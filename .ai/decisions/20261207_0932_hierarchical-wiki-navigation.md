---
origin: user conversation
work: 20261207_0932_wiki-index-routing-and-slugs
branch: feat/wiki-index-routing
worktree: .git-worktrees/wiki-index-routing
---

# Keep essential wiki references at the root and route specialized topics

## Decision

Consumer wikis use a flat filesystem with a short root `wiki/INDEX.md`. A small wiki lists its content pages directly. As independent subject areas grow, the root keeps essential cross-cutting pages visible and links to focused `INDEX_<topic-slug>.md` files for specialized material. Topic indexes list their pages directly; nested topic indexes are not used. Every content page has exactly one owning index.

Wiki page names use stable, informative lowercase `kebab-case` slugs that describe the specific knowledge in the page. Topic index slugs describe their domain. Avoid timestamps, sequence numbers, and vague names.

The source package provides root-index and topic-index templates in `.ai/templates/` for new and existing consumer projects using the approved install or migration path. Installation does not create generic content pages or a placeholder wiki index. GAMK's own wiki follows the same convention.

## Context and rationale

The previous wiki-index decision required every page to be cataloged directly in the root. That works for a small wiki but makes readers scan unrelated subjects as the wiki grows. Essential links need to remain visible while specialized topics become lazy-load routes.

Stable descriptive filenames improve direct discovery in a flat directory and make index descriptions and links more useful to both people and agents.

## Supersedes

- Supersedes the root-only listing requirement in `.ai/decisions/20261205_1145_wiki-index-contract.md`. Its requirements to maintain accurate relative links and update the owning index with structural or scope changes remain in force.

## Consequences

- The shared consumer instructions and templates define the root/sub-index routing and slug format.
- Both full and Python-free copy installers distribute the two wiki index templates.
- The installed structural schema advances from 5 to 6. Existing consumers are not rewritten automatically; schema 5 migration preserves pages and filenames and requires user approval for index reorganization or renames.
- The previous broad GAMK wiki page is split into focused, descriptively named pages and cataloged by the same pattern.


## Superseded schema assignment

The original plan assigned this wiki change to schema 6. Parallel changes were later integrated as schema 7, and this wiki contract now advances the combined structure to schema 8. The navigation and slug rules remain in effect; only the schema number and migration boundary are superseded by [the schema 8 decision](20261207_1022_schema8-wiki-navigation.md).
