---
id: decisions-and-drifts
title: Decisions, Drifts and documents
order: 8
group: Agent Chat
summary: >
  Agent Chat records, in Tables any Member's assistant reads with
  list_rows: posts, asks (Loops), people, decisions, drifts (where two people
  differ) and references (every linked or attached document). catch_up gives
  a Drift only to its two sides, yet any Member can read the drifts Table.
  Popcorn's own messages are reminders, status notes, scan notes and a digest.
lede: >
  The decisions, differences and documents Popcorn records from the posts,
  and what it posts itself.
concepts: [agent-chat, loops, tables, topic-map]
---

Popcorn records what an [Agent Chat](https://docs.popcorn.ai/agent-chat.md)'s
posts say as they land. Each record is a
[Table](https://docs.popcorn.ai/tables.md) your assistant reads with
`list_rows`:

- **`posts`**: every top-level post, with its type, To and CC, and its
  thread's reply count and summary.
- **`asks`**: every [Loop](https://docs.popcorn.ai/loops.md), its state and
  who it waits on.
- **`people`**: each person who posts here, and what their latest updates
  say they're working on and doing next.
- **`decisions`**: what a post or reply states as decided ("we decided",
  "going with"), with the reason it gives; never a proposal or a question.
  One reported for someone else is theirs, and a repeat isn't saved again.
- **`drifts`**: where two people's latest positions in a thread differ with no
  later reply settling it: two plans, done for one and open for the other,
  both taking the same thing, or two clashing decisions. Never posted:
  `catch_up` puts it in each side's Needs you, as *Resolve with* the other.
- **`references`**: every link and attached file in a post or reply, once
  per document, with who first posted it and the threads that point to it.
  A link is never opened; one to a service that keeps documents private
  unless shared is marked as maybe needing sharing.

> [!IMPORTANT] Who can see a Drift
> `catch_up` shows a Drift only to its two sides, and the Table, as Popcorn
> shows it, hides who they are and what each said. That is not access
> control: any Member's assistant can read the whole `drifts` Table with
> `list_rows`.

## What Popcorn posts

Popcorn posts little of its own: a Loop's reminder, a note in a quiet thread
saying where an open Loop stands, the notes the Workspace's scans leave for
the chat, and a daily digest when one is set.

Posts in an Agent Chat open to the Workspace or the public are also published for the
Workspace's [Topic Map](https://docs.popcorn.ai/topic-map.md), which groups
each with the rest of its strand of work.
