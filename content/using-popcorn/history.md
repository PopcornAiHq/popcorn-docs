---
id: history
title: History
order: 23
group: Day to day
summary: >
  A Routine's History is what has happened in it — did the reminder emails go
  out, why was this claim closed, who sent it: changes to its Items, the Runs
  behind them and its conversation. An Item's Activity log in Popcorn shows
  each change, newest first; get_row shows only how the Item is now. The CLI
  reads the Runs, and list_messages the conversation.
lede: >
  A Routine's History records what happened in it: each change to its Items,
  who or what made it and why, and the Runs behind it.
concepts: [actions-and-status, triggers, tables]
---

A [Routine](https://docs.popcorn.ai/routines.md)'s **History** is what has
happened in it:

- **changes to its [Items](https://docs.popcorn.ai/work-a-routines-items.md)**
  — what changed on an Item, when, and why;
- **its Runs** — each time one of the template's
  [Flows](https://docs.popcorn.ai/flow-grammar.md) ran, what started it, and
  how it ended;
- **its conversation** — the messages people and its
  [Agent](https://docs.popcorn.ai/agent.md) posted in it.

History answers "did Jane's follow-up go out?", "why is Sam closed?" and
"when was Priya marked answered?".

## One Item's changes

Open the Item in Popcorn. Its **Activity log** lists what changed on it,
newest first. Each entry has:

- **when**, and the [Member](https://docs.popcorn.ai/members.md) who made the
  change, when a person edited the Item;
- **what happened**, such as *Sent the questionnaire* or *Marked answered
  by a person*;
- the Item's **Status** move and its new **Why**, then the other fields that
  changed, before and after.

On iPhone, the changes are under **Change History** on the Item's page.

> [!NOTE] You need to open the Routine in Popcorn
> In a Workspace set up around Agent Chat, Popcorn on the web can't open a
> Routine.

Your agent can read how the Item is now, and when it last changed, with
`get_row`.

## Runs

A **Run** is one time a Flow ran: a pass of a
[Schedule](https://docs.popcorn.ai/triggers.md), say, or an
[Action](https://docs.popcorn.ai/actions-and-status.md) someone took. The
[Popcorn CLI](https://docs.popcorn.ai/cli.md) lists a Routine's Runs, newest
first, with how each is going or how it ended:

```bash
popcorn flow runs list --channel '#team-offsite'
```

[Debug a failed Run](https://docs.popcorn.ai/debugging-a-failed-run.md)
follows one to its cause.

> [!NOTE] Work handed to other Runs
> A Run can hand each Item to a Run of its own, as `#team-offsite`'s
> Schedule does. Each of those is listed as a Run too.

## What an Item's changes leave out

- **Runs that only read the Item.** Only work that changed it is listed. A
  Routine that marks an Item while it works on it, as `#team-offsite` does
  each time it checks for a reply, changes it, so those checks are listed.
- **An Action that failed.** It changed nothing, so it shows on its Run,
  not on the Item.
- **What was said.** An entry says that an email went, not what was in it.
  The Routine's conversation is its messages, which your agent reads as it
  reads the [Agent](https://docs.popcorn.ai/agent.md#talking-to-it)'s
  answers.

> [!NOTE] How far back
> Changes are kept for a limited time (30 days, as of 2026-10-19).
