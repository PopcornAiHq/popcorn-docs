#!/usr/bin/env python3
"""Regenerate the MCP pages in `content/reference/` from the server's tool definitions.

The pages list the tools the hosted Popcorn MCP server exposes, each with its
arguments, as the server itself declares them: the name and signature of each
function registered with `@mcp.tool`, its docstring, and its annotations.
Each tool has a page of its own (`mcp/tools/send-message.md`) with its
signature, arguments and example, and the Tools page (`mcp/tools/index.md`)
lists every tool by area (`AREAS`) and A to Z, one line each. They are generated, never
hand-written, for the same reason as the activity reference — the
definitions are what the server serves, and a hand-kept list is a second
source that can only drift from them. The Tools page's prose and frontmatter
are hand-written, though: this script fills only its `areas` and `tools` regions
(`fences.py`).

The MCP overview above them, `mcp/index.md`, is hand-written: what the
server offers, how to connect, and what every tool shares, none of which a
tool definition says. It carries no `generated:` line, so this script leaves
it alone.

The server lives in the private backend, so this runs only where a backend
checkout exists, named by `$POPCORN_BACKEND` (default `$HOME/popcorn/backend`),
the same checkout `scripts/drift.py` reads. With none there it prints a notice
and exits 0. It reads the source with `ast` and imports nothing, so it needs
none of the backend's dependencies. Check the checkout is on current main
before running: the page describes whatever that checkout defines.

    python3 scripts/sync-mcp.py            # read the checkout, write the pages
    python3 scripts/sync-mcp.py --check    # exit 1 if any page is stale
    python3 scripts/sync-mcp.py --platform-version V

After each prod deploy the backend's deploy pipeline runs the last form
against the deployed checkout with the deploy's version, then opens a pull
request here as the docs bot when the page changed. `--platform-version` sets
the page's `updated:` date; `platform_version.py` says when that line moves.

Some tools carry a worked example: a request a person might make, the calls
an assistant makes for it, and what each returns. The backend writes these as
`services/mcp/examples/<tool>.json` by running the real tools against fixed
sample data in its own tests, which fail when a tool's output stops matching
its file; this script only reads them, and trims what it shows — the
workspace line and long cursors — without changing the files. An example
naming a tool the server does not define stops the sync, since a rename must
carry its example along.

Some tools also take `options`, one object holding the arguments that change
how a call runs. The server adds it as it starts, with a decorator, so it is
in no tool's own definition: this script reads the keys and the wording from
the module that adds it, and stops if a decorated tool's page comes out
without them.

Descriptions come from backend docstrings, which can carry internal
references a public page must not; the leak guard runs on the generated page
like any other, and the fix for a hit is the docstring, not this script.
"""

from __future__ import annotations

import argparse
import ast
import json
import os
import pathlib
import re
import sys
import textwrap

import fences
import platform_version

ROOT = pathlib.Path(__file__).resolve().parent.parent
REFERENCE = ROOT / "content" / "reference"
# Written into every page this script generates; it is also how the script
# knows which pages under its folder are its own to rewrite or remove.
GENERATED_BY = "scripts/sync-mcp.py"
# The tool index, and the parent of every tool's page: its URL is the folder
# the tool pages sit in.
TOOLS = "mcp/tools"
# Where the MCP pages sit among the reference pages. The overview
# (`mcp/index.md`) is `ORDER` and the Tools page `ORDER + 1`, both hand-written
# with their own `order:`; each tool's page follows from `ORDER + 2`.
ORDER = 300
DEFAULT_BACKEND = pathlib.Path.home() / "popcorn" / "backend"
TOOLS_DIR = ("services", "mcp", "tools")
EXAMPLES_DIR = ("services", "mcp", "examples")
INTERNAL_TOOLS = ("services", "mcp", "internal_tools.py")
ROUTINE_TOOLS = ("services", "mcp", "routine_tools.py")
OPTIONS = ("services", "mcp", "options.py")

