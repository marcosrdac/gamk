---
status: done
branch: feat/schema9-inbox-analysis-forms
worktree: .git-worktrees/schema9-inbox-analysis-forms
origin: user conversation
objective: Make .ai/inbox a temporary user-response queue, archive answered forms under their required originating analyses, and require descriptive artifact slugs.
summary: Schema 9 instructions, installers, templates, and documentation are implemented, verified, and integrated into main; the feature worktree and branch are removed.
next_action: none
updated: 2026-12-07_11:11
progress:
  completed: 8
  total: 8
blockers: []
related_work:
  - .ai/decisions/20261207_1053_inbox-analysis-form-lifecycle.md
  - .ai/logs/20261207_1053_implemented-inbox-analysis-form-structure.md
---

# Move open forms into inbox and analyses

> **Status:** `done` · **Updated:** `2026-12-07_11:11` · **Progress:** `8/8`

## Overview

**Objective:** Keep open user interactions in `.ai/inbox/`, move answered forms into the `forms/` subdirectory of their required originating analysis, and give durable artifacts descriptive three-to-six-word slugs.

**Motivation:** The inbox should expose only live user interactions; completed records should live with the analysis that created and interprets them. Descriptive names should identify artifacts at a glance.

**Current state:** Schema 9 instructions, generated root AGENTS, installers, migration guidance, templates, docs, and existing test expectations are updated. Relevant suites and the NixOS PowerShell probe passed. The branch was integrated into local `main` at `e303c34`; its worktree and branch were safely removed.

**Next action:** None.

**Attention required:** None. The previously updated `gamked-project` is outside this task's scope.

## Work checklist

### Investigation
- [x] Inspect current source state, active work, worktrees, rules, skills, schema 8, and consumer installation paths.
- [x] Confirm the form lifecycle and analysis requirement with the user; inspect source form and analysis records.

### Implementation
- [x] Update shared AGENTS instructions for inbox staging, required analysis provenance, `analysis/forms/` archiving, and descriptive slugs.
- [x] Update work-item templates, installer schema 9 paths/migration guidance, and minimal installers.
- [x] Update README, wiki, manifest, source placeholders, and durable decision/log records.
- [x] Refresh the generated root AGENTS and update existing test expectations without adding test cases.

### Validation and delivery
- [x] Review the complete diff, generated output, stale-path references, and `git diff --check`; run the applicable existing verification suites without adding test cases.
- [x] Close the task, integrate this branch through the approved main workflow, and clean only this worktree.

## Findings and investigations

### F01 — No existing forms require migration in the source

- **Status:** Confirmed
- **Observation:** The source `.ai/forms/` contains only `answered/.gitkeep`; there are no live or answered form documents.
- **Evidence:** Source inventory at schema 8 (`b6a01bd`).
- **Implication:** Schema 9 needs safe migration guidance for consumers, but no source form content needs moving.

### F02 — Every form must be grounded in an analysis

- **Status:** Confirmed
- **Observation:** The user directed that forms always arise from work that is investigated, interpreted, and often iterated on; if no analysis exists, the agent must create one before preparing the form.
- **Evidence:** User conversation, 2026-12-07.
- **Implication:** No answered-form archive is needed in `.ai/inbox/`; forms move to the owning analysis after the user finishes responding.

## Decisions

### D01 — Use an inbox as temporary staging and the analysis as the archive

- **Decision:** Place open interactions in `.ai/inbox/`; put answered forms in `analyses/<analysis>/forms/`; do not create `interactions/` inside analyses or an inbox answered archive.
- **Rationale:** Keep the active response queue visible and store completed user input with the analysis that gives it context.
- **Alternatives:** Keep a permanent top-level `forms/` lifecycle; archive all completed interactions centrally.
- **Source:** User
- **Status:** Accepted

## Scope and constraints

**In scope**

- Source consumer instructions, schema 9, full and minimal installers, task templates, README, wiki, manifest, and existing test expectations.
- New artifact naming guidance: normally three to six descriptive lowercase kebab-case words, with the timestamp retained as immutable creation context.
- The GAMK source repository only.

**Out of scope**

- Updating `/home/marcosrdac/tmp/gamked-project` in this task.
- Renaming historical files wholesale.
- Adding new test cases.

**Constraints**

- Consumer `AGENTS.md` migrations remain agent-led and user-approved; installers do not rewrite them.
- Preserve existing files and resolve destination collisions without overwriting.
- Generate the mother root `AGENTS.md` from its consumer template and mother extension.

## Implementation map

| Path or component | Role in this task | State |
| --- | --- | --- |
| `.ai/templates/project/AGENTS.md` and `AGENTS.md` | Shared layout and form lifecycle | Schema 9 generated and aligned |
| `.ai/templates/work-item.md` and packaged copy | Work artifact naming guidance | Updated and identical |
| `scripts/install.py` | Schema and consumer migration | Schema 9 with approval-safe migration guidance |
| `scripts/copy-install.sh`, `scripts/copy-install.ps1` | Minimal new-project paths | Create `.ai/inbox/` |
| `README.md`, `.ai/wiki/` | Current source and consumer documentation | Updated to schema 9 |
| `global/manifest.json` | Source schema | Version 9 |
| `.ai/forms/answered/.gitkeep` and `.ai/inbox/.gitkeep` | Source placeholders | Old placeholder removed; inbox placeholder added |

## Acceptance criteria

