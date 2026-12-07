---
work: 20261207_0858_updated-timestamp-format
branch: task/update-updated-timestamp
worktree: .git-worktrees/update-updated-timestamp
origin: user conversation
integration: fast-forwarded locally; push pending
---

# Update work-item timestamps, AGENTS guidance, and wiki indexing

Changed the shared work-item template so both YAML `updated` and the visible Markdown `Updated` line use `YYYY-MM-DD_HH:MM`. Shared maintenance instructions specify 24-hour time and require synchronizing both values whenever task content or state changes meaningfully.

After the user flagged a redundant analysis-move sentence, reviewed the shared instructions and consolidated repeated wording about moving analyses, task tracking, worktree closure and verification, superseded decisions, and rules/skills discovery. Kept directory maps as structural summaries.

Added an explicit flat wiki contract: pages and indexes stay directly under `wiki/`; `INDEX.md` links focused `INDEX_<slug>.md` sub-indexes; each page has one owning index; and agents should split large or mixed-scope indexes proactively to avoid loading unrelated entries.

Regenerated root `AGENTS.md` from the canonical consumer template and mother extension. The generator check reports the file is up to date, and `git diff --check` passed. No scripts consume the `updated` field; tests were not run. The user has authorized pushing the integrated `main` branch. A fetch confirmed `origin/main` is 11 commits behind local `main` with no remote divergence; the direct integration, installation update, push, and worktree cleanup are now in progress.

Integration update: commit `fbcb435834f60fa9f7b03d250e6ef0498d19305e` was fast-forwarded into local `main`. The fetched `origin/main` has no divergence and is now 12 commits behind. The consumer installation update and push are still in progress.
