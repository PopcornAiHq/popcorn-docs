---
id: mcp/tools
title: Tools
order: 301
group: MCP
layout: lookup
generated: scripts/sync-mcp.py
updated: 2026-12-17
summary: >
  Every tool the hosted server offers, by area (Agent Chat, you and your
  Workspace, docs, working, setting up and changing a Routine, building a
  template) and A to Z, with what its badges mean and which tools preview a
  change before making it.
lede: >
  Every tool on the server, and how your assistant calls them.
concepts: [mcp]
---

Each tool's page, generated from the server's own definitions, has its call
and arguments. Many also have a worked example.

A tool's badges say how it behaves. The first four are hints the server
declares to your assistant, helping it decide what to ask before a call:

| Badge | Means |
|---|---|
| [read-only] | Safe to call any time. Takes a Routine's `#name` or ID, as `routine` |
| [writes] | May ask you first. Takes a Routine's ID only, as `routine_id` |
| [destructive] | Can remove or overwrite what's there |
| [idempotent] | Calling it again with the same arguments changes nothing more |
| [dry run] | Previews first, and acts when called again with `confirm=true` |
| [required] | Marks an argument that must be passed |

> [!NOTE] Straight to it
> Some [dry run] tools act straight away when you've asked for the change
> yourself, such as an Action on Items you named. Others, such as
> [deleting rows](https://docs.popcorn.ai/mcp/tools/delete-rows.md), always
> preview first. Each tool's page says which.

## By area

Most of what an assistant does in [Agent
Chat](https://docs.popcorn.ai/agent-chat.md) takes the Agent Chat tools and
those for you and your Workspace. It also moves a
[Loop](https://docs.popcorn.ai/loops.md) with `take_action` and reads what
Popcorn records with `list_rows`, both among the tools for working a
Routine.

<!-- generated: areas -->
| Area | Tools |
|---|---|
| Agent Chat | [`catch_up`](https://docs.popcorn.ai/mcp/tools/catch-up.md), [`create_message_upload`](https://docs.popcorn.ai/mcp/tools/create-message-upload.md), [`delete_message`](https://docs.popcorn.ai/mcp/tools/delete-message.md), [`edit_message`](https://docs.popcorn.ai/mcp/tools/edit-message.md), [`list_messages`](https://docs.popcorn.ai/mcp/tools/list-messages.md), [`react_to_message`](https://docs.popcorn.ai/mcp/tools/react-to-message.md), [`read_message`](https://docs.popcorn.ai/mcp/tools/read-message.md), [`search_messages`](https://docs.popcorn.ai/mcp/tools/search-messages.md), [`send_message`](https://docs.popcorn.ai/mcp/tools/send-message.md) |
| You and your Workspace | [`delete_memory`](https://docs.popcorn.ai/mcp/tools/delete-memory.md), [`get_memory`](https://docs.popcorn.ai/mcp/tools/get-memory.md), [`get_user`](https://docs.popcorn.ai/mcp/tools/get-user.md), [`get_workspace`](https://docs.popcorn.ai/mcp/tools/get-workspace.md), [`invite_teammate`](https://docs.popcorn.ai/mcp/tools/invite-teammate.md), [`list_memories`](https://docs.popcorn.ai/mcp/tools/list-memories.md), [`list_workspace_members`](https://docs.popcorn.ai/mcp/tools/list-workspace-members.md), [`save_memory`](https://docs.popcorn.ai/mcp/tools/save-memory.md), [`set_names_and_picture`](https://docs.popcorn.ai/mcp/tools/set-names-and-picture.md), [`set_notifications`](https://docs.popcorn.ai/mcp/tools/set-notifications.md) |
| Docs | [`read_doc`](https://docs.popcorn.ai/mcp/tools/read-doc.md), [`search_docs`](https://docs.popcorn.ai/mcp/tools/search-docs.md) |
| Working a Routine | [`create_rows`](https://docs.popcorn.ai/mcp/tools/create-rows.md), [`delete_rows`](https://docs.popcorn.ai/mcp/tools/delete-rows.md), [`get_routine`](https://docs.popcorn.ai/mcp/tools/get-routine.md), [`get_row`](https://docs.popcorn.ai/mcp/tools/get-row.md), [`get_run`](https://docs.popcorn.ai/mcp/tools/get-run.md), [`get_status`](https://docs.popcorn.ai/mcp/tools/get-status.md), [`get_table`](https://docs.popcorn.ai/mcp/tools/get-table.md), [`list_actions`](https://docs.popcorn.ai/mcp/tools/list-actions.md), [`list_history`](https://docs.popcorn.ai/mcp/tools/list-history.md), [`list_routines`](https://docs.popcorn.ai/mcp/tools/list-routines.md), [`list_rows`](https://docs.popcorn.ai/mcp/tools/list-rows.md), [`list_runs`](https://docs.popcorn.ai/mcp/tools/list-runs.md), [`list_tables`](https://docs.popcorn.ai/mcp/tools/list-tables.md), [`list_triggers`](https://docs.popcorn.ai/mcp/tools/list-triggers.md), [`read_history_entry`](https://docs.popcorn.ai/mcp/tools/read-history-entry.md), [`run_trigger`](https://docs.popcorn.ai/mcp/tools/run-trigger.md), [`stop_run`](https://docs.popcorn.ai/mcp/tools/stop-run.md), [`take_action`](https://docs.popcorn.ai/mcp/tools/take-action.md), [`update_row`](https://docs.popcorn.ai/mcp/tools/update-row.md) |
| Setting up a Routine | [`add_reference`](https://docs.popcorn.ai/mcp/tools/add-reference.md), [`complete_setup_step`](https://docs.popcorn.ai/mcp/tools/complete-setup-step.md), [`create_reference_upload`](https://docs.popcorn.ai/mcp/tools/create-reference-upload.md), [`create_routine`](https://docs.popcorn.ai/mcp/tools/create-routine.md), [`duplicate_routine`](https://docs.popcorn.ai/mcp/tools/duplicate-routine.md), [`list_connections`](https://docs.popcorn.ai/mcp/tools/list-connections.md), [`list_references`](https://docs.popcorn.ai/mcp/tools/list-references.md), [`list_routine_templates`](https://docs.popcorn.ai/mcp/tools/list-routine-templates.md), [`make_connection`](https://docs.popcorn.ai/mcp/tools/make-connection.md), [`open_setup`](https://docs.popcorn.ai/mcp/tools/open-setup.md), [`read_reference`](https://docs.popcorn.ai/mcp/tools/read-reference.md) |
| Changing how a Routine works | [`change_routine`](https://docs.popcorn.ai/mcp/tools/change-routine.md), [`get_instructions`](https://docs.popcorn.ai/mcp/tools/get-instructions.md), [`get_routine_change`](https://docs.popcorn.ai/mcp/tools/get-routine-change.md), [`get_routine_setting`](https://docs.popcorn.ai/mcp/tools/get-routine-setting.md), [`list_routine_settings`](https://docs.popcorn.ai/mcp/tools/list-routine-settings.md), [`update_routine_setting`](https://docs.popcorn.ai/mcp/tools/update-routine-setting.md) |
| Building a template | [`copy_routine_template`](https://docs.popcorn.ai/mcp/tools/copy-routine-template.md), [`create_routine_file_upload`](https://docs.popcorn.ai/mcp/tools/create-routine-file-upload.md), [`create_routine_template`](https://docs.popcorn.ai/mcp/tools/create-routine-template.md), [`create_routine_version`](https://docs.popcorn.ai/mcp/tools/create-routine-version.md), [`install_routine`](https://docs.popcorn.ai/mcp/tools/install-routine.md), [`list_routine_files`](https://docs.popcorn.ai/mcp/tools/list-routine-files.md), [`read_routine_file`](https://docs.popcorn.ai/mcp/tools/read-routine-file.md), [`run_code_block`](https://docs.popcorn.ai/mcp/tools/run-code-block.md) |
<!-- /generated -->

<!-- generated: tools -->
## A

- **[`add_reference`](https://docs.popcorn.ai/mcp/tools/add-reference.md)** — [writes] [destructive] [dry run] Add one of a Routine's References, or replace the one it has, as Replace on the Reference's card in Popcorn does.

## C

- **[`catch_up`](https://docs.popcorn.ai/mcp/tools/catch-up.md)** — [writes] Returns a catch-up brief for one Agent Chat Routine: what is new, what waits on the member, and what they wait on from others.
- **[`change_routine`](https://docs.popcorn.ai/mcp/tools/change-routine.md)** — [writes] [destructive] [dry run] Change a Routine's Steps by describing the change in words, previewed before anything is installed, or put back an earlier version of its Steps.
- **[`complete_setup_step`](https://docs.popcorn.ai/mcp/tools/complete-setup-step.md)** — [writes] [destructive] [dry run] Complete one step of a Routine's setup that asks for a value, as its card on the Today tab in Popcorn does.
- **[`copy_routine_template`](https://docs.popcorn.ai/mcp/tools/copy-routine-template.md)** — [writes] [destructive] [dry run] Give a Routine its own named copy of the Routine Template it runs.
- **[`create_message_upload`](https://docs.popcorn.ai/mcp/tools/create-message-upload.md)** — [writes] Get a URL to upload one file to attach to a message in a Routine.
- **[`create_reference_upload`](https://docs.popcorn.ai/mcp/tools/create-reference-upload.md)** — [writes] Get a URL to upload one file for one of a Routine's References.
- **[`create_routine`](https://docs.popcorn.ai/mcp/tools/create-routine.md)** — [writes] Create a Routine in this workspace, optionally from a Routine Template.
- **[`create_routine_file_upload`](https://docs.popcorn.ai/mcp/tools/create-routine-file-upload.md)** — [writes] Get a URL to upload one file you made, for the next version of a Routine's template.
- **[`create_routine_template`](https://docs.popcorn.ai/mcp/tools/create-routine-template.md)** — [writes] [dry run] Create a new Routine Template, owned by this workspace, from files you write, with its first Version.
- **[`create_routine_version`](https://docs.popcorn.ai/mcp/tools/create-routine-version.md)** — [writes] [destructive] [dry run] Save changes as the next version of the Routine's own copy of its Routine Template.
- **[`create_rows`](https://docs.popcorn.ai/mcp/tools/create-rows.md)** — [writes] [destructive] [dry run] Add rows to one of a Routine's tables.

## D

- **[`delete_memory`](https://docs.popcorn.ai/mcp/tools/delete-memory.md)** — [writes] [destructive] [idempotent] Drop one entry of your own memory in this workspace, by the name it is listed under.
- **[`delete_message`](https://docs.popcorn.ai/mcp/tools/delete-message.md)** — [writes] [destructive] [idempotent] [dry run] Delete a Routine message, for everyone.
- **[`delete_rows`](https://docs.popcorn.ai/mcp/tools/delete-rows.md)** — [writes] [destructive] [idempotent] [dry run] Delete rows from one of a Routine's tables, by ID.
- **[`duplicate_routine`](https://docs.popcorn.ai/mcp/tools/duplicate-routine.md)** — [writes] [dry run] Create a new Routine in this workspace that copies an existing one's setup.

## E

- **[`edit_message`](https://docs.popcorn.ai/mcp/tools/edit-message.md)** — [writes] [destructive] [idempotent] Replace the text of a Routine message you wrote, keeping its files.

## G

- **[`get_instructions`](https://docs.popcorn.ai/mcp/tools/get-instructions.md)** — [read-only] Show a Routine's Instructions, the guidance its agents work from, Routine-wide and for each Step.
- **[`get_memory`](https://docs.popcorn.ai/mcp/tools/get-memory.md)** — [read-only] One memory in full: its text, its category and name, when it was saved and last changed, and its metadata.
- **[`get_routine`](https://docs.popcorn.ai/mcp/tools/get-routine.md)** — [read-only] Show one Routine: its details, your membership, its Routine Template and the version it's on, and its Connections.
- **[`get_routine_change`](https://docs.popcorn.ai/mcp/tools/get-routine-change.md)** — [read-only] Show where a change to a Routine's Steps stands: still drafting, the proposal as Steps before and after, refused, failed or installed.
- **[`get_routine_setting`](https://docs.popcorn.ai/mcp/tools/get-routine-setting.md)** — [read-only] Show one of a Routine's settings in full: its whole value, the template default, what it accepts and who may change it.
- **[`get_row`](https://docs.popcorn.ai/mcp/tools/get-row.md)** — [read-only] Show one row in full: every column, its rev, when it was created and last changed, and its state if the table has a state machine.
- **[`get_run`](https://docs.popcorn.ai/mcp/tools/get-run.md)** — [read-only] One of a Routine's runs, by its reference: how it is going or how it ended, what started it, and its inputs and outputs.
- **[`get_status`](https://docs.popcorn.ai/mcp/tools/get-status.md)** — [read-only] Where a Routine stands: what its template reports, how many items are at each Status, and what is waiting for a person.
- **[`get_table`](https://docs.popcorn.ai/mcp/tools/get-table.md)** — [read-only] Show a table's columns in order, with each one's type and merge policy, the table's merge key, and its state machine if it has one.
- **[`get_user`](https://docs.popcorn.ai/mcp/tools/get-user.md)** — [read-only] Look up a person by handle: yourself, a member of this workspace, or someone from another workspace you share a Routine or direct message with.
- **[`get_workspace`](https://docs.popcorn.ai/mcp/tools/get-workspace.md)** — [read-only] Show the Popcorn workspace this connection is bound to, and your role in it.

## I

- **[`install_routine`](https://docs.popcorn.ai/mcp/tools/install-routine.md)** — [writes] [destructive] [dry run] Install the newest version of a Routine's copy of its template, move it onto a copy the workspace already has, or give a Routine that runs no template one.
- **[`invite_teammate`](https://docs.popcorn.ai/mcp/tools/invite-teammate.md)** — [writes] [destructive] [dry run] Invite someone to this workspace, with a message waiting for them.

## L

- **[`list_actions`](https://docs.popcorn.ai/mcp/tools/list-actions.md)** — [read-only] List the Actions a person can take on one of a Routine's items now: the buttons Popcorn shows on it, each with the Status it moves the item to.
- **[`list_connections`](https://docs.popcorn.ai/mcp/tools/list-connections.md)** — [read-only] List the Connections a Routine needs: the accounts and other services its template works through.
- **[`list_history`](https://docs.popcorn.ai/mcp/tools/list-history.md)** — [read-only] What happened to one item: each change with who or what made it and why, the runs that changed it and how they ended, and its email turns.
- **[`list_memories`](https://docs.popcorn.ai/mcp/tools/list-memories.md)** — [read-only] List the memories kept for a Routine, the workspace or you, most recently changed first: what people told an agent and what templates keep.
- **[`list_messages`](https://docs.popcorn.ai/mcp/tools/list-messages.md)** — [read-only] A Routine's top-level messages, newest first, or one thread's replies, for reading history.
- **[`list_references`](https://docs.popcorn.ai/mcp/tools/list-references.md)** — [read-only] List the documents a Routine works from (its References): what each is for, when it was added and by whom, and which are still waiting.
- **[`list_routine_files`](https://docs.popcorn.ai/mcp/tools/list-routine-files.md)** — [read-only] List the files of a version of a Routine's template, with each file's size and sha256.
- **[`list_routine_settings`](https://docs.popcorn.ai/mcp/tools/list-routine-settings.md)** — [read-only] List a Routine's settings, set or not: what its template lets this Routine change on its own.
- **[`list_routine_templates`](https://docs.popcorn.ai/mcp/tools/list-routine-templates.md)** — [read-only] List the Routine Templates a new Routine in this workspace can start from.
- **[`list_routines`](https://docs.popcorn.ai/mcp/tools/list-routines.md)** — [read-only] List the Routines you can see in this workspace: the ones you're in, and the ones you can view without joining.
- **[`list_rows`](https://docs.popcorn.ai/mcp/tools/list-rows.md)** — [read-only] List a table's rows, newest first unless sort says otherwise.
- **[`list_runs`](https://docs.popcorn.ai/mcp/tools/list-runs.md)** — [read-only] The Routine's runs, newest first: the work each did or is doing, how it ended, when, what started it, and its reference.
- **[`list_tables`](https://docs.popcorn.ai/mcp/tools/list-tables.md)** — [read-only] List the tables in a Routine, with each one's row count.
- **[`list_triggers`](https://docs.popcorn.ai/mcp/tools/list-triggers.md)** — [read-only] List how work arrives in a Routine: its schedules, the webhooks other systems post to, and the messages and References that start work.
- **[`list_workspace_members`](https://docs.popcorn.ai/mcp/tools/list-workspace-members.md)** — [read-only] List the members of this workspace, alphabetically by name.

## M

- **[`make_connection`](https://docs.popcorn.ai/mcp/tools/make-connection.md)** — [writes] [destructive] [dry run] Make one of a Routine's Connections: connect an account you have signed in to, or make the webhook another system posts to.

## O

- **[`open_setup`](https://docs.popcorn.ai/mcp/tools/open-setup.md)** — [writes] [idempotent] Show a Routine's setup checklist, the steps on its Today tab in Popcorn, in order, each with whether it's done and what it still needs.

## R

- **[`react_to_message`](https://docs.popcorn.ai/mcp/tools/react-to-message.md)** — [writes] [idempotent] Add an emoji reaction to a Routine message, or take yours off.
- **[`read_doc`](https://docs.popcorn.ai/mcp/tools/read-doc.md)** — [read-only] Read one page of the Popcorn docs by its id, or one section of it.
- **[`read_history_entry`](https://docs.popcorn.ai/mcp/tools/read-history-entry.md)** — [read-only] One change from an item's History, in full: every field it changed, before and after, and who or what made it and why.
- **[`read_message`](https://docs.popcorn.ai/mcp/tools/read-message.md)** — [read-only] One message in a Routine, in full: its whole text, a line per attachment or other part, its reply count and its reactions.
- **[`read_reference`](https://docs.popcorn.ai/mcp/tools/read-reference.md)** — [read-only] Read one of a Routine's References: its text, or a download link for a file that isn't text, such as a PDF.
- **[`read_routine_file`](https://docs.popcorn.ai/mcp/tools/read-routine-file.md)** — [read-only] Read one file of a version of a Routine's template, exactly as stored.
- **[`run_code_block`](https://docs.popcorn.ai/mcp/tools/run-code-block.md)** — [writes] Run one code block of a Routine's template on Popcorn's code runner, with inputs you give, and return what its run(inputs) returns, without publishing anything.
- **[`run_trigger`](https://docs.popcorn.ai/mcp/tools/run-trigger.md)** — [writes] [destructive] [dry run] Run one of a Routine's schedules now, with the inputs it runs with on schedule.

## S

- **[`save_memory`](https://docs.popcorn.ai/mcp/tools/save-memory.md)** — [writes] [destructive] [idempotent] Keep something about the person you work for, for every later session of yours to read: your own memory in this workspace, under the name category/key.
- **[`search_docs`](https://docs.popcorn.ai/mcp/tools/search-docs.md)** — [read-only] Search the Popcorn docs and get the best pages' titles, ids and summaries.
- **[`search_messages`](https://docs.popcorn.ai/mcp/tools/search-messages.md)** — [read-only] Search message text across the Routines you can see, ranked by relevance or newest first.
- **[`send_message`](https://docs.popcorn.ai/mcp/tools/send-message.md)** — [writes] Posts a message in a Routine, visible to its members.
- **[`set_names_and_picture`](https://docs.popcorn.ai/mcp/tools/set-names-and-picture.md)** — [writes] [destructive] Set the name of the person you work for, and the name and picture you post under in Popcorn.
- **[`set_notifications`](https://docs.popcorn.ai/mcp/tools/set-notifications.md)** — [writes] [destructive] [idempotent] Read or change when and how Popcorn's notifications reach the person you work for.
- **[`stop_run`](https://docs.popcorn.ai/mcp/tools/stop-run.md)** — [writes] [destructive] [idempotent] Stop one of a Routine's runs that's still going.

## T

- **[`take_action`](https://docs.popcorn.ai/mcp/tools/take-action.md)** — [writes] [destructive] [dry run] Take one Action on one or more of a Routine's items, as a person pressing its button in Popcorn would.

## U

- **[`update_routine_setting`](https://docs.popcorn.ai/mcp/tools/update-routine-setting.md)** — [writes] [destructive] [dry run] Change one of a Routine's settings, on this Routine only.
- **[`update_row`](https://docs.popcorn.ai/mcp/tools/update-row.md)** — [writes] [destructive] [idempotent] Change some columns of one row.
<!-- /generated -->
