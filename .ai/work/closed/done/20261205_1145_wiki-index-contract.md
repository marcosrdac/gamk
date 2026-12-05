---
status: done
branch: feat/wiki-index-contract
worktree: .git-worktrees/wiki-index-contract
origin: user conversation
---

# Establish the wiki index contract

## Objective

Make the repository's wiki discoverable through a maintained `.ai/wiki/INDEX.md` and make the shared agent instructions explicit about when that index must be updated. Clarify the existing analysis-directory contract only if it is needed to avoid ambiguity while addressing the index request.

## Plan

1. Add the initial wiki index and catalog the existing wiki page.
2. Update the canonical shared `AGENTS.md` template with the wiki-index contract and any necessary analysis wording.
3. Regenerate the mother `AGENTS.md` through the prescribed workflow.
4. Update repository documentation and regression assertions affected by the contract.
5. Run the generator check, tests, formatting checks, and review the complete diff.
6. Record the result in the task, log, and wiki as appropriate.

## Progress

- Inspected the current `.ai/` structure, rules, workflows, indexes, template, generated instructions, README, wiki, installer, and regression tests.
- Confirmed that `.ai/wiki/INDEX.md` is missing; only local `rules/` and `skills/` indexes currently exist.
- Created isolated branch/worktree for this task.
- Added `.ai/wiki/INDEX.md` with a catalog of the current wiki page and maintenance guidance.
- Updated the canonical consumer template, generated mother instructions, README, and regression tests.
- Chose a targeted maintenance rule: structural/title/scope changes update the index in the same change; routine wording edits only require revalidation.

## Relevant history and decisions

- The shared consumer template is authoritative; root `AGENTS.md` must be generated from it plus the mother extension.
- Analysis lifecycle is currently flat: `analyses/doing/`, `analyses/done/`, and `analyses/wontdo/`, with one directory and required `README.md` per analysis.

## Verification

- `nix shell nixpkgs#python3 --command python3 scripts/generate_mother_agents.py --check`: passed.
- `nix shell nixpkgs#python3 --command python3 scripts/test_install.py`: 46 tests passed.
- `git diff --check`: passed.

## Next action

Commit the completed task on this branch and await explicit authorization before integrating it into `main`.

## Completion criteria

- `.ai/wiki/INDEX.md` exists and accurately catalogs current wiki pages.
- Shared instructions explicitly define the index, its maintenance triggers, and the distinction between content edits and catalog changes.
- Generated `AGENTS.md` is current and parity remains intact.
- Relevant README/wiki/test references are synchronized.
- Verification passes and the task is closed in `.ai/work/closed/done/` before integration.
