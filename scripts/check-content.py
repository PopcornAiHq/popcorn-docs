#!/usr/bin/env python3
"""Enforce the frontmatter contract in `content/_frontmatter.md`.

That document tells a writer a file missing `id` or `summary` fails the build.
This is what makes that true. Without it the contract is a convention, and a
convention is what the summary cap was already losing to — a retrieval surface
returns many summaries in one response, so one long summary is a cost every
caller pays.

Checks, in the order a writer meets them:

* frontmatter parses at all
* `id` is present and equals the file's path under its part or kind, with a
  folder's `index.md` taking the folder's id, because the id is a permanent
  address and a file whose path disagrees with it has two; and no two files
  claim one id, as `cli.md` beside `cli/index.md` would
* `summary` is present and within the cap
* `lede`, when present, is a folded block within its own cap, with no code,
  URL or tool name in it. It is what a person reads under the title, so the
  details an agent needs belong in the summary instead
* no unwritten body is left behind a finished-looking summary
* every id in `concepts:` names a page that exists. The build drops a dangling
  one from "Related" rather than linking a 404, which is right for the site
  and exactly why nobody sees it: the reference just silently stops working
* `order`, when present, is a whole number from 1 — the build sorts by it, and
  a value it cannot read would crash the build rather than fail here by name
* no two pages in a part share an `order`. A part's pages are numbered in
  one sequence, and a tie would be settled by title, out of sight
* `layout`, when present, is `lookup` — the only layout the build knows, so
  anything else would silently render as an ordinary page
* `generated`, when present, names the script that writes the page, and
  the script exists, and the page is a reference page. It is what marks a page
  as generated — for a reader opening the file, for the build, which names
  such a page in llms-full.txt without inlining it, and for the script, which
  rewrites or removes only the pages that name it
* a generated region (`fences.py`) is a well-formed pair of markers, on a
  page whose `generated:` names the script that fills it
* `updated` and `version` only on a generated page, never both. `updated`,
  when present, is a real `YYYY-MM-DD` date: a malformed one would be a
  claim about freshness nobody can read. A hand-written page has neither: git
  knows when it changed. The old names, `deployed:` and `platform:`, are
  refused
* no `source:` field. The backend symbols behind a page are private names,
  kept in a mapping in the private backend repository; this repository is
  public, so a page that lists them leaks them, and this is the guard that
  stops one page at a time bringing the field back
* the page is in `content/using-popcorn/` or `content/building-templates/`,
  which is its part: Using Popcorn or Building Routine Templates. The sidebar and search read
  it, so a page in any other directory would belong to neither. The
  glossary and the reference pages serve both parts, in `content/glossary/`
  and `content/reference/`. A `part:` field is refused, because the
  directory says it and a field could only disagree; so is its old name,
  `layer:`
* no `applies_to:` field. It recorded which readers a page was for and
  nothing read it; a page that needs the CLI says so
  in its prose
* no `product_terms:` field. It named the product terms a page written in
  the platform's words explained; every page is now written in the
  product's words, so nothing reads it
"""

from __future__ import annotations

import datetime
import pathlib
import re
import sys

import fences

SUMMARY_MAX = 400
# A link preview cuts a description off at about this length, and a lede that
# needs more is doing the summary's job.
LEDE_MAX = 160
BODY_MIN_WORDS = 60
ROOT = pathlib.Path(__file__).resolve().parent.parent

_DOC = re.compile(r"^---\n(?P<fm>.*?)\n---\n(?P<body>.*)$", re.S)
_ID = re.compile(r"^id:\s*(\S+)", re.M)
_SUMMARY = re.compile(r"^summary:\s*>\n(?P<block>(?:[ \t]{2,}.*\n)+)", re.M)
_LEDE = re.compile(r"^lede:\s*(?P<value>.*)\n(?P<block>(?:[ \t]{2,}.*\n)*)", re.M)
# What a person should not meet in a lede: inline code, a bare address, and a
# snake_case name such as get_workspace, which is a tool's.
_LEDE_DETAIL = re.compile(r"`|https?://|\b[a-z]+_[a-z_]+\b")
_ORDER = re.compile(r"^order:\s*(?P<value>.*)$", re.M)
_LAYOUT = re.compile(r"^layout:\s*(?P<value>.*)$", re.M)
LAYOUTS = {"lookup"}
_GENERATED = re.compile(r"^generated:[ \t]*(?P<value>.*)$", re.M)
_UPDATED = re.compile(r"^updated:[ \t]*(?P<value>.*)$", re.M)
_VERSION = re.compile(r"^version\s*:", re.M)
_DEPLOYED = re.compile(r"^deployed\s*:", re.M)
_OLD_PLATFORM = re.compile(r"^platform\s*:", re.M)
_CONCEPTS = re.compile(r"^concepts:\s*\[(?P<ids>[^\]]*)\]", re.M)
_SOURCE = re.compile(r"^source\s*:", re.M)
_PART = re.compile(r"^part\s*:", re.M)
# The parts' directories; emit.py maps each to the part's short name.
PARTS = {"using-popcorn", "building-templates"}
SHARED = {"glossary", "reference"}
_LAYER = re.compile(r"^layer\s*:", re.M)
_APPLIES_TO = re.compile(r"^applies_to\s*:", re.M)
_PRODUCT_TERMS = re.compile(r"^product_terms\s*:", re.M)


