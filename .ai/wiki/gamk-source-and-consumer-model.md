# GAMK source and consumer model

GAMK (Git Agent Memory Kit) is both a maintained project and the canonical source package for installing a reusable `.ai/` memory structure into consumer projects. Shared consumer instructions and templates live in the source template package; mother-only maintenance material stays in this repository.

## Shared files and generated instructions

- `.ai/templates/project/AGENTS.md` is the canonical source for consumer instructions.
- `.ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py` builds this repository's root `AGENTS.md` from the shared template plus `.ai/templates/mother-AGENTS.extensions.md`. Never edit generated root instructions by hand.
- `.ai/templates/project/.ai/templates/` contains consumer templates. The full installer copies this package recursively; the Python-free copy installers explicitly copy the supported work-item and wiki index templates.
- Mother-only rules and skill packages live under this repository's `.ai/` and are not installed into consumers. Repeatable procedures are packaged with the applicable skills, rather than maintained in a separate `workflows/` category.

## Source and consumer global links

This repository tracks `.ai/global` as a relative symlink to `../global`. A consumer receives a local absolute `.ai/global` symlink to this source checkout; it is machine-specific and should not be committed. Local installation intentionally omits the link.

## Work tracking and delivery

Every substantive activity has a work item directly under `.ai/work/`; task files remain active there until their implementation, verification, and delivery boundary are complete. GAMK has no `dev` branch; the current route is direct integration into `main` after explicit authorization. A verified change in an isolated worktree is an intermediate state. Follow the [worktree cleanup skill](../skills/20261102_2321_finish-completed-worktree/SKILL.md) after authorized integration, and preserve the worktree if its safety checks fail.

## Related references

- [Consumer installation and migration](INDEX_consumer-installation-and-migration.md) — consumer install modes, safety boundaries, and approved upgrades.
- [Wiki navigation decision](../decisions/20261207_0932_hierarchical-wiki-navigation.md) — why essential pages stay visible while specialized subjects use topic indexes.
- [Schema 8 decision](../decisions/20261207_1022_schema8-wiki-navigation.md) — how the wiki change fits the complete installed structure.
- [Schema 9 decision](../decisions/20261207_1053_inbox-analysis-form-lifecycle.md) — why response-pending artifacts use a temporary inbox and completed forms live with their originating analysis.
- [README installation guide](../../README.md#install-gamk-into-another-project) — user-facing commands and setup.
- [Instruction parity skill](../skills/20261102_2005_agents-parity/SKILL.md) — changing shared or mother instructions.
- [Skills decision](../decisions/20261207_0941_skills-own-procedures.md) — why procedures and specialized guidance share skill packages.
