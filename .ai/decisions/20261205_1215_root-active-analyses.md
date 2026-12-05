# Decision: keep active analyses at the analyses root

- **Status:** Confirmed by the user in conversation on 2026-12-05.
- **Originating work:** `010_20261205_1212_analyses-root-layout`.
- **Branch/worktree:** `feat/analyses-root-layout` / `.git-worktrees/analyses-root-layout`.
- **Supersedes:** `20261103_1246_flatten-analysis-status.md`.

## Decision

Use root-level active analysis folders and a closed archive:

- `.ai/analyses/<YYYYMMDD_HHMM_slug>/` for each active or paused analysis;
- `.ai/analyses/closed/done/<YYYYMMDD_HHMM_slug>/` for completed analyses; and
- `.ai/analyses/closed/wontdo/<YYYYMMDD_HHMM_slug>/` for abandoned analyses.

Every analysis is a directory with a required `README.md`; supporting evidence and material remain inside that directory. Move the entire directory when its state changes. The execution task remains separate under `.ai/work/` and references the analysis.

## Rationale

Listing `.ai/analyses/` should immediately reveal active analyses. A single `closed/` archive keeps terminal states grouped without hiding work in a `doing/` directory, while preserving the analysis folder as the unit of movement and consultation.

## Consequences

- New installations use structural schema 4 and create `analyses/closed/done` and `analyses/closed/wontdo`.
- Existing schema 2 or 3 consumers require an explicit, user-approved agent-led migration; the installer does not rewrite them automatically.
- The prior flat-state decision remains historical and is superseded by this layout.
