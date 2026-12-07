---
work: .ai/work/closed/done/20261207_0941_merge-workflows-into-skills.md
branch: feat/merge-workflows-into-skills
worktree: .git-worktrees/merge-workflows-into-skills
origin: user conversation
---

# Reusable procedures are now packaged as skills

The user approved consolidating workflows into skills. In the isolated feature worktree, all three mother-local procedure documents were migrated into skills with explicit `When to use` sections. Procedure-specific utilities and tests now live inside their respective skill directories. The generator, worktree cleanup helper, and PowerShell probe were moved with their execution paths and documentation updated.

The shared contract now requires agents to read the skill index, match tasks against skill triggers, and follow each matching skill. Rules remain mandatory constraints and can require skills. The standalone `workflows/` category and global placeholder were removed. Installer schema 6 no longer creates that directory and gives schema 5 consumers a user-approved, non-destructive migration path.

The README, global context index, GAMK wiki, mother rules/extensions, backlog item, skill index, and generated root `AGENTS.md` were updated. A durable decision records the change and supersedes earlier placement of two mother procedures under `.ai/workflows/`.

The generator and its `--check` mode passed through Nix-provided Python, and `git diff --check HEAD` passed locally. Regression suites were not run. The main worktree remains clean; the implementation is isolated on `feat/merge-workflows-into-skills` pending the user's delivery choice.
