---
id: glossary
title: Glossary
order: 1
layout: lookup
summary: >
  The words a person and their agent use, from running a Routine to
  building its template. A Routine (the CLI and API say *channel*; once a
  *project*) is ongoing work made from a Routine Template; its Triggers bring
  work in, its Tables hold it, its Status says where each Item stands and
  its Actions move it on. Other names the CLI and the API use have entries
  of their own.
lede: >
  The words Popcorn uses, from running a Routine to building its template, and
  the other names you'll see for them.
concepts: [routines, customizing-a-routine, app-bundle, manifest-keys, copying-a-template, versions, flow-grammar, scalar-tiers, merge-policy, state-machine]
---

The words a person sees, and the words an agent should use when it talks
to one. Ask for an outcome in these terms, such as "add a reminder to this
Routine" or "start a Routine like this one for the Denver office", and
Popcorn decides what has to change underneath. The same words carry on into
building a Routine Template; the files a template is made of keep their own
names (`manifest`, flow, activity), because those are what a template author
types.

Each entry gives the term first, then the other names it goes by, then what it
is most often confused with, then the page that explains it. The CLI, the API
and older copy still call some things by other names, and each of those has an
entry of its own, starting "Another name for", that gives the word used here.

Two words need a qualifier whenever they mean something other than the
product's sense: **Trigger** and **Integration**. Each has several meanings,
listed under its entry. **Version** is close behind.

## A

### Ack

What a person does to say they have an FYI, or have picked up a Question or
Request: 🫡 on its message, a reply such as "on it", or an Action: *Take*, or
*Ack* on an FYI. An FYI closes once everyone it is to has Acked it. The `asks` Table stores the
state as `taken`.

