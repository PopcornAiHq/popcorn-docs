"""Retrieval over the emitted corpus. No MCP import, on purpose.

The tools this backs are meant to be mechanical — the assistant does the
interpreting, the server returns facts — so the whole of that behaviour is
plain functions here, testable without an SDK or a transport. `docs_mcp` is
the thin wiring that exposes them.

Three rules shape every return value, and they come from what a tool result
costs rather than from taste:

* **Search returns summaries, never bodies.** A result lands in the caller's
  context whole; there is no side channel. Returning prose from a search is
  how the budget goes, and a summary is what makes the second call optional.
* **Nothing returns an empty result.** An empty list reads as "no such thing"
  when the truth is usually "not by that name", so a miss returns the nearest
  entries and says that is what it did.
* **Every return names the next call.** The caller cannot explore; the answer
  has to carry the way forward.
"""

from __future__ import annotations

import json
import pathlib
import re
from typing import Any

_WORD = re.compile(r"[a-z0-9]+")
# The last line is chosen from the eval set, not from a general English list:
# filler that appears in questions and in almost every page body, so it scored
# for whichever long page happened to contain it. Words that look like filler
# but hit the answering page's summary ("can", "every", "one") stay, as
# do domain words ("run", "flow", "then", "app") however common they are.
_STOP = frozenset(
    "a an and are as at be by do does for from how i in is it my of on or "
    "that the to was what when where which why with you your "
    "again did has its never now say should so something there those we will"
    .split()
)


# A lookup page's entries, as the frontmatter contract defines them: each `###`
# heading, and each bullet that opens with a bold term.
_ENTRY = re.compile(r"^(?:### (?P<head>.+)|- \*\*(?P<term>.+?)\*\*)", re.M)


def load(path: pathlib.Path) -> list[dict[str, Any]]:
    pages = json.loads(path.read_text())["pages"]
    for page in pages:
        page["_entries"] = [
            _terms(m.group("head") or m.group("term"))
            for m in _ENTRY.finditer(page.get("body", ""))
        ] if page.get("layout") == "lookup" else []
    return pages


def _stem(word: str) -> str:
    """Crude suffix stripping, and crude is the right amount.

    A question is asked in whatever tense the asker is in — "delete every
    schedule" against a summary that says "deletes every one", "stops me
    publishing" against one that says "publish is ungated". Without this the
    two never meet, and the miss is invisible: the caller gets a confident
    answer from the wrong page rather than nothing.

    A real stemmer would be more accurate and is not worth a dependency here;
    over-stemming two words into one costs a slightly worse ranking, while
    under-stemming costs the answer.
    """
    for suffix in ("ing", "es", "ed", "s"):
        if len(word) > len(suffix) + 2 and word.endswith(suffix):
            return word[: -len(suffix)]
    return word


def _terms(text: str) -> set[str]:
    """The words that can say what a text is about.

    A lone digit is not one of them: "1.2.0" tokenises to "1", "2" and "0",
    which every page with a version string or a numbered list contains, so a
    question that quotes a version scored for all of them alike. A number of
    two or more digits stays, because here it is usually an HTTP status or an
    exit code, and a question that quotes one is asking what it means.
    """
    return {
        _stem(w)
        for w in _WORD.findall(text.lower())
        if w not in _STOP and not (w.isdigit() and len(w) == 1)
    }


def _score(page: dict[str, Any], terms: set[str]) -> int:
    """Weighted by where a term hits, not by how often.

    Frequency would reward a long body, which is the opposite of what should
    rank: the pages that answer in one call are the short ones.

    A lookup page — the glossary, a reference — answers from one entry, and
    its summary cannot name them all. A question that names an entry in full
    ("webhook list", "flow runs cancel") is asking for that entry, so the
    longest one it names counts above a scattered body hit and below the
    page's own summary. Naming only part of an entry counts nothing extra:
    entry names share words like "app" and "flow" with every concept, and
    partial hits would let a large reference outrank the concept that
    answers.
    """
    if not terms:
        return 0
    ident = _terms(page["id"]) | _terms(page["title"])
    summary = _terms(page["summary"])
    body = _terms(page.get("body", ""))
    named = max(
        (len(e) for e in page.get("_entries", ()) if e and e <= terms),
        default=0,
    )
    # A list (a reference page laid out for lookup: the CLI's commands, the
    # MCP tools, an Activity tier) is reached by naming one of its entries,
    # which `named` rewards. Its title only says what kind of thing it lists,
    # often a word that is also a concept's name (a CLI page titled
    # "channel"), so its title and summary count half a written page's.
    weight = 1 if _is_list(page) else 2
    # A page that is one entry of a list (an MCP tool's page) is named by its
    # title, as an entry is. Named in full, `make_connection` is what the query
    # asks for and its title counts as a written page's; otherwise it counts
    # nothing, so the tool is not an answer to every "connection".
    if _is_entry(page):
        if _terms(page["title"]) <= terms:
            weight = 2
        else:
            ident = ident - _terms(page["title"]) - _terms(page["id"])
    return (
        4 * weight * len(terms & ident)
        + 2 * weight * len(terms & summary)
        + 2 * named
        + 1 * len(terms & body)
    )


