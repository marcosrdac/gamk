---
origin: user conversation
work: 20261205_1152_completion-handoff-contract
branch: feat/wiki-index-contract
worktree: .git-worktrees/wiki-index-contract
---

# Clarify delivery handoff after isolated work

The user clarified that a response must not create a sense of completion when a correction only exists in a feature branch/worktree. The shared instructions now distinguish verified implementation from delivered work, require an active task while the delivery route is undecided, and require a proactive handoff question rather than a completion claim.

The contract preserves existing safeguards: diagnosis/review requests do not authorize implementation, and a fix/build request does not silently authorize merge, push, PR, release, or external messaging. Once the user authorizes the route, the repository's normal integration and cleanup workflow applies.
