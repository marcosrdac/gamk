---
work: .ai/work/closed/done/20261207_0941_merge-workflows-into-skills.md
branch: feat/merge-workflows-into-skills
worktree: .git-worktrees/merge-workflows-into-skills
origin: user conversation
---

# Consolidating procedures into skills

The user authorized merging workflows into skill packages throughout GAMK. The repository currently defines workflows as a separate reusable category, makes agents follow relevant workflows before optionally consulting skills, creates `workflows/` during installs, and has three mother-local procedure files. The PowerShell validation skill already points to its corresponding workflow; AGENTS parity instructions separately point to the instruction-generation workflow.

The implementation is isolated in `.git-worktrees/merge-workflows-into-skills` on `feat/merge-workflows-into-skills`. Because consumers may already have schema 5 trees with `workflows/`, this requires a schema increment and a migration prompt that preserves legacy procedure files and asks for approval before adapting them into skills. No consumer data will be rewritten automatically.

Next: consolidate the procedure content, update all source instructions/installers/docs/tests, regenerate root `AGENTS.md`, and leave the worktree active until the user chooses a delivery route.
