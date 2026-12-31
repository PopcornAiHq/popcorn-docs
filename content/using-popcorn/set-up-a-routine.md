---
id: set-up-a-routine
title: Set up your first Routine
order: 3
group: Getting started
summary: >
  Setting up a new Routine from the Questionnaire template: pick it with
  `popcorn channel templates`, create it with `popcorn channel create
  --template`, check what's left with open_setup, connect Gmail with
  make_connection, upload the questionnaire in Popcorn, set the reply-by
  date with complete_setup_step, then ask the Routine's Agent, with
  send_message, to add a recipient and say who has replied.
lede: >
  Create a Routine from a template, then ask your agent to make its
  Connections and check it's ready to run.
concepts: [routines, connections, reference-documents, tables, triggers]
---

This guide walks you through setting up a Routine called `#team-offsite`,
created from the Questionnaire template. The Routine emails each team member
a few questions about the offsite, such as their dietary needs, travel dates
and which sessions they'd like to attend. It records their answers and
follows up with anyone who hasn't answered them all.

Each step below starts with a prompt you might give your agent, except three:
you pick the template and create the Routine with the
[Popcorn CLI](https://docs.popcorn.ai/cli.md), and you add the questionnaire
yourself, in Popcorn.

> [!IMPORTANT] You need to open the Routine in Popcorn
> Adding the questionnaire means opening `#team-offsite` in Popcorn. In a
> Workspace set up around Agent Chat, Popcorn on the web can't open a Routine.

## Pick a Routine Template

[Install the CLI and sign in](https://docs.popcorn.ai/cli.md#install) to the
Workspace your agent uses, then list the
[Routine Templates](https://docs.popcorn.ai/routines.md) you can start from:

```bash
popcorn channel templates
```

Each comes with its short name, which the next step uses, and what it does.
Questionnaire's is `questionnaire`. The only
[Connection](https://docs.popcorn.ai/connections.md) it needs is Gmail.

> [!TIP] An agent with a terminal
> An agent that can run commands on your computer can run this one, and the
> next, for you.

## Create the Routine

Create `#team-offsite` from the template, by its short name:

```bash
popcorn channel create team-offsite \
  --template questionnaire --type private_channel
```

The CLI calls a Routine a *channel*. In the command:

- **Private or open.** `private_channel` is joined only by you and the people
  you invite. Leave `--type` out and everyone in the Workspace is a Member.
- **The name.** Spaces become hyphens, and a name already used in the
  Workspace is refused.

The Routine is created at once, and its template then installs, which
usually takes a few seconds. To check that it's finished:

> "Has #team-offsite finished installing?"

> [!TIP] MCP tool call
> Your agent calls `get_routine`, waiting until its **Install** field says
> `installed`.

## See what it needs

> "What does #team-offsite need before it can run?"

> [!TIP] MCP tool call
> Your assistant calls `open_setup`.

Your assistant reads the Routine's setup checklist and tells you what's
needed. `#team-offsite` has three required steps: connecting Gmail, adding
the questionnaire [Reference](https://docs.popcorn.ai/reference-documents.md)
and setting the reply-by date. The next three sections take them in turn.

## Connect Gmail

> "Connect my Gmail to #team-offsite."

> [!TIP] MCP tool call
> Your assistant calls `make_connection`.

`#team-offsite` uses Gmail to send questions and read replies. If you
haven't signed in to Google yet, your assistant gives you a link to sign in.

If you have only one Google account, your assistant connects it straight
away and tells you which one. If you have more than one, it asks which one
to use.

> [!NOTE] A teammate's or shared inbox
> A Connection signs in as the person who makes it, so you can only connect
> your own accounts. To use a teammate's inbox, they connect it themselves.
> For a shared inbox, anyone who can sign in to it can connect it.

> [!WARNING] A missing Connection stops work
> Work that uses a missing Connection can't run. Some Connections, such as
> Gmail here, hold back the whole Routine.

## Add the questionnaire Reference

The questionnaire gives the Routine a subject line for its emails and the
questions to ask. Save yours as a plain text file, `.txt` or `.md`:

```text title="questionnaire.txt"
Subject: A few questions for the offsite

1. Do you have any dietary needs?
2. Which day are you arriving, and how are you travelling?
3. Which sessions would you like to attend?
```

Then add it in Popcorn:

1. Open `#team-offsite`. On the web it opens on its setup checklist; on
   iPhone, choose **Finish setting up**.
2. On **Add your questionnaire**, which opens once Gmail is connected, choose
   **Upload file** and pick the file.

Popcorn reads the questions out of the file, then marks the step done. A
file with no questions in it is refused, and the step stays open.

## Set the reply-by date

> "Set #team-offsite's reply-by date to 14 November."

> [!TIP] MCP tool call
> Your assistant calls `complete_setup_step`.

The Routine asks for replies by this date in every email it sends. Once the
date passes, it stops following up and marks anyone who hasn't answered as
*No response*.

Your assistant confirms the date and tells you setup is complete. The
Routine is ready.

> [!TIP] Use draft mode
> Before adding anyone, you can ask your assistant to set `#team-offsite`'s
> send mode to `draft`, to check each email before it goes out. Each first
> email then waits in your Gmail Drafts for you to review and send, and its
> Row shows *Waiting* as soon as it's drafted. No follow-ups go out until
> you switch back to `send`. When you're happy with them, set
> the send mode back to `send`. Your assistant warns you first that emails
> will start going out.

## Add a Row

> "Ask #team-offsite's Agent to add jane@example.com as Jane."

> [!TIP] MCP tool call
> Your agent calls `send_message`, @mentioning the Agent, then
> `list_messages` to read the answer.

The Routine's own [Agent](https://docs.popcorn.ai/agent.md#talking-to-it)
adds Jane as a Row in its `recipients`
[Table](https://docs.popcorn.ai/tables.md), with her `Email` and `Name`. Her
email goes out on the Routine's next Run, which the next section covers.

Each email address appears once in the Table, so adding one that's already
there updates its Row instead. To add everyone at once, give the Agent the
whole list.

> [!TIP] With the CLI
> `popcorn table row create` adds a Row too, and `popcorn table import`
> adds a file of them; see [Tables, Rows and
> Columns](https://docs.popcorn.ai/tables.md#writing).

## Check the email went out

> "Ask #team-offsite's Agent whether it has emailed Jane yet."

`#team-offsite` works on a [Schedule](https://docs.popcorn.ai/triggers.md)
that runs every fifteen minutes, so Jane's email goes out within about that
long. Each Run emails anyone new and marks them *Waiting*, which is how the
Agent can tell. It then reads replies, records the answers on each Row, and
follows up on any questions still open. Replacing the questionnaire also
starts work, reading in the new questions.

> [!TIP] Don't want to wait?
> Ask the Routine's Agent to run its Schedule now. It says what will run,
> and starts it once you agree. If a Run is already going, nothing new
> starts.

## See the replies

> "Ask #team-offsite's Agent who has replied so far, and what they said."

The Agent answers from the `recipients` Table, which holds each person's
[Status](https://docs.popcorn.ai/actions-and-status.md) and the answers
recorded so far. Someone who has answered every question is *Answered*.
Anyone still *Waiting* gets a follow-up about the questions they left open,
every three days and up to three times, until the reply-by date.

To change how often it follows up, or how many times, see
[changing how a Routine behaves](https://docs.popcorn.ai/change-how-a-routine-behaves.md).