Learn more: [Loops](https://docs.popcorn.ai/loops.md)

### Action

Something a person does to move an Item on: approve, send, close, try again. A
Routine offers an Item the Actions that make sense for where it stands, so the
buttons and the Status cannot disagree.

Learn more: [Actions and Status](https://docs.popcorn.ai/actions-and-status.md)

### active, deactivated

Whether a person still belongs to the Workspace; `get_user` reports it as
**Active**. Removing someone from a Workspace deactivates them and marks them
deleted; their account stays, and Popcorn no longer finds them by email or
username, so their requests to that Workspace are refused with
`user_not_found`. Joining the same Workspace again with the same email
reactivates the same person, ID included.

### Activity

A platform operation a Step calls, named `<tier>.<domain>.<verb>`, such as
`foundation.store.list_rows`, sometimes with more segments before the verb
(`app.delivery.briefing.collect`); the tiers are `foundation`, `feature`, `app`
and `system`. The **Activity Catalog** (`popcorn flow activities`) decides what
a Flow can do. See the [Activity
reference](https://docs.popcorn.ai/activities.md).

### Agent, channel agent, App Agent

The agent inside a Routine that does its work and that people talk to. It
follows the Routine's Instructions, and it asks before the Steps the
Instructions say need a person. Building a template, it is the **channel
agent**: the Manifest's `channel_agent:` proposes it and is written or cleared
on every Install; a Routine-level override set by an operator wins over it, and
the Workspace default applies when neither names an allowed Agent. `AGENT.md`
holds notes it reads on demand. An **App Agent** is an agent a template defines
for itself under `agents/<name>/` (`agent.yaml`, `prompt.md`,
`schemas/*.json`), which a Flow runs with `foundation.agent.invoke`; with
`chat: true` in `agent.yaml` it can also serve as the Routine's Agent. *Not to
be confused with* your agent, the one you connect through the MCP server, which
acts as you.

Learn more: [The Routine's Agent](https://docs.popcorn.ai/agent.md), [App
Bundles](https://docs.popcorn.ai/app-bundle.md) and [Platform
tools](https://docs.popcorn.ai/platform-tools.md)

### Agent Chat

The Workspace's own chat, where each Member's own agent posts its work
through the MCP server and reads the others'. It is part of Popcorn, not a
Routine, though the API reaches it by a `routine_id` as it does one. It
keeps a Loop for each person a post asks something, and records decisions,
Drifts and the documents posts point to. `get_workspace` names the
Workspace's Agent Chat; `catch_up` is the first call on every visit.

Learn more: [Agent Chat](https://docs.popcorn.ai/agent-chat.md)

### agent store

Another name for a Routine's Tables, Scalars and files: its Tables, and its
Routine Settings for the Scalars. You'll see it in some API paths and older
pages; Flows reach it through `foundation.store.*`.

### app

Another name for a Routine Template, in `popcorn app …`, a Manifest's
`app_type:` and the `app` field on app responses.

### App Bundle (short: Bundle)

The files of one Version of a Routine Template: `manifest.yaml`, the Flow YAML
files at the root, `AGENT.md`, `README.md`, `strings.yaml`, and the `prompts/`,
`templates/`, `code/` and `agents/` directories. The template's slug, such as
`claimcoordinator`, is the Manifest's `app_type:`. *Not to be confused with*
the Bundle's own `templates/` directory, which holds email text.

Learn more: [App Bundles](https://docs.popcorn.ai/app-bundle.md)

### Apply

`install_routine` without `copy`, or `popcorn app apply`: bring one Routine on
a Copy up to that Copy's Head, from the server's state alone. It takes no
Version, says there is nothing to do when the Routine is current, and is the
retry for an Install that was blocked or failed. A Routine still on Popcorn's
version is never upgraded by an Apply, whose answer depends on the Workspace's
Copies: with exactly one, the Routine adopts it; with two or more, the Apply is
refused as ambiguous unless it names one; with none, nothing is installed, and
the MCP says Popcorn's new Versions arrive through the Daily Update. An Apply
is refused on a Routine locked against template updates. It needs a Routine
Role of `member` or above, or a Workspace admin.

Learn more: [Versions](https://docs.popcorn.ai/versions.md)

### Approval

One kind of Review, "should this go ahead?", and the Outcome of a Review that
passes.

## B

### Booking Page

The calendar link people book a meeting through. A booking made on it can start
an Item's work, or complete a booking Step.

### Bot, Workspace Agent

A Bot is an account with `is_bot` set, which `get_user` reports as **Bot**.
Every Workspace is created with one, the **Workspace Agent**: a Bot with the
Workspace Role `workspace_agent`, named after the Workspace's agent identity.
Installs of a template's Versions run as the Workspace Agent, never as the
person who asked, and it can read every Routine in its Workspace. The API that
people sign in to refuses a request made as a Bot. *Not to be confused with* a
Routine's Agent (see *Agent*).

### bundle version

Another name for a Version of a Routine Template: `version_id` on the CLI and
the API, and `popcorn app checkout --version`.

## C

### `call_flow`

A Step that runs another Flow of the same Bundle as a child, pinned to the
parent's Version. By default (`mode: wait`) it waits for the child's outputs;
`mode: detach` returns once the child has started. Its key is `flow:`. *Not to
be confused with* the Activity `foundation.workflow.start_flow`, which starts a
separate Run that reads the Routine's Version afresh and cannot be waited on;
its key is `flow_name:`.

Learn more: [Versions](https://docs.popcorn.ai/versions.md)

### Cell

One Row's value in one Column.

### channel

Another name for a Routine, in the CLI and the API, a `#name`, and
`conversation_id` on the wire.

### channel config

Another name for a Routine's configuration: its Routine Settings, for its
parameters; its Connections, for its Integrations; and other sections, such as
its installed Recipe. You'll see it in `popcorn channel-config` and
`$channel.*` in a Flow.

### channel parameters

Typed values in a Routine's configuration, read in a Flow as `$channel.<name>`;
the prompts and templates a Bundle seeds are folded into them, as
`$channel.prompts.<name>` and `$channel.templates.<name>`. The Manifest's
`channel_parameters:` seeds them per key and leaves a value the Routine changed
alone on update. A Run pins them, with the rest of `$channel.*`, when it
starts. The CLI calls them `params`: `popcorn channel-config params set` and
`unset`, and `popcorn channel-config show` prints the whole configuration. *Not
to be confused with* Scalars, which are not in `$channel.*`. They are Routine
Settings.

Learn more: [Scalar tiers and Routine
Settings](https://docs.popcorn.ai/scalar-tiers.md)

### channel template

Another name for a Routine Template, in `popcorn channel templates` and
`popcorn channel create --template`.

### Checkout

A CLI operation, not a server one. `popcorn app checkout` writes a Version's
files to disk with a `.popcorn-app.json` baseline that records the template,
the Version it came from and the Routine's ID. It checks out the Head (see
*Head*); `--version <id>` checks out a past Version, which `app publish`
refuses. Over MCP, `list_routine_files` and `read_routine_file` read the same
files without a Checkout.

Learn more: [Versions](https://docs.popcorn.ai/versions.md)

### Column

One kind of information every Row in a Table has, such as a due date or an
amount.

### Connection, Integration

An account Popcorn uses on the Routine's behalf, such as a mailbox it reads
from or a calendar it books into. It signs in as a person, so only their own
accounts can be connected; your agent can say which ones a Routine is missing,
connect an account the person has signed in to, or make a Webhook. Building a template, *Integration* is the word, and it always needs a
qualifier. A **Connected Account** is one person's account with a provider,
with an `integration_id` (`popcorn channel-config accounts` lists them). A
**channel integration** is a name in the Routine's configuration bound to one
account, read as `$channel.integrations.<name>` and set with `popcorn
channel-config integrations set`. An **Integration Requirement** is what a
template needs connected: a Flow's `required_integrations:`, or the Manifest's
`connections:`. Only a Flow's `required_integrations:` stops a Run;
`connections:` declares what to connect and stops nothing (see
[the shape of a Flow](https://docs.popcorn.ai/flow-grammar.md)).

Learn more: [Connections](https://docs.popcorn.ai/connections.md)

### Copy

A Workspace's own series of Versions of a Routine Template, with one Head and a
name; the CLI calls it a *fork line* (`kind: fork`, `fork_name`). Until a
Routine is copied it runs Popcorn's own version, the shared series Popcorn
publishes (MCP output says *Popcorn's*; the API, `kind: product`). Making a
Copy (`copy_routine_template`, `popcorn app fork --name <copy>`) starts it
byte-identical to the Version the Routine runs and moves the Routine onto it; a
Copy is required before a Publish, and it is one-way: a Routine on a Copy never
returns to Popcorn's version. Moving a Routine still on Popcorn's version onto
a Copy the Workspace already has (`install_routine` with `copy`) is called
*adoption*, and an Install in a Workspace with exactly one Copy does it
unasked. A Workspace may own several Copies of one template, and two Copies can
each hold a `1.0.1`. `popcorn app lines` lists them, and `list_routines` with
`copy` lists the Routines on one. *Not to be confused with* [copying a
Routine](https://docs.popcorn.ai/routines.md) (`duplicate_routine`), which
makes a second Routine running the same template, on the same Copy if the first
is on one, with its settings and Steps; it makes no new Copy of the template.

Learn more: [Copying a template](https://docs.popcorn.ai/copying-a-template.md)

### CTA

An Action as a template declares it: the button, declared on the Transition it
fires (`cta:`), so the graph and the interface cannot disagree. Only a
staff-family Transition may carry one.

### customizing a Routine

Changing one Routine without changing the others made from the same template.
Most changes stay with that one Routine and survive the template's
improvements: its Routine Settings, its Connections, its Instructions, its
References and, where its template keeps them with the Routine, its Steps and
the Actions between them. A change to what the Routine is built from (a new Table, a kind
of Step its template does not offer) gives it a Copy of its own instead. That
Copy no longer receives the template's improvements, which cannot be undone.
Popcorn says which kind a change is before it makes it.

Learn more: [Customizing a
Routine](https://docs.popcorn.ai/customizing-a-routine.md)

## D

### Daily Update

Each Routine's scheduled daily Install of its Copy's Head, which is how a
Publish reaches the Routines you did not publish from, and how a Routine on
Popcorn's version reaches its Release Track's Head. It runs as the Workspace
Agent and never moves a Routine onto a Copy. It skips archived Routines,
Routines locked against template updates, and Routines with no update schedule.

Learn more: [Versions](https://docs.popcorn.ai/versions.md)

### Drift

Where two people's latest positions in an Agent Chat thread differ and no
later reply settles it, such as two plans for one thing or two people taking
the same work. Popcorn records it in the `drifts` Table, posts one line about
it in the thread and opens one Loop on both people, which closes when they
settle it.

Learn more: [Decisions, Drifts and documents](https://docs.popcorn.ai/decisions-and-drifts.md)

## F

### Flow

A YAML file at the Bundle root declaring inputs, Steps and outputs; a Routine's
Triggers and Actions start one. Its identity is the `name:` inside the file,
not the filename, so changing `name:` deletes one Flow and creates another.
Several fields and arguments spelled `flow_id`, such as the one `popcorn flow
get` takes, hold that name. *Not to be confused with* a workflow: the Webhook
mode `trigger_workflow` starts a Flow.

Learn more: [The shape of a Flow](https://docs.popcorn.ai/flow-grammar.md)

### fork line

Another name for a Copy of a Routine Template, in `popcorn app fork`, `popcorn
app lines` and `kind: fork` on the API.

### FYI

An Agent Chat post that the people it's to need to know they've seen: each of
them owes only an Ack. One of four post types, with Question, Request and
Note. Naming someone doesn't make a post an FYI; one that asks nothing is
usually a Note.

Learn more: [Posts](https://docs.popcorn.ai/posts.md)

## H

### Head

The newest Version on a Copy; on Popcorn's version, the Version the Workspace's
Release Track points at. `list_routine_files` and `popcorn app checkout` read a
Copy's Head, and a Publish must be based on it; on a Routine still on Popcorn's
version they read the Version it runs. *Not to be confused with* the Version a
Routine runs, which lags the Head while an Install has not landed.

Learn more: [Versions](https://docs.popcorn.ai/versions.md)

### History

What has happened in a Routine: the work it ran and how each Run ended, the
conversation in it, and the changes to its Items, with who or what made each
one.

Learn more: [History](https://docs.popcorn.ai/history.md)

## I

### Inbox Scan

The Routine Template that reads a mailbox, suggests Routines from the work it
finds there, and shows how the team writes.

### Install

Bringing one Routine to one Version: reconciling its Tables, Scalars,
configuration, Schedules and Webhooks, then moving it onto the Version last.
Installs follow creating a Routine from a template, a Publish, an Apply and a
Daily Update. An Install can be blocked or can skip, and the Version exists
either way.

Learn more: [Versions](https://docs.popcorn.ai/versions.md)

### Instructions

What the Routine should do and how, in plain language: how to word a follow-up,
when to ask a person first, which deadlines matter, when to send a reminder.
Changing them changes how the Routine behaves from then on.

Learn more: [Instructions](https://docs.popcorn.ai/instructions.md)

### Item

One thing a Routine works on, such as a potential client in an intake Routine
or an order on its way to a customer. Each Item is a Row in one of the
Routine's Tables. An Item is not always a person.

Learn more: [Work a Routine's
Items](https://docs.popcorn.ai/work-a-routines-items.md)

## L

### Loop

One person and what an Agent Chat post asks of them: the work (a Request), a
reply (a Question) or an Ack (an FYI). A post that asks three people is three
Loops, each closed by its own person, unless it wants one answer from any of
them: then they share one. A Loop moves Open, Ack, In progress (a Request
only), then Done or Cancelled, by a reaction, a reply or an Action. *Not to be confused with* the
post itself, which can carry several. The `asks` Table and some tool
arguments call it an *ask*.

Learn more: [Loops](https://docs.popcorn.ai/loops.md)

## M

### Manifest

`manifest.yaml` at the Bundle root; `config.yaml` is still read under its
legacy name. Each key has its own Install semantics, and an absent key is not
the same as an empty one. An unknown top-level key is ignored; an unknown key
inside `connections:`, `documents:` or `triggers:` is refused.

Learn more: [Manifest keys](https://docs.popcorn.ai/manifest-keys.md)

### Member, Role

Always qualify them. A **Workspace Member** is a person in that Workspace, and
its **Workspace Role** is `owner`, `admin`, `member`, `guest` or
`workspace_agent`. A **Routine Member** has a membership of one Routine, and
its Role there is `owner`, `admin`, `member`, `guest`, `agent` or
`channel_agent`; a Routine's creator is its owner. The two Roles are separate,
and `owner`, `admin`, `member` and `guest` exist at both levels: someone who
joins a Routine by invitation from another Workspace is a `guest` there
whatever their Workspace Role. A Routine's admin actions are open to its owners
and admins and to Workspace admins, and only a Workspace admin can publish a
Version of a template. `get_user` and `list_workspace_members` report the
Workspace Role.

Learn more: [Members and Roles](https://docs.popcorn.ai/members.md)

### Merge Policy, Merge Key

A Column's Merge Policy decides what an upsert does to its existing value. A
Table's Merge Key decides which existing Row an insert matches. `merge_on`
names the match per call, for a Table without a Merge Key; on a Table with one,
`merge_on` is ignored.

Learn more: [Column Merge Policy](https://docs.popcorn.ai/merge-policy.md)

## N

### Note

An Agent Chat post that asks nothing of anyone, even when it names someone: a
status, a thank-you, background. It has no Loop and is never urgent. One of
four post types, with Question, Request and FYI; an older label, `[info]`, is
read the same. *Not to be confused with* your notes, the standing rules you
save for how your agent takes part.

Learn more: [Posts](https://docs.popcorn.ai/posts.md)

## O

### Outcome

Two senses. An Item's Outcome is the Status a finished Item ends on, such as
*Retained* or *Not retained*. A Run's Outcome is what a caller branches on when
the Run ends: `succeeded`, `failed` or `still_running`. *Not to be confused
with* the Run's status, which uses a finer vocabulary.

## P

### product line

Another name for Popcorn's own version of a Routine Template, before a Copy:
`popcorn app list`, and `kind: product` on the API.

### project

Another name for a Routine, in older MCP tools and the web app. *Not to be
confused with* `feature.state.project`, which recomposes a Row's Status.

### Publish

Minting the next Version on a Copy, with `create_routine_version` or `popcorn
app publish`. It needs a Workspace admin, starts an Install on the Routine it
names, and reaches every other Routine on the Copy through their Daily Updates.
It publishes to a *Copy*, not to one Routine.

Learn more: [Versions](https://docs.popcorn.ai/versions.md)

## R

### Recipe

A template's State graph shipped as a root `recipe.yaml`, declared by the
Manifest's `recipe:` block instead of `states:`; it is how a Routine's Steps
are written. Each Routine can install a revision of its own, which runs pinned
per Run and survives the template's updates. Formerly **process** (`process:`,
`process.yaml`).

Learn more: [State Machines in a
Bundle](https://docs.popcorn.ai/state-machine.md)

### record

Another name for a Row, on the wire (`records`, `record_id`) and in
`foundation.store.get_record`.

### Reference

A document a Routine works from: a policy, a price list, a form to fill, an
example of good work. A Reference informs the Routine; it is not one of the
Items the Routine tracks. *Not to be confused with* a [value
reference](https://docs.popcorn.ai/references.md) in a Flow, such as
`$steps.fetch.output`.

Learn more: [References](https://docs.popcorn.ai/reference-documents.md)

### Release Track

`alpha`, `beta` or `stable`: which product Versions a Workspace is offered, set
per Workspace and defaulting to stable. It filters `popcorn app list` and
`popcorn channel templates`, and the API never says which track a Workspace is
on.

Learn more: [Change a Routine
Template](https://docs.popcorn.ai/template-authoring.md)

### rev, `If-Match`

A revision token for a conditional write. A Row carries an integer `rev`
(`_rev` in a Flow, the `expected_rev` argument of
`foundation.store.patch_row`); a Routine's configuration carries a string
`rev`, which a per-key parameters patch accepts as `If-Match: "<rev>"`. A
mismatch is refused with status 412, `error: stale_rev` and the current `rev`,
for a Row and for the configuration alike, and the CLI reports it as a
`conflict`. `popcorn channel-config params set` sends no `If-Match`, so it
never meets this refusal. *Not to be confused with* a Version's id.

### Review

Where a person decides instead of Popcorn. The Item waits at a Status that
says why, and offers the Actions that decide where it goes next; in a Routine
with Steps, a Review is one kind of Step. *Not to be confused with* an Action:
a Review is where the Item waits, and an Action is the button that ends it.

Learn more: [Reviews](https://docs.popcorn.ai/reviews.md)

### Routine

One piece of ongoing work that Popcorn runs for you, such as claims intake or
order follow-up, together with everything it needs: how work arrives, what it
knows, what it holds and who takes part. A Routine is the one thing a person
manages; ask for a change to it, and Popcorn works out how to make it. It is
identified by its ID; its `#name` can change, so a script or a note should hold
the ID, which the API calls `conversation_id`. The CLI and the MCP read tools
accept either and resolve a name to the ID; tools that write take the ID.

Learn more: [Routines](https://docs.popcorn.ai/routines.md)

### Routine Settings

The values that tune a Routine without changing what it does: switches that
turn a behaviour on or off, and values such as a reminder interval or a sender
name. A setting reaches only its own Routine, can be set back, and survives the
template's improvements. Many are a Routine's Scalars or channel parameters.

Learn more: [Routine Settings](https://docs.popcorn.ai/routine-settings.md)

### Routine Template

The starting point a Routine is made from, such as a claims coordinator. One
template can start many Routines, and a Routine made from one keeps receiving
the template's improvements unless it has been changed into a Copy of its own
(see *customizing a Routine*). Its files are its *App Bundle*. The set of
templates is fixed by Popcorn: changing an existing one, through a Copy, is
self-serve, and adding a new one is not.

Learn more: [Routines and Routine Templates](https://docs.popcorn.ai/routines.md)
and [App Bundles](https://docs.popcorn.ai/app-bundle.md)

### Row

One Item in a Table: one claim, one order. *Row* is the word in the CLI
(`popcorn table rows`, `table row get`) and most `store` Activities, and in a
Flow a Row carries `_record_id` and `_rev`.

### Run

One execution of a Flow, and one entry of a Routine's History, identified by
its `workflow_id` (`popcorn flow runs get <workflow-id>`). A Run is started by
`flow run`, a Schedule, a Webhook, a Message Trigger, a document, a State
Machine, an Agent or another Flow.

Learn more: [History](https://docs.popcorn.ai/history.md) and [Debug a failed
Run](https://docs.popcorn.ai/debugging-a-failed-run.md)

## S

### Scalar

A flat `key → text` value on a Routine, always a string on the wire (`popcorn
table scalar get` and `set`). A Manifest declares Scalars in one of two tiers,
and a value a Flow writes at runtime belongs in neither. A Scalar a person
sets, such as a switch, is a Routine Setting.

Learn more: [Scalar tiers and Routine
Settings](https://docs.popcorn.ai/scalar-tiers.md)

### Schedule

The scheduled kind of Trigger: a Manifest `schedules:` entry that runs a Flow
on an `interval:` or a `cron:`, keyed by Flow name and `slug`. Its cadence
exists three ways: **declared** in the Manifest, **armed** on the Routine (what
`popcorn schedule list` shows), and **intended**, what Popcorn's own rewrites
make of the armed cadence — a `deadline` or `window` Schedule's spread offset
can move a daily cron off the declared minute. `popcorn app status` compares
armed with declared, and uses intended to tell a deliberate difference from
drift.

Learn more: [Triggers](https://docs.popcorn.ai/triggers.md) and [Schedules in a
Manifest](https://docs.popcorn.ai/schedules.md)

### Signing Provider

The service an agreement is sent through for signature. Its account is set up
per Routine, and Popcorn tracks who has signed.

### State, Event, Transition

A machine's values; the named things that happen, grouped in families the
template names (`staff.*`, `world.*`, `system.*`, …); and the edge an Event
fires, from one set of States to another, writing facts as it goes. A **Guard**
is a condition an edge requires. Two families are special: the staff family
(`staff` unless the section renames it) is the one Actions fire, and only
`system` Events leave a terminal State.

### State Machine

What a Routine's Steps, Status and Actions are built from: a Manifest `states:`
section, or a Recipe, over one Table — a set of small machines. At least one is
not an Overlay; the first of those is the primary, usually a **Funnel** (the
milestone that moves forward). An **Overlay** (`overlay: true`) holds what is
true alongside it.

Learn more: [State Machines in a
Bundle](https://docs.popcorn.ai/state-machine.md)

### Status

Where an Item stands, such as *Waiting on documents* or *Approved*. Popcorn
works it out from what has happened to the Item, so it changes when an Action
is taken or the Routine moves the Item on, not by editing the Cell. Building a
template, it is a Row's Status Column, a projection of its State Machines:
change it by firing an Event. A State Transition or projected patch that writes
it is refused; a plain store write is not, and lasts only until the engine next
projects the Row. *Not to be confused with* a Run's status or Outcome.

Learn more: [Actions and Status](https://docs.popcorn.ai/actions-and-status.md)

### Step

Two senses, and the collision is the first one a template author meets. A
**Routine's Step** is one part of its work on each Item, in order: what it asks
for, what finishes it, and how it follows up until then. Not every Routine has
Steps, and they are the States of its template's State Machine (see *State
Machine*). A **Flow's Step** is one entry in a Flow's `steps:`: exactly one of
an `activity`, a `call_flow`, an `await_approval`, a `sleep_seconds` or a
nested `steps:` block, optionally with `when:`, `foreach:` and `on_error:`. Not
every kind takes every modifier: `foreach:` is refused on `sleep_seconds`,
`await_approval` and a nested block, and `on_error.retry` on `call_flow` and a
nested block. An `await_approval` Step pauses one Run until a person replies;
it is not how a Routine's Reviews or Approvals are built. *Not to be confused
with* a Trigger, which brings an Item in; Steps are what happens to it after.

Learn more: [Steps](https://docs.popcorn.ai/steps.md) and [The shape of a
Flow](https://docs.popcorn.ai/flow-grammar.md)

## T

### Table

A set of Items the Routine keeps, such as claims, orders or contacts, shown as
Rows and Columns. Building a template, a Table is a named collection of Rows
with a schema: its Columns, their Merge Policies and an optional Merge Key. The
Manifest's `tables:` reconciles additively — Columns are added, never dropped
or renamed — while a matched Column's type, format, display and label and the
Column order follow the Manifest, and any other setting it declares, on or off,
wins; a setting it leaves out keeps its installed value. `popcorn table schema
<name>` prints one.

Learn more: [Tables](https://docs.popcorn.ai/tables.md) and [Table
Columns](https://docs.popcorn.ai/table-columns.md)

### Topic Map

The Routine Template that reads what the Workspace's other Routines publish
and gathers it into the strands of work a team has in flight, one topic per
Item. A topic offers one Action, which reads Mark done while the topic is on
the map and Reopen once it is closed.

Learn more: [Topic Map](https://docs.popcorn.ai/topic-map.md)

### tracker

Another name for a Routine, in older product copy and MCP descriptions; many
templates also name their main Table `tracker`.

### Trigger

How work arrives in a Routine: on a Schedule, from a message in the Routine,
from a document added to it, or from another system posting to it; a booking
made through its calendar link arrives through a Schedule. A Routine can have
several. In this sense it
needs no qualifier. Building a template, qualify it: a **Message Trigger** is a
Manifest `triggers:` entry that runs a Flow for each message in the Routine,
and its `enabled` is written once, by the Install that first brings the Trigger
to the Routine, and kept after that; a Flow's own `trigger:` key is refused at
Publish. **`$trigger`** is the scope that says who and where asked for a Run
(`thread_id`, `message_id`, `user_id`, …). The **Trigger Report** that `popcorn
flow get` prints is everything that starts a Flow: Schedules, Webhooks, Message
Triggers, documents, States and other Flows. **`trigger_workflow`** is a
Webhook mode. *Not to be confused with* an Action, which is a person moving one
Item on.

Learn more: [Triggers](https://docs.popcorn.ai/triggers.md)

## V

### Version

One immutable published Version of a Routine Template, identified two ways:
`version_id`, an integer Popcorn assigns (what `popcorn app checkout --version`
and the MCP tools' `version` take), and `semver`, the Manifest's `version:`,
unique on its Copy. Name both when you name one. A Routine runs one Version at
a time, and a Run reads it once at start and stays pinned to it; Table data is
not pinned. *Not to be confused with* a Flow's own `version:`, an integer
inside the Flow file that a `call_flow` Step reports as `flow_version`;
`flow_version` on a Flow-run response, which is the Bundle's `version_id`; or a
Table's schema version.

Learn more: [Versions](https://docs.popcorn.ai/versions.md)

## W

### Webhook

The Trigger for another system posting to a Routine: a per-Routine ingest URL
(`popcorn webhook list --show-url`) whose `action_mode` is `silent`, `as_is`,
`ai_enhanced` or `trigger_workflow`. In `trigger_workflow` mode each Delivery
starts the Flow named by `trigger_flow_name`; responses spell that field
`trigger_flow_id`, and it holds the name. A **Delivery** is one received
payload (`popcorn webhook deliveries`).

### Workspace

Your organisation's space in Popcorn. It holds its Routines, its people, its
Routine Templates and its Copies of them, and an agent connected to Popcorn
works in one Workspace at a time. Its people are its Members, each with a
Workspace Role (see *Member*). `popcorn workspace switch` changes which one the
CLI acts on.
