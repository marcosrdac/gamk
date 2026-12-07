---
work: 20261207_0932_wiki-index-routing-and-slugs
branch: feat/wiki-index-routing
worktree: .git-worktrees/wiki-index-routing
origin: user conversation
---

# Validate the wiki index model change

The first installer-suite run reported three failures: the shared instructions omitted the optional global-skills discovery line specified by the consumer contract, and two assertions expected older wording. Restored the missing instruction, updated the stale assertions, regenerated root `AGENTS.md`, and reran the validation.

## Results

- `nix shell nixpkgs#python3 --command python3 scripts/test_install.py` — passed, 50 tests.
- `nix shell nixpkgs#python3 --command python3 scripts/test_finish_worktree.py` — passed, 4 tests.
- `nix shell nixpkgs#python3 --command python3 scripts/test_powershell_wrappers.py` — passed; PowerShell Core wrapper probe on the Linux/NixOS environment.
- `nix shell nixpkgs#python3 --command python3 scripts/generate_mother_agents.py --check` — passed; generated root instructions are current.
- `bash -n scripts/install.sh scripts/copy-install.sh` — passed.
- `git diff --check` — passed.

The PowerShell probe does not verify native Windows filesystem behavior. No integration, push, or worktree cleanup was performed; the result remains isolated pending the user's delivery choice.
