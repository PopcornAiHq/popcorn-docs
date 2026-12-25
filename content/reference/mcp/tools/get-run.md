---
id: mcp/tools/get-run
title: get_run
order: 319
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-25
summary: >
  One of a Routine's runs, by its reference: how it is going or how it ended,
  what started it, and its inputs and outputs.
concepts: [history]
used_with: [mcp/tools/list-history, mcp/tools/run-trigger, mcp/tools/take-action, mcp/tools/make-connection, mcp/tools/list-runs]
---

[read-only]

```
get_run(routine, run, output=None, cursor=None, wait_seconds=0, options=None)
```

A failed run shows the error it failed with, and every run shows its newest steps.

A run still going shows the step it's on; call again to follow it, or pass `wait_seconds` to have this call wait for it to end. Outputs too long to show together are listed by name; pass one as `output` to read it whole, a range at a time when it is long. [`list_history`](https://docs.popcorn.ai/mcp/tools/list-history.md) with run shows the items it changed.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `routine` [required] | `str` | Routine name ("#intake") or ID. |
| `run` [required] | `str` | The run's reference: [`run_trigger`](https://docs.popcorn.ai/mcp/tools/run-trigger.md), [`take_action`](https://docs.popcorn.ai/mcp/tools/take-action.md) and [`make_connection`](https://docs.popcorn.ai/mcp/tools/make-connection.md) give it, and [`list_runs`](https://docs.popcorn.ai/mcp/tools/list-runs.md) and `list_history` show it. |
| `output` | `str` | One output's name, to read just that output whole. |
| `cursor` | `str` | `next_cursor` from the previous range of that output. |
| `wait_seconds` | `int` | Wait up to this many seconds for a run still going to end, then answer; the answer says whether it ended or the wait ran out. At most 20 (more is read as 20); 0, the default, doesn't wait. With output, the wait comes first. |
| `options` | `dict[str, Any]` | How the call runs, as an object: `wait_seconds`, each as its own argument above describes, and the same on every tool that takes it. Either spelling works; sent both ways, they must agree. |

**Example** — “How did the chase turn on row 88 in #intake go?”

```text
→ get_run(routine="#intake", run="run_WzEsIndmLWNoYXNlLTEiLCJyLWMxIl0")

Routine: #intake (c7d2…5b)
Run:
- chase turn: succeeded · started 2026-10-14 09:04 by another run · ended 2026-10-14 09:05
Steps, newest first:
- apply · completed · 1.2s
- assess · completed · 0.8s
- load_item · completed · 0.4s
list_history with this run shows the items it changed.
```
