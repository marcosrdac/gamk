---
status: done
branch: feat/merge-workflows-into-skills
worktree: .git-worktrees/merge-workflows-into-skills
origin: user conversation
objective: Consolidate GAMK repeatable procedures into applicable skill packages and remove workflows as a separate installed category.
summary: Combined the skills and root work/forms changes as schema 7, passed all suites, fast-forwarded main, and safely removed the feature worktree and merged branch.
next_action: none
updated: 2026-12-07_10:21
progress:
  completed: 10
  total: 10
blockers: []
related_work:
  - .ai/decisions/20261207_0941_skills-own-procedures.md
  - .ai/decisions/20261207_1013_schema7_combined-structure.md
  - .ai/logs/20261207_0941_merge-workflows-into-skills.md
  - .ai/logs/20261207_0958_skills-own-procedures-implemented.md
  - .ai/logs/20261207_1016_rebased-schema7-workflows-into-skills.md
  - .ai/logs/20261207_1021_integrate-schema7-skill-packages.md
---

# Consolidate workflows into skills

> **Status:** `done` · **Updated:** `2026-12-07_10:21` · **Progress:** `10/10`

## Overview

**Objective:** Make skill packages the single category for reusable agent procedures and specialized guidance, including their supporting scripts and references, while preserving rules as mandatory constraints.

**Motivation:** The separate workflows and skills categories make agents discover and reconcile overlapping material. Skills already have package directories capable of holding complete procedures and supporting assets.

**Current state:** Schema 7 is integrated into clean `main` at `c179631`. The feature worktree and merged branch were removed after the cleanup helper's dry run passed. Installer, generator, cleanup-helper, and PowerShell suites passed before integration.

**Next action:** None.

**Attention required:** None. The user authorized direct integration into `main`; no push or PR was requested.

## Work checklist

### Investigation

- [x] Inspect worktree state, applicable rules, skill packaging, prior decisions, and all workflow references.

### Implementation

- [x] Consolidate all three mother-local workflows into skill packages and remove the standalone workflow category.
- [x] Update shared/mother instructions, rules, global index, README, and wiki to define skill applicability and required procedures.
- [x] Combine the parallel schema 6 changes under schema 7; update installers, migration guidance, manifests, and regression assertions.
- [x] Record the architectural decision and update task/log/wiki memory.

### Validation and delivery

- [x] Regenerate and check root `AGENTS.md`; inspect generated output and run `git diff --check`.
- [x] Confirm the user-authorized delivery route: integrate into `main`; no push or PR was requested.
- [x] Rebase onto the latest `main`, preserve its root work/forms layout, combine both changes as schema 7, resolve overlaps, and rerun all checks.
- [x] Close this task immediately before the user-authorized fast-forward into `main` and cleanup of only this task's worktree and merged branch.

## Acceptance criteria

- [x] Skills are the only reusable procedure/capability package category; each package can contain its own scripts, references, assets, and other support.
- [x] Applicable skill triggers require reading and following the skill, while rules remain mandatory constraints.
- [x] All former workflow content is preserved in skills; no current instructions, tests, README, wiki, or installer behavior points to `.ai/workflows/` as an active category.
- [x] Fresh installations do not create `workflows/`, and schemas 5 and 6 receive explicit, non-destructive migration guidance to schema 7.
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
| `scripts/install.py` and copy installers | Schema 7 layout and combined consumer migration prompt | Updated |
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
| Installer suite on rebased combined tree `09e014e` | `PYTHONDONTWRITEBYTECODE=1 nix shell nixpkgs#python3 --command python3 scripts/test_install.py` | Passed: 50 tests |
| Generator suite on rebased combined tree `09e014e` | `PYTHONDONTWRITEBYTECODE=1 nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2005_agents-parity/tests/test_generate_mother_agents.py` | Passed: 1 test |
| Worktree-helper suite on rebased combined tree `09e014e` | `PYTHONDONTWRITEBYTECODE=1 nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2321_finish-completed-worktree/tests/test_finish_worktree.py` | Passed: 4 tests, including root and legacy active-task guards |
| PowerShell wrapper suite on rebased combined tree `09e014e` | `PYTHONDONTWRITEBYTECODE=1 nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2239_powershell-wrapper-validation/scripts/test_powershell_wrappers.py` | Passed: all Linux/NixOS probes |
| Generator parity check on rebased combined tree `09e014e` | `nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py --check` | Passed: generated `AGENTS.md` is up to date |
| Bash syntax on rebased combined tree `09e014e` | `bash -n scripts/install.sh scripts/copy-install.sh` | Passed |
| Staged diff whitespace on rebased combined tree `09e014e` | `git diff --cached --check` before completing rebase | Passed |

## Activity log

### 2026-12-07 — Integrated and cleaned up

- **Work:** Fast-forwarded `main` to `c179631`. The cleanup skill's dry run passed, then its helper removed `.git-worktrees/merge-workflows-into-skills`, deleted the merged branch, and pruned worktree records.
- **Result:** Schema 7 and the consolidated skill packages are on `main`; the worktree and feature branch are removed. The unrelated `wiki-index-routing` worktree remains untouched. No push or PR was performed.
- **Evidence:** `git status --short --branch` showed a clean `main`; `git branch --merged main` and `git worktree list` confirmed the feature branch/worktree were removed after integration.
- **Remaining:** None.

### 2026-12-07 — Rebased and validated combined schema 7

- **Work:** Rebased onto `main` commit `a5487cd`. Preserved its root-level work/forms structure and cleanup checks while consolidating workflows into skills. Resolved overlapping instruction, installer, test, README, and wiki changes. Assigned schema 7 because both independent changes had used schema 6 and recorded that resolution.
- **Result:** Feature branch now starts at `a5487cd` and its implementation commit is `09e014e`. All combined-tree tests and checks passed; no unresolved conflict markers remain.
- **Evidence:** Installer suite (50), generator suite (1), worktree-helper suite (4), PowerShell/NixOS probes, generator `--check`, Bash syntax, and staged diff check passed locally.
- **Remaining:** Close this task, fast-forward into `main`, then clean only `.git-worktrees/merge-workflows-into-skills` and its merged feature branch.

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
- `.ai/decisions/20261207_1013_schema7_combined-structure.md`
- `.ai/logs/20261207_0941_merge-workflows-into-skills.md`
- `.ai/logs/20261207_0958_skills-own-procedures-implemented.md`
- `.ai/logs/20261207_1016_rebased-schema7-workflows-into-skills.md`
- `.ai/logs/20261207_1021_integrate-schema7-skill-packages.md`
- `.ai/decisions/20261205_1229_skills-as-folders.md`
- `.ai/skills/20261102_2005_structural-upgrade/SKILL.md`
