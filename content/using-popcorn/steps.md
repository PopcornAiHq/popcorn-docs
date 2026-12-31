---
id: steps
title: Steps
order: 18
group: How a Routine works
summary: >
  A Routine's Steps are its work on each Item, in order: what each one asks
  for by email, what finishes it, and how it follows up when no reply comes. A
  Review is the kind of Step where a person decides. Where a template has
  Steps, they stay with the Routine; get_routine lists them, and the
  Routine's Agent changes them when someone in the Routine describes the
  change.
lede: >
  A Routine's Steps are its work on each Item, in order: what each asks for,
  what finishes it, and how it follows up.
concepts: [reviews, customizing-a-routine, routine-settings]
---

A Routine's **Steps** are the work it does on each
[Item](https://docs.popcorn.ai/work-a-routines-items.md), in order. Each Step
asks for one thing and follows up until it has it. Then the Item moves on to
the next Step, or stops at a [Review](https://docs.popcorn.ai/reviews.md)
for a person to decide.

> [!NOTE] Not every Routine has Steps
> One that follows deliveries or alerts tracks each Item as it changes, in
> no fixed order, and Popcorn shows no Steps for it.

## Kinds of Step

In a claims intake Routine, where each Item is a potential client:

- **Answers** — asks questions by email, checks each answer against what a
  complete one needs, and asks again only for what is missing.
- **Signature** — sends an agreement through the Signing Provider and waits
  until everyone has signed.
- **Booking** — shares the Booking Page and waits until a meeting is on the
  calendar.
- **Reminder** — reminds the person before a meeting they have booked.
- **Delivery** — follows a mailed letter with the carrier until it is
  delivered.
- **Review** — waits for a person on the team to decide what happens next.

`#team-offsite` has two: **Answers**, at *Waiting*, and a Review, *No
response*, whose choices are *Ask again*, *Mark answered* and *Close*.

> [!NOTE] Every Step works by email
> None collects files: a document is asked for as one of a Step's
> questions.

## Following up

A Step sends its first email, then follows up while nothing comes back:

- **When.** On a reminder schedule, within the Routine's sending hours. The
  schedule and the hours are
  [Routine Settings](https://docs.popcorn.ai/routine-settings.md), and a
  Step can have its own.
- **Until.** When the follow-ups run out, the Item stops waiting on a reply
  and waits at a [Review](https://docs.popcorn.ai/reviews.md), such as
  *No response*, for a person to decide.
- **After.** A reply after that reopens the Step it went quiet on.

An Item's [Status](https://docs.popcorn.ai/actions-and-status.md) names the
Step it is at, such as *Collecting info* or *Getting signatures*. The Status
a finished Item ends on is its **Outcome**, such as *Retained* or *Not
retained*.

## Seeing them

> "What are the Steps in #team-offsite?"

> [!TIP] MCP tool call
> Your agent calls `get_routine`.

Your agent lists the Steps in order, as the **Routine steps** tab in
Popcorn does:

- each Step's kind and name, and the ways an Item leaves it on its own;
- each Review's reason and choices, where each leads, and which are made
  only in Popcorn;
- in a Routine whose Steps are its own, the
  [Version](https://docs.popcorn.ai/versions.md) of them that is installed.

> [!TIP] Filtering by Step
> Each Step shows its Status value. `popcorn table rows`, with a
> `--filter` on that value, lists the Items at the Step; see [List the
> Items at a
> Review](https://docs.popcorn.ai/work-a-routines-items.md#list-the-items-at-a-review).

## Changing them

The Routine's [Agent](https://docs.popcorn.ai/agent.md) changes its Steps,
when someone in the Routine describes the change to it in Popcorn: "check
with me before the agreement goes out". The Agent takes a few minutes to
draft it, and installs it once a Member of the Routine agrees. The
walkthrough is
[changing a Routine's Steps](https://docs.popcorn.ai/change-how-a-routine-behaves.md#change-its-steps).

> [!NOTE] Only where the Steps are the Routine's own
> A Routine's Steps can be changed this way only when its template keeps
> its Steps with the Routine. `#team-offsite`'s come with its template, so
> they change only on a Copy of it.

## In the template

A Routine's Steps are the States of its template's
[State Machine](https://docs.popcorn.ai/state-machine.md), and a Routine
with Steps of its own has them installed as a Recipe. A template whose
Flows do a Step's work marks the State instead, as Questionnaire does. A
Step is not one of a
[Flow](https://docs.popcorn.ai/flow-grammar.md)'s `steps:`.
