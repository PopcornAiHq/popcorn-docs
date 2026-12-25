---
id: reference-documents
title: References
order: 17
group: How a Routine works
summary: >
  A Reference is a document a Routine works from: a policy, a price list, a
  form to fill, an example of good work, not one of its Items. People add a
  Routine's required References in Popcorn on its setup checklist, and open
  or replace them under Automations; most Routines' Agents can do it for a
  plain-text one. Adding some starts work, which list_triggers lists.
lede: >
  A Reference is a document a Routine works from, such as a policy, a price
  list or an example of good work.
concepts: [triggers, customizing-a-routine]
---

A **Reference** is a document a
[Routine](https://docs.popcorn.ai/routines.md) works from:

- the questionnaire `#team-offsite` asks its questions from;
- the agreement it sends for signature;
- the sample email a [Step](https://docs.popcorn.ai/steps.md)'s questions
  and wording come from;
- the policy it checks claims against;
- an example of a good reply.

A Reference informs the Routine. It is not one of the
[Items](https://docs.popcorn.ai/work-a-routines-items.md) the Routine
tracks, which live in its [Tables](https://docs.popcorn.ai/tables.md).

A Routine's template says which References it expects, and the Routine works
without one it is still waiting for until someone adds it. A Reference
belongs to its Routine: adding or replacing one changes that Routine only,
and survives the template's improvements.

> [!TIP] In the template
> The References a template expects are its Manifest's `documents:` key,
> where a document that starts work names the Flow it starts. See
> [Manifest keys](https://docs.popcorn.ai/manifest-keys.md).

## Adding one can start work

Adding some documents also starts work, and a Routine's
[Triggers](https://docs.popcorn.ai/triggers.md) list those under
**Documents**. In `#team-offsite`, adding the questionnaire reads its
questions, and the email's subject, opening and closing, and starts a Run
that asks anyone waiting to be asked. It is the one Reference the Routine
requires. In a claims intake Routine, adding the sample email sets up the
first Step's questions, and adding the agreement makes it the one sent for
signature.

## Which References a Routine has

Once a Routine's setup is finished, open it in Popcorn on the web and choose
**Automations**. The References the Routine requires are there, with the
Connections it uses. Until then, they are steps on its setup checklist.

For every Reference the template expects, required or not, ask the Routine's
[Agent](https://docs.popcorn.ai/agent.md) in the Routine: "which documents
do you work from?" Most Routines' Agents can tell you what the Routine uses
each one for, whether it's required and whether it's still waiting, and,
once added, when and by whom.

> [!NOTE] Drive picks don't say who
> For a Reference picked from Google Drive, the Agent can say when it was
> picked, but not who picked it: Popcorn doesn't record that.

## Reading one

Choose a required document under **Automations** to open it. For any
Reference, you can ask the Routine's Agent about it, in the Routine: "what
does the questionnaire ask?"

## Adding or replacing one

A Reference that setup asks for is a step on the Routine's setup checklist:
choose **Upload file** on the step, as
[Set up your first Routine](https://docs.popcorn.ai/set-up-a-routine.md#add-the-questionnaire-reference)
does for the questionnaire.

Once setup is finished, replace a required one under **Automations**: choose
**Change** or **Replace**, whichever it shows, and pick the new file. This
starts the same work as adding it did.

> [!NOTE] On iPhone
> The iPhone app has the setup checklist, under **Finish setting up**, but
> its Automations don't show References. To replace one later, use Popcorn on
> the web or ask the Routine's Agent.

A Reference takes only the kinds of file its template names, such as plain
text for the questionnaire.

Most Routines' Agents can add or replace a Reference that takes plain text,
required or not. Tell it the change in the Routine, such as "add a question
to the questionnaire: any dietary needs?" It says what it would add or
replace, and does it once you agree.

Three kinds of Reference the Agent doesn't add this way:

- **A Reference that can only be picked from Google Drive.** A person picks
  it in Popcorn.
- **A Reference that takes no plain text**, such as one that must be a PDF
  or Word file. A person uploads it in Popcorn.
- **The Routine's Steps.** The Agent changes them when someone in the
  Routine describes the change, with a preview and a way back (see
  [Change how a Routine behaves](https://docs.popcorn.ai/change-how-a-routine-behaves.md)),
  not by replacing the document wholesale.

> [!NOTE] Who can add one
> A [Member](https://docs.popcorn.ai/members.md) of the Routine who isn't a
> guest, or a Workspace admin, who joins a private Routine first.

## On a Workspace that guards personal data

A Reference is free text, which no Column marking can vouch for. So on a
Workspace that guards personal data, the Routine's Agent isn't given a
Reference's file name, text or file when it looks one up. It can say when the
Reference was added and by whom. To change one there, give the Agent the
whole new text, or replace the file in Popcorn, where people still open it.