def check(path: pathlib.Path, ids: set[str]) -> list[str]:
    text = path.read_text()
    doc = _DOC.match(text)
    if not doc:
        return ["no frontmatter block"]

    problems: list[str] = []
    front, body = doc.group("fm"), doc.group("body")

    ident = _ID.search(front)
    if not ident:
        problems.append("no id")
    elif ident.group(1) != page_id(path):
        problems.append(f"id '{ident.group(1)}' is not its path; it should be '{page_id(path)}'")

    summary = _SUMMARY.search(front)
    if not summary:
        problems.append("no summary, or it is not a folded block (summary: >)")
    else:
        folded = " ".join(
            line.strip() for line in summary.group("block").splitlines()
        ).strip()
        if len(folded) > SUMMARY_MAX:
            problems.append(f"summary is {len(folded)} chars, cap is {SUMMARY_MAX}")

    lede = _LEDE.search(front)
    if lede and lede.group("value").strip() != ">":
        problems.append("lede is not a folded block (lede: >)")
    elif lede:
        folded = " ".join(
            line.strip() for line in lede.group("block").splitlines()
        ).strip()
        if not folded:
            problems.append("lede is empty")
        elif len(folded) > LEDE_MAX:
            problems.append(f"lede is {len(folded)} chars, cap is {LEDE_MAX}")
        if detail := _LEDE_DETAIL.search(folded):
            problems.append(f"lede has '{detail.group()}' in it; code, URLs and tool names go in the summary")

    concepts = _CONCEPTS.search(front)
    if concepts:
        for ref in (i.strip() for i in concepts.group("ids").split(",")):
            if ref and ref not in ids:
                problems.append(f"concepts: '{ref}' is not the id of any page")
    used = re.search(r"^used_with:\s*\[(?P<ids>[^\]]*)\]", front, re.M)
    if used:
        for ref in (i.strip() for i in used.group("ids").split(",")):
            if ref and ref not in ids:
                problems.append(f"used_with: '{ref}' is not the id of any page")
    parent = re.search(r"^parent:\s*(\S+)\s*$", front, re.M)
    if parent and parent.group(1) not in ids:
        problems.append(f"parent: '{parent.group(1)}' is not the id of any page")

    order = _ORDER.search(front)
    if order and not order.group("value").strip().isdigit():
        problems.append(f"order '{order.group('value').strip()}' is not a whole number")
    elif order and int(order.group("value")) < 1:
        problems.append("order starts at 1")

    layout = _LAYOUT.search(front)
    if layout and layout.group("value").strip() not in LAYOUTS:
        problems.append(f"layout '{layout.group('value').strip()}' is not one of {sorted(LAYOUTS)}")

    generated = _GENERATED.search(front)
    if generated:
        script = generated.group("value").strip()
        if not script.startswith("scripts/") or not (ROOT / script).is_file():
            problems.append(f"generated: '{script}' is not a script in scripts/")
        if section_of(path) != "reference":
            problems.append("generated: is for a reference page; a generator writes only there")

    if fences.unbalanced(body):
        problems.append("a generated region's markers are unpaired or misnamed (see scripts/fences.py)")
    if fences.names(body) and not generated:
        problems.append("generated regions need generated: naming the script that fills them")

    updated = _UPDATED.search(front)
    if len(_UPDATED.findall(front)) > 1:
        problems.append("updated: appears more than once; the build would show the last")
    if updated and _VERSION.search(front):
        problems.append("a page has version: or updated:, never both")
    if (updated or _VERSION.search(front)) and not generated:
        problems.append("updated: and version: are for a generated page; git knows when a hand-written one changed")
    elif updated:
        value = updated.group("value").strip()
        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                raise ValueError
            datetime.date.fromisoformat(value)
        except ValueError:
            problems.append(f"updated '{value}' is not a YYYY-MM-DD date")
    if _DEPLOYED.search(front) or _OLD_PLATFORM.search(front):
        problems.append("deployed: and platform: are old names of the date field; write updated:")

    # The glossary and the references serve both parts; every other page is in one.
    # A page's part is its directory; the glossary and the references serve both.
    if section_of(path) not in PARTS | SHARED:
        problems.append(
            f"content/{section_of(path)}/ is not a part ({', '.join(sorted(PARTS))}) "
            f"or a shared kind ({', '.join(sorted(SHARED))}); move the page into one"
        )
    if _PART.search(front) or _LAYER.search(front):
        problems.append("part: (or layer:) is refused — a page's part is the directory it is in")

    if _APPLIES_TO.search(front):
        problems.append("applies_to: is retired — say in the page's prose when it needs the CLI")
    if _PRODUCT_TERMS.search(front):
        problems.append(
            "product_terms: is retired — every page is written in the product's words, "
            "so none needs to declare which it explains"
        )

    if _SOURCE.search(front):
        problems.append(
            "source: is refused — a page's backend symbols are private and live "
            "in the backend's mapping, not here (see content/_frontmatter.md)"
        )

    words = len(body.split())
    if words < BODY_MIN_WORDS:
        problems.append(f"body is {words} words; a stub is not publishable")

    return problems


