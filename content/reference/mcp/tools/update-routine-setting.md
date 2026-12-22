---
id: mcp/tools/update-routine-setting
title: update_routine_setting
order: 365
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-22
summary: >
  Change one of a Routine's settings, on this Routine only.
concepts: [routine-settings]
used_with: [mcp/tools/create-routine-version, mcp/tools/list-routine-settings]
---

[writes] [destructive] [dry run]

```
update_routine_setting(routine_id, key, value=…, changes=None, confirm=False, plan_id=None, options=None)
```

**Dry run.** Without `confirm=true` this is a dry run that changes nothing: it shows the old and new value, what the setting does, and the warning the new option carries. For a long value, or one whose option carries a warning, it also gives a `plan_id`: to change it, call again with the key, `confirm=true` and that `plan_id`, and the value needn't be sent again. Setting the template default resets the setting. A switch takes one of its options; any other setting keeps the shape of the template default (a list stays a list, a number a number). Secrets and the Routine's Steps aren't changed here. A switch, such as a send mode, can be changed by any member of the Routine or a workspace admin; any other setting, prompts included, needs a workspace admin, who needn't be a member. An archived Routine's settings can't be changed.

**Long text.** For a long text (a prompt, an email template, agent guidance), pass changes instead of value: text ops applied in order to the current text, as [`create_routine_version`](https://docs.popcorn.ai/mcp/tools/create-routine-version.md)'s ops are. The anchor is the text exactly and must match once:

```text
{"op": "replace", "old_string": "Hi,", "new_string": "Hello,"}
```

Also `insert_before` and `insert_after` (anchor, text), prepend and append (text), and `replace_range` (from, to, `new_string`).

**Credentials.** A value with credentials inside it shows them as [secret]. Keep [secret] exactly where a read shows it; the stored credential stays in place. Credentials, and what surrounds them, change in the app.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `routine_id` [required] | `str` | The Routine's ID (not its name). |
| `key` [required] | `str` | The setting's key, as [`list_routine_settings`](https://docs.popcorn.ai/mcp/tools/list-routine-settings.md) shows it. |
| `value` | `str \| int \| float \| bool \| list \| dict` | The whole new value: text, a number, a list, a mapping, or null. Omit it to pass changes instead. |
| `changes` | `list[Op]` | Text ops on the current text, instead of value. |
| `confirm` | `bool` | true changes it; without it, a dry run that changes nothing. A new value whose option carries a warning (drafts to sending) is confirmed only with its dry run's `plan_id`; any other needs no dry run first. Default `False`. |
| `plan_id` | `str` | The `plan_id` the dry run gave, with `confirm=true`, in place of value and changes. Required for a warned value. A Routine's own agent in Popcorn must pass it, from a dry run in an earlier run; an assistant connected from outside Popcorn needs it only for a warned value. |
| `options` | `dict[str, Any]` | How the call runs, as an object: `confirm`, `plan_id`, each as its own argument above describes, and the same on every tool that takes it. Either spelling works; sent both ways, they must agree. |

**Example** — “Stop chasing after five follow-ups on #chase-renewals.”

```text
→ update_routine_setting(routine_id="4b0e…12", key="chase_max_followups", value=5)

Routine: #chase-renewals (4b0e…12) · template: chase 0.3.1
**Dry run.** Nothing was changed.

Change: chase_max_followups on #chase-renewals.
- 10 → 5
- Reach: this Routine only. It can be set back with update_routine_setting. Template updates won't change the new value.

Call again with `confirm=true` to change chase_max_followups.

→ update_routine_setting(routine_id="4b0e…12", key="chase_max_followups", value=5, confirm=true)

Routine: #chase-renewals (4b0e…12) · template: chase 0.3.1
Changed chase_max_followups on #chase-renewals: 10 → 5.
Runs already under way keep the value they started with.
```
