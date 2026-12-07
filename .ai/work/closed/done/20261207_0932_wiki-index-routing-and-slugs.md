---
status: done
branch: feat/wiki-index-routing
worktree: .git-worktrees/wiki-index-routing
origin: user conversation
objective: Make the installed wiki model and GAMK's own wiki use informative page slugs, essential root links, and scoped topic indexes.
summary: Schema 8 wiki routing is verified on the latest local main base; closed immediately before the authorized fast-forward and worktree cleanup.
next_action: none
updated: 2026-12-07_10:40
progress:
  completed: 11
  total: 11
blockers: []
related_work:
  - .ai/work/closed/done/20261207_0941_merge-workflows-into-skills.md
---

# Make wiki navigation and filenames specific

> **Status:** `done` · **Updated:** `2026-12-07_10:40` · **Progress:** `11/11`

## Overview

**Objective:** Make the installed `.ai/wiki/` contract explicit and usable: informative kebab-case page names, direct root links for essential references, topic subindexes for specialized material, and a GAMK wiki that demonstrates the same structure.

**Motivation:** Consumers lacked index templates, the wiki guidance did not clearly require descriptive slugs or a single owning index, and GAMK's broad page mixed several independent subjects.

**Current state:** The workflow-to-skills change and its schema 7 integration log are in local main. This change is rebased onto latest main at `576b280`; wiki routing and templates are schema 8. All requested checks pass. The user authorized direct local integration; no consumer project was modified and no push was requested.

**Next action:** None. This task is closed immediately before the authorized fast-forward into local `main`. If integration or cleanup fails, reopen it and record the blocker.

**Attention required:** None. The user authorized local integration after the prerequisite branch landed; no push or PR was requested.

## Work checklist

### Investigation

- [x] Inspect active work, repository state, applicable rules, and instruction-generation workflow.
- [x] Confirm install and copy-install behavior for new consumer templates and schema 8 migration guidance.

### Implementation

- [x] Specify descriptive wiki page and index slugs; define root essentials and scoped topic-index routing in shared instructions.
- [x] Add concise root-index and topic-index templates to the shared consumer template package and distribute them through supported installers.
- [x] Split GAMK's broad wiki page into focused, descriptively named pages and route them from the root and topic index.
- [x] Synchronize schema, README, generated AGENTS, and existing wiki-index regression expectations.

### Validation and delivery

- [x] Generate root AGENTS, inspect the changed files, and run the requested tests and checks.
- [x] Wait for `feat/merge-workflows-into-skills` to land in `main`, then rebase this branch on the combined base.
- [x] Resolve the wiki changes against the schema 7 base and document the resulting schema 8 contract.
- [x] Rerun the requested regression suites and generated-instruction checks sequentially on the combined tree.
- [x] Rebase onto latest local `main`; close this task immediately before integration, fast-forward, verify, and remove only this merged worktree and branch.

## Scope and constraints

**In scope**

- Shared instructions, consumer templates/installers, structural schema documentation, GAMK wiki, and relevant existing regression expectations.

**Out of scope**

- Migrating or editing any already installed external consumer project.
- Pushing or opening a PR; the user authorized local integration and worktree cleanup but did not request a push.

**Constraints**

- Root `AGENTS.md` is generated from the consumer template and mother extension.
- Existing consumer context is never rewritten automatically.
- Do not add new test cases or run tests unless the user asks for test/verification; update only existing regression expectations if needed to avoid preserving an obsolete contract.

## Implementation map

