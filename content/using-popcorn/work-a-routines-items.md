---
id: work-a-routines-items
title: Review what needs you
order: 11
group: Common tasks
summary: >
  Reviewing what needs you: see a Routine's Reviews, why an Item waits at
  each and the choices it offers, with get_routine; find the recipients or
  other Items waiting at a Review, or still open, with list_rows, filtering
  by Status; read one with get_row; take an Action on it with take_action;
  and correct Rows with update_row.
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

Each step below starts with a prompt you might give your assistant.

## Find what is waiting

> "Who in #team-offsite needs us to decide what to do next?"

> [!TIP] MCP tool call
> Your agent calls `get_routine` for the Routine's Reviews, then `list_rows`
> with a `filter` on the Status Column.

For a Routine with [Steps](https://docs.popcorn.ai/steps.md), your agent
reads each Review, with why an Item waits there and its
[Status](https://docs.popcorn.ai/actions-and-status.md), then lists the Items
at those Statuses and says how many there are.

> [!TIP] A list of what is waiting
> Some Routines, such as a claims intake one, also keep a second Table,
> `issues`, of what is waiting. Your agent lists its Rows whose `Status` is
> `open`: each has its reason, under `Why`, and the IDs of the Rows it is
> about. That includes Items stopped by an error, which are at no Review, so
> count from `issues` where there is one. `#team-offsite` has none.

## List the Items at a Review

> "List everyone in #team-offsite with no response."

> [!TIP] MCP tool call
> Your assistant calls `list_tables`, then `list_rows` with a `filter` on
> the Status Column.

Your assistant lists the Items, newest first. You can narrow the list in
your request:

- **by Status** — one Review, several, or every Item still open;
- **by a name or any text** — "Jane" finds that Item whatever Column
  holds the name;
- **by what to show** — the order of the Rows, and which Columns each line
  shows.

> [!NOTE] A Status's label and its value
> Popcorn shows a Status by its label, and the Row holds its value:
> *No response* is `no_response`, so the filter is
> `{"Status": "no_response"}`. For several, use `$in`. There is no "not
> in", so every Item still open is `$in` the Statuses that aren't an
> Outcome: in `#team-offsite`, `new`, `waiting` and `no_response`. The Status Column isn't always named "Status"; `get_table`
> names it.

## Read one

> "Show me everything on Jane."

> [!TIP] MCP tool call
> Your assistant calls `get_row`.

Your agent shows the Row in full: every Column, its Status, and when it was
created and last changed. For what changed before that, see
[History](https://docs.popcorn.ai/history.md#one-item-s-changes).

## See what it offers

> "What can I do about Jane?"

> [!TIP] MCP tool call
> Your agent calls `get_row`: the Row's `CTAs` Column holds the Item's
> buttons. In a Routine with an `issues` Table, the buttons of an Item that
> needs a person may be there instead, under `ctas`.

Your agent reads the Actions the Item offers now, given its Status, each
with the Status it moves the Item to. At *No response* those are the
Review's three choices ([Reviews](https://docs.popcorn.ai/reviews.md)).

Someone not asked yet, or still *Waiting*, offers *Mark answered* and
*Close*. Someone just added shows *Not asked yet* and offers both as soon
as their Row is saved, or at the latest once the next
[Run](https://docs.popcorn.ai/history.md) has passed over
them.

> [!NOTE] Not while a Run holds it
> While a Run is emailing someone or reading their replies, they offer no
> Actions. Ask again once the Run has finished.

## Make the call

> "Jane answered at standup. Mark Jane as answered."

> [!TIP] MCP tool call
> Your agent calls `take_action`, then `get_row` for the new Status.

Taking an Action is the same as pressing its button: anything it sends or
records happens. You named the Item and the Action, so your agent takes
it straight away. Otherwise it shows you first what happens to each Item,
and acts once you agree.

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

> [!NOTE] All or nothing
> If one of the Items you name doesn't offer the Action now, nothing is done
> to any of them, and your agent is told which Actions that Item does offer.

## Fix what is wrong

> "Jane's email is wrong: it's jane.doe@example.com."

> [!TIP] MCP tool call
> Your assistant calls `update_row`, `create_rows` or `delete_rows`.

| What's wrong | What your assistant does |
|---|---|
| **A wrong value** | Changes the Columns you name. If someone changed the Row in the meantime, nothing is written and it shows you the Row as it is now. |
| **A missing Item** | Adds it: straight away for up to ten Rows you name, and otherwise once you agree to what it shows you. A Row that matches an existing one merges into it rather than adding a duplicate. |
| **A duplicate** | Deletes it, once you agree to what it shows you. |

None of these starts work by itself, and none can set a Status: the
Routine's work and its Actions change that. See
[Tables, Rows and Columns](https://docs.popcorn.ai/tables.md).

> [!NOTE] A new address starts over
> In `#team-offsite`, correcting the Email of someone *Waiting* starts them
> over: the Routine emails the new address the whole questionnaire as a
> new email, and keeps the answers already given.

> [!WARNING] A new Item is real work
> The Routine's next Run picks up an
> added Item, and may send it an email.

> [!CAUTION] Deleting is permanent
> A deleted Row can't be restored with these tools.

## Run the Routine's work now

To send `#team-offsite`'s due follow-ups without waiting for its next check,
ask the Routine's [Agent](https://docs.popcorn.ai/agent.md), in the Routine,
to run its [Schedule](https://docs.popcorn.ai/triggers.md#running-a-schedule-now)
now.
