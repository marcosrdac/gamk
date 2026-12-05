---
status: done
branch: task/apply-gamk-gamked-project
worktree: .git-worktrees/apply-gamk-gamked-project
origin: user conversation
objective: Apply GAMK to `~/tmp/gamked-project`, preserve its existing context, and record current installation provenance.
summary: Consumer upgraded from schema 3 to schema 5; status is current, existing proposal/history remain, and the local global link points to main.
next_action: none
updated: 2026-12-05
progress:
  completed: 9
  total: 9
blockers: []
related_work:
  - .ai/work/closed/done/20261205_1237_markdown-first-work-items.md
---

# Update GAMK installation in `gamked-project`

> **Status:** `done` · **Updated:** `2026-12-05` · **Progress:** `9/9`

## Overview

**Objective:** Apply GAMK to `~/tmp/gamked-project`, preserve its existing context, and record current installation provenance.

**Motivation:** The user asked for the existing GAMK installation to receive the updated instructions and Markdown-first work-item template after the source change was integrated.

**Current state:** The target is not a Git checkout. Its schema 5 migration was applied from source commit `b3b273b04916617c44c5b6df4eff2f20df6d31fb`; the GAMK installer reported `Status: current` after the migration.

**Next action:** None. The consumer migration is complete. This task is closed immediately before the authorized source-record integration.

**Attention required:** If the target directory is later initialized as Git, ignore its machine-local `.ai/global` symlink before committing.

## Work checklist

### Investigation

- [x] Inspect the target, its current AGENTS, provenance, work/history, analysis proposal, and global index.
- [x] Compare the installed AGENTS with the template recorded by its source commit; confirm it has no local edits.
- [x] Read applicable structural-upgrade and GAMK maintenance instructions.

### Installation and migration

- [x] Perform the user-authorized initial full installation and record schema 3 provenance.
- [x] Upgrade the consumer AGENTS and migrate empty analysis state directories to the current layout.
- [x] Install `.ai/templates/work-item.md` and repair `.ai/global` to point to the canonical `main` checkout.
- [x] Update provenance to schema 5 only after the migration was applied.

### Validation and delivery

- [x] Confirm installer status, source identity, template match, directory layout, and preservation of existing files.
- [x] Record the consumer migration and close the target-local work item.
- [x] Record this source task and integrate it through the user's authorized delivery route.

## Open questions and blockers

None known.

## Findings and investigations

### F01 — Initial target was empty

- **Status:** Confirmed
- **Observation:** On first install, the target had no existing agent instructions or `.ai/` context.
- **Evidence:** Read-only `plan` reported no migration signals before the initial installation.
- **Implication:** The first schema 3 install was safe to perform as authorized.

### F02 — The old target instructions had no project-specific edits

- **Status:** Confirmed
- **Observation:** Before the schema upgrade, `AGENTS.md` matched the schema 3 consumer template exactly.
- **Evidence:** Compared the target with `git show 240295d:.ai/templates/project/AGENTS.md`.
- **Implication:** Applied the current instructions as a patch while preserving the target's other files.

### F03 — There was no analysis or skill data to relocate

- **Status:** Confirmed
- **Observation:** The schema 3 analysis lifecycle directories and `.ai/skills/` were empty.
- **Evidence:** `find` over the target paths before migration.
- **Implication:** Migrated only empty directory structure; no analysis or skill content was rewritten or lost.

### F04 — The old global link pointed into an execution worktree

- **Status:** Confirmed
- **Observation:** The initial `.ai/global` link resolved to `.git-worktrees/apply-gamk-gamked-project/global`.
- **Evidence:** `readlink -f .ai/global` before repair.
- **Implication:** Repaired it to `/home/marcosrdac/prj/gamk/global` after the source change was integrated.

## Decisions

### D01 — Upgrade the installed context to current schema 5

- **Decision:** Apply the current shared instructions, analysis layout, work-item template, global link, and provenance to the target.
- **Rationale:** The user explicitly requested the installation update after the source change.
- **Alternatives:** Leave the prior schema or update only the task template; neither would match the current instructions and installed layout.
- **Source:** User conversation.
- **Status:** Accepted and implemented.

