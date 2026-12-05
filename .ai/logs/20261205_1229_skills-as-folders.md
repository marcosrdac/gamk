---
origin: user conversation
work: 20261205_1212_analyses-root-layout
branch: feat/analyses-root-layout
worktree: .git-worktrees/analyses-root-layout
---

# Package skills as folders with SKILL.md

The user identified that the current skills contract was not aligned with common agent skill packaging: the instructions described loose Markdown files, while skills typically need a folder with `SKILL.md` and optional supporting resources. The shared contract now requires that layout and treats `skills/INDEX.md` as the catalog exception.

The three mother-local skills were moved intact into their own directories, the index and current references were corrected, schema 5 was published, and the migration prompt explains how schema 4 consumers can adapt flat skill files without automatic rewrites. The Python installer and Bash/PowerShell copy wrappers now document that they create only the `skills/` container; project-owned skill packages remain separate. The installer regression suite passed with 49 tests after this clarification.
