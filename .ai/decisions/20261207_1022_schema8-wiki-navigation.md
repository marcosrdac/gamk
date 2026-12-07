---
status: accepted
origin: User-authorized stacked integration
work: 20261207_0932_wiki-index-routing-and-slugs
related_work:
  - .ai/work/010_20261207_0932_wiki-index-routing-and-slugs.md
related_decisions:
  - .ai/decisions/20261207_1013_schema7_combined-structure.md
  - .ai/decisions/20261207_0932_hierarchical-wiki-navigation.md
---

# Use schema 8 for wiki routing and index templates

## Decision

Schema 8 adds the wiki navigation contract and index templates to the combined schema 7 structure. The schema 7 contract already includes root-level active work and forms, the analysis lifecycle, and procedures packaged inside skills. Schema 8 adds flat wiki pages with informative slugs, a concise root INDEX.md for essential cross-cutting references, and optional one-level INDEX_<topic-slug>.md catalogs for specialized areas. It installs the root-index and topic-index templates.

Existing schema 7 consumers retain their wiki files and filenames. Migration is agent-led and requires user approval. The agent reviews the existing root index, routes specialized groups when useful, keeps each content page in exactly one index, installs the two templates, and updates provenance to schema 8 only when all approved changes are complete. Existing page renames remain a separate explicit change.

## Rationale

Schema numbers describe the complete installed contract. Schema 7 already represents the two parallel root-work/forms and workflow-to-skills changes. Reusing schema 7 for a further consumer-facing wiki template and routing change would make existing schema 7 installations appear structurally current without that contract. Schema 8 keeps the migration discoverable and non-destructive.

## Consequences

- The source manifest, installer, README, wiki, and regression checks declare schema 8.
- Schema 7 migration guidance focuses on wiki templates and index routing.
- Schemas 6 and earlier apply all relevant prior migration steps after inspecting the actual consumer tree.
- Existing content, links, and filenames are preserved unless the user approves a specific reorganization or rename.
- The prior decision to move from schema 5 to 6 for wiki routing is superseded; schema 7 remains the combined work/forms and skills structure.

## Related decisions

- [Combined schema 7 structure](20261207_1013_schema7_combined-structure.md)
- [Wiki navigation model](20261207_0932_hierarchical-wiki-navigation.md)