_ARG = re.compile(r"^(?P<name>\w+):\s*(?P<text>.*)$")
# The end of a description's first sentence: a stop followed by a capital, or
# by a tool's snake_case name ("… the table. update_row needs …"), which starts
# a sentence lowercase. An "e.g." or "i.e." before one does not end it.
_SENTENCE_END = re.compile(r"(?<!\be\.g\.)(?<!\bi\.e\.)(?<=[.!?])\s+(?=[A-Z]|[a-z]+_[a-z_]+\b)")

# The concept page each tool module's tools are about, shown as Related on a
# tool's page: the idea behind the tool, for a reader who has its arguments
# and wants the why. The server files its tools one module per area, so the
# map is by module. None says the area has no concept page of its own; a
# module missing here stops the sync, so a new area is placed, not dropped.
CONCEPTS: dict[str, tuple[str, ...] | None] = {
    "context": None,
    "invites": None,
    "profile": None,
    "details": ("routines",),
    "new_project": ("set-up-a-routine",),
    "routine_change": ("steps",),
    "messages": None,
    "search_messages": None,
    "check_in": ("catching-up", "agent-chat"),
    "mark_caught_up": ("catching-up", "agent-chat"),
    "loops": ("loops",),
    "loop_lookup": ("loops",),
    "app_bundle": ("copying-a-template", "versions"),
    "code_blocks": ("template-authoring",),
    "flows": ("flow-grammar",),
    "setup": ("set-up-a-routine",),
    "settings": ("routine-settings",),
    "instructions": ("instructions",),
    "agent_store": ("tables",),
    "triggers": ("triggers",),
    "connections": ("connections",),
    "references": ("reference-documents",),
    "status": ("actions-and-status",),
    "actions": ("actions-and-status",),
    "history": ("history",),
    "memories": None,
    "notifications": ("notifications",),
    "docs": None,
}
# The area of Popcorn each tool module's tools serve, in the order the Tools
# page lists them: what a reader is doing, rather than which page explains
# it. A module missing here stops the sync, as one missing from CONCEPTS
# does, so a new module is placed in an area, not left out.
AREAS: dict[str, tuple[str, ...]] = {
    "Agent Chat": ("check_in", "mark_caught_up", "messages", "search_messages", "loops", "loop_lookup"),
    "You and your Workspace": ("context", "profile", "invites", "memories", "notifications"),
    "Docs": ("docs",),
    "Working a Routine": ("details", "status", "actions", "agent_store", "history", "triggers"),
    "Setting up a Routine": ("new_project", "setup", "connections", "references"),
    "Changing how a Routine works": ("settings", "instructions", "routine_change"),
    "Building a template": ("app_bundle", "code_blocks", "flows"),
}
# Stands in a signature for a default that is no value a caller could send.
UNSET = "…"
# Long enough that no word or shortened ID matches, only an opaque token.
_LONG_TOKEN = re.compile(r"[A-Za-z0-9+/=_-]{32,}")

def backend() -> pathlib.Path | None:
    path = pathlib.Path(os.environ.get("POPCORN_BACKEND") or DEFAULT_BACKEND).expanduser()
    return path if path.joinpath(*TOOLS_DIR).is_dir() else None


def docstring(text: str) -> tuple[str, dict[str, str]]:
    """Split a Google-style docstring into its prose and its `Args:` entries.

    Prose after the `Args:` block, as in a closing "provide one or the other"
    note, is kept with the summary rather than dropped.
    """
    prose: list[str] = []
    args: dict[str, str] = {}
    current: str | None = None
    in_args = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped == "Args:":
            in_args = True
            continue
        if in_args and line.startswith("    ") and stripped:
            arg = _ARG.match(stripped)
            if arg and not line.startswith("        "):
                current = arg.group("name")
                args[current] = arg.group("text")
            elif current:
                args[current] += " " + stripped
            continue
        if in_args and not stripped:
            continue
        in_args = False
        prose.append(line.rstrip())
    # Lines and blank lines kept: a description's paragraphs, lists and
    # example lines are its structure, and description() lays them out.
    return "\n".join(prose).strip(), args


