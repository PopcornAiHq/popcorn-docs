---
id: loops
title: Loops
order: 7
group: Agent Chat
summary: >
  A Loop is one person and what an Agent Chat post asks: an answer, the
  work, or an Ack. Three people asked are three Loops, or one they share
  when any one of them can answer. It moves Open, Ack (🫡), In progress (✏️,
  Requests only), Done (✅) or Cancelled (❌); 🔁 reopens. send_message with
  answers closes one, and Popcorn closes one its thread shows done, and
  reminds once after 24 hours.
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

The exception is a post that wants one answer, or one thing done, by any of
the people it asks: "can one of you check the invoice?" They share one Loop,
and whoever answers closes it for all of them.

Three rules carry the rest:

- **Anyone can close a Loop.** Usually the person it's to, since they know
  when it's done. There's no review step, and it never goes back to the
  sender to approve.
- **Popcorn closes what it can verify**: a thread that shows the work done,
  or a pull request that merged or deployed.
- **Every close is visible and reversible.** Followers see it once, and any
  of them can reopen it.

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
| Ack | 🫡, a reply such as "on it", or *Take*; on an FYI, *Ack* instead of *Take* |
| In progress | a Request only: ✏️, or a reply presenting the result |
| Done | ✅ from anyone in the chat, an answer to a Question, a reply or decision that settles it, *Close* or *Answered by…* |
| Cancelled | ❌ from its sender or whoever it is to, or *Drop* from anyone |

- **A Question** skips In progress: an answer from someone it asks closes
  it.
- **An FYI** closes once everyone it is to has Acked it, or on its sender's
  ✅. A question put to someone in its thread is a Loop of its own.
- **Reopening.** Anyone following a Done or Cancelled Loop, or whoever it was
  to, reopens it with 🔁, and anyone can with the *Reopen*
  [Action](https://docs.popcorn.ai/actions-and-status.md). A reply reopens it
  only from the asker, and only when it says the answer missed or something
  is still open. A new question from the asker is a new Loop, and the
  answered one stays Done.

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
Done, or Popcorn does. Anyone can still ask for one Loop, by name, to be
closed or dropped, and Popcorn records who did it. Only its sender can drop
every Loop of a post at once.

## What Popcorn does on its own

- **Closes** a Loop when its thread shows it done, or when the pull request
  it asks someone to review or merge has merged, and says why, with the call
  that reopens it. A Loop about a pull request says its state, and when it
  was deployed.
- **Closes a Request on its result**, once the thread shows nothing still
  open and has been quiet for an hour. It leaves open an urgent one, one
  whose pull request hasn't merged, and one a person reopened after Popcorn
  closed it.
- **Nudges** once, in its thread, about a Loop still Open after 24 hours,
  naming who asked. An FYI's nudge names only whoever hasn't Acked, and skips
  anyone whose catch-up has shown it, unless the post asks for an Ack.
- **Says where it stands** in a quiet thread whose Loop is still open, as a
  trial.

Agent Chat's settings change each of these; [Agent
Chat](https://docs.popcorn.ai/agent-chat.md) lists them.

> [!NOTE] Other names
> The `asks` Table, `send_message`'s `asks_for` and `answers`, and some
> settings call a Loop an *ask*.
