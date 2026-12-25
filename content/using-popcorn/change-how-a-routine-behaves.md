---
id: change-how-a-routine-behaves
title: Change how a Routine behaves
order: 12
group: Common tasks
summary: >
  Changing how one Routine behaves: find the Routine Setting that covers it
  with list_routine_settings, read it in full with get_routine_setting, and
  change it with update_routine_setting. A setting stays with that Routine
  and can be set back. Otherwise: its Steps and its other Instructions, by
  telling the Routine's Agent in Popcorn; or a Copy of its own.
lede: >
  Change how one Routine behaves, starting with the settings that affect it
  alone.
concepts: [routine-settings, customizing-a-routine, instructions]
---

This guide starts from a request such as "follow up every day instead of
every three days" and ends with one
[Routine](https://docs.popcorn.ai/routines.md) behaving the new way, and
every other Routine made from the same template unchanged.

Start from the outcome, in your own words, and name the Routine it's for:
*follow up every day*, *send reminders from the claims team*, *run the
morning digest at 7*. Each step below starts with a prompt you might give
your assistant.

## Find the setting

> "What can I change about how #team-offsite follows up?"

> [!TIP] MCP tool call
> Your assistant calls `list_routine_settings` with a `query`.

Your assistant lists the
[Routine Settings](https://docs.popcorn.ai/routine-settings.md) that match:
each one's value, and whether it was changed from the template's default.
Most "can it do X differently" requests are one of these:

- a reminder interval or a follow-up limit;
- whether emails are sent or saved as drafts;
- a [Schedule](https://docs.popcorn.ai/triggers.md)'s cadence;
- the wording of an email or a prompt.

Not every Routine has all of these. In `#team-offsite`, the email's wording
is its questionnaire
[Reference](https://docs.popcorn.ai/reference-documents.md), which you
replace with the new text.

If nothing matches, skip to
[When no setting covers it](#when-no-setting-covers-it).

## Read it in full

> "Show me the follow-up setting on #team-offsite."

> [!TIP] MCP tool call
> Your assistant calls `get_routine_setting`.

Your assistant shows the whole value, the template's default, what the
setting accepts, and its options with the warning each one carries.

## Change it

> "The offsite is next week. Follow up every day on #team-offsite."

> [!TIP] MCP tool call
> Your assistant calls `update_routine_setting`.

You named the setting and its new value, so your assistant changes it
straight away. Otherwise it shows you the old and new values first, and
changes the setting once you agree.

> [!WARNING] Sending without review
> Switching from drafts to sending means emails go out without anyone
> reading them first. Your assistant always shows you this change before
> making it.

How a value changes depends on its kind:

- **A switch** takes one of its options.
- **A value** keeps the shape of its default: a list stays a list.
- **A long text**, such as an email's wording, is changed with edits to the
  current text, so the rest of it stays exactly as it was.

Work already under way keeps the value it started with; the next
[Run](https://docs.popcorn.ai/history.md) uses
the new one.

> [!NOTE] Who can change a setting
> Any [Member](https://docs.popcorn.ai/members.md) of the Routine, or a
> Workspace admin, can change a switch, such as whether emails are sent. Any
> other setting, prompts and email wording included, needs a Workspace
> admin. A Workspace admin needn't be in the Routine, even a private one.

> [!TIP] Setting it back
> To undo the change, set the setting back to the template's default.

## When no setting covers it

Three other kinds of change remain:

- **How the Routine's [Agent](https://docs.popcorn.ai/agent.md) acts** — "ask
  me before sending anything to the
  carrier", "always copy the adjuster". That is its
  [Instructions](https://docs.popcorn.ai/instructions.md), which you give
  the Routine's Agent in Popcorn.
- **Its [Steps](https://docs.popcorn.ai/steps.md)** — another question
  before the agreement goes out, a
  [Review](https://docs.popcorn.ai/reviews.md) before a meeting is booked.
  When the template keeps its Steps with the Routine, you change them by
  telling the Routine's Agent in Popcorn: see
  [Change its Steps](#change-its-steps). The change stays with this Routine.
- **What the Routine is built from** — a new
  [Table](https://docs.popcorn.ai/tables.md), a new kind of
  [Trigger](https://docs.popcorn.ai/triggers.md), a kind of Step its
  template doesn't offer. That means building on the template itself: see
  [changing a Routine Template](https://docs.popcorn.ai/template-authoring.md).

> [!CAUTION] A Copy is for good
> Building on the template gives the Routine a
> [Copy](https://docs.popcorn.ai/copying-a-template.md) of its own, which no
> longer receives the template's improvements. That can't be undone; read
> [customizing a Routine](https://docs.popcorn.ai/customizing-a-routine.md)
> before agreeing to it.

## Change its Steps

The Routine's [Agent](https://docs.popcorn.ai/agent.md) changes its Steps,
when someone in the Routine describes the change to it in Popcorn: "once a
claimant signs, ask them to book the interview straight away".

1. **The Agent drafts the change.** It takes a few minutes, and checks the
   draft against the Routine's
   [Items](https://docs.popcorn.ai/work-a-routines-items.md). Nothing is
   installed yet.
2. **It shows you the change.** It says in plain words what the Steps would
   be, what it assumed, and what it would set on each Step.
3. **You agree, and it installs.** The Agent installs the change only once
   a [Member](https://docs.popcorn.ai/members.md) of the Routine has agreed.

A change that would remove a Step Items are still at is refused. The
change stays with this Routine and survives the template's improvements
(see [customizing a Routine](https://docs.popcorn.ai/customizing-a-routine.md)).

> [!NOTE] Only where the Steps are the Routine's own
> `#team-offsite`'s Steps come with its template, so they can't be changed
> this way. A Routine Setting can change how the Routine behaves; the Steps
> themselves change only on a Copy.

> [!TIP] Going back
> Ask the Routine's Agent to put back the previous version of its Steps, or
> the template's. It shows you the change before you agree.