def kind(annotation: ast.expr | None) -> tuple[str, bool]:
    """(type as a reader writes it, whether None is allowed)."""
    if annotation is None:
        return "", True
    text = ast.unparse(annotation)
    optional = "| None" in text or text.startswith("Optional[")
    text = text.replace(" | None", "")
    literal = re.fullmatch(r"Literal\[(.*)\]", text)
    if literal:
        values = [v.strip().strip("'\"") for v in literal.group(1).split(",")]
        text = "one of " + ", ".join(f"`{v}`" for v in values)
    else:
        text = f"`{text}`"
    return text, optional


def hints(decorator: ast.Call, named: dict[str, ast.expr]) -> dict[str, bool]:
    """A tool's annotations, written in its decorator or as a constant of its
    module that several tools share."""
    for kw in decorator.keywords:
        value = named.get(kw.value.id) if isinstance(kw.value, ast.Name) else kw.value
        if kw.arg == "annotations" and isinstance(value, ast.Call):
            return {
                k.arg: bool(k.value.value)
                for k in value.keywords
                if k.arg and isinstance(k.value, ast.Constant)
            }
    return {}


def hidden(root: pathlib.Path) -> set[str]:
    """The tools the page leaves out by name: the keys of
    `EXTERNAL_EXCLUDED_TOOLS` in the server's dispatch module, the names in
    its `SWITCHER_TOOLS`, and those in `ROUTINE_TOOLS`, in a module of its
    own. They stay defined in the server, so nothing else marks them. A
    checkout that predates a module or a set hides nothing by it; a set that
    is there but can't be read stops the sync, since its tools would
    otherwise be published."""
    names: set[str] = set()
    for source, wanted in (
        (INTERNAL_TOOLS, ("EXTERNAL_EXCLUDED_TOOLS", "SWITCHER_TOOLS")),
        (ROUTINE_TOOLS, ("ROUTINE_TOOLS",)),
    ):
        path = root.joinpath(*source)
        if not path.exists():
            continue
        named = constants(ast.parse(path.read_text()))
        for name in wanted:
            if name in named:
                names |= tool_names(name, named[name])
    return names


def tool_names(name: str, value: ast.expr) -> set[str]:
    """The strings in a set of tool names: a dict's keys, a set literal, or
    `frozenset({...})`."""
    if isinstance(value, ast.Call) and value.args:
        value = value.args[0]
    items = value.keys if isinstance(value, ast.Dict) else getattr(value, "elts", None)
    if items is None or not all(isinstance(i, ast.Constant) for i in items):
        sys.exit(f"✖  can't read the tool names in the server's `{name}` — hidden() expects them written out")
    return {i.value for i in items}


def constants(module: ast.Module) -> dict[str, ast.expr]:
    """The values a tool module assigns at its top level, by name."""
    found = {}
    for node in module.body:
        if isinstance(node, ast.Assign):
            found.update({t.id: node.value for t in node.targets if isinstance(t, ast.Name)})
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.value:
            found[node.target.id] = node.value
    return found


def default_text(default: ast.expr, named: dict[str, ast.expr]) -> str | None:
    """An argument's default as the page writes it, or None for null.

    A default given by name is the value that name holds: the name is the
    server's own and means nothing to a caller. One that holds no plain value
    is `UNSET`: a tool uses such a marker to tell an argument left out from
    one sent as null."""
    if isinstance(default, ast.Name):
        default = named.get(default.id, default)
    try:
        value = ast.literal_eval(default)
    except ValueError:
        return UNSET
    return None if value is None else ast.unparse(default).strip("'\"")


def shared_options(root: pathlib.Path) -> tuple[list[str], ast.JoinedStr]:
    """The keys `options` can hold, in the server's order, and the f-string
    its description is written from: `_KEYS` and what `_doc_line` returns, in
    the module that adds the argument. Stops the sync when either has changed
    shape, since the pages would otherwise lose the argument unnoticed."""
    path = root.joinpath(*OPTIONS)
    module = ast.parse(path.read_text()) if path.exists() else ast.Module([], [])
    keys = constants(module).get("_KEYS")
    line = next(
        (n.value for f in module.body if isinstance(f, ast.FunctionDef) and f.name == "_doc_line"
         for n in f.body if isinstance(n, ast.Return)),
        None,
    )
    if (
        not isinstance(keys, ast.Dict)
        or not all(isinstance(k, ast.Constant) for k in keys.keys)
        or not isinstance(line, ast.JoinedStr)
        or [ast.unparse(v.value) for v in line.values if isinstance(v, ast.FormattedValue)] != ["listed"]
    ):
        sys.exit("✖  can't read the keys and wording of `options` from the server's options module — "
                 "shared_options() expects `_KEYS` and `_doc_line` there")
    return [k.value for k in keys.keys], line


