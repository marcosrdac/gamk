work: 20261207_0932_wiki-index-routing-and-slugs
branch: feat/wiki-index-routing
worktree: .git-worktrees/wiki-index-routing
origin: user conversation
---

# Validate schema 8 wiki routing on the combined base

Rebased the wiki-index change onto the completed schema 7 work/forms and skills integration. Schema 8 adds flat wiki navigation, informative page slugs, essential root links, one owning index per page, and the root/topic index templates. The installer migration prompt tells schema 7 consumers how to adopt those templates and review routing without renaming or moving existing pages automatically.

All requested checks passed on the rebased tree:

- Installer regression suite: 50 passed.
- Mother AGENTS generator suite: 1 passed; generator `--check` passed after the suite.
- Worktree cleanup suite: 4 passed.
- PowerShell Core/NixOS wrapper probe passed; native Windows behavior remains unverified.
- Bash syntax and Git diff whitespace checks passed.

The first parallel test batch overlapped the generator test, which temporarily writes `AGENTS.md` to a stale fixture. That caused transient root-instruction failures and a stale check. Running generator and installer checks sequentially resolved the race; both passed. Local main then advanced to `576b280` with a schema 7 integration log, so the feature branch will be rebased once more before integration.
