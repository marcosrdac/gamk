---
status: done
branch: task/update-updated-timestamp
worktree: .git-worktrees/update-updated-timestamp
origin: user conversation
objective: Require full work-item `updated` timestamps, remove redundant instructions, and define a flat wiki with proactive topic sub-indexes.
summary: Timestamp format, redundancy cleanup, and flat wiki/index guidance are validated; user authorized pushing the integrated main branch.
next_action: none
updated: 2026-12-07_09:22
progress:
  completed: 12
  total: 12
blockers: []
related_work: []
---

# Require full work-item timestamps and remove duplicate guidance

> **Status:** `done` · **Updated:** `2026-12-07_09:22` · **Progress:** `12/12`

## Overview

**Objective:** Require work-item `updated` timestamps to include date and 24-hour time in `YYYY-MM-DD_HH:MM` format, remove redundant instructions, and define a flat wiki with proactive topic sub-indexes.

**Motivation:** Date-only metadata does not distinguish updates made on the same day, and duplicated instructions make the canonical rules longer without adding behavior.

**Current state:** The timestamp rule, redundancy cleanup, and flat wiki with global and topic indexes are in the canonical template. Generated `AGENTS.md` passes parity and whitespace checks. The user authorized pushing the integrated `main` branch; this task is being closed immediately before the fast-forward and final delivery sequence required by the repository workflow.

**Next action:** None. The approved delivery workflow now fast-forwards, updates the consumer installation, pushes `main`, and removes this worktree.

**Attention required:** None; the user authorized push.

## Work checklist

### Investigation

- [x] Read applicable maintenance and AGENTS parity rules, workflow, and skill.
- [x] Search templates, instructions, and scripts for `updated` format or consumers.
- [x] Review shared instructions for repeated rules after the user flagged a redundant analysis-move sentence.

### Implementation

- [x] Set the YAML and visible Markdown `Updated` placeholders to `YYYY-MM-DD_HH:MM`.
- [x] State that the timestamp is 24-hour time and must be refreshed with meaningful task changes.
- [x] Consolidate repeated instructions about moving completed analyses and tracking their work items.
- [x] Consolidate repeated work-item completion and worktree handoff guidance.
- [x] Define the flat wiki layout and the roles of `INDEX.md` and `INDEX_<slug>.md`.
- [x] State when to proactively split a large or mixed-scope index into topic sub-indexes and how to keep links/catalogs consistent.
- [x] Regenerate root `AGENTS.md` from the canonical consumer template.

### Validation and delivery

- [x] Run generator and `--check`; inspect parity and whitespace diff without running tests.
- [x] Close this task immediately before the authorized fast-forward; update the consumer installation, push `main`, and remove the clean worktree.

## Findings and investigations

### F01 — The date-only format is in the two instruction sources

- **Status:** Confirmed
- **Observation:** The task template uses `updated: YYYY-MM-DD` and repeats the date-only value in the visible `Updated` line; the consumer instruction example also uses a date only.
- **Evidence:** `.ai/templates/project/.ai/templates/work-item.md` and `.ai/templates/project/AGENTS.md`.
- **Implication:** Update the shared template and instructions, then regenerate the mother root file.

### F02 — No automation parses `updated`

- **Status:** Confirmed
- **Observation:** Repository search found no scripts or validators consuming this field.
- **Evidence:** Search across `scripts/`, templates, rules, workflows, and project documentation.
- **Implication:** This is a documentation/template format change; no parser migration is needed.

### F03 — Analysis and delivery rules repeat across nearby sections

- **Status:** Confirmed
- **Observation:** The analysis section repeated the whole-directory move and task-link rules; the worktree close-before-merge timing and test verification also appeared in both the setup text and procedure; the decisions section repeated its flat-directory rule in the supersession clause.
- **Evidence:** `.ai/templates/project/AGENTS.md` around the worktree lifecycle, execution protocol, relationship overview, analyses section, and decisions section.
- **Implication:** Keep each operational rule once at its authoritative location; preserve high-level summaries only when they add navigation rather than repeat a procedure.

### F04 — Wiki guidance only supports a single index

- **Status:** Confirmed
- **Observation:** Current shared instructions require every page to be listed directly in `wiki/INDEX.md`, with no sub-index naming, flatness rule, or split criteria.
- **Evidence:** The `## 5. Wiki` section of `.ai/templates/project/AGENTS.md`.
- **Implication:** Replace the single-index catalog rule with a flat page/index layout and an explicit global-index plus topic-subindex contract.

## Decisions

### D01 — Use `YYYY-MM-DD_HH:MM`

- **Decision:** Store the date and 24-hour time together, separated by an underscore, in both YAML and the visible Markdown `Updated` line.
- **Rationale:** This follows the user's explicit request and distinguishes multiple task updates on one day.
- **Alternatives:** Keep date-only metadata; not selected.
- **Source:** User.
- **Status:** Accepted.

### D02 — Remove repeated instructions while preserving the rule

- **Decision:** Consolidate duplicate analysis-move, work-item tracking, and task-completion wording in the canonical shared instructions.
- **Rationale:** The user pointed out that the rule to move the whole analysis directory already made the README-specific sentence redundant and requested a check for more cases.
- **Alternatives:** Leave the restatement as reinforcement; not selected where it repeats the same action without adding a condition.
- **Source:** User.
- **Status:** Accepted.