def options_arg(args: list[dict], keys: list[str], line: ast.JoinedStr) -> dict:
    """The `options` argument of a tool taking ``args``: it holds the shared
    keys the tool has an argument for, as the server's `option_keys` picks them."""
    named = {a["name"] for a in args}
    listed = ", ".join(f"`{k}`" for k in keys if k in named)
    text = "".join(v.value if isinstance(v, ast.Constant) else listed for v in line.values)
    return {"name": "options", "type": "`dict[str, Any]`", "required": False, "default": None,
            "text": text.removeprefix("options: ")}


def tools(root: pathlib.Path) -> list[dict]:
    """Every tool a person's assistant gets, by name."""
    skip = hidden(root)
    shared = None
    found = []
    for path in sorted(root.joinpath(*TOOLS_DIR).glob("*.py")):
        source = path.read_text()
        if "@mcp.tool" in source and path.stem not in CONCEPTS:
            sys.exit(f"✖  tool module {path.stem!r} has no entry in CONCEPTS — name the page its tools are about, or None")
        module = ast.parse(source)
        named = constants(module)
        for node in ast.walk(module):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            decorator = next(
                (d for d in node.decorator_list
                 if isinstance(d, ast.Call) and ast.unparse(d.func) == "mcp.tool"),
                None,
            )
            if decorator is None or node.name in skip:
                continue
            summary, described = docstring(ast.get_docstring(node) or "")
            params = node.args.args
            defaults = [None] * (len(params) - len(node.args.defaults)) + node.args.defaults
            args = []
            for param, default in zip(params, defaults):
                type_text, optional = kind(param.annotation)
                args.append({
                    "name": param.arg,
                    "type": type_text,
                    "required": default is None and not optional,
                    "default": None if default is None else default_text(default, named),
                    "text": described.get(param.arg, ""),
                })
            if any(ast.unparse(d) == "takes_options" for d in node.decorator_list):
                shared = shared or shared_options(root)
                args.append(options_arg(args, *shared))
            found.append({"name": node.name, "summary": summary, "module": path.stem,
                          "hints": hints(decorator, named), "args": args})
    return sorted(found, key=lambda t: t["name"])


# A tool the server gives `options`, found in the source text and not through
# tools(), so that check_options() doesn't share a mistake with what it checks.
_TAKES_OPTIONS = re.compile(r"^[ \t]*@takes_options\b.*\n(?:[ \t]*@.*\n)*[ \t]*(?:async )?def (\w+)", re.M)


def check_options(root: pathlib.Path, wanted: dict[pathlib.Path, str]) -> None:
    """Stop unless every tool the server gives `options` shows it, in its call
    and in its arguments table with at least one key."""
    skip = hidden(root)
    takes = {
        name
        for path in root.joinpath(*TOOLS_DIR).glob("*.py")
        for name in _TAKES_OPTIONS.findall(path.read_text())
    } - skip
    if not takes and root.joinpath(*OPTIONS).exists():
        sys.exit("✖  the server has an options module but no tool decorated with `@takes_options` — "
                 "has the decorator been renamed?")
    missing = []
    for name in sorted(takes):
        page = wanted.get(REFERENCE / f"{tool_id(name)}.md", "")
        if not re.search(rf"^{name}\(.*\boptions=None\)$", page, re.M) or not re.search(
            r"^\| `options` \|.*: `\w+`", page, re.M
        ):
            missing.append(name)
    if missing:
        sys.exit(f"✖  {len(missing)} tool page(s) lack the `options` argument the server gives them: "
                 f"{', '.join(missing)}")


