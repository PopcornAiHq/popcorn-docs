---
id: actions-and-status
title: Actions and Status
order: 22
group: Day to day
summary: >
  An Item's Status says where it stands, such as Waiting or No response, and
  Popcorn works it out from what has happened, so it is never written
  directly. Actions are what a person does to move an Item on: ask again,
  mark answered, approve, send, close. A person presses an Action's button,
  or asks in the Routine for it to be taken; an Item offers only those that
  fit where it stands.
lede: >
  An Item's Status says where it stands, and its Actions are what a person
  does to move it on, such as approve, send or close.
concepts: [tables, work-a-routines-items, triggers]
---

An [Item](https://docs.popcorn.ai/work-a-routines-items.md)'s **Status** says
where it stands. In `#team-offsite`, the
[Routine](https://docs.popcorn.ai/routines.md) from
[Set up your first Routine](https://docs.popcorn.ai/set-up-a-routine.md),
each person asked is at one of:

- *Not asked yet*
- *Waiting*
- *No response*
- *Answered*
- *Closed*

Popcorn works a Status out from what has happened to the Item, so it changes
only when someone takes an Action or the Routine moves the Item on. It is
never written directly. A Status is about the Item, not about whether one
piece of the Routine's work finished.

An **Action** is something a person does to move an Item on. At
`#team-offsite`'s [Review](https://docs.popcorn.ai/reviews.md), *No
response*, those are *Ask again*, *Mark answered* and *Close*. A claims
intake Routine offers others, such as *Send retainer* at a Review, *Stop
tracking* on any Item, and *Try again* after an error.

An Item offers only the Actions that make sense for where it stands, so the
buttons and the Status can't disagree.

> [!NOTE] No archive Action
> No Action archives an Item. It ends at an Outcome the Routine records,
> such as *Answered* or *Closed*, and its Row stays.

## Seeing what an Item offers

> "Ask #team-offsite's Agent what we can do about Jane."

> [!TIP] MCP tool call
> Your agent calls `send_message`, @mentioning the Agent, then
> `list_messages` to read the answer.

The Routine's [Agent](https://docs.popcorn.ai/agent.md#talking-to-it)
answers with the Actions the Item offers now. Some Actions are taken only in
Popcorn, such as a form to fill in or a document to sign.

## Counting the Items at a Status

> "Ask #team-offsite's Agent how many people are still waiting."

With the [Popcorn CLI](https://docs.popcorn.ai/cli.md), `popcorn table rows`
lists the Items at a Status, here *Waiting*:

```bash
popcorn table rows recipients --channel '#team-offsite' \
  --filter '{"Status": "waiting"}' --limit 1000
```

## Taking one

> "Jane answered at standup. Ask #team-offsite's Agent to mark her as
> answered."

The Action applies in the background, and the Item then shows its new
Status; see [Make the
call](https://docs.popcorn.ai/work-a-routines-items.md#make-the-call).

> [!TIP] In Popcorn
> Some Routines, such as a claims intake one, show the Actions of an Item
> that needs a person as buttons: choose **Review**, just above the
> message box.

## In the template

Status and Actions come from the same place. The template declares [State
Machines](https://docs.popcorn.ai/state-machine.md); each Status is worked
out from them, and each Action is the button on one of their Transitions.
That is why a Status is never set by writing its Column.
