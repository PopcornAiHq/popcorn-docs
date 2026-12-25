---
id: mcp/tools/run-trigger
title: run_trigger
order: 351
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-25
summary: >
  Run one of a Routine's schedules now, with the inputs it runs with on
  schedule.
concepts: [triggers]
used_with: [mcp/tools/list-triggers, mcp/tools/get-run, mcp/tools/list-history]
---

[writes] [destructive] [dry run]

```
run_trigger(routine_id, trigger, confirm=False, plan_id=None, options=None)
```

A schedule is one the Routine's template declares, as [`list_triggers`](https://docs.popcorn.ai/mcp/tools/list-triggers.md) lists it; no other name runs. Running it starts the work its template gives it, the same run the schedule starts on time.

Its schedule is unchanged: the next scheduled run still happens.

The run does what the schedule's work does, for real. Without `confirm=true` this is a dry run that starts nothing and says what will run. Each confirmed call starts a run, so don't repeat one that timed out: the run may have started. A started run comes back with its reference: [`get_run`](https://docs.popcorn.ai/mcp/tools/get-run.md) with it shows how it is going or how it ended, and [`list_history`](https://docs.popcorn.ai/mcp/tools/list-history.md) with it the items it changed. If a run of this schedule is already going, nothing new starts. Workspace admins and members of the Routine only; an archived Routine can't run.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `routine_id` [required] | `str` | The Routine's ID (not its name). |
| `trigger` [required] | `str` | The schedule's name, as `list_triggers` shows it. |
| `confirm` | `bool` | true starts the run; without it, a dry run that starts nothing. No dry run is required first. Default `False`. |
| `plan_id` | `str` | The `plan_id` the dry run gave, with `confirm=true` and the same request. A Routine's own agent in Popcorn must pass it, from a dry run in an earlier run; an assistant connected from outside Popcorn is given none and needn't. |
| `options` | `dict[str, Any]` | How the call runs, as an object: `confirm`, `plan_id`, each as its own argument above describes, and the same on every tool that takes it. Either spelling works; sent both ways, they must agree. |

**Example** — “Send #intake's morning digest now; don't wait.”

```text
→ run_trigger(routine_id="c7d2…5b", trigger="morning")

Routine: #intake (c7d2…5b)
**Dry run.** Nothing was changed.

Run: the morning schedule's work on #intake, now.
- Schedule: cron '0 8 * * 1-5' (America/Los_Angeles); unchanged by this run.
- It runs as it would on schedule, in the background: posts, emails and row changes are real.

Call again with `confirm=true` to run it now.

→ run_trigger(routine_id="c7d2…5b", trigger="morning", confirm=true)

Routine: #intake (c7d2…5b)
Started the morning schedule's work.
Run: run_WzEs…
It runs in the background. get_run with that run shows how it is going or how it ended, and list_history with it the items it changed; each of those items' own History lists it too. Work it hands to runs of their own is in list_runs.
```
