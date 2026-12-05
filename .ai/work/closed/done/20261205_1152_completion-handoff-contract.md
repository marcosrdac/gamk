---
status: done
branch: feat/wiki-index-contract
worktree: .git-worktrees/wiki-index-contract
origin: user conversation
---

# Clarify proactive completion handoff

## Objective

Make the shared `AGENTS.md` instructions explicit that a verified change in an isolated worktree is not silently treated as delivered. Require the agent to inspect the project's delivery path and proactively ask whether to continue through integration, PR, push, release, or worktree cleanup when the user has not already specified the boundary.

## Plan

1. Update the canonical shared template without weakening the explicit-authorization and branch-protection safeguards.
2. Regenerate the mother `AGENTS.md` through the required workflow.
3. Add regression assertions and synchronize README/wiki/decision/log records as appropriate.
4. Run the generator check, relevant tests, and diff validation.
5. Commit the change on this isolated branch and explicitly ask about integration or another delivery route.

## Progress

- Retained the existing wiki-index worktree so the prior correction and this instruction refinement can be delivered together.
- Read the applicable mother rules, parity skill, and agent-instruction workflow.
- Added the shared completion/delivery handoff contract, regenerated root `AGENTS.md`, and synchronized README, wiki, decision, log, and regression coverage.
- User explicitly authorized integration into `main` and safe worktree cleanup.

## Verification

- `nix shell nixpkgs#python3 --command python3 scripts/generate_mother_agents.py --check`: passed.
- `nix shell nixpkgs#python3 --command python3 scripts/test_install.py`: 47 tests passed.
- `git diff --check`: passed.

## Relevant history and decisions

- The repository forbids modifying `main` unless the user explicitly authorizes it.
- The previous wiki-index correction was committed on this branch but has not been integrated; the user now asked for a durable proactive handoff rule.

## Next action

From the clean `main` checkout, fast-forward the branch, run post-integration verification, then use the documented dry-run/apply worktree cleanup workflow.

## Completion criteria

- Shared instructions distinguish implementation completion from delivery completion.
- Agents are told to inspect project workflows and proactively ask about merge/PR/push/release/cleanup when the delivery boundary is unspecified.
- Explicit authorization, branch protection, and user-requested isolation remain respected.
- Generated instructions, tests, documentation, task state, and logs are synchronized.
- Verification passes and the task is committed on the isolated branch.
