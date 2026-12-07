# Consumer schema and migration

`.ai/global-manifest.json` records the `gamk-consumer` format, installation mode, structural schema, credential-free source URL when available, and full source commit. It does not store the machine-specific absolute path used by `.ai/global`. The source schema is declared in `global/manifest.json` and enforced by `scripts/install.py`.

For compatibility, the installer still recognizes the previous `git-ai-global-source`, `git-ai-global-consumer`, and `git-ai-global` identifiers. New installations write GAMK identifiers.

## Current installed structure

Schema 8 contains the schema 7 work, forms, analysis, and skills layout plus the wiki navigation model:

- Active or paused work items are Markdown files directly under `.ai/work/`; planned, pooled, and closed items stay in their respective subdirectories.
- Creating and pending forms are files directly under `.ai/forms/` and are distinguished by YAML `status`; answered forms are under `.ai/forms/answered/`.
- Active analyses are folders directly under `.ai/analyses/`; completed or abandoned folders are under `closed/done/` or `closed/wontdo/`. Every analysis folder has a required `README.md`.
- Project-local skills are directories with a required root `SKILL.md`, cataloged in `.ai/skills/INDEX.md`. Skill-specific scripts, tests, and supporting material belong inside that skill folder. There is no separate `workflows/` category.
- Decisions are flat Markdown files directly under `.ai/decisions/`.
- The wiki is flat. When it has pages, `.ai/wiki/INDEX.md` is required; it keeps essential cross-cutting pages visible and links focused `INDEX_<topic-slug>.md` indexes for specialized areas. Each content page has one owning index and a specific, informative, stable lowercase kebab-case filename.
- `.ai/templates/wiki-index.md` and `.ai/templates/wiki-topic-index.md` help create useful indexes. Installation does not create generic wiki pages or a placeholder index.

## Deliberate upgrades

Existing consumers with schemas 2–7 are not rewritten automatically. An agent compares the recorded schema and source with the actual project tree, explains each required change, preserves all project content, and asks the user to approve structural changes. Provenance changes to schema 8 only after the approved migration is complete.

Schema 7 consumers already have root-level active work and forms, the analysis layout, and skill-packaged procedures. Their schema 8 migration adds the two wiki templates and reviews the index routing. Preserve all page names, contents, and links; reorganize index ownership only with approval. Renaming existing pages is a separate explicit change.

Schemas 6 and earlier may also need earlier work/forms or procedure-to-skill migrations. For example, schema 6 uses root-level active work and forms but may still have a `workflows/` directory. Inspect the actual files, preserve legacy procedures and support material, and reconcile them into matching or dedicated skills only after approval. Schema 5 and earlier may need both those steps. Resolve filename collisions deliberately; never discard or overwrite existing context.

See the [structural-upgrade skill](../skills/20261102_2005_structural-upgrade/SKILL.md), the [schema 7 decision](../decisions/20261207_1013_schema7_combined-structure.md), and the [schema 8 decision](../decisions/20261207_1022_schema8-wiki-navigation.md) for the rationale and review procedure.
