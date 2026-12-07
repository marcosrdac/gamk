---
status: done
branch: feat/root-active-work-and-forms
worktree: .git-worktrees/root-active-work-and-forms
origin: user conversation
objective: Put active and paused work items and creating/pending forms directly in their container roots, with instructions and tooling that enforce and migrate the layout.
summary: Root work/forms layout and parallel-worktree independence guidance are implemented and verified; this task is closed for its authorized integration into main.
next_action: none
updated: 2026-12-07_10:02
progress:
  completed: 9
  total: 9
blockers: []
related_work: []
---

# Show active work and forms at their container roots

> **Status:** `done` · **Updated:** `2026-12-07_10:02` · **Progress:** `9/9`

## Overview

**Objective:** Make active/paused work files and creating/pending form files immediately visible in `.ai/work/` and `.ai/forms/`, while retaining `next/`, work pools, `closed/`, and `answered/`.

**Motivation:** State subdirectories hide current work and forms from a quick listing, unlike the direct-root layout already chosen for active analyses.

**Current state:** The shared contract, schema 6 path plan, minimal installers, cleanup invariant, and parallel-worktree independence rule are updated and verified. The user authorized this branch's independent integration into `main`; the consumer installation update will be tracked separately after integration.

**Next action:** None. This task is closed immediately before its authorized integration into `main`.

**Attention required:** None for this source change. The separately requested consumer migration follows source integration.

## Work checklist

### Investigation
- [x] Inspect repository state, worktrees, source rules/workflow/skills, consumers, scripts, and references.
- [x] Define the exact root-state lifecycle and safe schema 5 to 6 migration.

### Implementation
- [x] Update shared instructions, root layout map, task lifecycle, forms lifecycle, and parallel-worktree independence rule.
- [x] Update installer directory plans, copy installers, schema manifest, schema 6 migration guidance, README, and current wiki.
- [x] Update worktree cleanup logic and existing regression expectations for root tasks.
- [x] Record the structural decision and project log.
- [x] State explicitly that other active or dirty worktrees do not block this task's implementation or integration.

### Validation and delivery
- [x] Regenerate/check AGENTS, inspect `git diff --check` and current references, and run existing relevant tests before integration.
- [x] Close this task, integrate this branch independently into `main`, and clean up only this task's worktree.

## Findings

### F01 — Existing migration state is empty
- **Status:** Confirmed
- **Observation:** GAMK source `.ai/work/doing/` and `.ai/forms/{creating,pending}/` contain only `.gitkeep`; the target installation's corresponding directories contain no files.
- **Evidence:** Directory listings in source and `/home/marcosrdac/tmp/gamked-project/.ai/`.
- **Implication:** Source schema guidance must preserve and relocate any consumer files, but no existing source or target task/form content currently needs reconstruction.

### F02 — Existing unrelated worktree is dirty
- **Status:** Confirmed
- **Observation:** `.git-worktrees/wiki-index-routing` is on the same base commit but contains an untracked active work item.
- **Evidence:** `git status --short --branch` in that worktree reports `?? .ai/work/doing/010_20261207_0932_wiki-index-routing-and-slugs.md`.
- **Implication:** Preserve it; do not reuse or remove that worktree during this task.

### F03 — Two active worktrees have overlapping schema 6 work
- **Status:** Confirmed
- **Observation:** The active wiki-navigation and workflow-to-skills worktrees have overlapping schema and instruction changes. Their branches can be integrated independently using normal Git conflict resolution.
- **Evidence:** `git status --short --branch` and active task files in `.git-worktrees/wiki-index-routing` and `.git-worktrees/merge-workflows-into-skills`.
- **Implication:** Their existence does not block this branch or require coordination. Preserve their worktrees and integrate this branch independently.

## Scope and constraints

**In scope**
- Shared consumer instructions, generated mother AGENTS, installer schema and migration prompt, minimal installers, README, current wiki/decision/log, worktree cleanup script and existing expectations.

**Separate follow-up**
- Apply the user-requested schema 6 migration to `/home/marcosrdac/tmp/gamked-project` after this source change is integrated; track it as a distinct task in that project.
- Do not modify or remove other active worktrees while integrating and cleaning up this task.

**Constraints**
- Root AGENTS is generated from the consumer template and mother extension.
- Run existing relevant tests before integration, as required by the direct-main workflow.
- Preserve existing archive/historical text where it accurately records the previous layout.

