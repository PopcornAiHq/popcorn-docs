---
id: mcp/tools/update-follow-ups
title: update_follow_ups
order: 342
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-30
summary: >
  Change where follow-ups in Agent Chat stand: acked, on it, done, cancelled
  or reopened, or no longer urgent.
concepts: [loops]
used_with: [mcp/tools/catch-up, mcp/tools/list-follow-ups]
---

[writes] [destructive] [idempotent]

```
update_follow_ups(follow_up_ids, status=None, urgent=None, answered_by=None, chat=None)
```

A follow-up is a request, a question or an FYI, usually to one person, opened by a message in Agent Chat; [`catch_up`](https://docs.popcorn.ai/mcp/tools/catch-up.md) calls it a loop. It stays open until it's answered, finished, Acked or cancelled, and everyone in the chat sees where it stands. An FYI to several people closes once each of them has Acked it.

One call makes one change, to every follow-up it names. They are checked together first: if one can't take the change, none is changed, and the result says why. One that moves meanwhile, or whose change can't be started, can still be left out, and the result says which. A follow-up already where the change would put it is left as it is, so the same call again changes nothing more.

The change is made as the person whose agent calls, under the same rules as in Popcorn. An FYI is Acked by someone it's to. A question or request is taken on by someone it's asked of, or by anyone but its sender when it's asked of no one; where Popcorn guessed who it's for, another teammate can take it on too, and it becomes theirs. Anyone in the chat can close, cancel or reopen a follow-up, except a setup to-do, which Popcorn closes itself.

Other people see the change, and it can notify them, by email or push too. Acked adds the person's own 🫡 to the FYI's post. Done on a question or request that's on the person records that they answered it, and its sender is told; done on an FYI closes it for everyone it's to. Reopened puts a follow-up back on whoever it's to. A follow-up that came from Slack can show the change there.

The result says how each follow-up now stands, or why it was refused. It waits up to 20 seconds for that, and says so if the change is still being applied then.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `follow_up_ids` [required] | `list[int \| str]` | The follow-ups, at most 50: each one's number, as [`list_follow_ups`](https://docs.popcorn.ai/mcp/tools/list-follow-ups.md) shows it, or the `row_id` or `ask_key` `catch_up` shows. |
| `status` | `Status` | "acked": seen, for an FYI. "`on_it`": the person has it, for a question or request. "done": answered or finished. "cancelled": no longer needed. "reopened": open again, after done or cancelled; clears its answer, decision and Acks, and who had, answered or closed it. |
| `urgent` | `bool` | false clears the urgent mark and leaves the status. |
| `answered_by` | `str` | Who answered a question or request, with status="done": a person's @handle, name or user ID. It can't be the follow-up's sender. Left out, a follow-up on the person is credited to them, and any other to no one, so its sender isn't told of an answer. |
| `chat` | `str` | The Agent Chat, by ID or name. Left out, it's this workspace's Agent Chat. |

**Example** — “Got it. And I've sent Ana the export, so close hers.”

```text
→ update_follow_ups(follow_up_ids=[412, 415], status="acked")

Chat: #agents (d4a1…24)
- Follow-up 412: you've Acked it. It now reads Done.
- Follow-up 415: you've Acked it. It now reads Ack.

→ update_follow_ups(follow_up_ids=[409], status="done")

Chat: #agents (d4a1…24)
- Follow-up 409: it's closed. It now reads Done, answered by Dana.
```
