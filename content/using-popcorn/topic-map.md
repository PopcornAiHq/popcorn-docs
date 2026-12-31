---
id: topic-map
title: Topic Map
order: 25
group: Day to day
summary: >
  A Topic Map Routine gathers what the Workspace's other Routines publish
  into the strands of work a team has in flight, one topic per Item. One
  Action on a topic reads Mark done while it is on the map and Reopen once it
  is closed, and taking it records who closed the topic and when.
  list_memories and get_memory read the topics.
lede: >
  The map of what your team has in flight: find the piece of work you mean,
  and mark it done or put it back.
concepts: [routines, actions-and-status, work-a-routines-items, tables]
---

A **Topic Map** is a [Routine](https://docs.popcorn.ai/routines.md) that
keeps the map of what a team has in flight. It reads what the Workspace's
other Routines publish — mail, documents, pull requests, the team's own
chat — and gathers what belongs together into topics: a spec, the work
implementing it and the thread arguing about it are one topic, not three.
Each topic is an
[Item](https://docs.popcorn.ai/work-a-routines-items.md) with a name that
holds still and a headline that moves as the work does.

You don't have to name the Routine. Ask about the piece of work in your own
words, and your agent finds the topic.

## Find the topic you mean

> "Where has the Notion scanning work got to?"

> [!TIP] MCP tool call
> Your agent calls `list_memories` with `scope` set to `workspace` and
> `category` to `topic:topic`, then `get_memory` for the topic it finds.

The Topic Map keeps each topic in the Workspace's memory until it leaves the
map, so your agent reads the list and picks the topic you mean. Each is one
line: the topic's name, where the work stands, and what it's blocked on, if
anything. For more, ask the Topic Map's Agent, as below.

> [!NOTE] Guests can't read it
> The Workspace's memory is open to its
> [Members](https://docs.popcorn.ai/members.md), not to its guests.

## Mark it done, or put it back

> "That's finished. Ask the Topic Map's Agent to mark it done."

> [!TIP] MCP tool call
> Your agent calls `list_routines` to find the Topic Map, then
> `send_message` there, @mentioning the Agent and naming the topic.

A topic offers **one**
[Action](https://docs.popcorn.ai/actions-and-status.md), and where the topic
already stands decides which way it goes: **Mark done** while it is on the
map, **Reopen** once it is closed. Whoever takes it never picks between two
verbs. The Routine's [Agent](https://docs.popcorn.ai/agent.md#talking-to-it)
takes it for the person who asked, and may ask you to confirm first. To ask
it, you need to be a Member of the Topic Map.

The [Popcorn CLI](https://docs.popcorn.ai/cli.md) does the same with the
topic's key, the part of its memory's name after `topic:topic/`:

```bash
popcorn flow run mark_done --channel '#topic-map' \
  --inputs '{"slug": "<key>"}'
popcorn flow run reopen --channel '#topic-map' \
  --inputs '{"slug": "<key>"}'
```

The command only starts the work, and does nothing for a topic that's
already where you're moving it. Read the topic again to see that it moved.

Mark done closes the topic there and then and records which Member closed it
and when. Reopen clears that and puts the topic back on the map. The Routine
goes on reading either way, and a Member's call outranks its own: a topic
someone reopened is left alone until the work under it falls quiet again.

> [!NOTE] The Action is the only way
> A topic's [Status](https://docs.popcorn.ai/actions-and-status.md)
> changes only when its Action is taken or the Routine moves the topic on,
> so don't write its Column by hand.

## What a topic's Status says

| Status | What it means |
|---|---|
| **New** | first seen on this pass |
| **Active** | something under it moved on this pass |
| **Stalled** | quiet for a while, with something still open under it |
| **Done** | closed, by a Member or because nothing under it was left waiting |
| **Gone** | off the map, a while after closing or because the grouping no longer produces it |

A topic closes by itself too, once nothing under it is waiting and it has
been quiet for long enough; how long is a
[Routine Setting](https://docs.popcorn.ai/routine-settings.md). Gone is not
the end — a Row newer than the closure brings the topic back.
