# Decision: Make work items Markdown-first

- **Status:** Confirmed direction from the user's proposal; implemented on `feat/work-item-template` pending delivery.
- **Originating work:** `010_20261205_1237_markdown-first-work-items`.
- **Branch/worktree:** `feat/work-item-template` / `.git-worktrees/work-item-template`.

## Decision

Work-item YAML frontmatter is a compact machine-readable projection used for lifecycle routing and quick resumption. The Markdown body is the canonical human-readable execution record and must carry the operational checklist, current state, open questions, findings, ideas, decisions, scope, implementation map, acceptance criteria, validation evidence, activity log, and related resources.

New consumers receive `.ai/templates/work-item.md`. Existing work items remain valid and are not rewritten automatically; agents should migrate or improve them opportunistically when they next work on them.

## Rationale

Long-running tasks need an external memory that can be scanned quickly without reconstructing a chat. Separating YAML projection from Markdown narrative avoids putting detailed investigation and history into machine-oriented fields while preserving reliable routing metadata.

## Consequences

- The shared `AGENTS.md` contract explains the YAML/Markdown division and maintenance duties.
- The template uses a visible overview, checked work checklist, distinct evidence/interpretation sections, explicit questions and decisions, and newest-first activity history.
- Full Python installation and the Python-free Bash/PowerShell installers distribute the template.
- This additive template payload does not require a structural schema increment; source-commit divergence and the normal explicit update flow identify newer content.
- Historical task files retain their existing layout and provenance.