## Acceptance criteria

- [x] Active/paused work items are direct files in `.ai/work/`; `next/`, `pool/`, and `closed/` retain their roles.
- [x] Creating/pending forms are direct files in `.ai/forms/`; answered forms remain in `answered/`; YAML status controls the two root states.
- [x] New installs create only the new structure; schema 6 migration guidance preserves content and detects destination collisions.
- [x] Cleanup tooling refuses to remove a worktree that still has root-level or legacy active/paused tasks.
- [x] Generated instructions and current docs agree; old paths remain only in migration guidance, regression expectations, and historical/task records.
- [x] Other active worktrees are explicitly independent; resolve branch overlap with normal Git operations.

## Validation evidence

| Check | Command or evidence | Result |
| --- | --- | --- |
| Source state | `git status --short --branch`, `git worktree list --porcelain` | Main clean at `67d1379`; preserved both other active worktrees; worked only in this isolated branch |
| Generated instructions | `nix shell nixpkgs#python3 --command python3 scripts/generate_mother_agents.py --check` | Passed; root `AGENTS.md` matches template and mother extension |
| Diff whitespace | `git diff --check` | Passed |
| Current-reference audit | `rg` over instructions, README, workflows, wiki, scripts, and manifest | Old paths remain only in schema migration guidance and expectations; no current operational docs describe old state dirs |
| Consumer review | Compared target `AGENTS.md` with schema 5 template; listed work/forms state files | Template matches exactly; legacy creating/pending/doing directories are empty; migration is a separate authorized follow-up after integration |
| Concurrent worktree review | Inspected both active task documents and Git status | Both are based on `67d1379`; their activity does not block independent integration of this branch |
| Installer suite | `nix shell nixpkgs#python3 --command python3 scripts/test_install.py` | Passed; 50 tests |
| Worktree cleanup suite | `nix shell nixpkgs#python3 --command python3 scripts/test_finish_worktree.py` | Passed; 4 tests |
| PowerShell wrapper probe | `nix shell nixpkgs#python3 --command python3 scripts/test_powershell_wrappers.py` | Passed; Linux/NixOS probe only |

## Activity log

### 2026-12-07 — Prepared the root-state contract for review
- **Work:** Updated the shared lifecycle contract, installer schema and migration prompt, minimal installer directory lists, worktree cleanup guard, README, current wiki, and migration expectations. Moved this active task to the new `.ai/work/` root.
- **Result:** Current work and open forms are defined at their container roots; schema 6 preserves a deliberate consumer migration path.
- **Evidence:** `.ai/templates/project/AGENTS.md`, `scripts/install.py`, `scripts/copy-install.sh`, `scripts/copy-install.ps1`, `scripts/finish-worktree.py`, and current docs.
- **Remaining:** Run required tests, close this task, integrate this branch independently into `main`, then handle the requested consumer migration.

### 2026-12-07 — Clarified parallel worktree independence
- **Work:** Added an explicit shared AGENTS rule and contract assertions that each task continues and integrates its own branch independently; updated the current wiki and recorded the decision.
- **Result:** Other active, dirty, or overlapping worktrees are no longer treated as blockers or reasons to request cross-agent coordination. Git resolves branch overlap during ordinary integration.
- **Evidence:** Shared AGENTS template, generated root AGENTS, `scripts/test_install.py`, and `.ai/wiki/gamk.md`.
- **Remaining:** Integrate only this branch into `main` as requested; then perform the separately requested migration in `gamked-project`.

### 2026-12-07 — Closed source implementation for integration
- **Work:** Closed this task immediately before the user-authorized fast-forward into `main`.
- **Result:** Source implementation and relevant checks are complete. Other active worktrees remain untouched; the consumer migration is a separate follow-up.
- **Evidence:** Installer suite (50 tests), worktree cleanup suite (4 tests), PowerShell wrapper probe (Linux/NixOS), generator `--check`, and `git diff --check` all passed.
- **Remaining:** Perform the authorized integration and then update the consumer installation.

## Related resources
- `.ai/workflows/20261102_2200_update-agent-instructions.md`
- `.ai/skills/20261102_2005_agents-parity/SKILL.md`
- `.ai/skills/20261102_2005_structural-upgrade/SKILL.md`
- `.ai/rules/20261102_2005_structural-upgrade.md`
