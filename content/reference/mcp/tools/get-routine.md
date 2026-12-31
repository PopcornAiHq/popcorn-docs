---
id: mcp/tools/get-routine
title: get_routine
order: 309
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-31
summary: >
  Show one Routine: its details, your membership, its Routine Template and the
  version it's on, and its Connections.
concepts: [routines]
---

[read-only]

```
get_routine(routine, wait_seconds=0, options=None)
```

It also shows the latest version, where its updates come from (Popcorn, or this workspace's own copy of the template), whether the latest install landed, and each account or webhook the template needs, with whether it's connected. A Routine made by duplicating another also shows how much of it was copied, and any part that wasn't, with why.

Connections are shown only to the Routine's members and workspace admins. A Routine shared in from another workspace shows no version, Connections or Steps: its home workspace manages them.

A Routine whose template has Steps also lists them in order, with which version of them is installed. A Step's Status value is the one stored on an item at that Step, except while another state, such as a problem, shows over it. A Review's choices are Actions, the buttons on its items in Popcorn; one marked [in Popcorn] isn't done by a press alone, as when it opens a form, needs a signature or messages the Routine's agent.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `routine` [required] | `str` | The Routine's ID, or its name ("#intake" or "intake"). Names aren't unique: if more than one Routine has it, the call lists them with their IDs; pass an ID instead. |
| `wait_seconds` | `int` | Wait up to this many seconds for an install in progress to land (installed, or failed for good), then answer; the answer says whether it landed or the wait ran out. At most 20 (more is read as 20); 0, the default, doesn't wait. |
| `options` | `dict[str, Any]` | How the call runs, as an object: `wait_seconds`, each as its own argument above describes, and the same on every tool that takes it. Either spelling works; sent both ways, they must agree. |

**Example** — “Is #intake on the latest version of its template?”

```text
→ get_routine(routine="#intake")

ID: c7d2…5b
Name: #intake
Kind: Routine
Description: New claims, triaged and assigned
Archived: no
Members (incl. bots): 9
Joined: yes
Your role: admin
Unread: 4
Mentions: 1
Muted: no
Template: Claim Coordinator (claimcoordinator)
Updates from: Popcorn
Version: 0.15.1 (the latest)
Install: installed
Connections:
- Claims inbox (email): connected: claims@acme.example (google)
- Adjuster calendar (calendar): NOT CONNECTED; work that uses it can't run
- Carrier portal (webhook): connected: carrier-portal
Whether a connected account has since been revoked or its sign-in has expired isn't checked here. A Routine member connects these with make_connection, or in the Routine's settings in Popcorn.
list_connections says whose account each one uses and what stops without it.
```
