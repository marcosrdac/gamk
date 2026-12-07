---
status: active
branch: feat/merge-workflows-into-skills
worktree: .git-worktrees/merge-workflows-into-skills
origin: user conversation
objective: Consolidate GAMK repeatable procedures into applicable skill packages and remove workflows as a separate installed category.
summary: Consolidated procedures into skill packages; baseline suites pass, but main advanced with a separate schema 6 layout change, so both changes must be reconciled as schema 7 and revalidated.
next_action: Rebase onto current main, combine both structural changes as schema 7, resolve conflicts, and rerun the full validation suite.
updated: 2026-12-07_10:06
progress:
  completed: 8
  total: 10
blockers: []
related_work:
  - .ai/decisions/20261207_0941_skills-own-procedures.md
  - .ai/logs/20261207_0941_merge-workflows-into-skills.md
  - .ai/logs/20261207_0958_skills-own-procedures-implemented.md
---

# Consolidate workflows into skills

> **Status:** `active` · **Updated:** `2026-12-07_10:06` · **Progress:** `8/10`

## Overview

**Objective:** Make skill packages the single category for reusable agent procedures and specialized guidance, including their supporting scripts and references, while preserving rules as mandatory constraints.

**Motivation:** The separate workflows and skills categories make agents discover and reconcile overlapping material. Skills already have package directories capable of holding complete procedures and supporting assets.

**Current state:** Implementation is in `.git-worktrees/merge-workflows-into-skills` on `feat/merge-workflows-into-skills`. The installer, generator, worktree-helper, and PowerShell suites pass on the original base `67d1379`. While the task was isolated, `main` advanced to `a5487cd` with a separate schema 6 change for root-level active work and open forms. The combined structure must use schema 7 and preserve both migrations. The active task is now at `.ai/work/010_20261207_0941_merge-workflows-into-skills.md`, matching current `main` layout.

**Next action:** Rebase onto current `main`, combine the two structural changes as schema 7, resolve overlaps, and rerun all checks before closing and integrating.

**Attention required:** Two independent changes both used schema 6. Keep the root-level work/forms layout from current `main` and increment the combined consumer schema to 7 so existing schema 6 installations receive the skills migration.

## Work checklist

### Investigation

- [x] Inspect worktree state, applicable rules, skill packaging, prior decisions, and all workflow references.

### Implementation

- [x] Consolidate all three mother-local workflows into skill packages and remove the standalone workflow category.
- [x] Update shared/mother instructions, rules, global index, README, and wiki to define skill applicability and required procedures.
- [x] Bump consumer schema and update installers, migration guidance, and regression assertions for schema 6.
- [x] Record the architectural decision and update task/log/wiki memory.

### Validation and delivery

- [x] Regenerate and check root `AGENTS.md`; inspect generated output and run `git diff --check`.
- [x] Confirm the user-authorized delivery route: integrate into `main`; no push or PR was requested.
- [ ] Rebase onto the latest `main`, combine both schema 6 changes as schema 7, and rerun all checks on the combined tree.
- [ ] Close this task, integrate into `main`, and clean up only this task's worktree and merged branch.

## Acceptance criteria

- [x] Skills are the only reusable procedure/capability package category; each package can contain its own scripts, references, assets, and other support.
- [x] Applicable skill triggers require reading and following the skill, while rules remain mandatory constraints.
- [x] All former workflow content is preserved in skills; no current instructions, tests, README, wiki, or installer behavior points to `.ai/workflows/` as an active category.
- [x] Fresh installations do not create `workflows/`, and schema 5 consumers receive explicit, non-destructive migration guidance to schema 6.
- [x] The root AGENTS output remains generated from the consumer template plus mother-only extensions.

## Findings and investigations

### F01 — Workflows are duplicated across runtime contract, installer, and docs

- **Status:** Confirmed
- **Observation:** There are three mother-local workflow documents; the PowerShell skill points to one, the AGENTS update rule/extension point to another, and the README/wiki index them separately. Installers create an empty `workflows/` directory and schema 5 has no workflow-to-skill migration.
- **Evidence:** `.ai/workflows/`, `.ai/skills/`, `scripts/install.py`, `scripts/copy-install.sh`, `scripts/copy-install.ps1`, `scripts/test_install.py`, `README.md`, `.ai/wiki/gamk.md`.
- **Implication:** This is a structural consumer schema change, not only a documentation rename.

## Scope and constraints

**In scope**

- Shared consumer instruction contract, mother-only instruction extension, local rules/skills, installer schema and migration prompt, docs and regression assertions.

**Out of scope**

- Automatic modification of existing consumer projects.
- Pushing, opening a PR, or publishing; the user authorized direct integration into `main` only.

**Constraints**

- Preserve all procedure content and safety boundaries.
- Keep mother-only references out of the consumer template.
- Do not hand-edit generated root `AGENTS.md`.
- Do not modify or clean the separate `wiki-index-routing` worktree; its work is independent.

## Implementation map

