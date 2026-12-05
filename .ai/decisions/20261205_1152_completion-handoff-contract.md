---
origin: user conversation
work: 20261205_1152_completion-handoff-contract
branch: feat/wiki-index-contract
worktree: .git-worktrees/wiki-index-contract
---

# Treat isolated implementations as pending delivery

## Decision

A verified change in a feature branch or worktree is an intermediate state, not a completed delivery. Agents must inspect the project's expected delivery path and proactively ask whether to continue with integration, PR/review, push, release, or cleanup when the user has not already chosen that boundary.

Until the delivery route is chosen, the task remains active and the response must describe the exact isolated state without completion language. Once the route is authorized, the final handoff may close the task immediately before integration when the Git invariant requires an empty `work/doing/`; delivery is reported as complete only after that route succeeds. The task may be closed without integration only when the user explicitly chooses to leave the result isolated.

## Context

The previous wiki-index correction was correctly implemented and tested, but the response presented it as finished even though it remained only on a feature branch/worktree. That creates a misleading sense of delivery and leaves the user to discover the unfinished handoff.

## Rationale

Implementation, verification, delivery, and cleanup are distinct states. Making the distinction explicit preserves branch protections while ensuring the agent actively offers the next safe step.

## Consequences

- Change/build tasks must end with a delivery handoff question when no route was specified.
- Diagnosis/review/explanation requests remain non-mutating unless the user authorizes implementation.
- Merge, push, PR, release, and external-message actions still require the relevant authorization and project workflow.
