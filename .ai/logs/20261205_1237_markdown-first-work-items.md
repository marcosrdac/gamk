---
origin: user conversation
work: 20261205_1237_markdown-first-work-items
branch: feat/work-item-template
worktree: .git-worktrees/work-item-template
---

# Add a Markdown-first work-item template

The task-document contract now distinguishes machine-readable routing from human-readable execution memory. A new `.ai/templates/work-item.md` is installed into consumers; its YAML frontmatter summarizes lifecycle, objective, current state, next action, progress, blockers, and relationships, while its Markdown body provides the checklist, questions, findings, ideas, decisions, scope, implementation map, acceptance criteria, validation evidence, activity log, and related resources.

The shared `AGENTS.md` instructions now identify Markdown as the canonical task-specific narrative, require synchronization of the YAML projection after meaningful changes, and require agents to keep the overview/checklist and handoff state current. Full Python installation and the Python-free Bash/PowerShell installers distribute the template. Historical work items are not rewritten automatically.

Validation on the isolated branch: 50 installer tests passed; PowerShell/NixOS wrapper probes passed; generated-agent parity, Bash syntax, and `git diff --check` passed. Integration and worktree cleanup remain a delivery step awaiting the user's choice.