### D03 — Keep wiki files flat and organize navigation through index files

- **Decision:** Keep every wiki page and index file directly under `wiki/`. Use `INDEX.md` as the global entrypoint and `INDEX_<slug>.md` for focused topics. Give each page one owning index; proactively split indexes when agents cannot scan them quickly or when topic groups are not relevant together.
- **Rationale:** This keeps the wiki's file layout simple while letting agents load only the relevant catalog and pages.
- **Alternatives:** Put topic pages in subdirectories or list all pages in the global index; not selected.
- **Source:** User.
- **Status:** Accepted and implemented in the isolated worktree.

## Scope and constraints

**In scope**

- The canonical shared AGENTS template, work-item template, generated root `AGENTS.md`, and a source log.
- The flat wiki directory and hierarchical index instructions.

**Out of scope**

- Changing task filename timestamps or activity-log headings.
- Adding or running tests; no code consumes this field.
- Rewriting historical closed task records or removing overview diagrams that only summarize the directory structure.

**Constraints**

- Do not hand-edit generated root `AGENTS.md`.
- Keep consumer and mother shared instructions aligned.

## Implementation map

| Path or component | Role in this task | State |
| --- | --- | --- |
| `.ai/templates/project/.ai/templates/work-item.md` | Canonical work-item template | Updated |
| `.ai/templates/project/AGENTS.md` | Shared maintenance contract and example | Updated |
| `AGENTS.md` | Generated mother instructions | Regenerated |

## Acceptance criteria

- [x] Both template placeholders use `YYYY-MM-DD_HH:MM`.
- [x] Shared instructions require a 24-hour time and refreshing `updated` alongside meaningful task changes.
- [x] Redundant analysis-move and task-delivery wording is consolidated without weakening the rules.
- [x] Wiki pages and indexes are flat; the global index links focused `INDEX_<slug>.md` sub-indexes and each page has one owning index.
- [x] Agents are instructed to split large or mixed-scope indexes proactively to avoid loading irrelevant entries.
- [x] Generated `AGENTS.md` matches the shared template plus mother extension.
- [x] User authorized push; the task is closed immediately before fast-forwarding, consumer update, push, and worktree cleanup.

## Validation evidence

| Check | Command or evidence | Result |
| --- | --- | --- |
| Generator | `nix shell nixpkgs#python3 --command python3 scripts/generate_mother_agents.py` | Passed; root file regenerated after the cleanup |
| Generator parity | `nix shell nixpkgs#python3 --command python3 scripts/generate_mother_agents.py --check` | Passed; root `AGENTS.md` is up to date |
| Whitespace | `git diff --check` | Passed |

## Activity log

### 2026-12-07 — Audited and consolidated repeated guidance

- **Work:** After the user flagged the sentence about moving an analysis with its README, reviewed related rules in the shared instructions.
- **Result:** Removed the README-specific move sentence and duplicate analysis-to-work tracking bullet; consolidated close-before-merge timing, test-verification wording, task-tracking summary, and decision-folder wording at their primary locations. Kept directory maps as structural summaries.
- **Evidence:** Source template review around the analyses section, repository-memory relationship, and worktree handoff/completion rules.
- **Remaining:** Await the user's delivery choice; if direct integration is approved, close the task and continue the fast-forward, installation update, and cleanup workflow.

### 2026-12-07 — Defined the flat wiki and topic sub-indexes

- **Work:** Replaced the single-index rule with a flat file layout, a global `INDEX.md`, and topic `INDEX_<slug>.md` catalogs.
- **Result:** The global index links sub-indexes and uncategorized pages; each page has one owning index. Agents are told to split indexes proactively when a quick scan fails or topics are not relevant together.
- **Evidence:** Generated `AGENTS.md`; generator parity and whitespace checks passed.
- **Remaining:** Await the user's choice on direct integration, then update the consumer installation and clean up the worktree if approved.

### 2026-12-07 — Changed the timestamp format

- **Work:** Updated the work-item template and shared maintenance guidance to use `YYYY-MM-DD_HH:MM` in 24-hour time; regenerated root `AGENTS.md`.
- **Result:** The YAML field and visible `Updated` line now use the same full timestamp format.
- **Evidence:** Generator completed successfully.
- **Remaining:** Close this task, record the source change, integrate, and clean up the worktree.

### 2026-12-07 — Verified generated instruction parity

- **Work:** Ran the generator check, whitespace check, and inspected the changes to the consumer template, shared instructions, and generated root file.
- **Result:** Generator reports the root file is up to date; only the intended timestamp placeholders and maintenance guidance changed.
- **Evidence:** `generate_mother_agents.py --check` and `git diff --check` passed.
- **Remaining:** The repository workflow will fast-forward this branch and remove its clean worktree; implementation work is complete.

### 2026-12-07 — Located the date-only placeholders

- **Work:** Read the parity skill and applicable maintenance workflow; searched the templates, instructions, and scripts.
- **Result:** Found date-only examples in the work-item template and shared AGENTS text; no parser depends on the value.
- **Evidence:** `rg` search; relevant paths recorded above.
- **Remaining:** Update both sources, regenerate root AGENTS, validate, and integrate.

## Related resources

- `.ai/workflows/20261102_2200_update-agent-instructions.md`
- `.ai/skills/20261102_2005_agents-parity/SKILL.md`