- [x] `.ai/inbox/` is temporary staging for user-response artifacts; every inbox item links to an analysis, created first when missing.
- [x] After the user explicitly finishes, the original form and its supporting materials move to `analyses/<origin>/forms/`; no answered archive remains in inbox and no generic `interactions/` analysis folder is prescribed.
- [x] New durable artifact slugs normally contain three to six informative words; timestamps remain immutable creation context.
- [x] Schema 9 and migration guidance preserve existing consumer records and resolve collisions without overwrites.
- [x] Generated instructions, installers, docs, manifest, and existing test expectations agree; old top-level forms paths appear only in legacy migration guidance, explicit prohibitions, or assertions that the path is absent.

## Validation evidence

| Check | Command or evidence | Result |
| --- | --- | --- |
| Source base and worktrees | `git status`, `git worktree list`, `git rev-list origin/main...main` | Clean schema 8 main at `b6a01bd`; no other worktree; main synchronized with origin |
| Applicable instructions | `.ai/rules/INDEX.md`, agents-parity and GAMK maintenance rules, relevant skills | Read; source template remains authoritative |
| Existing form records | `find .ai/forms -maxdepth 4 -type f` | Only `.gitkeep`; no form content to relocate |
| Generated consumer and mother instructions | `nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py` | Passed; root `AGENTS.md` regenerated from the consumer template and mother extension |
| Installer suite | `nix shell nixpkgs#python3 --command python3 scripts/test_install.py` | Passed: 50 tests after correcting stale schema/tree expectations |
| Agent instruction generator | `nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2005_agents-parity/tests/test_generate_mother_agents.py` | Passed: 1 test |
| PowerShell wrappers | `nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2239_powershell-wrapper-validation/scripts/test_powershell_wrappers.py` | Passed: all Linux/NixOS probes; native Windows validation was not run |
| Diff whitespace | `git diff --check` | Passed |
| Base freshness before integration | `git rev-parse main origin/main HEAD` | All three were at `b6a01bd`; no rebase needed |
| Integration | `git merge --ff-only feat/schema9-inbox-analysis-forms` | Fast-forwarded `main` to `e303c34` |
| Worktree cleanup | `finish-worktree.py .git-worktrees/schema9-inbox-analysis-forms` dry run and `--apply` | Removed the clean, merged worktree and branch; `main` is the only registered worktree |

## Activity log

### 2026-12-07 — Started schema 9 inbox and analysis forms change

- **Work:** Inspected the latest integrated schema 8 source and opened this task in a dedicated worktree from current `main`.
- **Result:** Work starts at `b6a01bd`; no form documents require source-side migration.
- **Evidence:** `feat/schema9-inbox-analysis-forms` worktree and source file inventories.
- **Remaining:** Implement the accepted inbox lifecycle and naming rules, then review the result and determine the authorized delivery step.

### 2026-12-07 — Implemented schema 9 inbox and analysis-owned artifacts

- **Work:** Updated the consumer contract, schema, installer paths and migration instructions, minimal installers, templates, README, wiki, manifest, and existing schema expectations. Generated root `AGENTS.md` from its source template.
- **Result:** Response-pending artifacts now use a temporary inbox and remain linked to an analysis; answered forms move into the analysis's `forms/` directory. The source has no form data to migrate.
- **Evidence:** Schema 9 source manifest; generated instructions; migration guidance covers old forms, associated materials, collisions, and analysis reconstruction. No test suite was run.
- **Remaining:** Review complete changes and references; delivery into `main` requires its authorized workflow.

### 2026-12-07 — Validated schema 9 inbox migration

- **Work:** Ran the installer and generator suites plus the PowerShell wrapper validation procedure. Corrected existing test expectations for the new migration wording and generated tree label, then reran the installer suite.
- **Result:** Installer suite passed all 50 tests; the generator test and all Linux/NixOS PowerShell probes passed. `git diff --check` passed, and the current/legacy path audit found only expected migration instructions, prohibitions, and absence assertions.
- **Evidence:** [Validation log](../logs/20261207_1107_validated-schema9-inbox-migration.md). No native Windows validation was run.
- **Remaining:** Integrate into `main`, push, and clean up this worktree; these steps are authorized by the user's standing delivery instruction.

### 2026-12-07 — Integrated schema 9 and cleaned its worktree

- **Work:** Fast-forwarded `main` to `e303c34`, then ran the completed-worktree helper's dry run and apply steps.
- **Result:** Schema 9 is integrated locally; `.git-worktrees/schema9-inbox-analysis-forms` and `feat/schema9-inbox-analysis-forms` were removed. Only the main worktree remains.
- **Evidence:** [Integration log](../logs/20261207_1111_integrated-schema9-inbox-main.md).
- **Remaining:** Push the updated `main` to `origin` as requested.

## Related resources

- `.ai/decisions/20261207_1022_schema8-wiki-navigation.md`
- `.ai/decisions/20261207_1053_inbox-analysis-form-lifecycle.md`
- `.ai/logs/20261207_1053_implemented-inbox-analysis-form-structure.md`
- `.ai/logs/20261207_1107_validated-schema9-inbox-migration.md`
- `.ai/logs/20261207_1111_integrated-schema9-inbox-main.md`
- `.ai/skills/20261102_2005_agents-parity/SKILL.md`
- `.ai/skills/20261102_2005_structural-upgrade/SKILL.md`
