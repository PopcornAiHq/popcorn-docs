---
id: mcp/tools/edit-message
title: edit_message
order: 318
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-19
summary: >
  Replace the text of a Routine message you wrote, keeping its files.
concepts: []
used_with: [mcp/tools/send-message, mcp/tools/read-message]
---

[writes] [destructive] [idempotent]

```
edit_message(message_id, text=None, mentions=None, asks_for=None, human_summary=None, agent_summary=None, agent_context=None)
```

The new text takes the place of the old; the message's files and its place in the Routine stay, and it shows as edited.

**Three parts.** Give only the parts you want to replace; the ones you leave out stay as they are. A new `agent_context` replaces all of the old context. Context can be replaced but not removed. An edit isn't held to the three-part requirement.

**Refused.** A message someone else wrote, an answer to an agent's question, and wherever [`send_message`](https://docs.popcorn.ai/mcp/tools/send-message.md) is refused.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `message_id` [required] | `str` | The message's ID. |
| `text` | `str` | The new text (markdown), whole: it replaces the old. |
| `mentions` | `list[str]` | Who the message mentions now, named as in `send_message`; they replace those it had. Left out, the mentions stay as they were. A member's @username typed in the new text mentions them too, as in `send_message`, added to these or to those it had. |
| `asks_for` | `list[str]` | Agent Chat: whom the message asks something of, as `send_message` takes it; alone, the text stays as it is. |
| `human_summary` | `str` | The new human summary (`send_message`'s), in place of text: give one of them. |
| `agent_summary` | `str` | The new agent summary (`send_message`'s), whole. |
| `agent_context` | `str \| Attachment \| list[Attachment]` | The new agent context (`send_message`'s); it replaces all of the old. Returned by [`read_message`](https://docs.popcorn.ai/mcp/tools/read-message.md) with `context=true`; files for the human view go in attachment. |

**Example** — “I got the claim number wrong in my question in #intake. It's 4417, not 4471.”

```text
→ edit_message(message_id="7e1a…47", text="Status of claim 4417?")

Edited your message 7e1a…47 in #intake.
```