def examples(root: pathlib.Path, names: set[str]) -> dict[str, dict]:
    """The worked examples by the tool each documents.

    A hidden tool's example is skipped with its tool. Every call in the rest
    must name a tool on the page: a stale example would show a call nobody
    can make, so it stops the sync instead.
    """
    skip = hidden(root)
    found = {}
    for path in sorted(root.joinpath(*EXAMPLES_DIR).glob("*.json")):
        example = json.loads(path.read_text())
        if example["tool"] in skip:
            continue
        unknown = {c["tool"] for c in example["calls"]} - names
        if example["tool"] not in names or unknown:
            sys.exit(f"✖  example {path.name} calls a tool the server doesn't define: "
                     f"{sorted(unknown | ({example['tool']} - names))}")
        found[example["tool"]] = example
    return found


def call(tool: str, arguments: dict) -> str:
    """A call as the server's own responses write one: `name(arg="value")`."""
    args = ", ".join(f"{k}={json.dumps(v, ensure_ascii=False)}" for k, v in arguments.items())
    return f"{tool}({args})"


def shown_response(response: str) -> str:
    """A response as the page shows it: without the workspace line every
    response opens with, which the page's introduction states once, and with
    any long opaque token, such as a cursor, cut to its first characters. The
    point of an example is the response's shape, which neither carries."""
    lines = response.splitlines()
    if lines and lines[0].startswith("Workspace: "):
        lines = lines[1:]
    return "\n".join(_LONG_TOKEN.sub(lambda m: m.group()[:8] + "…", line) for line in lines)


def worked(example: dict) -> list[str]:
    """The example under a tool's arguments: the request on one line, then one
    block holding each call, marked `→`, and the response it returns, a blank
    line apart so the call stands out from the output. The response is a block
    because its line breaks are part of the payload."""
    out = [f"**Example** — “{' '.join(example['prompt'].split())}”", "", "```text"]
    for i, c in enumerate(example["calls"]):
        out += ([""] if i else []) + [f"→ {call(c['tool'], c['arguments'])}", "", shown_response(c["response"])]
    return out + ["```", ""]


def access(tool: dict) -> str:
    """The tool's access hints as badges, which the renderer colours, and
    `[dry run]` on a tool that takes `confirm`: it only previews until called
    again with `confirm=true`, the convention an assistant most often misses."""
    h = tool["hints"]
    if h.get("readOnlyHint"):
        words = ["read-only"]
    else:
        words = ["writes"]
        if h.get("destructiveHint"):
            words.append("destructive")
        if h.get("idempotentHint"):
            words.append("idempotent")
    if any(a["name"] == "confirm" for a in tool["args"]):
        words.append("dry run")
    return " ".join(f"[{w}]" for w in words)


def tool_id(name: str) -> str:
    """A tool's page id: `send_message` → `mcp/tools/send-message`. Dashes, like
    every other address on the site; the page's title keeps the tool's name."""
    return f"{TOOLS}/" + name.replace("_", "-")


_BULLET = re.compile(r"^[-*] ")
# A line of example input, such as one of update_routine_setting's change
# shapes: JSON, shown as code rather than run into the prose around it. It
# opens as JSON does, `{"` or `[{` or `["`: a wrapped line of prose can start
# with a bracketed marker ("[secret]. Keep it…") and is still prose.
_CODE_LINE = re.compile(r'^(?:\{"|\[[{"])')
# A JSON object written inline in a sentence, as an example argument. Shown
# as code: in prose, the site would read a "* * *" in it as emphasis.
_INLINE_JSON = re.compile(r'(?<!`)\{"[^{}`]*\}(?!`)')


