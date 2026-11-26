---
name: prs
description: List the open pull requests this Claude Code session (or its subagents) created or edited, plus the current branch's PR, with live GitHub state and CI status. Use when the user types /prs or asks "what PRs did we open", "PR status", or "is CI green on our PRs". Read-only.
allowed-tools: Bash(~/.claude/hooks/pr-tracker-list.sh*)
---

# PR tracker

Port of Kit Langton's OpenCode `pr-tracker` plugin. A PostToolUse hook in `~/.claude/settings.json` (`~/.claude/hooks/pr-tracker.sh`) records every PR URL from successful `gh pr create`, `gh pr edit` and `gh api repos/<o>/<r>/pulls/<n>` commands into `~/.claude/pr-tracker/<session_id>.tsv`. PRs that were only mentioned are not recorded.

Run:

```bash
~/.claude/hooks/pr-tracker-list.sh ${CLAUDE_SESSION_ID}
```

If that prints "No tracked pull requests", run it with no argument to show the last 7 days across all sessions, and say so.

Reply with one line per PR: state (OPEN/DRAFT), CI (passing/failing/running/no checks), review decision, number, title, link. Merged and closed PRs are hidden. Lead with any PR whose CI is failing. Do not merge, close, comment on or edit anything.