| Path or component | Role in this task | State |
| --- | --- | --- |
| `.ai/templates/project/AGENTS.md` | Shared wiki naming, root index, subindex, ownership rules | Updated |
| `.ai/templates/project/.ai/templates/` | Installable wiki index templates | Added |
| `scripts/copy-install.sh`, `scripts/copy-install.ps1` | Python-free consumer template distribution | Updated |
| `scripts/install.py`, `global/manifest.json` | Consumer schema 8 and migration guidance | Updated |
| `.ai/wiki/` | Mother-repository example of the recommended layout | Reorganized |
| `.ai/decisions/20261207_1022_schema8-wiki-navigation.md` | Schema 8 boundary for the wiki templates and routing contract | Added |
| `scripts/test_install.py`, `README.md`, `AGENTS.md` | Existing expectations, public map, generated instructions | Updated/generated |

## Acceptance criteria

- [x] Consumer instructions define informative stable slugs, essential direct links, topic indexes, and one owning index per page.
- [x] Both full and minimal installers provide the root-index and topic-index templates.
- [x] GAMK's own wiki follows the same routing and naming conventions.
- [x] Schema 8 and schema 7 upgrade guidance accurately describe the added templates without modifying existing consumer files.
- [x] Generated root instructions match the shared template, all requested checks pass on the rebased tree, and the change is integrated into the user-authorized local base.

## Validation evidence

| Check | Command or evidence | Result |
| --- | --- | --- |
| Worktree setup | `git worktree add -b feat/wiki-index-routing .git-worktrees/wiki-index-routing main` | Passed; clean branch created from `main` at `67d1379` |
| Generate root instructions | `nix shell nixpkgs#python3 --command python3 scripts/generate_mother_agents.py` | Passed; generated root file from the shared template and mother extension |
| Installer tests | `nix shell nixpkgs#python3 --command python3 scripts/test_install.py` | Passed; 50 tests |
| Worktree cleanup tests | `nix shell nixpkgs#python3 --command python3 scripts/test_finish_worktree.py` | Passed; 4 tests |
| PowerShell wrapper probe | `nix shell nixpkgs#python3 --command python3 scripts/test_powershell_wrappers.py` | Passed; Linux/NixOS wrapper probe, not native Windows validation |
| Generator check | `nix shell nixpkgs#python3 --command python3 scripts/generate_mother_agents.py --check` | Passed; root AGENTS is up to date |
| Shell syntax | `bash -n scripts/install.sh scripts/copy-install.sh` | Passed |
| Diff whitespace | `git diff --check` | Passed |
| Installer suite on rebased schema 8 tree | `nix shell nixpkgs#python3 --command python3 scripts/test_install.py` | Passed; 50 tests |
| Generator suite on rebased schema 8 tree | `nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2005_agents-parity/tests/test_generate_mother_agents.py` | Passed; 1 test |
| Worktree helper suite on rebased schema 8 tree | `nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2321_finish-completed-worktree/tests/test_finish_worktree.py` | Passed; 4 tests |
| PowerShell probe on rebased schema 8 tree | `nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2239_powershell-wrapper-validation/scripts/test_powershell_wrappers.py` | Passed; Linux/NixOS probe, not native Windows validation |
| Generator freshness after generator suite | `nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py --check` | Passed |
| Shell syntax and committed diff hygiene | `bash -n scripts/install.sh scripts/copy-install.sh`; `git diff HEAD^ --check` | Passed |

## Activity log

### 2026-12-07 — Started isolated wiki-model change

- **Work:** Inspected current Git state, project rules/workflow, wiki instructions, installer template copying, schema, README, and regression expectations; created a dedicated worktree.
- **Result:** Confirmed the shared wiki guidance already allows topic indexes, while installed templates and copy installers do not distribute index scaffolds. The current wiki has one broad page and one root-only catalog test.
- **Evidence:** `.ai/templates/project/AGENTS.md`, `.ai/wiki/`, `scripts/install.py`, copy-install wrappers, `global/manifest.json`, `README.md`, and `scripts/test_install.py`.
- **Remaining:** Implement the agreed consumer contract and mother-repository example; decide schema increment and document the schema 5 path.

### 2026-12-07 — Implemented the wiki model and dogfooded it

