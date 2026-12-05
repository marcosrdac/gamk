---
origin: user conversation
work: 20261205_1157_apply-gamk-gamked-project
branch: task/apply-gamk-gamked-project
worktree: .git-worktrees/apply-gamk-gamked-project
target: ~/tmp/gamked-project
---

# Upgraded the `gamked-project` installation to schema 5

The user asked to update the existing GAMK installation after the Markdown-first work-item change was integrated. The target was not a Git checkout, and its existing `AGENTS.md` matched the schema 3 consumer template exactly. The schema 3 analysis lifecycle directories and `.ai/skills/` were empty, so no analysis or skill content needed relocation.

Patched the consumer instructions in place, moved the empty analysis layout to root-active plus `closed/{done,wontdo}`, installed `.ai/templates/work-item.md`, repaired `.ai/global` to the canonical GAMK `main/global`, and updated provenance to schema 5 after migration. The installer reported `Status: current` at source commit `b3b273b04916617c44c5b6df4eff2f20df6d31fb`.

The user's proposal, prior closed task, and original installation log remain present. The target's `.ai/global` is a machine-local absolute symlink; if the directory is later initialized as Git, ignore it before committing.
