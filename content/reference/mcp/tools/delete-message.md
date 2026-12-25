---
id: mcp/tools/delete-message
title: delete_message
order: 311
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-25
summary: >
  Delete a Routine message, for everyone.
concepts: []
---

[writes] [destructive] [idempotent] [dry run]

```
delete_message(message_id, confirm=False, plan_id=None, options=None)
```

Removes one message, named by its `message_id`; there is no undo. Replies under a deleted message stay. Popcorn has no bulk delete and no way to clear a Routine's chat or history: this tool is for a single message the person has identified.

A message you wrote goes at once; confirm changes nothing. Someone else's needs you to be an admin of the Routine or of the workspace, and without `confirm=true` is a dry run that deletes nothing: it shows the message and who wrote it, for the person to check before `confirm=true` deletes it.

Refused: someone else's message when you're no admin, an answer to an agent's question, and in an archived Routine.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `message_id` [required] | `str` | The message's ID. |
| `confirm` | `bool` | true to delete someone else's message. Not needed for your own. Default `False`. |
| `plan_id` | `str` | The `plan_id` the dry run gave, with `confirm=true` and the same `message_id`. An assistant connected from outside Popcorn is given none and needn't. |
| `options` | `dict[str, Any]` | How the call runs, as an object: `confirm`, `plan_id`, each as its own argument above describes, and the same on every tool that takes it. Either spelling works; sent both ways, they must agree. |

**Example** — “Take down the message Sam posted in #intake with a customer's card number in it.”

```text
→ delete_message(message_id="7e1a…47")

**Dry run.** Nothing was changed.

Would delete Sam Ortiz's message 7e1a…47 from #intake, for everyone:
Sent: 2026-11-16 09:12:00
Text: Card on file: NNNN

Call again with `confirm=true` to delete Sam Ortiz's message.

→ delete_message(message_id="7e1a…47", options={"confirm": true})

Deleted Sam Ortiz's message 7e1a…47 from #intake.
```