# Text inline() leaves as it is: code already, a link, or an address.
_KEPT = re.compile(r"`[^`]*`|\[[^\]]*\]\([^)]*\)|https?://\S+")
# An argument given a value, as a call writes it: confirm=true, sort="recent".
_ASSIGNED = re.compile(
    r'(?<![\w`])[a-z][a-z0-9_]*=(?:true|false|None|"[^"]*"|-?\d+|[a-z][a-z0-9_]*)\b'
)
# A snake_case name: a tool's or an argument's. Not the last part of a
# dotted name (foundation.store.upsert_rows), nor a call written out.
_IDENT = re.compile(r"(?<![\w.`/-])[a-z][a-z0-9]*(?:_[a-z0-9]+)+(?![\w(`])")
# A paragraph that opens with a short label and then a sentence of its own
# ("Webhooks: For a webhook Connection, …") is a topic: the label is set as
# a run-in heading, so a long description can be scanned. The capital after
# the colon is what makes it a label; "Its schedule is unchanged: the next
# run still happens" is a sentence, and stays one.
_LABEL = re.compile(r"^([A-Z][\w'’-]*(?: [\w'’-]+){0,3}): ([A-Z].*)$")


class Inline:
    """Sets the names a description uses as code, whether or not the
    docstring did: every tool name, each linking its page the first time a
    page names it (never the page's own tool), and every other snake_case
    name or argument=value, as an argument table and a call show them. What
    is code, a link or an address already is left as it is. The docstrings
    are written for an assistant, which reads them as plain text either way;
    this is only how the site shows them."""

    def __init__(self, names: set[str], own: str) -> None:
        self.names, self.own, self.linked = names, own, {own}

    def _ident(self, m: re.Match) -> str:
        name = m.group(0)
        if name in self.names and name not in self.linked:
            self.linked.add(name)
            return f"[`{name}`](https://docs.popcorn.ai/{tool_id(name)}.md)"
        return f"`{name}`"

    def __call__(self, text: str) -> str:
        for pattern, sub in (
            (_INLINE_JSON, lambda m: f"`{m.group(0)}`"),
            (_ASSIGNED, lambda m: f"`{m.group(0)}`"),
            (_IDENT, self._ident),
        ):
            out, last = [], 0
            for kept in _KEPT.finditer(text):
                out += [pattern.sub(sub, text[last:kept.start()]), kept.group(0)]
                last = kept.end()
            text = "".join(out + [pattern.sub(sub, text[last:])])
        return text


def description(text: str, inline=lambda t: t) -> list[str]:
    """A description's text as Markdown: each paragraph a paragraph, a run of
    `- ` lines a list (an indented line continues the item above it), and a
    run of JSON lines a code block. Docstrings are written as plain text, so
    without this every line break is lost and a page reads as one block.
    ``inline`` sets the names in prose and list items (Inline); a paragraph
    that opens with a label ("Webhooks: …") starts with it in bold."""
    out: list[str] = []
    for paragraph in re.split(r"\n\s*\n", text.strip()):
        prose: list[str] = []
        items: list[str] = []
        code: list[str] = []

        def flush() -> None:
            if prose:
                text = " ".join(" ".join(prose).split())
                label = _LABEL.match(text) if not out or out[-1] == "" else None
                if label:
                    text = f"**{label.group(1)}.** {inline(label.group(2))}"
                else:
                    text = inline(text)
                out.extend([text, ""])
                prose.clear()
            if items:
                out.extend([*(f"- {inline(' '.join(i.split()))}" for i in items), ""])
                items.clear()
            if code:
                out.extend(["```text", *code, "```", ""])
                code.clear()

        for line in paragraph.splitlines():
            stripped = line.strip()
            if _CODE_LINE.match(stripped):
                if not code:
                    flush()
                code.append(stripped)
            elif _BULLET.match(stripped):
                if not items:
                    flush()
                items.append(stripped[2:])
            elif items and line.startswith((" ", "\t")):
                items[-1] += " " + stripped
            else:
                if items or code:
                    flush()
                prose.append(stripped)
        flush()
    return out


def lead(summary: str) -> tuple[str, str]:
    """A description split into its first sentence and the rest. Only the
    first paragraph is split; the paragraphs after it are returned as written,
    for description() to lay out."""
    first, _, others = summary.strip().partition("\n\n")
    parts = _SENTENCE_END.split(" ".join(first.split()), maxsplit=1)
    rest = "\n\n".join(x for x in (parts[1] if len(parts) > 1 else "", others.strip()) if x)
    return parts[0], rest


def cell(text: str) -> str:
    return " ".join(str(text).split()).replace("|", "\\|")


