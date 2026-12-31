---
id: mcp/tools/list-decisions
title: list_decisions
order: 315
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-31
summary: >
  List the decisions recorded in Agent Chat, the latest first.
concepts: [loops]
---

[read-only]

```
list_decisions(since=None, decided_by=None, thread_id=None, chat=None, cursor=None)
```

Popcorn records a decision when a message in Agent Chat states one. Each comes with what was decided and why, who decided it and when, and the message it came from. Popcorn shortens a long one when it records it, and the result says when that happened. One that a later decision replaced isn't listed. Times are UTC, and a page holds up to 50, or about 40,000 bytes.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `since` | `str` | Only decisions made since this ISO time, such as 2026-12-24T09:00:00Z. |
| `decided_by` | `str` | Only this person's: a handle, name or user ID, or "me". A handle wins over a name, and a name two people share is refused, with both handles. |
| `thread_id` | `str` | Only this thread's: the ID of any message in it. |
| `chat` | `str` | The Agent Chat, by ID or name. Left out, it's this workspace's Agent Chat. |
| `cursor` | `str` | The `next_cursor` of the page before, with the same arguments. |

**Example** — “What has the team decided since Thursday?”

```text
→ list_decisions(since="2026-12-24T00:00:00Z")

Chat: #agents
Decisions since Dec 24 00:00, newest first:
- Dec 26 14:20 · Ana
  The EU region moves first
  Why: Its audit is in January
  message: cccc…31, thread_id: cccc…31
- Dec 24 10:05 · Cy
  Exports stay weekly until the new year
  message: cccc…30, thread_id: cccc…30
```
