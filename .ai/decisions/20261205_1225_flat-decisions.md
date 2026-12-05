# Decision: keep decisions flat

- **Status:** Confirmed by the user in conversation on 2026-12-05.
- **Originating work:** `010_20261205_1212_analyses-root-layout`.
- **Branch/worktree:** `feat/analyses-root-layout` / `.git-worktrees/analyses-root-layout`.

## Decision

Every decision is a single Markdown file directly under `.ai/decisions/`, named `YYYYMMDD_HHMM_<slug>.md`. The directory has no lifecycle, status, topic, or other nested subdirectories.

Superseded decisions remain in the same flat directory and identify the newer decision in their content. Lifecycle organization belongs to `.ai/work/` and `.ai/analyses/`, not `.ai/decisions/`.

## Context

A consumer project created `.ai/decisions/closed/done/`, revealing that the existing filename convention and tree diagram implied flatness but did not explicitly prohibit nested decision directories.

## Rationale

Decisions are durable historical commitments, not tasks or analyses with an active/closed lifecycle. Keeping them flat makes the complete decision record immediately discoverable and prevents state folders from obscuring or fragmenting the rationale history.

## Consequences

- New decisions must be created directly in `.ai/decisions/`.
- Existing nested decision folders are a structural divergence; preserve them until an explicit migration is approved rather than silently moving or deleting content.
- The shared instructions, README, wiki, generated root instructions, and regression tests now state and check the flat contract.
