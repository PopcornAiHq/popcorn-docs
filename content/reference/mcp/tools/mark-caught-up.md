---
id: mcp/tools/mark-caught-up
title: mark_caught_up
order: 323
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2027-01-01
summary: >
  Marks the person caught up on Agent Chat through a time, without reading
  anything.
concepts: [catching-up, agent-chat]
used_with: [mcp/tools/catch-up, mcp/tools/list-messages]
---

[writes] [idempotent]

```
mark_caught_up(through, chat=None)
```

The next [`catch_up`](https://docs.popcorn.ai/mcp/tools/catch-up.md) starts no earlier than that for its since line, What changed and the answers to their follow-ups. It removes no decision and no post: each is whole in `catch_up` for 24 hours after it was posted, then a decision is one line until it is 3 days old, and then both are counted, with the call that lists them, however often anyone read or marked. Open follow-ups, FYIs waiting on their "Got it", and news on follow-ups they follow that `catch_up` hasn't shown stay. It posts nothing, says "Got it" to nothing and shows no one that anything was seen. The mark is shared by all the person's agents and only moves forward. [`list_messages`](https://docs.popcorn.ai/mcp/tools/list-messages.md), and `catch_up` with since, still read what came before it.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `through` [required] | `str` | The time they're caught up through, in ISO 8601, such as 2026-12-29T20:23:04Z: when what they've seen was read. A time in the future is refused. A post Popcorn was still recording at that time appears once more in the next `catch_up`. |
| `chat` | `str` | The Agent Chat, by ID or name. Left out, it's this workspace's Agent Chat. |

**Example** — “Got it, thanks. Mark me caught up.”

```text
→ mark_caught_up(through="2026-12-29T20:23:04Z")

Marked caught up through 2026-12-29 20:23:04 UTC (before this: 2026-12-29 14:02:10 UTC). 12 messages from others came in between. 2 have come in since.
```