- **Work:** Added descriptive slug and routing rules, distributed root/topic index templates through full and copy-only installs, advanced the installed schema to 6, documented the approved schema 5 migration path, split GAMK wiki content into focused pages, updated README and existing regression expectations, and recorded the superseding decision.
- **Result:** The shared model keeps essential pages directly visible and routes scoped material through one-level topic indexes. GAMK's own wiki follows that structure.
- **Evidence:** Shared template, both install paths, schema manifests/prompts, generated root `AGENTS.md`, wiki index and pages, README, decision, log, and existing installer test expectations.
- **Remaining:** Automated tests were not run. The task stays active until the user chooses whether to integrate, push, and clean up this worktree.

### 2026-12-07 — Ran requested tests and checks

- **Work:** Ran the installer, worktree cleanup, and PowerShell wrapper suites, then checked generated instructions, Bash syntax, and diff whitespace.
- **Result:** The first installer run found three failures: one missing optional global-skills discovery line and two stale exact-text expectations. Restored the shared global-skills instruction and aligned the old expectations with current shared wording. The rerun passed all 50 installer tests; the other suites and checks passed.
- **Evidence:** `.ai/logs/20261207_1006_test-wiki-index-change.md` records exact commands and results.
- **Remaining:** Keep the task active until the user selects whether to reconcile with the newer `main`, integrate, push, and clean up.

## Related resources

- `.ai/templates/project/AGENTS.md`
- `.ai/skills/20261102_2005_agents-parity/SKILL.md`
- `.ai/skills/20261102_2005_structural-upgrade/SKILL.md`
- `.ai/decisions/20261207_1022_schema8-wiki-navigation.md`
- `.ai/decisions/20261207_0932_hierarchical-wiki-navigation.md`
- `.ai/logs/20261207_0932_hierarchical-wiki-navigation.md`


### 2026-12-07 — Waited for the prerequisite merge and rebased

- **Work:** Left the initial rebase paused while the workflow-to-skills task completed. Once its integration and task closure appeared in local `main`, aborted the stale rebase onto its old feature ref and rebased this branch onto the updated `main`.
- **Result:** The combined base includes root-level active work/forms and skill-packaged procedures as schema 7. Wiki templates and routing are being treated as schema 8 so existing schema 7 consumers can be identified for the new, user-approved wiki migration.
- **Evidence:** Local `main` is at `c179631`; feature commit `09e014e` is in its history.
- **Remaining:** Finish conflict resolution, regenerate root instructions, rerun validation, integrate, and clean this task's worktree.


### 2026-12-07 — Rebased and validated schema 8

- **Work:** Resolved the wiki, README, installer, test, and generated-instruction overlaps against the schema 7 base. Added the schema 8 boundary and preserved existing consumer pages and names. Ran the requested suites.
- **Result:** All 50 installer tests, the generator test, four worktree-helper tests, the PowerShell/NixOS probe, generator freshness check, shell syntax, and diff hygiene passed. The first concurrent test batch briefly raced because the generator suite writes a stale AGENTS fixture; rerunning the generator and installer suites sequentially passed.
- **Evidence:** Local main at the initial post-merge base `c179631`; tests and checks recorded above.
- **Remaining:** Rebase onto latest local main at `576b280`, then close the task, integrate, and clean up. No push requested.


### 2026-12-07 — Closed in the authorized integration handoff

- **Work:** Rebased the verified branch onto latest local `main` (`576b280`), closed this task as required immediately before integration, and prepared the fast-forward and cleanup handoff.
- **Result:** Schema 8 implementation and all requested checks are complete. No push or PR is requested.
- **Evidence:** Feature branch `feat/wiki-index-routing`; installer 50, generator 1, cleanup helper 4, PowerShell/NixOS probe, generator check, Bash syntax, and diff hygiene all passed.
- **Remaining:** None after the immediate authorized integration; reopen this task if fast-forward or cleanup fails.
