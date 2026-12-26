# Frontmatter contract

Every file under `content/` carries this block. The build reads it; so does
the MCP server. A file missing `id` or `summary` fails the build.

```yaml
---
id: copying-a-template         # kebab-case, citable; never reused for another page
title: Copying a template      # a page about one thing is a noun phrase; a task is imperative: Set up a Routine
order: 2                       # reading position within its part
group: Making a change        # optional: sidebar topic within the part
parent: cli/commands         # optional: listed under that page in the sidebar
layout: lookup                 # optional: the page's own entries index the rail
generated: scripts/sync-cli.py # generated pages only: the script that writes it
version: 0.57.0                # optional, generated pages only: the release described
updated: 2026-09-25            # optional, generated reference pages only: the deploy that last changed it
summary: >                     # THE PRODUCT — under 400 characters
  A Copy of a Routine Template is the Workspace's own Version series of it.
  Publishing a Version to it reaches every Routine on the Copy, not just the
  one you edited.
lede: >                        # optional: what a person reads under the title, under 160 characters
  A Copy of a template is your Workspace's own, and its changes reach every
  Routine on it.
concepts: [versions, customizing-a-routine]   # other ids, for "see also" and search
---
```

## Field notes

**`id`** is the page's handle: its URL, what MCP responses and `get_doc` use,
and what another page's `concepts:` names. It is the file's path under its
part or kind, without `.md`, and a folder's `index.md` takes the folder's
id: a hand-written page is one word at the root (`steps`), and a generated
reference page nests under the pages above it (`content/reference/mcp/tools/
send-message.md` is `mcp/tools/send-message`, and `mcp/tools/index.md` is
`mcp/tools`). `check-content.py` fails an id that is not its path. An id never
changes meaning and is never reused for another page. When a page is merged
into another, its id is retired: removed everywhere it is named, in this
repository and in the ones that link it, not redirected. Choose one as if it
were a URL, because it is.

**`summary`** is what an agent gets back from `search_docs` and often the only
thing it ever reads. Three rules: state the fact, then its consequence; use the
product's words, as every page does; never open with "This page describes."

The 400-character cap is not a style preference. Search returns many summaries
in one response, and the whole response lands in the model's context, so an
uncapped summary is a cost every caller pays.

**`lede`** is what a person reads under the page's title, in the site's
search results and in a link preview. Write it for someone deciding whether
this is the page they want: one or two plain sentences, with no code, no
address and no tool name, which `check-content.py` refuses. A page without
one shows its summary there instead. The summary stays what agents read —
in `search_docs`, `llms.txt` and the page's Markdown twin — because an agent
acts on the details a lede leaves out.

**`source` is refused.** Listing the backend symbols a page describes in its
own frontmatter would publish private names in a public repository. The list
for each page lives in a mapping kept in the private backend repository,
keyed by the page's `id`, where the backend's own CI fails when a listed
symbol loses its definition. `check-content.py` fails a page that carries the
field, so the names cannot drift back in one page at a time.

Writing a page that describes specific backend behaviour means adding its
entry to that mapping, in a backend PR; `scripts/drift.py` reads it from a
local backend checkout. Omit a page from it when no single symbol owns what
it describes; do not invent one.

**`order`** is the page's place in its part's reading path, starting at 1.
A part's pages are numbered in one sequence, and no two pages in a part
share a number. Tasks come first, so a reader finds what they came to do
before the pages about one thing that the tasks link to. The sidebar, the previous/next links on every page and `llms.txt` all
follow it. The glossary and the references have no part and are numbered
within their kind. Filenames sort alphabetically, which is no reading order
at all — it once put an advanced task ahead of the one it builds on. Number by what a reader
needs first; a page with no `order:` goes after the ordered ones.
Renumbering is cheap, because nothing links to a position.

**`group`** is the page's topic: a heading in the site sidebar, under its
part's tab, holding every page about that topic. A group sits where its first
page does in reading order, so it needs no order of its own, and a later page
in it is listed there too. Pages without one are listed with no heading.
Spell a group identically on every page in it — the label is the
key. The Overview leads the group `Getting started` in `use`.

**`parent`** names another page's `id` to list this page under it in the
sidebar: indented beneath the parent, and shown only while the reader is on
the parent or one of its children, as the CLI's command pages sit under
Commands. `check-content.py` fails a parent that is not the id of any page.
A page with no parent is listed in its group as usual.

