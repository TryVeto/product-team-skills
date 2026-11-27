---
name: "/handoff"
keyword: "/handoff"
enabled: true
show_confirmation: false
---

Write a self-contained handoff for a local agent taking over this task. Do not continue the task or send anything on my behalf.

Use the current conversation and relevant source records. Include:
- The original goal, what “done” means, and any decisions or constraints that still apply.
- What was completed and verified, with evidence. Separate that from attempts, blockers, and unknowns.
- Relevant Linear issue IDs and links, repo and branch, full paths to artifacts, and exact commands or checks to rerun, where applicable.
- The first concrete next step, remaining checks, and any approvals needed. Tell the next agent what not to repeat.

Leave out secrets, tokens, and unrelated private data. Save the handoff as a Markdown file in my Mac’s Downloads folder with a descriptive filename. Use Remote Desktop Commander if needed to reach my Mac. Verify the file exists and reply with its full absolute path. If you can’t write to my Mac, say so and provide the handoff in chat instead.
