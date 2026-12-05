---
status: done
branch: feat/work-item-template
worktree: .git-worktrees/work-item-template
origin: user conversation
objective: Provide a reusable work-item template whose Markdown is a readable operational dashboard and whose YAML is a compact machine-readable projection.
summary: Markdown-first work-item contract and template are implemented and verified; user authorized integration and a consumer update.
next_action: none
updated: 2026-12-05
progress:
  completed: 9
  total: 9
blockers: []
related_work:
  - .ai/work/closed/done/20261205_1152_completion-handoff-contract.md
---

# Make work items Markdown-first and easy to scan

## Overview

**Objective:** Provide a reusable work-item template whose Markdown is a readable operational dashboard and whose YAML is a compact machine-readable projection.

**Motivation:** The current task contract is resumable but its plan, progress, evidence, and next action are spread across similarly weighted sections. A person inspecting a long-running task should understand its objective, current state, remaining work, open questions, findings, decisions, and delivery gate within seconds.

**Current state:** The Markdown-first contract and `.ai/templates/work-item.md` are implemented and validated in commit `a9ef700`. The user authorized integration into `main` and requested that `~/tmp/gamked-project` be updated afterward.

**Next action:** None for this source task; the consumer update is tracked by the existing `apply-gamk-gamked-project` task.

**Attention required:** Preserve the existing lifecycle, worktree, and delivery-boundary invariants while improving readability.

## Work checklist

### Investigation

- [x] Inspect the current work-item contract, existing records, templates, installer mapping, and relevant rules.
- [x] Identify which YAML fields are consumed by scripts or only documented for agents.
- [x] Compare the proposed Markdown sections with the repository's lifecycle and handoff requirements.

### Implementation

- [x] Add a canonical reusable work-item template in the source and consumer installation path.
- [x] Update shared instructions so Markdown is the canonical task-specific narrative and YAML is its compact projection.
- [x] Preserve compatibility with existing task locations, statuses, provenance, ordering, and delivery handoff rules.

### Validation and delivery

- [x] Add regression coverage for template presence, installation, and the Markdown/YAML contract.
- [x] Run generator, installer, wrapper, and static checks relevant to the changed paths.
- [x] Record the resulting convention in project memory.
- [x] Close the task, integrate it into `main`, and remove this worktree after authorization.

## Open questions and blockers

| ID | Question or blocker | Status | Next step |
| --- | --- | --- | --- |
| Q01 | Should the template be installed at `.ai/templates/work-item.md`, or remain mother-local? | Accepted | Keep the source package at `.ai/templates/project/.ai/templates/work-item.md` and install it at the consumer path. |
| Q02 | Which existing YAML keys must remain for compatibility? | Accepted | Preserve lifecycle, branch, worktree, origin, and existing status values; add summary fields without rewriting historical tasks. |

## Findings and investigations

### F01 — The initial source had no dedicated work-item template

- **Status:** Confirmed
- **Observation:** Before this task, `.ai/templates/` contained only the mother extension and the consumer `AGENTS.md` template.
- **Evidence:** `find .ai/templates -maxdepth 5 -print` and `git ls-tree -r --name-only main .ai/templates`.
- **Implication:** The task defined a consumer package path plus a mother-local convenience link, then updated all installers to distribute the consumer copy.

### F02 — Existing task files use a smaller established contract

- **Status:** Confirmed
- **Observation:** Closed work records consistently use `status`, `branch`, and `worktree`, followed by Markdown sections for objective, plan, progress, verification, and completion criteria.
- **Evidence:** `.ai/work/closed/done/20261205_1212_analyses-root-layout.md` and the current task instructions in `.ai/templates/project/AGENTS.md`.
- **Implication:** The new template should improve scanning without requiring historical task rewrites.

## Ideas and alternatives

| ID | Approach | Trade-offs | Disposition |
| --- | --- | --- | --- |
| I01 | Ship `.ai/templates/work-item.md` to consumers and describe it from `AGENTS.md`. | Discoverable and reusable; changes the installed template payload. | Accepted and implemented. |
| I02 | Keep the template only in the mother repository. | Smaller consumer payload; agents may not find it when creating tasks. | Not preferred. |
| I03 | Put the full format only in `AGENTS.md`. | No extra file; instructions become longer and harder to scan. | Retain only as maintenance guidance, not as the sole template. |

## Decisions

### D01 — Treat the proposal as a new work-item contract, not a cosmetic rewrite