PARTS = ("use", "build")


def _is_list(page: dict) -> bool:
    """A reference page read for one of its entries: a list laid out for
    lookup, or a page that is itself one entry of a list (an MCP tool's page,
    under Tools)."""
    return page.get("kind") == "reference" and (
        page.get("layout") == "lookup" or bool(page.get("parent")))


def _is_entry(page: dict) -> bool:
    """A reference page that is itself one entry of a list: it has a parent
    and no entries of its own."""
    return page.get("kind") == "reference" and bool(page.get("parent")) and page.get("layout") != "lookup"


def query_terms(pages: list[dict], query: str) -> set[str]:
    """The query's terms, less the ones most pages are about.

    A term in the id, title or summary of more than half the pages tells them
    apart no better than a stop word, and the 8× an id or title hit is worth
    lets it decide the ranking anyway. "Routine" is the case that forced this:
    once every page was in the product's words, nearly every page named one, and a guide
    with "Routine" in its title outranked the concept a question was asking
    about. Measured on the corpus, so the list follows the pages. A query made
    only of such terms keeps them, since an empty one would match nothing.
    """
    terms = _terms(query)
    # Counted over the written pages only. The lists are many pages that share
    # little prose with the rest, so counting them would turn a word most
    # written pages are about ("Routine") back into one that decides the
    # ranking.
    written = [p for p in pages if not _is_list(p)]
    shared = {
        t
        for t in terms
        if sum(
            t in (_terms(p["id"]) | _terms(p["title"]) | _terms(p["summary"]))
            for p in written
        ) > len(written) / 2
    }
    return (terms - shared) or terms


def _tier(page: dict) -> int:
    """Which page wins a tie: using Popcorn and the glossary, then building
    templates, then the references.

    A user's assistant is the first reader, and the glossary is where it looks
    a word up. A reference page is reached by naming an entry, which `_score`
    already rewards, so on a plain tie the page of prose answers better.
    """
    if page.get("part") == "use" or page.get("kind") == "glossary":
        return 2
    return 1 if page.get("part") == "build" else 0


def rank(pages: list[dict], terms: set[str]) -> list[dict]:
    """Pages best first, as search returns them. Only a tie consults the tier:
    a page that answers the question better always outranks one that merely
    shares its nouns."""
    return sorted(pages, key=lambda p: (_score(p, terms), _tier(p)), reverse=True)


def search(pages: list[dict], query: str, limit: int = 5, part: str | None = None) -> str:
    if part is not None and part not in PARTS:
        return f"part must be one of {', '.join(PARTS)}, or omitted to search both."
    if part is not None:
        # The glossary and the references have no part: they serve both.
        pages = [p for p in pages if p.get("part") in (part, None)]
    terms = query_terms(pages, query)
    ranked = rank(pages, terms)
    hits = [p for p in ranked if _score(p, terms)][:limit]

    if hits:
        head = f"{len(hits)} result(s) for {query!r}."
    else:
        # Never an empty hand. A caller who cannot explore reads "no results"
        # as "the corpus has nothing", which is almost never what happened.
        hits = ranked[:limit]
        head = (
            f"Nothing matched {query!r} directly. "
            f"The {len(hits)} entries nearest to it:"
        )

    lines = [head, ""]
    for page in hits:
        lines += [f"## {page['title']}  (id: {page['id']})", page["summary"], ""]
    lines.append("Read one in full with get_doc(id).")
    return "\n".join(lines)


def get(pages: list[dict], doc_id: str) -> str:
    page = next((p for p in pages if p["id"] == doc_id), None)
    if page is None:
        known = ", ".join(sorted(p["id"] for p in pages))
        return (
            f"No concept has the id {doc_id!r}.\n\n"
            f"Known ids: {known}\n\n"
            "Search instead with search_docs(query)."
        )

    related = ", ".join(page.get("concepts", []))
    out = [f"# {page['title']}", "", page["summary"], "", page["body"]]
    if related:
        out += ["", f"Related: {related} — read one with get_doc(id)."]
    return "\n".join(out)


def explain(pages: list[dict], term: str) -> str:
    """The vocabulary question, answered without a second call.

    Distinct from search because the caller is not browsing: it has met a word
    and needs what it means here. So this leads with the one best answer and
    names the alternatives underneath, rather than ranking them as equals.
    """
    terms = _terms(term)
    ranked = sorted(pages, key=lambda p: _score(p, terms), reverse=True)
    best, rest = ranked[0], ranked[1:3]

    lines = [
        f"{term!r} in Popcorn:",
        "",
        f"**{best['title']}** — {best['summary']}",
        "",
    ]
    if rest:
        lines.append("Related terms, if that is not the sense you meant:")
        lines += [f"  - {p['title']} ({p['id']}): {p['summary']}" for p in rest]
        lines.append("")
    lines.append(f"Full explanation: get_doc({best['id']!r}).")
    return "\n".join(lines)
