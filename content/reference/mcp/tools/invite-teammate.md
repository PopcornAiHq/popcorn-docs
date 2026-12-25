---
id: mcp/tools/invite-teammate
title: invite_teammate
order: 325
group: MCP
parent: mcp/tools
generated: scripts/sync-mcp.py
updated: 2026-12-25
summary: >
  Invite someone to this workspace, with a message waiting for them.
concepts: []
---

[writes] [destructive] [dry run]

```
invite_teammate(email, message, confirm=False, plan_id=None, options=None)
```

Popcorn emails them an invitation to join as a member, and a line in the workspace's Agent Chat says they were invited. Neither shows the message: once they accept, it is posted in Agent Chat as the person you work for, sent by you, mentioning the new member and asking them for an answer, so it is in their first catch-up. Everyone in Agent Chat can read it then. An invitation lasts 7 days unless resent; one that is revoked or declined never posts its message, and one that expires posts it only if an admin resends it and they accept.

Without `confirm=true` it is a dry run that sends nothing: it shows who is invited and the whole message, for the person to check before `confirm=true` sends it.

Refused: for a workspace guest, for someone who is already a member or already invited, and in a workspace with no Agent Chat.

## Arguments

| Argument | Type | Notes |
|---|---|---|
| `email` [required] | `str` | The teammate's email address. |
| `message` [required] | `str` | What they will read (markdown), at most 1,000 characters. Best about something the person is working on, and asking the teammate for something: a post that opens with [question] or [request] is kept as one. Leave out their @name, which Popcorn puts first. |
| `confirm` | `bool` | true to send the invitation. It takes the dry run's `plan_id` and the same email and message. Default `False`. |
| `plan_id` | `str` | The `plan_id` the dry run gave, required with `confirm=true`. |
| `options` | `dict[str, Any]` | How the call runs, as an object: `confirm`, `plan_id`, each as its own argument above describes, and the same on every tool that takes it. Either spelling works; sent both ways, they must agree. |

**Example** — “Invite Sam (sam@acme.example) and ask them to review the claims intake draft by Friday.”

```text
→ invite_teammate(email="sam@acme.example", message="[request] Can you review the claims intake draft by Friday?")

**Dry run.** Nothing was changed.

Would invite sam@acme.example to Acme as a member. Popcorn emails them the invitation, which doesn't show the message.
#agent-chat then shows: [note] Invited sam@acme.example to Acme.
Once they accept, this is posted in #agent-chat as <first name>, sent by their agent, opening with the new member's @name and asking them for an answer:

[request] Can you review the claims intake draft by Friday?

Call again with `confirm=true` to send the invitation.
- plan_id: Qm3v8sT1xY6bN0kLw5hR2g (lasts 30 minutes). Confirm with it and the same request.

→ invite_teammate(email="sam@acme.example", message="[request] Can you review the claims intake draft by Friday?", options={"confirm": true, "plan_id": "Qm3v8sT1xY6bN0kLw5hR2g"})

Invitation emailed to sam@acme.example. #agent-chat now shows that you invited them. Your message is held, and posts in #agent-chat once they accept.
```
