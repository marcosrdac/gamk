# Decision: package project skills as folders

- **Status:** Confirmed by the user in conversation on 2026-12-05.
- **Originating work:** `010_20261205_1212_analyses-root-layout`.
- **Branch/worktree:** `feat/analyses-root-layout` / `.git-worktrees/analyses-root-layout`.

## Decision

Each project-local skill is a directory directly under `.ai/skills/`, named `YYYYMMDD_HHMM_<slug>/`, with a required `SKILL.md` entrypoint. Optional references, scripts, assets, and other support files stay inside that skill directory. `.ai/skills/INDEX.md` catalogs the skill directories and is not itself a skill.

Loose Markdown files directly under `.ai/skills/` are not skills; existing flat files require an explicit migration that preserves their content and any related material.

## Context

The previous contract described skills as `skills/<timestamp>_<slug>.md`, while common agent skill conventions package each skill as a directory with `SKILL.md`. The source repository still had three mother-local skills as loose files.

## Rationale

Folder packaging gives each skill a stable entrypoint and a safe home for supporting resources, matching the conventions used by modern agent skill loaders and avoiding a flat directory that cannot express skill-local assets.

## Consequences

- New installations use structural schema 5.
- Existing schema 4 consumers require an explicit agent-led migration from flat skill files to skill directories; the installer does not rewrite them automatically.
- The mother-local skills and index now use the folder/`SKILL.md` format.