- **Decision:** Evaluate the YAML/Markdown split, visual order, checklist, findings, questions, decisions, validation, and activity log as one operational contract.
- **Rationale:** A readable dashboard requires both a template and maintenance rules that keep it current during execution.
- **Alternatives:** Change only headings; rejected because it would preserve ambiguity about canonical content and update behavior.
- **Source:** User conversation and repository inspection.
- **Status:** Accepted for implementation.

## Scope and constraints

**In scope**

- The reusable work-item template and its consumer installation mapping.
- Shared instructions for Markdown-first maintenance and YAML synchronization.
- Regression tests and documentation needed to keep the contract discoverable.

**Out of scope**

- Rewriting all historical closed work records.
- Changing worktree isolation, lifecycle directories, or delivery authorization rules.
- Inventing a parser or automatic YAML/Markdown synchronization mechanism without evidence it is needed.

**Constraints**

- `.ai/work/doing/` must be empty before integration.
- Root `AGENTS.md` is generated from `.ai/templates/project/AGENTS.md` and must not be edited by hand.
- Existing task files and provenance must remain independently resumable.

## Implementation map

| Path or component | Role in this task | State |
| --- | --- | --- |
| `.ai/templates/project/AGENTS.md` | Shared task-maintenance contract | Updated |
| `.ai/templates/work-item.md` | Mother-local convenience link for the task template | Added |
| `.ai/templates/project/.ai/templates/work-item.md` | Installed work-item template source | Added |
| `scripts/install.py` | Copies template files and renders migration guidance | Reused and verified |
| `scripts/copy-install.sh` / `.ps1` | Minimal-install behavior | Updated |
| `scripts/test_install.py` | Regression coverage | Updated |
| `README.md` / `.ai/wiki/gamk.md` | Current source and installation documentation | Updated |

## Acceptance criteria

- [x] A new agent can create a task from a discoverable canonical template without relying on chat history.
- [x] The first part of a work item exposes objective, current state, next action, attention, and checklist progress.
- [x] Markdown is explicitly the canonical human-readable task narrative; YAML remains a compact machine-readable summary.
- [x] Findings, hypotheses, open questions, ideas, decisions, validation evidence, and activity history have distinct homes.
- [x] Existing worktree, lifecycle, provenance, and delivery-boundary rules remain intact.
- [x] Installation and regression tests cover the chosen template path.

## Validation evidence

| Check | Command or evidence | Result |
| --- | --- | --- |
| Repository audit | `rg`, `find`, and `git ls-tree` over templates, scripts, rules, and work records | Passed; established the pre-change absence and compatibility surface |
| Generator | `nix shell nixpkgs#python3 --command python3 scripts/generate_mother_agents.py --check` | Passed |
| Installer tests | `nix shell nixpkgs#python3 --command python3 scripts/test_install.py` | 50 passed |
| PowerShell probes | `nix shell nixpkgs#python3 --command python3 scripts/test_powershell_wrappers.py` | Passed |
| Static checks | `bash -n scripts/install.sh scripts/copy-install.sh`; `git diff --check` | Passed |

## Activity log

Newest entries first.

### 2026-12-05 — Opened the work-item template design task

- **Work:** Created an isolated worktree and audited the current task contract and template distribution.
- **Result:** Confirmed the proposal concerns both a human-facing Markdown dashboard and a machine-facing YAML summary; no dedicated template currently exists in GAMK.
- **Evidence:** Branch `feat/work-item-template`; current base `da605e9`.
- **Remaining:** Commit the isolated implementation and deliver it through the approved route.

### 2026-12-05 — Implemented the Markdown-first work-item contract

- **Work:** Added the reusable template, shared maintenance rules, installer distribution, documentation, and regression coverage.
- **Result:** New consumers receive `.ai/templates/work-item.md`; Markdown carries the operational dashboard while YAML carries the compact summary.
- **Evidence:** 50 installer tests, PowerShell probes, generator check, Bash syntax, and diff checks passed.
- **Remaining:** Integrate commit `a9ef700` into `main` and remove the temporary worktree.

### 2026-12-05 — User authorized integration and consumer update

- **Work:** Received approval to integrate the work-item template and update `~/tmp/gamked-project` after integration.
- **Result:** Delivery can proceed; the consumer update is tracked separately because it includes upgrading its installed schema 3 structure.
- **Evidence:** User instruction in this conversation.
- **Remaining:** Complete integration, update the consumer, and close its existing application task.

## Related resources

- `.ai/templates/project/AGENTS.md` — current shared task-document instructions.
- `.ai/work/closed/done/20261205_1152_completion-handoff-contract.md` — delivery-boundary contract.
- `.ai/wiki/gamk.md` — installer and source architecture.
