---
id: members
title: Members and Roles
order: 20
group: How a Routine works
summary: >
  Who may do what in a Routine. A Workspace Role and a Routine Role are
  separate. Most changes need a Member of the Routine or a Workspace admin,
  who can set up any Routine, private ones too, without joining it, but not
  read its messages or rows. A prompt or email wording needs a Workspace
  admin. Your assistant has your Roles, so what it's refused you
  are too; list_workspace_members shows them.
lede: >
  Who is in a Workspace and in each Routine, and what their Role lets them
  do.
concepts: [routines, connections, routine-settings]
---

People belong to Popcorn at two levels, and each level gives them a
**Role**:

| Level | A Member is | Roles |
|---|---|---|
| **Workspace** | a person in the Workspace | owner, admin, member, guest |
| **Routine** | a person who has joined one [Routine](https://docs.popcorn.ai/routines.md) | owner, admin, member, guest |

The two Roles are separate. A Workspace admin isn't a Member of every
Routine, and someone invited into a Routine from another Workspace is a
guest there, whatever their Role at home.

Popcorn's own accounts have Roles of their own: the Workspace's Bot, which
the Routine's [Agent](https://docs.popcorn.ai/agent.md) posts as, is
`workspace_agent`, and lists of Members mark it as a bot.

## Joining a Routine

Who is in a Routine depends on how it was created:

- **An open Routine** adds everyone in the Workspace.
- **A private Routine** is joined only by the person who created it and the
  people they named.

The person who creates a Routine is its owner.

## Seeing who is in a Workspace

> "Who's in our Workspace?"

> [!TIP] MCP tool call
> Your assistant calls `list_workspace_members`, or `get_user` for one
> person.

Your assistant lists the Workspace's Members, each with their name,
username, email and Workspace Role, and can look one person up by name,
email or @username.

> [!NOTE] People from another Workspace
> Someone from another Workspace who is in a shared Routine isn't listed,
> and shows only their name and username. A deactivated Member isn't listed
> either; both are found by their ID only.

## What each Role can do

Most changes to a Routine need a Member of that Routine or a Workspace
admin. Some need more:

| To | You need to be |
|---|---|
| see a Routine's [Connections](https://docs.popcorn.ai/connections.md) | a Member of the Routine, or a Workspace admin |
| make a Connection, add a [Reference](https://docs.popcorn.ai/reference-documents.md), run a [Schedule](https://docs.popcorn.ai/triggers.md), finish a setup step | a Member of the Routine, or a Workspace admin |
| change a switch, such as whether emails are sent, or the notes the Routine's Agent works from | a Member of the Routine, or a Workspace admin |
| change any other [Routine Setting](https://docs.popcorn.ai/routine-settings.md), prompts and email wording included | a Workspace admin |
| replace a Webhook someone else made | an admin of the Routine, or a Workspace admin |
| post in a Routine set to announcements only | an admin of the Routine, or a Workspace admin |
| stop a [Run](https://docs.popcorn.ai/history.md) | a Member of the Routine, not a guest, or a Workspace admin |
| create a Routine | anyone in the Workspace but a guest |
| publish a [Version](https://docs.popcorn.ai/versions.md) of a template | a Workspace admin |

Here, a Member of the Routine means a Routine Role of `member` or above: a
guest of the Routine is refused unless they are a Workspace admin.

## A Workspace admin outside a Routine

A Workspace admin or owner controls any Routine in their Workspace without
joining it, a private one included. Without being a Member, they can:

- see and finish its setup steps;
- see and change its Routine Settings;
- see its [Schedules](https://docs.popcorn.ai/triggers.md), and run one now,
  with the [CLI](https://docs.popcorn.ai/cli/commands/schedule.md), giving
  the Routine's ID: there, its `#name` is found only for Members;
- see and make its Connections;
- see whether its template has finished installing.

Its messages, its Members and its
[Items](https://docs.popcorn.ai/work-a-routines-items.md) stay with its
Members: to read them, join the Routine. Join it too to add a
[Reference](https://docs.popcorn.ai/reference-documents.md) to a private
Routine, and so to finish a setup step that asks for a document. Anyone else
in the Workspace needs to be a Member to change a Routine.

> [!NOTE] Name the Routine
> A private Routine you haven't joined isn't listed when your assistant
> lists Routines, and isn't shown in full. Name it, such as
> `#team-offsite`, and ask for its setup, settings or
> Connections.

> [!NOTE] Your assistant has your Roles
> Your assistant acts as you, so it can do what your Roles allow and
> nothing more. A change it's refused is one you would be refused too.
