---
id: routines
title: Routines and Routine Templates
order: 13
group: How a Routine works
summary: >
  A Routine is one piece of ongoing work Popcorn runs for you, such as claims
  intake, made from a Routine Template. An agent finds Routines with
  list_routines, reads one with get_routine — its template, the Version it
  runs, whether the latest Install landed, its Connections — and lists the
  templates one can start from with list_routine_templates. `popcorn channel
  create --template` starts a new one.
lede: >
  A Routine is a piece of ongoing work Popcorn runs for you, such as claims
  intake, made from a Routine Template.
concepts: [customizing-a-routine, connections, set-up-a-routine]
---

A Routine is one piece of ongoing work that Popcorn runs for you: claims
intake, order follow-up, renewals chasing. It reads across email, messages and
files, catches every update and decision, and keeps its
[Items](https://docs.popcorn.ai/work-a-routines-items.md) current. People
talk to its [Agent](https://docs.popcorn.ai/agent.md) like a member of the
team, and a person's assistant works
with it through the
[Popcorn MCP server](https://docs.popcorn.ai/add-the-mcp-server.md).

Every Routine is made from a **Routine Template**, the starting point that
says what kind of work it is: a claims coordinator, an order follow-up. One
template can start many Routines, and each keeps receiving the template's
improvements unless it has been given a
[Copy](https://docs.popcorn.ai/copying-a-template.md) of its own (see
[customizing a Routine](https://docs.popcorn.ai/customizing-a-routine.md)).

> [!NOTE] Another name in the CLI and API
> The CLI and the API call a Routine a *channel*, with the same `#name` and
> IDs, and a template's files are its
> [App Bundle](https://docs.popcorn.ai/app-bundle.md).

## Finding one

> "Which Routines are made from the claims coordinator template?"

> [!TIP] MCP tool call
> Your assistant calls `list_routines`, with a `query` for a name or a
> `template` for a template.

Your assistant lists the Routines you can see in the Workspace:

- the ones you're in, including Routines shared in from another Workspace;
- ones you can view without joining, marked `[not joined]`;
- archived ones, when you ask for them.

Each row names the Routine's template and whose version of it it runs. A
Routine whose template needs an account nobody has connected is marked
`[missing a connection]`.

> [!NOTE] Names aren't unique
> Your assistant can read a Routine by its `#name` or its ID, and when more
> than one Routine has the name it lists the candidates. Changing a Routine
> takes its ID only, so a change never lands on the wrong one by name.

## Reading one

> "What state is #team-offsite in?"

> [!TIP] MCP tool call
> Your assistant calls `get_routine`.

Your assistant shows one Routine in full:

| Field | What it says |
|---|---|
| Template | the Routine Template it is made from |
| Updates from | Popcorn, or this Workspace's own Copy of the template |
| Version | the template [Version](https://docs.popcorn.ai/versions.md) it runs, and whether it is the latest |
| Install | whether the latest Version has finished installing |
| Connections | each account or Webhook the template needs, and whether it is [connected](https://docs.popcorn.ai/connections.md) |
| Steps | for a template with [Steps](https://docs.popcorn.ai/steps.md), each in order, and which version of them is installed |

Only the Routine's [Members](https://docs.popcorn.ai/members.md) and Workspace
admins see its Connections. A
Routine shared in from another Workspace shows no Version, Connections or
Steps, because its home Workspace manages them.

> [!TIP] Waiting for an Install
> Your agent can wait up to 20 seconds for an Install in progress to land
> before it answers, so you can ask it whether a new Routine is ready.

## Starting one

> "Which templates can I start a Routine from?"

> [!TIP] MCP tool call
> Your agent calls `list_routine_templates`.

Your agent lists the templates this Workspace can start a Routine from, each
with what it does and the Connections it needs. The
[Popcorn CLI](https://docs.popcorn.ai/cli.md) then creates the Routine, with
the template's short name:

```bash
popcorn channel create team-offsite \
  --template questionnaire --type private_channel
```

The Routine is created at once, private here or open to the whole Workspace,
and its template starts installing. Anyone in the Workspace but a guest can
create one. The walkthrough is
[setting up your first Routine](https://docs.popcorn.ai/set-up-a-routine.md).
