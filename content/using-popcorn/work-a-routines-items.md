---
id: work-a-routines-items
title: Review what needs you
order: 11
group: Common tasks
summary: >
  Reviewing what needs you: see a Routine's Reviews, why an Item waits at
  each and the choices it offers, with get_routine; ask in the Routine, with
  send_message, who is waiting or still open, what an Item offers, to take
  an Action on it, or to correct a Row. The CLI's table commands list the
  Items at a Status too.
lede: >
  See what is waiting on you in a Routine, make the call, and correct anything
  that's wrong.
concepts: [reviews, actions-and-status, tables]
---

This guide covers the day-to-day: finding the Items waiting for someone,
making the call at their [Review](https://docs.popcorn.ai/reviews.md), and
fixing what is wrong on them. The example works `#team-offsite`, the
[Routine](https://docs.popcorn.ai/routines.md) from
[Set up your first Routine](https://docs.popcorn.ai/set-up-a-routine.md),
whose `recipients` [Table](https://docs.popcorn.ai/tables.md) holds one Row
per person asked. Its one Review is *No response*: someone who stopped
answering, where a person decides what next.

Each step below starts with a prompt you might give your agent. Most ask the
Routine's own [Agent](https://docs.popcorn.ai/agent.md#talking-to-it), which
reads the Items, corrects them and takes Actions on them. Your agent posts
the question in the Routine, as you, with `send_message`, and reads the
answer with `list_messages`.

## Find what is waiting

> "What are the Reviews in #team-offsite? Then ask its Agent who is
> waiting at one."

> [!TIP] MCP tool call
> Your agent calls `get_routine` for the Routine's Reviews, then
> `send_message`, @mentioning the Agent.

For a Routine with [Steps](https://docs.popcorn.ai/steps.md), your agent
reads each Review, with why an Item waits there and its
[Status](https://docs.popcorn.ai/actions-and-status.md). The Routine's Agent
says which Items are at those Statuses.

> [!TIP] In Popcorn
> Some Routines, such as a claims intake one, count what is waiting just
> above the message box. **Review** goes through the Items one at a time,
> each with its choices. `#team-offsite` doesn't, and in a Workspace set
> up around Agent Chat, Popcorn on the web can't open a Routine.

## List the Items at a Review

> "Ask #team-offsite's Agent to list everyone with no response."

To list them yourself, use the [Popcorn
CLI](https://docs.popcorn.ai/cli.md), which calls a Routine a *channel*:

```bash
popcorn table rows recipients --channel '#team-offsite' \
  --filter '{"Status": "no_response"}'
```

That shows the first 50; pass `--limit` for more. You can filter by any
other Column too; see [Tables, Rows and
Columns](https://docs.popcorn.ai/tables.md#reading).

> [!NOTE] A Status's label and its value
> Popcorn shows a Status by its label, and the Row holds its value: *No
> response* is `no_response`. For several, use `$in`. There is no "not
> in", so every Item still open is `$in` the Statuses that aren't an
> Outcome: in `#team-offsite`,
> `{"Status": {"$in": ["new", "waiting", "no_response"]}}`. The Status Column isn't always named "Status";
> `popcorn table schema` lists the Columns.

> [!TIP] A list of what is waiting
> Some Routines, such as a claims intake one, also keep a second Table,
> `issues`, of what is waiting. Its Rows whose `Status` is `open` each
> have their reason, under `Why`, and the IDs of the Rows they are about.
> That includes Items stopped by an error, which are at no Review, so
> count from `issues` where there is one. `#team-offsite` has none.

## Read one

> "Ask #team-offsite's Agent what Jane has said so far."

With the CLI, `popcorn table row get recipients <record-id>` prints the Row
in full: every Column, its Status included. `table rows` lists each Row's
ID. For what changed before, see
[History](https://docs.popcorn.ai/history.md#one-item-s-changes).

## See what it offers

> "Ask #team-offsite's Agent what we can do about Jane."

An Item offers the Actions that fit its Status. At *No response* those are
the Review's three choices ([Reviews](https://docs.popcorn.ai/reviews.md)).

Someone not asked yet, or still *Waiting*, offers *Mark answered* and
*Close*. Someone just added shows *Not asked yet* and offers both as soon
as their Row is saved, or at the latest once the next
[Run](https://docs.popcorn.ai/history.md) has passed over
them.

> [!NOTE] Not while a Run holds it
> While a Run is emailing someone or reading their replies, they offer no
> Actions. Ask again once the Run has finished.

## Make the call

> "Jane answered at standup. Ask #team-offsite's Agent to mark her as
> answered."

Taking an Action is the same as pressing its button: anything it sends or
records happens. The Agent asks you to confirm first: answer in the same
thread within half an hour. Nothing happens until you do.

> [!NOTE] A Status that doesn't move
> The Action applies in the background, and the Routine can still refuse it,
> such as when the Item changed meanwhile. The Row doesn't say so: if an
> Action that moves the Status hasn't moved it after about a minute, its Run
> may still be going, or may have failed or been refused. To see which, read
> the Run with the CLI:
> [Debug a failed Run](https://docs.popcorn.ai/debugging-a-failed-run.md).

If you ask again after the reply-by date has passed, the next Run marks
them *No response* again, so
[change the date](https://docs.popcorn.ai/set-up-a-routine.md#set-the-reply-by-date) first.

## Fix what is wrong

> "Jane's email is wrong. Ask #team-offsite's Agent to change it to
> jane.doe@example.com."

| What's wrong | What to ask for |
|---|---|
| **A wrong value** | The Column to change, and its new value. |
| **A missing Item** | The Item to add. A Row that matches an existing one merges into it rather than adding a duplicate. |
| **A duplicate** | The Row to delete. The Agent shows it to you and asks first. |

None of these starts work by itself, and none is a way to set a Status: the
Routine's work and its Actions change that. The CLI makes the same changes;
see [Tables, Rows and Columns](https://docs.popcorn.ai/tables.md#writing).

> [!NOTE] A new address starts over
> In `#team-offsite`, correcting the Email of someone *Waiting* starts them
> over: the Routine emails the new address the whole questionnaire as a
> new email, and keeps the answers already given.

> [!WARNING] A new Item is real work
> The Routine's next Run picks up an
> added Item, and may send it an email.

> [!CAUTION] Deleting is permanent
> A deleted Row can't be restored.

## Run the Routine's work now

To send `#team-offsite`'s due follow-ups without waiting for its next check,
ask the Routine's [Agent](https://docs.popcorn.ai/agent.md), in the Routine,
to run its [Schedule](https://docs.popcorn.ai/triggers.md#running-a-schedule-now)
now.
