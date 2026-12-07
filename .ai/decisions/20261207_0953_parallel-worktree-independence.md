---
status: accepted
origin: user conversation
related_work:
  - .ai/work/010_20261207_0936_root-active-work-and-forms.md
related_decisions:
  - .ai/decisions/20261102_2246_direct-main-integration.md
  - .ai/decisions/20261102_2324_worktree-lifecycle.md
---

# Integrate each worktree task independently

## Decision

Each agent owns and integrates its own branch through the repository's approved Git workflow. The existence, dirty state, active task, or overlapping paths of another worktree does not block implementation, verification, integration, or cleanup of this task.

Agents must not edit or clean another task's worktree. When the base advances or branches edit shared files, use ordinary Git merge or rebase operations and preserve both branches' intended changes. Ask the user only when a genuine behavior, scope, or policy choice cannot be derived from existing requirements or decisions. Do not ask the user to coordinate solely because other worktrees are active or paths overlap.

## Rationale

Worktrees isolate working directories so agents can make progress in parallel. Git branches provide the integration mechanism; requiring all worktrees to be clean or waiting for their owners defeats that isolation.

## Relationship to existing decisions

This clarifies the independent-branch behavior under the direct-main integration decision and the worktree lifecycle safeguards. Each agent still closes its own task and removes only its own worktree after its branch is integrated and its target passes cleanup checks.
