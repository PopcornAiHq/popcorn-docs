---
id: instructions
title: Instructions
order: 28
group: Customizing a Routine
summary: >
  A Routine's Instructions say in plain language what its Agent should do
  and how: how to word a follow-up, when to ask a person before emailing,
  what each Step asks.
  Your agent reads the settings among them with list_routine_settings and
  what people told the Agent with list_memories, and changes a setting with
  update_routine_setting; ask the Routine's Agent for the rest.
lede: >
  A Routine's Instructions say in plain language what it should do and how,
  from the wording of a follow-up to when to ask a person.
concepts: [routine-settings, customizing-a-routine]
---

A [Routine](https://docs.popcorn.ai/routines.md)'s **Instructions** are what
it should do and how, in plain language: how to word a follow-up, when to ask
a person before acting, which deadlines matter, when to send a reminder. The
Routine's [Agent](https://docs.popcorn.ai/agent.md) follows them, and asks
before the Steps they say need a
person. Changing them changes how the Routine behaves from then on, for that
Routine only, and the change survives the template's improvements.

## Where they live

Instructions come from more than one place:

- **The template's own guidance**, which every Routine made from it starts
  with.
- **Wording that is a
  [Routine Setting](https://docs.popcorn.ai/routine-settings.md)** — the
  text of a reminder email, a prompt the Agent writes from.
- **A [Reference](https://docs.popcorn.ai/reference-documents.md)**, in a
  Routine whose emails are written from one: `#team-offsite`'s questionnaire
  sets its email's subject, opening and closing as well as the questions.
- **What people tell the Routine's Agent** in the Routine itself — "add
  people by their full name", "always ask me before emailing anyone outside
  the company". The
  Agent keeps the preferences and decisions it is given.
- **Each [Step](https://docs.popcorn.ai/steps.md)'s own Instructions**, in a
  Routine whose Steps are its own: the questions a Step asks and what a
  complete answer to each needs, the wording of its emails, and a note on
  how to handle it. These are the Instructions people change most, by
  telling the Routine's Agent: "ask when it happened, and accept a month if
  they don't know the day".

> [!NOTE] A Step's emails keep one voice
> A Step's first email uses the opening and closing of the sample email it
> was set up from, word for word, and its later emails keep that voice.

## Reading them

> "Show me the prompts #team-offsite works from, and what people have told its
> Agent."

> [!TIP] MCP tool call
> Your agent calls `list_routine_settings`, then `get_routine_setting` for
> each prompt. For what people told the Agent it calls `list_memories`, then
> `get_memory` for a long one.

Your agent reads two parts of a Routine's Instructions itself:

- **Wording that is a Routine Setting**, notes for an Agent included: the
  whole text, and whether it was changed from the template's default.
- **What people told the Agent**, most recently changed first.

For the rest, such as what each Step asks, ask the Routine's Agent, in the
Routine: "what instructions are you working from?" `#team-offsite`'s Agent can
read every part; some Routines' Agents can't. Your agent can put the question
to it for you: see [Talking to it](https://docs.popcorn.ai/agent.md#talking-to-it).

Each part is changed in its own place:

| Part | Changed by |
|---|---|
| Guidance for each of the Routine's Agents, kept with its Steps | the Agent, when someone in the Routine describes the change |
| Prompt and email wording that is a Routine Setting | a Routine Setting |
| Notes for an Agent | a Routine Setting |
| The Routine's own guidelines for its Agent | Popcorn |
| What people told the Agent | telling the Agent, in Popcorn |
| Each Step's note, wording, questions and deadlines | the Agent, when someone in the Routine describes the change |
| The template's guide | a Routine [Member](https://docs.popcorn.ai/members.md), in Popcorn |

For `#team-offsite`, the Instructions are two prompt files, one for reading
the questionnaire and one for reading each reply, and the template's guide. Its
template reads no notes for an Agent, and its Steps come with the template
and carry no Instructions of their own.

## Changing them

No single change rewrites the Instructions; each part changes its own way:

- **Wording that is a setting** — your assistant changes it with edits to
  its text: see
  [Change how a Routine behaves](https://docs.popcorn.ai/change-how-a-routine-behaves.md).
- **A Routine's Steps, with their own Instructions** — tell the Routine's
  Agent, in Popcorn, which drafts the change and shows it to you: see
  [Change its Steps](https://docs.popcorn.ai/change-how-a-routine-behaves.md#change-its-steps).
- **Wording that comes from a Reference** — replace the document, as
  `#team-offsite`'s questionnaire: see
  [References](https://docs.popcorn.ai/reference-documents.md).
- **Everything else** — tell the Routine's Agent, in Popcorn.

> [!TIP] For template authors
> The template's guidance is its `AGENT.md` and the prompt files it seeds,
> which [App Bundles](https://docs.popcorn.ai/app-bundle.md) describes.
