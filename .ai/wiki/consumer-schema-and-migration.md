# Consumer schema and migration

`.ai/global-manifest.json` records the `gamk-consumer` format, installation mode, structural schema, credential-free source URL when available, and full source commit. It does not store the machine-specific absolute path used by `.ai/global`. The source schema is declared in `global/manifest.json` and enforced by `scripts/install.py`.

For compatibility, the installer still recognizes the previous `git-ai-global-source`, `git-ai-global-consumer`, and `git-ai-global` identifiers. New installations write GAMK identifiers.

## Current installed structure

Schema 9 contains the schema 8 work, analysis, skills, and wiki navigation model, and uses a temporary inbox for user-response artifacts:

- Active or paused work items are Markdown files directly under `.ai/work/`; planned, pooled, and closed items stay in their respective subdirectories.
- Artifacts actively awaiting a user response live directly under `.ai/inbox/`; each links to its originating analysis. Move the artifact into that analysis and organize it by purpose when the interaction ends. Forms being prepared or pending are flat Markdown files with YAML `status: creating | pending`; every form references an analysis, and the same file moves to its analysis's `forms/` subdirectory with `status: answered` after the user explicitly finishes. There is no top-level `.ai/forms/` directory or inbox answered archive.
- Active analyses are folders directly under `.ai/analyses/`; completed or abandoned folders are under `closed/done/` or `closed/wontdo/`. Every analysis folder has a required `README.md`.
- An analysis may contain a `forms/` directory for answered forms that belong to it. Create the analysis and its `README.md` before drafting a form when no originating analysis exists.
- Project-local skills are directories with a required root `SKILL.md`, cataloged in `.ai/skills/INDEX.md`. Skill-specific scripts, tests, and supporting material belong inside that skill folder. There is no separate `workflows/` category.
- Decisions are flat Markdown files directly under `.ai/decisions/`.
- The wiki is flat. When it has pages, `.ai/wiki/INDEX.md` is required; it keeps essential cross-cutting pages visible and links focused `INDEX_<topic-slug>.md` indexes for specialized areas. Each content page has one owning index and a specific, informative, stable lowercase kebab-case filename.
- `.ai/templates/wiki-index.md` and `.ai/templates/wiki-topic-index.md` help create useful indexes. Installation does not create generic wiki pages or a placeholder index.
- New date- or slug-based artifacts normally use three to six descriptive lowercase kebab-case words; the slug should identify the subject without relying on the timestamp.

## Deliberate upgrades

Existing consumers with schemas 2–8 are not rewritten automatically. An agent compares the recorded schema and source with the actual project tree, explains each required change, preserves all project content, and asks the user to approve structural changes. Provenance changes to schema 9 only after the approved migration is complete.

Schema 8 consumers need the inbox-and-analysis forms migration: move creating and pending forms to `.ai/inbox/`, and move answered forms into their originating analysis folders. Preserve filenames, responses, YAML, links, and unrelated content; create a named analysis with a required README if an answered form has no existing origin, documenting any reconstructed context and uncertainty. Inspect collisions and never overwrite either artifact. Remove old directories only when empty after review.

Schema 7 consumers also need the schema 8 wiki migration, which installs the two wiki templates and reviews index routing. Preserve all page names, contents, and links; reorganize index ownership only with approval. Renaming existing pages is a separate explicit change. Consumers older than schema 7 may need the applicable work/forms and procedure-to-skill migrations as well.

Schemas 6 and earlier may also need earlier work/forms or procedure-to-skill migrations. For example, schema 6 uses root-level active work and forms but may still have a `workflows/` directory. Inspect the actual files, preserve legacy procedures and support material, and reconcile them into matching or dedicated skills only after approval. Schema 5 and earlier may need both those steps. Resolve filename collisions deliberately; never discard or overwrite existing context.

See the [structural-upgrade skill](../skills/20261102_2005_structural-upgrade/SKILL.md), the [schema 7 decision](../decisions/20261207_1013_schema7_combined-structure.md), the [schema 8 decision](../decisions/20261207_1022_schema8-wiki-navigation.md), and the [schema 9 decision](../decisions/20261207_1053_inbox-analysis-form-lifecycle.md) for the rationale and review procedure.
