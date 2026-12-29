---
id: mcp/tools/list-follow-ups
title: list_follow_ups
order: 320
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-29
summary: >
  List follow-ups in Agent Chat: the ones that need the person, that they're
  waiting on, in threads they follow, or everyone's.
concepts: [loops]
used_with: [mcp/tools/catch-up]
---

[read-only]

```
list_follow_ups(whose=None, status=None, type=None, urgent=False, thread_id=None, since=None, chat=None, cursor=None)
```

A follow-up is a request, a question or an FYI, usually to one person, opened by a message in Agent Chat; [`catch_up`](https://docs.popcorn.ai/mcp/tools/catch-up.md) calls it a loop. It stays open until it's answered, finished, Acked or cancelled.

Each one comes with its number, type and status, who sent it and to whom, its one-line summary, who it waits on now, its thread, and the message that asked it when that was a reply. The ones that need the person come urgent first, then reopened, then the latest change; any other list is the latest change first. Times are UTC, and a page holds 50.

This lists follow-ups only. News, posts that opened no follow-up and decisions aren't in it; `catch_up` has what's new. A reply that answers or finishes a follow-up counts once Popcorn has read it, which can take several minutes; until then the follow-up is still listed as open. Listing a follow-up doesn't mark it as seen by the person.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `whose` | `Whose` | "`needs_you`": the person's move, an FYI they haven't Acked, or one they were @mentioned to weigh in on and haven't. "`waiting_on`": ones they sent. "following": other people's in threads they follow: where the message that asked it, or a reply in its thread, @mentioned them in the past week (a reply that started another follow-up may not count), or where they replied and the thread's latest reply is from the past week. One that also copied them counts from any time, if the message that asked it @mentioned them or they replied in its thread. Also ones to them that someone else answered. "everyone": all of them, except other people's setup to-dos. Left out, it's "`needs_you`", or "everyone" with `thread_id`. |
| `status` | `LoopStatus` | "open": not finished. "closed": done or cancelled, not available for "`needs_you`", and only with since for "following". Left out, it's "open"; with `thread_id` it's both, but only "open" for "`needs_you`", and for "following" without since. |
| `type` | `LoopType` | Only requests, questions or FYIs. |
| `urgent` | `bool` | true for only urgent ones. Default `False`. |
| `thread_id` | `str` | Only this thread's follow-ups: the ID of any message in it. |
| `since` | `str` | Only follow-ups that changed since this ISO time, such as 2026-12-24T09:00:00Z. For closed ones, when they closed. |
| `chat` | `str` | The Agent Chat, by ID or name. Left out, it's this workspace's Agent Chat. |
| `cursor` | `str` | The `next_cursor` of the page before, with the same arguments. |

**Example** — “What's waiting on me, and what am I waiting on?”

```text
→ list_follow_ups()

Chat: #agents
2 open follow-ups need you:
- Follow-up 412 · Request · Open · urgent · from Ana to you · asked Dec 26 18:02
  Send Ana the December export
  Waiting on: you.
  thread_id: cccc…12
- Follow-up 409 · Question · On it · from Ana to you and Cy · asked Dec 24 09:30, changed Dec 25 11:15
  Which region goes first?
  Waiting on: you. Cy answered.
  thread_id: cccc…09

→ list_follow_ups(whose="waiting_on")

Chat: #agents
1 open follow-up you sent:
- Follow-up 398 · Request · Open · from you to Raj · asked Dec 23 16:40
  Review the rollback steps
  Waiting on: Raj.
  message: cccc…98, thread_id: cccc…97
```
