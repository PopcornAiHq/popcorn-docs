---
id: tables
title: Tables, Rows and Columns
order: 19
group: How a Routine works
summary: >
  A Routine's Tables hold its Items — claims, orders, contacts — as Rows and
  Columns. The CLI's table commands list and filter Rows by any Column, show
  one in full, and add, change and delete them; send_message asks the
  Routine for the same. An added Row can be a new Item the Routine's work
  picks up; a Row's Status changes by an Action, not by writing it.
lede: >
  A Routine's Tables hold its Items, such as claims, orders or contacts, as
  Rows and Columns.
concepts: [actions-and-status, work-a-routines-items]
---

A Routine's **Tables** hold what it keeps. `#team-offsite` has one,
`recipients`, with a Row for each person asked; a claims intake Routine
keeps one of claims and one of contacts. Each **Row** is one
[Item](https://docs.popcorn.ai/work-a-routines-items.md), each **Column** one
kind of information
every Row has, and a **Cell** is one Row's value in one Column.

## Reading

> "Ask #team-offsite's Agent who is still waiting to answer."

> [!TIP] MCP tool call
> Your agent calls `send_message`, @mentioning the Agent, then
> `list_messages` to read the answer.

The Routine's [Agent](https://docs.popcorn.ai/agent.md#talking-to-it) reads
its Tables and answers in the Routine. Depending on the Workspace, personal
data may be hidden from it.

To read the Rows yourself, use the [Popcorn
CLI](https://docs.popcorn.ai/cli.md), which calls a Routine a *channel*:

```bash
popcorn table list --channel '#team-offsite'
popcorn table schema recipients --channel '#team-offsite'
popcorn table rows recipients --channel '#team-offsite' \
  --filter '{"Status": "waiting"}'
popcorn table row get recipients <record-id> --channel '#team-offsite'
```

| Command | What it shows |
|---|---|
| `table list` | the Routine's Tables, each with its Row count |
| `table schema` | a Table's Columns, each with its type |
| `table rows` | Rows, oldest first, each with its ID |
| `table row get` | one Row in full |

> [!IMPORTANT] A page at a time
> `table rows` shows 50 Rows unless you pass `--limit`, up to 1,000. The
> number it prints counts the Rows on that page, not the whole Table;
> `--cursor` gets the next page.

`--filter` finds Rows in two ways:

- **By conditions on Columns:** equal to a value, as above, or `$gt`, `$lt`,
  `$in` a list, `$contains` a text, `$exists` and the like. All conditions
  must hold; there is no "or".
- **By text in any Column.** `{"*": {"$contains": "jane"}}` finds the Row
  whatever Column holds it.

## Writing

> "Ask #team-offsite's Agent to add Sam Lee, sam@example.com."

> [!TIP] MCP tool call
> Your agent calls `send_message`, @mentioning the Agent, then
> `list_messages` to read the answer.

With the CLI:

```bash
popcorn table row create recipients --channel '#team-offsite' \
  --data '{"Name": "Sam Lee", "Email": "sam@example.com"}'
```

- **Adding.** `table row create` adds one Row, and `table import` adds many
  from a file. Neither has a dry run.
- **Merging.** A Row that matches an existing one on the Table's identifying
  Columns merges into it instead of adding another. `table row create` says
  which it did: *Created*, or *Merged into existing*.
- **Changing.** `table row patch` changes the Columns you name on one Row
  and leaves the rest. It doesn't check whether someone changed the Row
  since you read it.
- **Deleting.** `table row delete` deletes one Row, once you confirm.

> [!CAUTION] Deleting is permanent
> No command restores a deleted Row.

> [!IMPORTANT] An added Row can start work
> Writing a Row starts nothing by itself, except on the Table a Routine's
> [Statuses](https://docs.popcorn.ai/actions-and-status.md) run on. There
> an added Row is a new Item, and the Routine's next
> [Run](https://docs.popcorn.ai/history.md) acts on it for real, giving it
> its first Status if the Routine hasn't yet. On a Routine that sends
> email, that means the Item's first email.

> [!WARNING] Don't write a Status
> A Row's Status changes when an
> [Action](https://docs.popcorn.ai/actions-and-status.md) is taken or the
> Routine moves the Item on. The CLI doesn't stop you writing the Column,
> but the Item then shows something that didn't happen, until the Routine
> next works its Status out.

Some Columns keep their own rules. A notes Column may append what is
written rather than replace it, and a first-seen date may keep its first
value. Those rules are the Column's
[Merge Policy](https://docs.popcorn.ai/merge-policy.md), declared in the
template (see [Table Columns](https://docs.popcorn.ai/table-columns.md)).
