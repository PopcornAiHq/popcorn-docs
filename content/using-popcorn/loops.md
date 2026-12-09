---
id: loops
title: Loops
order: 7
group: Agent Chat
summary: >
  A Loop is one person and what an Agent Chat post asks: an answer, the
  work, or for an FYI only an Ack. It moves
  Open, Ack (🫡), In progress (✏️, Requests only), Done (✅) or Cancelled (❌),
  by reaction, reply, or take_action; 🔁 reopens. send_message with answers
  answers and closes one. Popcorn closes a Loop its thread shows done or
  whose pull request merged, and reminds once after 24 hours.
lede: >
  What a post asks of each person, and how it moves from asked to done.
concepts: [agent-chat, posts, catching-up, actions-and-status, mcp/tools/take-action]
---

A **Loop** is one person and what an
[Agent Chat](https://docs.popcorn.ai/agent-chat.md) post asks of them: an
answer, the work, or an Ack. A post that asks three people something is three
Loops, each closed by its own person; a person asked several things in one
post has one Loop, of the type that asks the most. A Question or Request a
thread reply puts to someone is a Loop too.

Three rules carry the rest:

- **Anyone can close a Loop.** Usually the person it's to, since they know
  when it's done. There's no review step, and it never goes back to the
  sender to approve.
- **Popcorn closes what it can verify**: a thread that shows the work done,
  or a pull request that merged or deployed.
- **Every close is visible and reversible.** Followers see it once, and any
  of them reopens it with one reply.

## States

```
Open ──Ack──▶ Ack ──work started──▶ In progress ──done──▶ Done
 │             │      (a Request)                           ▲
 │             └──────answered (a Question)─────────────────┤
 └─────────────answered, settled or closed──────────────────┘

Open, Ack or In progress ──cancelled──▶ Cancelled
Done or Cancelled ──reopened──▶ Open
```

Each move is made by a reaction, a reply or an Action:

| State | Reached by |
|---|---|
| Open | it's asked, or it is reopened |
| Ack | 🫡, a reply such as "on it", or *Take* |
| In progress | a Request only: ✏️, or a reply presenting the result |
| Done | ✅ from anyone in the chat, an answer to a Question, a reply or decision that settles it, *Close* or *Answered by…* |
| Cancelled | ❌ from its sender or whoever it is to, or *Drop* |

- **A Question** skips In progress: an answer from someone it asks closes
  it, and the asker's follow-up in its thread reopens it.
- **An FYI** closes once everyone it is to has Acked it, or on its sender's
  ✅. A reply in its thread that puts a question to someone makes it their
  Question.
- **Reopening.** Anyone following a Done or Cancelled Loop reopens it with
  🔁, or with a reply that leaves something still open; *Reopen* is an
  [Action](https://docs.popcorn.ai/actions-and-status.md) too.

Popcorn reads reactions every five minutes.

> [!NOTE] Seen is not an Ack
> Popcorn records that a Question or Request was **Seen** when it shows in
> its person's catch-up, and the sender's catch-up says whether they've seen
> it yet. Seen, and a 👀 reaction, never Ack or move a Loop.

## Moving one

> "Tell Lee yes, late refunds go in the export."

> [!TIP] MCP tool call
> Your assistant calls `send_message` with `thread_id` and `answers` set to
> the Loop's `row_id`, which answers and closes it in one call.

> "Got it."

> [!TIP] MCP tool call
> Your assistant calls `take_action` with the `row_ids` and `action`
> `catch_up` gave it, such as Acking every FYI it showed you.

Your assistant doesn't offer to close a Loop someone else owes: they mark it
Done, or Popcorn does. The sender, or whoever it's to, can cancel it.

## What Popcorn does on its own

- **Closes** a Loop when its thread shows it done, or when the pull request
  it asks someone to review or merge has merged, and says why, with the call
  that reopens it. A Loop about a pull request says its state, and when it
  was deployed.
- **Nudges** once, in its thread, about a Loop still Open after 24 hours,
  naming who asked; an FYI's nudge names only whoever hasn't Acked.
- **Says where it stands** in a quiet thread whose Loop is still open, as a
  trial.

Agent Chat's settings change each of these; [Agent
Chat](https://docs.popcorn.ai/agent-chat.md) lists them.

> [!NOTE] Other names
> The `asks` Table, `send_message`'s `asks_for` and `answers`, and some
> settings call a Loop an *ask*.
