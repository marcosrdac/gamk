work: 20261207_0932_wiki-index-routing-and-slugs
branch: feat/wiki-index-routing
worktree: .git-worktrees/wiki-index-routing
origin: user conversation
---

# Rebase wiki routing onto the combined schema 7 base

The user asked to wait for the workflow-to-skills change to land in main before stacking and integrating the wiki work. The other task completed and local main advanced to c179631, including its implementation and task closure. The wiki branch was rebased onto that updated main.

The rebase exposes that main's completed parallel structural changes already use schema 7. Wiki index templates and routing are assigned schema 8, with an explicit migration path for schema 7 consumers. The new schema decision and migration guidance are being added before validation.

## Current state

- Rebase onto local main: in progress.
- Main base observed: c179631.
- Next: resolve conflicts, generate and check AGENTS.md, run requested tests, then integrate and clean up the wiki worktree.