def signature(tool: dict) -> str:
    """The call as an assistant writes it: required arguments by name, the rest
    with their defaults."""
    parts = []
    for a in tool["args"]:
        if a["required"]:
            parts.append(a["name"])
        else:
            default = a["default"]
            # The parsed default has lost its quotes, so a number or a boolean
            # is written bare and anything else as the string it was.
            if default is None:
                default = "None"
            elif default != UNSET and not re.fullmatch(r"-?\d+(\.\d+)?|True|False", default):
                default = json.dumps(default)
            parts.append(f"{a['name']}={default}")
    return f"{tool['name']}({', '.join(parts)})"


def header(*, id: str, title: str, order: int, summary: str, lede: str,
           concepts: list[str], lookup: bool, parent: str = "",
           used_with: list[str] = ()) -> list[str]:
    wrapped = lambda text: textwrap.wrap(text, 76, break_on_hyphens=False)
    return [
        "---",
        f"id: {id}",
        f"title: {title}",
        f"order: {order}",
        "group: MCP",
        *([f"parent: {parent}"] if parent else []),
        *(["layout: lookup"] if lookup else []),
        f"generated: {GENERATED_BY}",
        "summary: >",
        *(f"  {line}" for line in wrapped(summary)),
        *(["lede: >", *(f"  {line}" for line in wrapped(lede))] if lede else []),
        f"concepts: [{', '.join(concepts)}]",
        *([f"used_with: [{', '.join(used_with)}]"] if used_with else []),
        "---",
        "",
    ]


def named_tools(tool: dict, names: set[str]) -> list[str]:
    """The other tools a tool's description and argument notes name, in the
    order they first appear: the workflow it belongs to, as the server
    describes it ("list_rows shows the items; take_action acts on one").
    Read from the server's own text, so it follows each deploy."""
    text = " ".join([tool["summary"], *(a["text"] for a in tool["args"])])
    found = re.findall(r"(?<![\w.])([a-z]+(?:_[a-z]+)+)(?![\w(])|(?<![\w.])([a-z]+(?:_[a-z]+)+)\(", text)
    seen = []
    for a, b in found:
        n = a or b
        if n in names and n != tool["name"] and n not in seen:
            seen.append(n)
    return seen


def tool_page(tool: dict, shown: dict[str, dict], order: int, names: set[str]) -> str:
    """One tool: its badges, what it does, the call, its arguments and, where
    the server has one, a worked example. The summary is the tool's own first
    sentence, which is what an assistant searching for it should read."""
    first, rest = lead(tool["summary"])
    summary = cell(first)
    if len(summary) > 380:
        summary = summary[:377].rsplit(" ", 1)[0] + "…"
    out = header(
        id=tool_id(tool["name"]),
        title=tool["name"],
        order=order,
        summary=summary,
        lede="",
        concepts=list(CONCEPTS[tool["module"]] or ()),
        lookup=False,
        parent=TOOLS,
        used_with=[tool_id(n) for n in named_tools(tool, names)],
    )
    # The first sentence is the summary, which the page shows under its
    # title; the call comes next, as a usage line does, then the rest.
    out += [access(tool), "", "```", signature(tool), "```", ""]
    inline = Inline(names, tool["name"])
    if rest:
        out += description(rest, inline)
    if tool["args"]:
        out += ["## Arguments", "", "| Argument | Type | Notes |", "|---|---|---|"]
        for a in tool["args"]:
            note = inline(cell(a["text"]))
            # A docstring often states its own default; say it once.
            if a["default"] not in (None, UNSET) and "default" not in note.lower():
                note = f"{note} Default `{a['default']}`.".strip()
            name = f"`{a['name']}`" + (" [required]" if a["required"] else "")
            # A union type ("int | str") has pipes, which would split the row.
            out.append(f"| {name} | {a['type'].replace('|', chr(92) + '|')} | {note} |")
        out.append("")
    if tool["name"] in shown:
        out += worked(shown[tool["name"]])
    return "\n".join(out).rstrip() + "\n"


