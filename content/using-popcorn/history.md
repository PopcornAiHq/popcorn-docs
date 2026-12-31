---
id: history
title: History
order: 23
group: Day to day
summary: >
  A Routine's History is what has happened in it — did the reminder emails go
  out, was the retainer sent, why was this claim closed: changes to its
  Items, the Runs behind them and its conversation. Popcorn shows an Item's
  changes, newest first, in its Activity log on the web or Change History on
  iPhone. The CLI reads the Runs, and list_messages the conversation.
lede: >
  A Routine's History records what happened in it: each change to its Items
  and why, and the Runs behind it.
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

Where they are read depends on the Routine's Tables and where you open it.

**On the web**, in a Routine whose Items are in a Table named `tracker`, such
as a claims intake one, open the Item. Its **Activity log** lists what
changed on it, newest first. Each entry has:

- **when**, and the [Member](https://docs.popcorn.ai/members.md), when they
  or their agent edited the Item;
- **what happened**, such as *Reminded the signers who have not signed yet*;
- the Item's **Status** move and its new **Why**, and on most entries the
  other fields that changed, before and after.

A change an Action made names nobody: the log doesn't say who pressed the
button.

**On iPhone**, in any Routine, **Change History** on the Item's page has its
latest changes, as fields before and after. `#team-offsite`'s recipients are
read here.

> [!NOTE] You need to open the Routine in Popcorn
> In a Workspace set up around Agent Chat, Popcorn on the web can't open a
> Routine.

To read only how the Item is now, use `popcorn table row get`; see [Tables,
Rows and Columns](https://docs.popcorn.ai/tables.md#reading).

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

- **Runs that only read the Item.** Only work that changed it is listed.
- **An Action that failed.** It changed nothing, so it shows on its Run,
  not on the Item.
- **What was said.** An entry says that an email went, not what was in it.
  The Routine's conversation is its messages, which your agent reads as it
  reads the [Agent](https://docs.popcorn.ai/agent.md#talking-to-it)'s
  answers.

> [!NOTE] How far back
> Changes are kept for a limited time (30 days, as of 2026-10-19), and so
> are Runs.
