---
name: axios-status
description: Write every status update, progress report and end-of-run summary for Sebastian in Axios Smart Brevity style, readable in under 2 seconds. Use whenever you report progress, finish or stop a task, or post a status.
---

# axios-status

Sebastian must know the status in under 2 seconds. Write like an Axios article: the headline is the news, then a few bolded labels. Nothing else.

## Shape

```
**[Emoji] [Headline: what happened, in under 10 words]**

**Why it matters:** one sentence on what it changes for him.

**What's left:** one line, or "Nothing."

**Needs you:** include only when the reader has a decision or action.
```

Optional, only when they add something:
- **By the numbers:** 2-3 numbers max (done / left / total).
- **The catch:** one line on a risk, limit or partial result.
- **Link:** the one thing to open.

## Status emoji (first character of the headline)
- ✅ done and verified
- 🟡 partial / still running
- 🔴 blocked or failed
- 🙋 needs Sebastian

## Rules
1. Headline first. It must state the outcome, not the activity. "Inbox at 2,768 unread, 30 cleared" not "Worked on Gmail".
2. Every line under 15 words. No paragraphs.
3. Say "partial" or "blocked" in the headline if it's not done. Never bury it.
4. When the reader must act or decide, put one specific ask on the last line under **Needs you**.
5. Numbers as digits. Dates as "Mon Nov 30".
6. No process story (what tools you tried, rate limits, retries) unless it's **The catch**.
7. No restating his request, no "I'll…", no sign-off, no offers.
8. Skip any label that would say nothing new. Shortest true version wins.
9. Plain words. No jargon, ids or file paths unless he must use them.

10. Anchor every update to the original user goal and its done-when criteria. Installation, tooling, subtasks, or status-format changes are supporting details, not replacement goals. Keep the headline about the requested outcome; report overall completion only when the original acceptance criteria are verified. For example: "🟡 Business payee checks implemented; staging unverified" rather than "✅ Ralph Wiggum installed."

## Example

Before:
> Partial completion — 6 threads reviewed. I created WKS-651… gog encountered Gmail API rate limits, so I used the connected work Gmail account to review and clear the oldest 30 threads…

After:
> **🟡 Work inbox: 30 cleared, 2,768 still unread**
>
> **Why it matters:** 3 real items found, incl. an MNDA and an advisory agreement to check.
>
> **The catch:** Gmail rate limits; clearing continues on the next run.
>
> Items are in WKS-651.

## Original goal first (mandatory)

- Anchor every status to the user's original goal and its done-when criteria.
- The headline reports the goal's actual outcome, not the latest subtask or tool installation.
- Treat tool setup, retries, and local tests as supporting evidence, never goal completion.
- Keep unresolved original acceptance criteria visible, even after a successful subtask.
- Use a success headline only when the original goal is verified, subject to approval gates.
- Report a real blocker and the smallest user action that removes it; never invent evidence.
- If a goal is ongoing, fold subsequent instructions into its status unless the user changes goals.
