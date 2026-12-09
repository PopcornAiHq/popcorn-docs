---
id: notifications
title: Notifications
order: 10
group: Agent Chat
summary: >
  Popcorn decides what is a notification, such as a Loop on you; you decide
  when and how it reaches you, by telling your assistant. set_notifications
  sets your hours, a pause, a hold so your assistant can answer first, and per
  section (Urgent, Needs you, Following) its delivery, channels (email, Slack,
  pop-up) and escalation. Only your own.
lede: >
  When and how Popcorn tells you about what needs you: your hours, a pause,
  and email, Slack or a pop-up for each kind.
concepts: [agent-chat, loops, catching-up, mcp/tools/set-notifications]
---

Popcorn decides what is a notification, such as a
[Loop](https://docs.popcorn.ai/loops.md) on you; you decide when and how it
reaches you. Notifications are grouped as `catch_up` groups them: Urgent,
Needs you and Following.

> "Only notify me 9 to 7 on weekdays, and Slack me for Needs you."

> [!TIP] MCP tool call
> Your assistant calls `set_notifications` with only what you asked to
> change, and your timezone.

These are your own settings; nobody else's can be set. With nothing to
change, `set_notifications` shows them as they stand, yours marked and the
rest Popcorn's defaults.

## What you can set

| Setting | What it decides |
|---|---|
| Hours | when notifications may arrive, and whether weekends count |
| Urgent outside hours | whether Urgent still arrives outside them |
| Pause | nothing arrives before a time you give; "I'm back" ends it |
| Hold | minutes a notification waits, so your assistant can answer first |
| Email | off stops email in every section |
| Per section | delivery (now, hourly, every 3 hours, twice daily, daily, or with email), a time for daily, grouping by thread, person or topic, lines or counts, where it goes (email, Slack, a browser pop-up, or the bell only), and where one still unread goes next after a wait |

By default each section is emailed, with a Slack DM too when the Workspace
connected Slack.
