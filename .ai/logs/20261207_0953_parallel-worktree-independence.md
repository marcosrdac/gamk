---
work: .ai/work/010_20261207_0936_root-active-work-and-forms.md
branch: feat/root-active-work-and-forms
worktree: .git-worktrees/root-active-work-and-forms
origin: user conversation
---

# Clarified independent worktree integration

## What happened

The user clarified that parallel worktrees are meant to let each agent integrate its own branch without depending on other agents. The shared AGENTS template now says to continue independently, use normal Git integration, resolve overlapping changes there, and avoid modifying other worktrees.

## Why it matters

Another agent's active or dirty worktree is not a lock on this task. Each agent remains responsible for its own task, branch integration, and worktree cleanup.

## Current state and next steps

This change is in `.git-worktrees/root-active-work-and-forms`. The user directed integration into `main`. Run the required existing checks, close this task, integrate this branch independently, and clean only its own worktree. Other worktrees remain untouched.