| Path or component | Role in this task | State |
| --- | --- | --- |
| `.ai/templates/project/AGENTS.md` | Shared skill discovery and directory contract | Updated |
| `.ai/templates/mother-AGENTS.extensions.md` | Mother-only skill discovery and update-instructions trigger | Updated |
| `.ai/skills/` and `.ai/skills/INDEX.md` | Sole catalog for reusable procedures and guidance, including exclusive support files | Updated |
| `.ai/workflows/` | Former standalone procedure category | Removed after content migration |
| `scripts/install.py` and copy installers | Schema 6 layout and consumer migration prompt | Updated |
| `README.md`, `global/INDEX.md`, `.ai/wiki/gamk.md` | Current architecture documentation | Updated |
| `AGENTS.md` | Generated contract | Regenerated and checked |

## Validation evidence

| Check | Command or evidence | Result |
| --- | --- | --- |
| Generate root AGENTS | `nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py` | Passed locally; direct `python` was unavailable, so the documented Nix-provided interpreter was used |
| Check generated output | `nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py --check` | Passed locally: `AGENTS.md` is up to date |
| Diff whitespace | `git diff --check HEAD` | Passed locally |
| Installer suite on original base `67d1379` | `PYTHONDONTWRITEBYTECODE=1 nix shell nixpkgs#python3 --command python3 scripts/test_install.py` | Passed: 50 tests. Initial run exposed five stale text expectations; expectations were aligned to the existing shared contract and the full suite passed. |
| Generator suite on original base `67d1379` | `PYTHONDONTWRITEBYTECODE=1 nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2005_agents-parity/tests/test_generate_mother_agents.py` | Passed: 1 test |
| Worktree-helper suite on original base `67d1379` | `PYTHONDONTWRITEBYTECODE=1 nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2321_finish-completed-worktree/tests/test_finish_worktree.py` | Passed: 4 tests |
| PowerShell wrapper suite on original base `67d1379` | `PYTHONDONTWRITEBYTECODE=1 nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2239_powershell-wrapper-validation/scripts/test_powershell_wrappers.py` | Passed: all Linux/NixOS probes |
| Generator parity check on original base `67d1379` | `nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py --check` | Passed: generated `AGENTS.md` is up to date |
| Bash syntax on original base `67d1379` | `bash -n scripts/install.sh scripts/copy-install.sh` | Passed |
| Diff whitespace on original base `67d1379` | `git diff --check HEAD` | Passed |
| Combined tree after rebase | Same suites plus parity, Bash syntax, and diff checks | Pending; the base branch advanced after these baseline checks |

## Activity log

### 2026-12-07 — Integration authorized; main advanced

- **Work:** The user chose direct integration into `main`. Ran the four regression suites plus generator parity, Bash syntax, and diff hygiene on the feature branch. Updated five stale installer-test text expectations after the first installer-suite run failed on wording mismatches; the rerun passed all 50 tests. Moved this active task to the current root-level `.ai/work/` layout.
- **Result:** All checks passed against base `67d1379`. Current `main` has advanced to `a5487cd`, which independently introduces schema 6 for root-level active work and open forms.
- **Evidence:** Main's `a5487cd` changes `.ai/templates/project/AGENTS.md`, installer paths, cleanup guard, tests, README, wiki, and schema manifest. The feature change also used schema 6 for workflow consolidation.
- **Remaining:** Rebase onto latest `main`, combine both changes under schema 7, rerun validations on the combined tree, then close and integrate this task.

### 2026-12-07 — Consolidated procedures into skill packages

- **Work:** Moved all three mother-local procedures into skill packages; moved the generator, worktree helper, wrapper probe, and their specific tests under their skills. Updated the shared and mother instructions, schema 6 migration, source installers, skill/global indexes, README, wiki, and the open Windows validation task. Added the decision record.
- **Result:** Matching skill triggers now require reading and following the skill; rules remain mandatory constraints. Fresh installs no longer create `workflows/`, while schema 5 migration guidance preserves consumer data and requires user approval. The root `AGENTS.md` was regenerated.
- **Evidence:** Generator `--check` and `git diff --check HEAD` passed locally. Regression suites were not run. The main worktree remains untouched.
- **Remaining:** The user has now authorized integration; see the newer activity entry. Reconcile with the subsequently advanced `main` before final integration.

### 2026-12-07 — Started isolated implementation

- **Work:** Created `feat/merge-workflows-into-skills` in `.git-worktrees/merge-workflows-into-skills`; inspected rules, prior skill-folder decision, all three workflows and skills, installer/schema references, tests, README, and wiki.
- **Result:** Confirmed that removing the category requires schema 6 and explicit schema 5 migration guidance. No changes were made to the main worktree.
- **Evidence:** Main worktree was clean at `67d1379`; `.ai/work/doing/` was empty; worktree inventory showed no branch-name collision.
- **Remaining:** See the newer implementation and integration entries above.

## Related resources

- `.ai/decisions/20261207_0941_skills-own-procedures.md`
- `.ai/logs/20261207_0941_merge-workflows-into-skills.md`
- `.ai/logs/20261207_0958_skills-own-procedures-implemented.md`
- `.ai/decisions/20261205_1229_skills-as-folders.md`
- `.ai/skills/20261102_2005_structural-upgrade/SKILL.md`
