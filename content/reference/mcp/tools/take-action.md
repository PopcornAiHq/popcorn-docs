---
id: mcp/tools/take-action
title: take_action
order: 337
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-26
summary: >
  Take one Action on one or more of a Routine's items, as a person pressing
  its button in Popcorn would.
concepts: [actions-and-status]
used_with: [mcp/tools/get-row]
---

[writes] [destructive] [dry run]

```
take_action(routine_id, row_ids=None, action=None, fields=None, confirm=False, run_key=None, plan_id=None, options=None)
```

An Action is one of the buttons the Routine's template puts on its items; no other name is taken. Taking one moves each item to that Action's Status and runs the work the template gives it, such as sending an email.

One item it can't be taken on (not offered now, or Popcorn only), or a Connection it needs and lacks, refuses the whole call, saying why. For an item that doesn't offer it, the refusal lists the Actions the item does offer now: the name each is taken by, the Status it moves the item to, and any fields it collects. Some are taken only in Popcorn; they're marked.

Without `confirm=true` this is a dry run: it says what happens to each item and gives a `run_key`. To act, call again with the same request, `confirm=true` and that `run_key`, which acts once: a repeat finds the first run, and starts another only if that one failed, timed out or was stopped. Once the item no longer offers the Action, as after it applied, a repeat is refused. A dry run isn't required first: `confirm=true` without a `run_key` acts on the request as given, and each such call starts its own run, sending again anything the Action sends. A confirm that timed out may still have started its Run.

A confirm returns immediately with the Run, which applies the Action in the background. [`get_row`](https://docs.popcorn.ai/mcp/tools/get-row.md) shows each item's new Status once it has; an Action that keeps the Status looks the same there either way. An item that should have moved and hasn't after about a minute may have a run still going, or one that failed or was refused: the move may not be this person's to make, say, or the item changed meanwhile.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `routine_id` [required] | `str` | The Routine's ID (not its name). |
| `row_ids` | `list[int]` | The items' row IDs in the Routine's main table, at most 50. Required, except on a confirm with a `plan_id`. |
| `action` | `str` | The Action's name, e.g. "close"; its button label names it too. Required, except on a confirm with a `plan_id`. |
| `fields` | `dict[str, str]` | Values the Action collects, by field name, e.g. `{"to": "@ana"}`. A call that leaves out a required one is refused, naming it. |
| `confirm` | `bool` | true acts; without it, a dry run that changes nothing. Default `False`. |
| `run_key` | `str` | The `run_key` the dry run gave, with `confirm=true`. |
| `plan_id` | `str` | The `plan_id` the dry run gave, with `confirm=true`. It stands in for the rest of the request: leave it out and the confirm takes the dry run's, or send it and it must be the same. A Routine's own agent in Popcorn must pass it, from a dry run in an earlier run; an assistant connected from outside Popcorn is given none and needn't. |
| `options` | `dict[str, Any]` | How the call runs, as an object: `confirm`, `plan_id`, each as its own argument above describes, and the same on every tool that takes it. Either spelling works; sent both ways, they must agree. |

**Example** — “Close claim 4471 in #intake.”

```text
→ take_action(routine_id="c7d2…5b", row_ids=[88], action="close")

Routine: #intake (c7d2…5b) · table: claims
**Dry run.** Nothing was changed.

Take: close on 1 item(s), now.
- row 88, Close claim: Open (open) → Closed (closed)
- It runs as the workspace's agent, for you, as the button would: what the Action sends or records is real. The template's own checks, such as who may make the move, run then and may still refuse it; get_row shows each item's new Status once it has applied.
- run_key: Hc4pW8sN…

Call again with `confirm=true` to take it, with run_key="Hc4pW8sN…" and the same items.

→ take_action(routine_id="c7d2…5b", row_ids=[88], action="close", confirm=true, run_key="Hc4pW8sNz1bVq6Tj20d155d5c65bdaaa")

Routine: #intake (c7d2…5b) · table: claims
Taking close on 1 item(s).
Run: run_WzEs…
It applies in the background; get_row shows each item's new Status once it has. If the Action moves the Status and it hasn't moved after about a minute, the run may still be going, or may have failed or been refused: the move may not be this person's to make, say, or the item changed meanwhile.
```
