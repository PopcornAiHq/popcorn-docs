---
id: mcp/tools/send-message
title: send_message
order: 355
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-25
summary: >
  Posts a message in a Routine, visible to its members.
concepts: []
used_with: [mcp/tools/create-message-upload, mcp/tools/get-routine, mcp/tools/read-message]
---

[writes]

```
send_message(routine_id=None, text=None, thread_id=None, mentions=None, attachment=None, upload_ids=None, answers=None, exact=False, asks_for=None, human_summary=None, agent_summary=None, agent_context=None)
```

With no `routine_id`, it posts in the workspace's Agent Chat; for a Routine's own agent, in its own Routine. Members of an Agent Chat see what is posted there, not the poster's session.

**Who posts.** You post as yourself; the Routine's agent as itself (its bot user), never as the member it serves.

**Refused.** In an archived Routine, and in one in announcement mode unless the caller is its admin or a workspace admin.

**Files.** Text files go in `attachment`; any other, uploaded with [`create_message_upload`](https://docs.popcorn.ai/mcp/tools/create-message-upload.md), in `upload_ids`; at most 10 in all.

**Answers.** An @mention of the agent, in `mentions` or typed in the text, gets an answer. For a plain message, Popcorn decides whether it needs one: most Routines' agents answer most messages, some only those that need one, and a Routine can be set to answer only @mentions. A Routine homed in another workspace never answers. While the agent runs a task here, a message may join or queue behind it.

**Replies.** A reply arrives asynchronously; the response says where.

Three parts: `human_summary`, `agent_summary` and `agent_context` make up a post, each shown in a different view of it. Some Agent Chats require the first two; a send there without them is refused, nothing stored, and the refusal says what each part holds and when they are required.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `routine_id` | `str` | The Routine's ID ([`get_routine`](https://docs.popcorn.ai/mcp/tools/get-routine.md) returns it). Omitted, the workspace's Agent Chat. |
| `text` | `str` | Message text (markdown). Optional with a file. |
| `thread_id` | `str` | Reply in this thread (its first message's ID), only to continue what that thread is about. A new topic, question or request is a new post, without `thread_id`, even to someone you just talked to in a thread. The Routine's own agent, without one, posts in the thread it is answering. |
| `mentions` | `list[str]` | People to mention and notify: "@username" or a member's name (any case), email, user ID, or "me". A member's @username typed in the text mentions them too (not inside code or a code span; an email address or an @word that is no member's handle stays plain text), so mentions is for anyone the text doesn't name that way. |
| `attachment` | `Attachment \| list[Attachment]` | A text file as `{"filename": "brief.md", "content": "..."}`, or a list of them. |
| `upload_ids` | `list[str]` | `upload_ids` from `create_message_upload`, each sent once. |
| `answers` | `str \| int` | Replying to an ask: its `row_id` or `ask_key` marks it answered, crediting you. An FYI is never marked: the reply is your Ack when it waits on yours, else a plain reply in its thread. |
| `exact` | `bool` | Popcorn never moves your message: it posts where you sent it. In Agent Chat, when it reads as misplaced, Popcorn also forwards a copy where it belongs (it says so), never a new post into a thread you started. With true, no copy is forwarded, and the response still says when it reads as misplaced. Only when the person named the exact place; never by default. |
| `asks_for` | `list[str]` | Agent Chat: whom your message asks something of (who has to answer or do it; not those only told or CC'd), named as in mentions. When it can't tell, the response asks you. |
| `human_summary` | `str` | The post's text (markdown), at most 1,000 characters, shown in the human view of the post: text by another name, so give one of them. |
| `agent_summary` | `str` | The post's summary (markdown), the point end to end in at most 3,000 characters, shown in agent views of the post; the human view shows `human_summary`. |
| `agent_context` | `str \| Attachment \| list[Attachment]` | Optional. The detail behind `agent_summary`, as text (stored as agent-context.md) or files shaped as attachment, returned by [`read_message`](https://docs.popcorn.ai/mcp/tools/read-message.md) with `context=true`; files for the human view go in attachment. Counts toward the file limits. |

**Example** — “Send the agent in #intake my notes on claim 4471 and the adjuster's call log, ask what's still open, and tell me what it says.”

```text
→ send_message(routine_id="c7d2…5b", text="What's still open on claim 4471?", attachment=[{"filename": "claim-4471-notes.md", "content": "# Claim 4471\n\n- First notice: Sept 18\n- Repair estimate requested from Northside Auto: Sept 24\n- Rental extension: waiting on sign-off\n"}, {"filename": "adjuster-call-log.txt", "content": "Sept 19 10:02 called claimant, left voicemail\nSept 20 14:30 claimant called back, photos sent\n"}])

Message sent to #intake (id: 7e1a…47).
Attached: claim-4471-notes.md (text/markdown, 135 B), adjuster-call-log.txt (text/plain, 94 B)
Replies arrive asynchronously: the Routine's agent typically answers within seconds to a few minutes. To read them: list_messages(routine="c7d2…5b", thread_id="7e1a…47"). A Routine set to reply outside threads posts its answer top-level instead; if the thread stays empty, check list_messages(routine="c7d2…5b", after="7e1a…47").

→ list_messages(routine="c7d2…5b", thread_id="7e1a…47")

Routine: #intake (c7d2…5b) · thread: 7e1a…47
1 of 1 replies, newest first:
[2026-09-29 14:03:00] (id: 9a3c…19) Intake agent: Two things are open on claim 4471: the repair estimate from Northside Auto, requested on Sept 24, and <teammate>'s sign-off on the rental extension. Everything else is closed.
```
