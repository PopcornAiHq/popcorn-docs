---
id: mcp/tools/react-to-message
title: react_to_message
order: 340
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-26
summary: >
  Add an emoji reaction to a Routine message, or take yours off.
concepts: []
---

[writes] [idempotent]

```
react_to_message(emoji, message_id=None, remove=False)
```

You react as yourself; the Routine's own agent reacts as itself (its bot user), never as the member it is serving. Adding one that's already there, or removing one that isn't, succeeds and changes nothing.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `emoji` [required] | `str` | A Unicode emoji, e.g. "👍". Several in one string are each added; remove takes one at a time. |
| `message_id` | `str` | The message's ID. The Routine's own agent may leave it out for the message it is answering. |
| `remove` | `bool` | Take your reaction off instead of adding it. Default `False`. |

**Example** — “Give the agent's answer on claim 4471 a thumbs up, and take my 👀 off the question.”

```text
→ react_to_message(message_id="9a3c…19", emoji="👍")

Reacted 👍 to message 9a3c…19.

→ react_to_message(message_id="7e1a…47", emoji="👀", remove=true)

Removed your 👀 from message 7e1a…47.
```
