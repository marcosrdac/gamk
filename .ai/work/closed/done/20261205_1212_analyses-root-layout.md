---
status: done
branch: feat/analyses-root-layout
worktree: .git-worktrees/analyses-root-layout
origin: user conversation
---

# Simplify the analysis directory layout

## Objective

Change the canonical analysis structure so active analyses are visible directly under `.ai/analyses/`, while completed and abandoned analysis folders move under `.ai/analyses/closed/done/` and `.ai/analyses/closed/wontdo/`. Make the folder-per-analysis and required-`README.md` contract explicit and synchronize all installed-structure references.

## Plan

1. Audit current analysis content, installer paths, schema/provenance, templates, documentation, tests, and historical migration references.
2. Update the shared `AGENTS.md` template and regenerate the mother root instructions.
3. Update installers, wrappers, schema, tests, README, wiki, and migration guidance where the live contract requires it.
4. Move existing source analyses as complete folders, preserving contents and correcting links.
5. Validate direct active visibility, closed destinations, stale live references, generator parity, and test behavior.
6. Record the analysis-layout decision, flat-decisions clarification, skills-packaging decision, implementation logs, and delivery handoff; integrate and clean the worktree after explicit authorization.

## Progress

- Created an isolated worktree and branch from the current `main`.
- Confirmed the source initially had empty lifecycle directories and two completed analyses under the old `analyses/done/` path.
- Read the applicable mother rules, parity skill, structural guidance, and instruction-generation workflow.
- Updated the shared analysis contract, generated root instructions, installer paths, Bash/PowerShell wrappers, schema/provenance, README, wiki, migration prompt, tests, and current references.
- Moved both existing analysis folders intact to `.ai/analyses/closed/done/` and corrected their relative links; no active analyses existed to move to the root.
- Audited the decision contract and confirmed that its existing files are flat; added explicit documentation and regression coverage prohibiting nested decision directories.
- Audited the skills contract, moved the three mother-local skills into folders with `SKILL.md`, updated `skills/INDEX.md` and references, and raised the structural schema to 5 with explicit migration guidance.
- Verified the generated instructions, installer guidance, source skill catalog, Bash/PowerShell wrappers, and full validation suite; commit `661ad6d` contains the isolated implementation.

## Relevant history and decisions

- The pre-change source used schema 3 and flat analysis paths; the analysis migration introduced schema 4 and the skills packaging change introduces schema 5.
- The user supplied the desired root-active plus `closed/{done,wontdo}` layout and requested preservation of analysis folders.
- An unrelated active worktree `.git-worktrees/apply-gamk-gamked-project` must remain untouched.

## Next action

Integrate commit `661ad6d` into `main`, rerun post-integration validation, then remove this merged worktree and branch without touching the unrelated active worktree.

## Verification

- `nix shell nixpkgs#python3 --command python3 scripts/generate_mother_agents.py --check`: passed.
- `nix shell nixpkgs#python3 --command python3 scripts/test_install.py`: 49 tests passed after the decisions-flat and skills-folder clarifications.
- `nix shell nixpkgs#python3 --command python3 scripts/test_finish_worktree.py`: 4 tests passed.
- `nix shell nixpkgs#python3 --command python3 scripts/test_powershell_wrappers.py`: all NixOS/PowerShell probes passed.
- `bash -n scripts/install.sh scripts/copy-install.sh`: passed.
- `git diff --check`: passed.
- Relative links from moved analysis READMEs resolve; no live installer/template/schema references to the old lifecycle paths remain.
- Every mother-local skill is a directory with `SKILL.md`; no loose skill Markdown files remain directly under `.ai/skills/`.
- The Python installer and Bash/PowerShell copy wrappers document and preserve `skills/` as a container; they do not generate mother-local skills in consumer projects.

## Completion criteria

- Active analyses are represented as direct child folders of `.ai/analyses/`.
- Closed and abandoned analyses are complete folders under `.ai/analyses/closed/done/` or `.ai/analyses/closed/wontdo/`.
- Every analysis folder has a required `README.md`; no analysis is a loose Markdown file.
- `skills/` is a container of skill directories; every skill has a required `SKILL.md`, and `skills/INDEX.md` is synchronized as its catalog.
- Installers, schema/provenance, templates, documentation, tests, and migration guidance agree with the new layout.
- Existing analysis contents are preserved and moved as whole folders.
- Validation passes, the task is delivered through the approved integration route, and the completed worktree is removed without touching unrelated worktrees.
