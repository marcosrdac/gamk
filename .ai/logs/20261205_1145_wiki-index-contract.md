---
origin: user conversation
work: 20261205_1145_wiki-index-contract
branch: feat/wiki-index-contract
worktree: .git-worktrees/wiki-index-contract
---

# Establish the wiki index contract

The project had local indexes for mother rules and skills, but no `.ai/wiki/INDEX.md` and no shared instruction explaining how the wiki catalog should be maintained. The wiki index was added with the existing `gamk.md` page, and the shared template now directs agents to read and maintain it.

The maintenance rule updates the index for page lifecycle or scope changes and requires revalidation after routine edits without forcing an unnecessary file change. README documentation and installer regression coverage were synchronized, and the generated root instructions were regenerated through the official script.

Validation passed with 46 installer tests, generator `--check`, and `git diff --check`. The branch remains isolated in `.git-worktrees/wiki-index-contract` pending explicit authorization to integrate it into `main`.