**`used_with`** is written by `sync-mcp.py` on an MCP tool's page: the other
tools its description names, in the order it names them, which the rail lists
as "Used with" above the concepts. A hand-written page never sets it, and
`check-content.py` fails an id that names no page.

**`layout: lookup`** is for a page read by looking something up in it rather
than top to bottom — the glossary and the reference pages. Its own entries
replace the rail's contents list, with a filter: each `##` heading is a
group, and each `###` heading or bold-led bullet (`- **term** — …`) is an
entry, so prose on such a page that needs bold-led points uses a numbered
list. It is the only value; omit the field for every other page.

**`generated`** names the script that writes the page, or part of it, and
is on every such page and no other: a wholly hand-written page leaves it out.
It is the one mark of a generated page. A person opening the file sees which
script writes it; the build names such a page in `llms-full.txt` without its
body; `check-vocabulary.py` leaves its wording to the platform it describes;
and the script rewrites or removes only the pages that name it, so a
hand-written page can sit beside generated ones, as the MCP overview does.
Every generated page is a reference page, and `check-content.py` fails the
field anywhere else, or naming a script that does not exist.

**Generated regions.** An index or landing page whose prose a person writes
around a list a script derives — the Tools page, the CLI overview, the
Commands page, the Activity Catalog — keeps that prose in the page and marks
the derived part:

```
<!-- generated: tools -->
…written by the script…
<!-- /generated -->
```

The script replaces only what is between the markers and leaves every other
line, frontmatter included, as written; `scripts/fences.py` says how. Such a
page carries `generated:` too, and its prose is edited in place like any
page's: `check-vocabulary.py` reads it, with the regions taken out. The
markers never reach a reader. `check-content.py` fails an unpaired marker,
and a region on a page whose `generated:` does not name a script, and the
script stops on a region it does not write or one it writes and the page
lacks.

**`version`** is written by a generator whose page describes one release of
something — `sync-cli.py` records the `popcorn` version it read — and is shown
beside the title. A hand-written page never sets it.

**`updated`** is `version`'s counterpart for pages that describe the
deployed platform rather than a release — `sync-activities.py` and
`sync-mcp.py` write it from `--platform-version`. It is not shown on the
page: those pages are regenerated after every prod deploy, and the footer's
"Last updated" says how fresh the site is. It holds only the date of the prod
deploy the page was regenerated from, since the deploy's own id carries a
commit hash from a private repository, which cannot appear here. It changes
only when something else on the page does, so a deploy that changes nothing leaves the page untouched: the date is
that of the deploy that last changed what the generator writes. A hand edit to
the page does not move it, and a hand run that changes the page drops the
line, since it does not know which deploy it read. A page has `version` or
`updated`, never both, and only with `generated`. A hand-written page has
neither, and `check-content.py` refuses either on one: git knows when a hand-written page changed. The
field's old names, `deployed:` and `platform:`, are refused.

**The part is the directory**, not a field: a page is written in
`content/using-popcorn/` or `content/building-templates/`, which says which
half of the site it is in. Its URL is `/<id>` either way, so moving a page
between parts changes nothing a reader has linked to. Each part also has a
short name, which search and the docs tools' `part` argument use:

- `use` (`content/using-popcorn/`) — Using Popcorn: for a Popcorn user and
  their assistant, working with Routines, their Triggers, Actions, Status and
  Routine Settings.
- `build` (`content/building-templates/`) — Building Routine Templates: for
  someone building or changing a template, its files, flows, copies and
  versions. It opens with the product idea before the mechanism ("A
  Routine's scheduled Triggers are schedules in its template's manifest").

The glossary and the reference pages serve both halves, so they sit in
`content/glossary/` and `content/reference/` and have the header's third
tab, Reference, to themselves. Every page, in either half, is written in the product's
words: file-level terms the reader types (`manifest`, flow, activity) stay,
and a name the CLI or the API uses where the product has its own word is given
once, in italics, as the other name — "a copy of the template (the CLI calls it
a *fork line*)". The [glossary](https://docs.popcorn.ai/glossary.md)
gives each such name an entry of its own, opening "Another name for" and the
product's word, and `scripts/check-vocabulary.py --strict` fails a page that
uses one in prose. `INFORMATION-ARCHITECTURE.md` has the rule in full.

The part describes the page, not its reader: someone building a template
reads both halves. A page that needs the CLI says so in its first paragraph.
Four retired fields are refused: `part:` (the directory says it now),
its older name `layer:`, `product_terms:` and `applies_to:`.
