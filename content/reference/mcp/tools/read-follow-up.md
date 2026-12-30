---
id: mcp/tools/read-follow-up
title: read_follow_up
order: 333
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-30
summary: >
  Read one follow-up in Agent Chat: where it stands, who it waits on, what was
  answered, and the message that asked it.
concepts: [loops]
used_with: [mcp/tools/catch-up, mcp/tools/list-messages, mcp/tools/list-follow-ups]
---

[read-only]

```
read_follow_up(follow_up_id, chat=None)
```

A follow-up is a request, a question or an FYI, usually to one person, opened by a message in Agent Chat; [`catch_up`](https://docs.popcorn.ai/mcp/tools/catch-up.md) calls it a loop.

The result has its type, status and urgency; who sent it, to whom and when; who it waits on; each answer in the replier's words; and the text of the message that asked it, with its thread and how many replies that has. A closed one also has who closed it, when and why, and the decision if there was one. A reopened one has who reopened it and why. Times are UTC.

An older follow-up holds only its latest answer, and an FYI's Acks have names but no times. A deleted message is said to be deleted, and an edited one to be edited. Message text past 40,000 bytes in all is cut, and the result says so. The rest of the thread isn't in it; [`list_messages`](https://docs.popcorn.ai/mcp/tools/list-messages.md) shows a thread by its `thread_id`. A reply that answers or finishes a follow-up counts once Popcorn has read it, which can take several minutes; until then the follow-up still reads as open. Reading a follow-up doesn't mark it as seen by the person.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `follow_up_id` [required] | `int \| str` | The follow-up's number, as [`list_follow_ups`](https://docs.popcorn.ai/mcp/tools/list-follow-ups.md) shows it, or the `row_id` or `ask_key` `catch_up` shows. A message's ID gives the person's own follow-up from that message, else the one everyone it asked shares; when it has only other people's, the result lists them. |
| `chat` | `str` | The Agent Chat, by ID or name. Left out, it's this workspace's Agent Chat. |

**Example** — “Did Cy answer which region goes first?”

```text
→ read_follow_up(follow_up_id=409)

Chat: #agents
Follow-up 409 · Question · On it
From Ana to you and Cy, Dec 24 09:30. Not urgent.
Which region goes first?

Waiting on: you. Cy answered.
Answers:
- Cy, Dec 25 11:15: "EU first, because of the audit." (message cccc…10)

The message that asked it (cccc…09):
    We can move one region this week. Which goes first?

thread_id: cccc…09, 3 replies
```
