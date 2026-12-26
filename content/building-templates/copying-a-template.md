---
id: copying-a-template
title: Copying a template
order: 3
group: Making a change
summary: >
  Customizing a Routine beyond its Routine Settings gives it a Copy that the
  Workspace owns (`popcorn app fork`). A change published to the Copy
  reaches every Routine on it by their Daily Update, not only the one you
  changed. It is one-way: nothing undoes a Copy or
  moves a Routine back to Popcorn's version.
lede: >
  A Copy of a template is your Workspace's own. A change to it reaches every
  Routine on it, and a Copy can't be undone.
concepts: [customizing-a-routine, versions, app-bundle]
---

A Routine made from a Routine Template runs Popcorn's own version of it,
which every Workspace can install. To change what the Routine is built
from, the Workspace makes a Copy of the template (the CLI calls it a
*fork line*): a series of [Versions](https://docs.popcorn.ai/versions.md)
the Workspace owns, which it publishes to.

This guide gives `#team-offsite`, the
[Questionnaire](https://docs.popcorn.ai/questionnaire-template.md)
[Routine](https://docs.popcorn.ai/routines.md) from
[Set up your first Routine](https://docs.popcorn.ai/set-up-a-routine.md),
a Copy of its template named `offsite`, so that a later Version can add a
`Team` Column to its `recipients` Table. Your agent can read the Routine for
you, and each of those steps starts with a prompt you might give it. Making
the Copy takes the [Popcorn CLI](https://docs.popcorn.ai/cli.md), which you
can run yourself or have an agent with a terminal run.

## Check its settings first

> "Can I change how #team-offsite follows up without copying its
> template?"

> [!TIP] MCP tool call
> Your assistant calls `list_routine_settings`.

Your assistant lists the Routine's
[Routine Settings](https://docs.popcorn.ai/routine-settings.md). On
Questionnaire they include `follow_up_days`, `max_follow_ups`,
`popcorn.email_send_mode`, and the two prompts that read the questionnaire
and the replies, `prompts.read_questionnaire` and `prompts.read_answers`.
The questions themselves are the questionnaire
[Reference](https://docs.popcorn.ai/reference-documents.md). A change any
of these covers needs no Copy: a setting reaches one Routine, can be set
back, and survives the template's updates.

A new Column is not a setting, so it needs a Copy. Which changes do, and
which stay with one Routine without one, is in
[customizing a Routine](https://docs.popcorn.ai/customizing-a-routine.md).

## Try the change before copying

The Copy is the step that can't be undone, so check the edit first. Check
out the Version the Routine runs, without copying it, then edit the files
and validate them:

```bash
popcorn app checkout --channel '#team-offsite'
# ... edit ./questionnaire
popcorn app validate ./questionnaire
```

`app validate` checks here that the files agree with each other. The checks
a Publish makes run on the server, and only for a Checkout of a Copy, so
here it prints `server checks: skipped`. It also reports
`version-not-advanced` until you raise `version:` in `manifest.yaml`, which a
Publish needs. A Checkout of Popcorn's version can't be published: once the
Copy exists, check that out into another directory and bring over the files
you edited, but not `.popcorn-app.json`, which records what was checked out.

## Make the Copy

See which Copies the Workspace already has, then make a new one:

```bash
popcorn app lines
popcorn app fork --channel '#team-offsite' --name offsite
```

> [!CAUTION] It happens at once
> `popcorn app fork` with a `--name` doesn't ask first, and a Copy can't be
> undone. If the Workspace already has a Copy of the template by that name,
> the Routine joins that one instead of getting a new one.

A Copy's name is lowercase letters, digits, `-` and `_`, starting with a
letter or digit.

The Copy starts byte-identical to the Version the Routine runs, and the
Routine moves onto it, so nothing it runs changes at that moment. Copying
needs a Routine Role of `member` or above, or a Workspace admin, so a guest
of the Routine is refused, and so is a Copy of an archived Routine.
Publishing to the Copy afterwards needs a Workspace admin: see
[Versions](https://docs.popcorn.ai/versions.md), which takes the `Team`
Column from here.

To make the Copy and check out its files in one command, use
`popcorn app checkout --channel '#team-offsite' --fork=offsite --dir offsite`.
`--dir` keeps them apart from the files you tried the change in.

## See what it runs

> "What does #team-offsite run now?"

> [!TIP] MCP tool call
> Your assistant calls `get_routine`.

Its **Updates from** line now names this Workspace's Copy `offsite`
instead of Popcorn. `list_routines` says the same for every Routine
(`· Popcorn's` or `· copy "offsite"`), and `list_routines` with `template`
and `copy` lists the Routines on the Copy that you can see.

## Moving another Routine onto the Copy

Joining a Copy the Workspace already has is the same command, naming that
Copy:

```bash
popcorn app fork --channel '#board-offsite' --name offsite
popcorn app status --channel '#board-offsite'
```

It starts an Install of the Copy's newest Version on `#board-offsite`, again
without asking first, and `popcorn app status` says when that has landed.

## A Copy reaches every Routine on it

A Workspace has one Copy of a template unless it names more, and **every
Routine on a Copy is brought to the Copy's newest Version**: the one you
published from by an Install that starts at once, and each of the others by
its own Daily Update, within a day. A `Team` Column tested on `#team-offsite`
reaches `#board-offsite` too. The exceptions are in
[installing](https://docs.popcorn.ai/versions.md#installing): the Install
on the Routine you published from can be blocked, and the Daily Update
skips some Routines. `popcorn app publish` says how many other Routines will
update, but only once the Version is published.

A Routine already on a Copy can never move to another one. So a change
meant to reach some Routines and not their siblings needs a second, named
Copy, started from a different Routine that is still on Popcorn's version;
a second Copy can only be started from such a Routine. Once a Workspace has
two Copies of a template, a Routine still on Popcorn's version is refused
as ambiguous when it joins one without naming it: `popcorn app fork`
without `--name`, or `popcorn app apply`. A Routine already on a Copy is
unaffected; `popcorn app apply` there catches it up to its own Copy's Head.

## A Copy is one-way

There is no undoing a Copy. A Routine on a Copy no longer receives the
template's improvements from Popcorn, and it cannot be moved back to
Popcorn's version or across to another Copy: the only move there is, is from
Popcorn's version onto a Copy. An earlier Version of the Copy can be read
back, but a Routine cannot be put back on it; the way back to old content is
to publish it forward as a new Version.

> [!WARNING] Joining a Copy by accident
> Running `popcorn app apply` on a Routine still on Popcorn's version, in a
> Workspace that owns exactly one Copy of its template, moves it onto that
> Copy, without asking. That is how a mistyped Routine turns one in use into
> an edited Copy. `popcorn app fork` without `--name` joins the same Copy,
> but names it and asks first, unless you pass `--yes`.

So copying is a decision about the Workspace, not a step in an edit.

## See the Workspace's Copies

`popcorn app lines` lists every Copy the Workspace owns, with its Head and
when that was published. `popcorn app list --channel '#team-offsite'` shows
what one Routine runs. The CLI calls a Routine a *channel*, its template an
*app* and a Copy a *fork line*, so its commands and their output use those
names.
