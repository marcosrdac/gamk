---
origin: user conversation
work: 20261205_1145_wiki-index-contract
branch: feat/wiki-index-contract
worktree: .git-worktrees/wiki-index-contract
---

# Maintain a navigable wiki index

## Decision

The project wiki uses `.ai/wiki/INDEX.md` as its navigation entrypoint and catalog. Every wiki page must have one concise entry with a relative link and a description of its scope.

Update the index in the same change when a page is created, renamed, moved, removed, or its title or scope changes. A routine wording correction does not require an index diff when the existing catalog entry remains accurate, but the index must be rechecked.

## Context

The wiki was documented as a living knowledge base, but it had no explicit index file or maintenance contract. That made navigation and completeness dependent on directory scanning.

## Rationale

An explicit catalog gives agents and humans a stable starting point while avoiding unnecessary churn for edits that do not change a page's identity or scope.

## Consequences

- New wiki pages require an index entry before the change is complete.
- The index is not itself cataloged as a content page.
- The generated and shared agent instructions now direct readers to the index first.
