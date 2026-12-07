---
status: accepted
origin: user conversation
related_work:
  - .ai/work/010_20261207_0936_root-active-work-and-forms.md
related_decisions:
  - .ai/decisions/20261102_2324_worktree-lifecycle.md
  - .ai/decisions/20261205_1152_completion-handoff-contract.md
  - .ai/decisions/20261102_2246_direct-main-integration.md
---

# Keep active work and open forms at their container roots

## Decision

Active and paused work items are Markdown files directly under `.ai/work/`, named `<ORDER>_<YYYYMMDD>_<HHMM>_<slug>.md`. Planned items remain under `next/`, pooled work under `pool/`, and completed or abandoned items under `closed/{done,wontdo}/`.

Forms being created or awaiting user input are Markdown files directly under `.ai/forms/`. Their YAML `status` distinguishes `creating` from `pending`; answered forms remain under `.ai/forms/answered/`. No `doing/`, `creating/`, or `pending/` state directories are part of the new layout.

## Context and rationale

State directories hid the work and forms that agents most often need to inspect. Listing each container root should reveal its current items immediately, consistent with the active-analysis layout.

The worktree cleanup invariant now checks that no active or paused task files remain directly under `.ai/work/`. Closing a form changes its YAML status to `answered` and moves it to the archive; changing a form from `creating` to `pending` updates status in place.

## Migration

Schema 5 consumers may migrate to schema 6 only through an agent-led, user-approved change. Preserve every task and form, move files without overwriting collisions, reconcile each form's YAML status with its former state, and update provenance only after the approved migration is complete.

## Relationship to earlier decisions

This updates the work-item path referenced by the worktree lifecycle decision above and the old `.ai/work/doing/` references in the completion-handoff and direct-main-integration decisions. Their integration and cleanup safeguards remain in effect; only the active-task path and empty-work-area invariant are superseded. Historical records remain unchanged.
