---
work: .ai/work/closed/done/20261207_0941_merge-workflows-into-skills.md
branch: feat/merge-workflows-into-skills
worktree: .git-worktrees/merge-workflows-into-skills
origin: user conversation
---

# Rebased procedure consolidation onto current main

The base branch advanced to `a5487cd` while this task was isolated. That commit introduced schema 6 for root-level active work and open forms, while this feature also initially assigned schema 6 to workflow consolidation. The branch was rebased onto the new base, overlapping instructions, installer behavior, tests, README, and wiki were combined, and the combined structure was assigned schema 7. The cleanup skill and helper retain the newer guard for root-level tasks and continue checking legacy `work/doing/` paths.

The user authorized direct integration into `main`; the separate `wiki-index-routing` worktree was left untouched. The rebased implementation is `09e014e`, based on `a5487cd`.

## Validation

- `PYTHONDONTWRITEBYTECODE=1 nix shell nixpkgs#python3 --command python3 scripts/test_install.py` — passed, 50 tests.
- `PYTHONDONTWRITEBYTECODE=1 nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2005_agents-parity/tests/test_generate_mother_agents.py` — passed, 1 test.
- `PYTHONDONTWRITEBYTECODE=1 nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2321_finish-completed-worktree/tests/test_finish_worktree.py` — passed, 4 tests.
- `PYTHONDONTWRITEBYTECODE=1 nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2239_powershell-wrapper-validation/scripts/test_powershell_wrappers.py` — all Linux/NixOS probes passed.
- `nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py --check` — passed; generated `AGENTS.md` is current.
- `bash -n scripts/install.sh scripts/copy-install.sh` — passed.
- `git diff --cached --check` before completing the rebase — passed.

## Current state

The source implementation is verified on the rebased feature branch. The task is closed immediately before the authorized fast-forward integration and feature worktree cleanup from a clean `main` checkout.
