---
work: 20261207_0932_wiki-index-routing-and-slugs
branch: feat/wiki-index-routing
worktree: .git-worktrees/wiki-index-routing
origin: user conversation
---

# Define hierarchical wiki navigation and informative slugs

The consumer model now describes a flat wiki with stable, informative page slugs. Small wikis can list all pages directly in `INDEX.md`; as distinct areas grow, essential references stay at the root while specialized pages are routed through one-level topic indexes. Each content page has one owning index.

Root-index and topic-index templates were added to the shared consumer template package and to both full and Python-free copy installation. The source schema is now 6, and the migration prompt describes a user-approved schema 5 path that preserves existing pages and links.

GAMK's own wiki was reorganized into focused pages and a consumer-installation sub-index. The prior root-only index decision is explicitly superseded by a new decision record. Existing regression expectations were updated for unique ownership, flat relative links, slug shape, and installed templates.

Automated tests were not run in this turn. The root `AGENTS.md` was regenerated from its canonical template; the final result remains isolated in its worktree pending the user's delivery choice.
