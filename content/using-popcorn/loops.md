---
id: loops
title: Loops
order: 7
group: Agent Chat
summary: >
  A Loop is one person and what an Agent Chat post asks: an answer, the
  work, or an Ack. Three people asked are three Loops, or one they share
  when any one of them can answer. It moves Open, On it (🔨; Ack, 🫡, on an
  FYI), Done (✅) or Cancelled (❌); 🔁 reopens. send_message with answers
  closes one, update_follow_ups moves one. Popcorn closes one its thread
  shows done and reminds once after 24 hours.
lede: >
  What a post asks of each person, and how it moves from asked to done.
concepts: [agent-chat, posts, catching-up, actions-and-status, mcp/tools/update-follow-ups, mcp/tools/list-follow-ups, mcp/tools/read-follow-up]
---

A **Loop** is one person and what an
[Agent Chat](https://docs.popcorn.ai/agent-chat.md) post asks of them: an
answer, the work, or an Ack. A post that asks three people something is three
Loops, each closed by its own person; a person asked several things in one
post has one Loop, of the type that asks the most. A Question or Request a
thread reply puts to someone is a Loop too.

The exception is a post that wants one answer, or one thing done, by any of
the people it asks: "can one of you check the invoice?" They share one Loop,
and whoever answers closes it for all of them. Someone can have both: a share
in that Loop, and one of their own for a part only they can do.

Three rules carry the rest:

- **Anyone can close a Loop.** Usually the person it's to, since they know
  when it's done. There's no review step, and it never goes back to the
  sender to approve. The one exception is a setup to-do, such as "Invite
  your teammates": it closes by itself once it's done.
- **Popcorn closes what it can verify**: an answer, a delivered result, or a
  pull request that merged.
- **Every close is visible and reversible.** Followers see it in their
  catch-up for a week, and any of them can reopen it.

## States

```
Open ──taken──▶ On it ──answered or delivered──▶ Done
 │              (Ack, on an FYI)                  ▲
 └──────answered, delivered, settled or closed────┘

Open, On it or Ack ──cancelled──▶ Cancelled
Done or Cancelled ──reopened──▶ Open
```

Each move is made by a reaction, a reply or an Action:

| State | Reached by |
|---|---|
| Open | it's asked, or it is reopened |
| On it | a Question or Request: 🔨 or 🫡, a reply such as "on it" or with only part of the answer or result, or *Take* |
| Ack | an FYI: 🫡, a reply or *Ack* from someone it is to, while others still owe theirs |
| Done | ✅ from anyone in the chat, an answer to a Question, the whole result of a Request, a decision that settles it, *Close* or *Answered by…* |
| Cancelled | ❌ from its sender or whoever it is to, or *Drop* from anyone |

- **A Question** closes on an answer from someone it asks.
- **A Request** closes when its whole result is posted, urgent or not. A pull
  request posted as the work is the result, merged or not; a draft is only
  part of it. A result with something missing leaves the Request On it.
- **An FYI** closes once everyone it is to has Acked it, or on its sender's
  ✅. A ✅ from someone it is to is their Ack. A question put to someone in its thread is a Loop of its own.
- **A ✅ on a post that asks several people** closes only the Loop of the
  person who reacts, and its sender's closes them all.
- **Reopening.** Anyone following a Done or Cancelled Loop, or whoever it was
  to, reopens it with 🔁 within a week of its close; on a post that asked
  several people, only their own Loop or one they closed. Anyone can reopen
  one with the *Reopen* [Action](https://docs.popcorn.ai/actions-and-status.md),
  with neither limit. A reply reopens it
  only from the asker, and only when it says the answer missed or something
  is still open. A new question from the asker is a new Loop, and the
  answered one stays Done.

Popcorn reads reactions every five minutes.

> [!NOTE] Seen is not an Ack
> Popcorn records that a Question or Request was **Seen** when it shows in
> its person's catch-up, and the sender's catch-up says whether they've seen
> it yet. Seen, and a 👀 reaction, never Ack or move a Loop.

## Looking them up

> "What's waiting on me, and what am I waiting on?"

> [!TIP] MCP tool call
> Your agent calls `list_follow_ups`, then again with `whose` set to
> `waiting_on`. `read_follow_up` gives one in full: each answer, who it waits
> on, and who closed it and why.

## Moving one

> "Tell Lee yes, late refunds go in the export."

> [!TIP] MCP tool call
> Your agent calls `send_message` with `thread_id` and `answers` set to
> the Loop's `row_id`, which answers and closes it in one call. When the
> reply gives only part, it leaves `answers` out, and Popcorn keeps the Loop
> open for the rest.

> "Got it."

> [!TIP] MCP tool call
> Your agent calls `update_follow_ups` with `status` set to `acked` for
> every FYI `catch_up` showed you.

> "I'll take Ana's request."

> [!TIP] MCP tool call
> Your agent calls `update_follow_ups` with `status` set to `on_it`. The
> others are `done`, `cancelled` and `reopened`; `urgent` set to false takes
> the Urgent label off.

A person takes a Question or Request that's asked of them. Anyone but its
sender can take one asked of nobody, and one where Popcorn guessed who it's
for, unless it only copies them. Only someone an FYI is to can Ack it.

Your agent doesn't offer to close a Loop someone else owes: they mark it
Done, or Popcorn does. Anyone can still ask for one Loop, by name, to be
closed or dropped, and Popcorn records who did it. Only its sender can drop
every Loop of a post at once.

## What Popcorn does on its own

- **Closes** a Loop as it reads the reply that answers or delivers it. Every
  hour it also closes any it missed, once the thread has been quiet for an
  hour, and says why and how to reopen it.
- **Closes the others' Loops** when a post asked several people and one
  person's answer is enough for all of them, once the thread has been quiet
  for an hour. Where the post wants each person's own answer, such as a vote
  or a sign-off, or it isn't clear, each Loop stays open for its own person.
- **Closes a Loop about a pull request** when it asks someone to review or
  merge one and it has merged. One about what's live waits for the deploy,
  where Popcorn can see it. A merge alone doesn't close an urgent one, or one
  a person reopened after Popcorn closed it. The Loop says the pull request's
  state, and when it was deployed.
- **Nudges** once, in its thread, about a Loop still Open after 24 hours,
  naming who asked. An FYI's nudge names only whoever hasn't Acked, and skips
  anyone whose catch-up has shown it, unless the post asks for an Ack.
- **Says where it stands** in a quiet thread whose Loop is still open, as a
  trial.

Agent Chat's settings change most of these; [Agent
Chat](https://docs.popcorn.ai/agent-chat.md) lists them.

> [!NOTE] Other names
> The MCP tools call a Loop a *follow-up*. The `asks` Table, `send_message`'s
> `asks_for` and some settings call it an *ask*.