def tool_list(found: list[dict]) -> str:
    """The Tools page's `tools` region: every tool A to Z under a heading for
    its first letter, one line each — its badges and what it does, linking its
    page. The page around it, and its frontmatter, are hand-written; the tool
    pages are its children in the sidebar."""
    out = []
    letter = None
    for tool in sorted(found, key=lambda t: t["name"]):
        if tool["name"][0].upper() != letter:
            letter = tool["name"][0].upper()
            out += ["", f"## {letter}", ""]
        first, _ = lead(tool["summary"])
        out.append(f"- **[`{tool['name']}`](https://docs.popcorn.ai/{tool_id(tool['name'])}.md)** — "
                   f"{access(tool)} {cell(first)}")
    return "\n".join(out).strip("\n")


def area_table(found: list[dict]) -> str:
    """The Tools page's `areas` region: one row per area of Popcorn, in
    `AREAS` order, listing its tools A to Z, each linking its page."""
    placed = {m for modules in AREAS.values() for m in modules}
    missing = sorted({t["module"] for t in found} - placed)
    if missing:
        sys.exit(f"✖  tool module(s) {missing} have no area in AREAS — place each in one")
    rows = ["| Area | Tools |", "|---|---|"]
    for area, modules in AREAS.items():
        names = sorted(t["name"] for t in found if t["module"] in modules)
        if names:
            links = ", ".join(f"[`{n}`](https://docs.popcorn.ai/{tool_id(n)}.md)" for n in names)
            rows.append(f"| {area} | {links} |")
    return "\n".join(rows)


def pages(found: list[dict], shown: dict[str, dict]) -> dict[pathlib.Path, str]:
    """Every MCP page, by the path it is written to, without `updated:`."""
    names = {t["name"] for t in found}
    index = REFERENCE / TOOLS / "index.md"
    if not index.exists():
        sys.exit(f"✖  {index.relative_to(ROOT)} is missing — it is hand-written, with `areas` and `tools` regions")
    page = fences.fill(index.read_text(), {"areas": area_table(found), "tools": tool_list(found)}, str(index.relative_to(ROOT)))
    out = {index: platform_version.without(page)}
    for n, tool in enumerate(sorted(found, key=lambda t: t["name"]), 2):
        out[REFERENCE / f"{tool_id(tool['name'])}.md"] = tool_page(tool, shown, ORDER + n, names)
    return out


def ours(path: pathlib.Path) -> bool:
    """A page this script generated, by its `generated:` line. A hand-written
    page beside the generated ones is never this script's to remove."""
    return re.search(rf"^generated: {re.escape(GENERATED_BY)}$", path.read_text(), re.M) is not None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="exit 1 if the page differs, write nothing")
    platform_version.add_argument(ap)
    args = ap.parse_args()

    root = backend()
    if root is None:
        print("ℹ  no backend checkout found. The MCP server's source is in the private "
              "backend, so this runs only beside a checkout; set POPCORN_BACKEND to point at one.")
        return 0
    found = tools(root)
    if not found:
        sys.exit("✖  no @mcp.tool definitions found — has the server moved in the checkout?")

    shown = examples(root, {t["name"] for t in found})
    wanted = {
        path: platform_version.stamp(text, path.read_text() if path.exists() else "", args.platform)
        for path, text in pages(found, shown).items()
    }
    check_options(root, wanted)
    stale = [p for p in (REFERENCE / "mcp").rglob("*.md") if p not in wanted and ours(p) and not fences.names(p.read_text())]
    changed = [p for p, text in wanted.items() if not p.exists() or p.read_text() != text]
    if args.check:
        for p in changed + stale:
            print(f"✖  {p.relative_to(ROOT)} is stale — run scripts/sync-mcp.py", file=sys.stderr)
        if changed or stale:
            return 1
        print(f"✔  the {len(wanted)} MCP pages match the server's tool definitions")
        return 0
    if not changed and not stale:
        print(f"✔  the {len(wanted)} MCP pages already match — nothing to write")
        return 0
    for p in changed:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(wanted[p])
    for p in stale:
        p.unlink()
    print(f"✔  wrote {len(changed)} and removed {len(stale)} of the MCP pages ({len(found)} tools). "
          "Review the diff, then run the leak guard before committing.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