def shared_orders(files: list[pathlib.Path]) -> dict[pathlib.Path, list[str]]:
    """Each page whose `order` another page in its part also has, and with whom.

    A page's part is its directory. Pages with no part are numbered within
    their kind, so they are left out."""
    seen: dict[tuple[str, str], list[pathlib.Path]] = {}
    for path in files:
        doc = _DOC.match(path.read_text())
        if not doc:
            continue
        part, order = section_of(path), _ORDER.search(doc.group("fm"))
        if part in PARTS and order:
            key = (part, order.group("value").strip())
            seen.setdefault(key, []).append(path)
    out: dict[pathlib.Path, list[str]] = {}
    for (part, order), paths in seen.items():
        for path in paths if len(paths) > 1 else []:
            others = ", ".join(page_id(o) for o in paths if o != path)
            out[path] = [f"order {order} is also {others}'s, in part {part}"]
    return out


def section_of(path: pathlib.Path) -> str:
    """The content folder a page is in: its part's or its kind's, the top one."""
    return path.relative_to(ROOT / "content").parts[0]


def page_id(path: pathlib.Path) -> str:
    """The id a page's path gives it: the path under its part or kind, without
    `.md`, with a folder's `index.md` taking the folder's id. A generated
    reference page nests under the pages above it, so its id is its URL:
    `reference/mcp/tools/send-message.md` is `mcp/tools/send-message`."""
    rel = path.relative_to(ROOT / "content" / section_of(path)).with_suffix("")
    return str(rel.parent if rel.name == "index" else rel)


def main() -> int:
    files = sorted((ROOT / "content").rglob("*.md"))
    files = [f for f in files if not f.name.startswith("_")]
    if not files:
        print("✖  no content files found", file=sys.stderr)
        return 1

    # A page's id is its path, which the id check above enforces, so these
    # are the ids a `concepts:` entry may name.
    ids = {page_id(f) for f in files}
    claims: dict[str, list[pathlib.Path]] = {}
    for f in files:
        claims.setdefault(page_id(f), []).append(f)
    twins = {f: [f"id '{i}' is also {', '.join(str(o.relative_to(ROOT)) for o in fs if o != f)}'s"]
             for i, fs in claims.items() if len(fs) > 1 for f in fs}
    shared = shared_orders(files)
    failed = 0
    for path in files:
        problems = check(path, ids) + shared.get(path, []) + twins.get(path, [])
        if problems:
            failed += 1
            print(f"\n✖  {path.relative_to(ROOT)}")
            for problem in problems:
                print(f"     {problem}")

    if failed:
        print(
            f"\n   {failed} of {len(files)} files break the contract in "
            "content/_frontmatter.md.\n"
        )
        return 1

    print(f"✔  {len(files)} content files satisfy the frontmatter contract")
    return 0


if __name__ == "__main__":
    sys.exit(main())