## Scope and constraints

**In scope**

- The installed `AGENTS.md`, empty analysis directories, new work-item template, `.ai/global` link, and consumer manifest.
- Updating the target-local work task and the source-side provenance record for this install.

**Out of scope**

- Initializing Git or changing ignore files in the target.
- Editing the user-provided `analysis-workflow-proposal.md` or its original log/closed task.
- Reconstructing analyses or skills; none were present.

**Constraints**

- Preserve the source URL, `full` installation mode, existing project proposal, and prior work/log records.
- Update manifest schema/base commit only after the approved migration is complete.
- The target is not a Git checkout, so it has no target branch/worktree.

## Implementation map

| Path or component | Role in this task | State |
| --- | --- | --- |
| `/home/marcosrdac/tmp/gamked-project/AGENTS.md` | Consumer operating instructions | Updated to current template |
| `/home/marcosrdac/tmp/gamked-project/.ai/analyses/` | Analysis lifecycle | Schema 5 layout; no analyses existed |
| `/home/marcosrdac/tmp/gamked-project/.ai/templates/work-item.md` | Reusable task template | Installed and matches source |
| `/home/marcosrdac/tmp/gamked-project/.ai/global` | Local source link | Resolves to canonical `main/global` |
| `/home/marcosrdac/tmp/gamked-project/.ai/global-manifest.json` | Installed source/schema provenance | Schema 5; current at integrated source commit |

## Acceptance criteria

- [x] GAMK is installed with current consumer instructions and schema 5 provenance.
- [x] Active analyses use the root-active layout and closed analyses use `closed/{done,wontdo}`.
- [x] The Markdown-first work-item template is installed and matches the source.
- [x] `.ai/global` resolves to the canonical GAMK `main/global`.
- [x] The installer reports the target as current.
- [x] The proposal, prior log, and original closed task remain present.

## Validation evidence

| Check | Command or evidence | Result |
| --- | --- | --- |
| Initial preflight | `scripts/install.py plan /home/marcosrdac/tmp/gamked-project` | No signals before initial install |
| Initial provenance | `scripts/install.py status /home/marcosrdac/tmp/gamked-project` | Schema 3 current at `240295d` |
| Upgraded provenance | `scripts/install.py status /home/marcosrdac/tmp/gamked-project` | Schema 5 current at `b3b273b04916617c44c5b6df4eff2f20df6d31fb` |
| Template and instructions | `cmp` and `diff` against current consumer source files | Both match |
| Preserved project data | Presence checks for proposal, prior log, and original closed task | Passed |

## Activity log

Newest entries first.

### 2026-12-05 — Upgraded the consumer from schema 3 to schema 5

- **Work:** Patched the consumer instructions, moved empty analysis lifecycle directories, installed the work-item template, repaired the global link, and updated provenance after migration.
- **Result:** Installer reports `Status: current`; no analysis or skill data needed relocation.
- **Evidence:** Current source commit `b3b273b`; target manifest schema 5; preserved project files verified.
- **Remaining:** None. The source task is closed immediately before its authorized fast-forward integration.

### 2026-12-05 — Installed GAMK schema 3 for the first time

- **Work:** Ran the read-only plan and then the user-authorized full installation against the initially empty target.
- **Result:** Created the consumer instructions, standard `.ai/` structure, schema 3 manifest, and source link.
- **Evidence:** Initial source commit `240295d`; installer status was current and ignore files were unchanged.
- **Remaining:** Awaited the user's later request to update this installation to the current schema.

## Related resources

- `.ai/logs/20261205_1157_gamk-applied-to-gamked-project.md` — immutable record of the initial schema 3 installation.
- `.ai/work/closed/done/20261205_1237_markdown-first-work-items.md` — source change that added the reusable Markdown-first template.
- `~/tmp/gamked-project/.ai/work/closed/done/20261205_1411_update-gamk-installation.md` — consumer-side migration record.
