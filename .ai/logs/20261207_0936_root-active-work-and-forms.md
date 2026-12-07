---
work: .ai/work/010_20261207_0936_root-active-work-and-forms.md
branch: feat/root-active-work-and-forms
worktree: .git-worktrees/root-active-work-and-forms
origin: user conversation
---

# Active work and open forms moved to their container roots

## What happened

The shared layout now places active or paused work items directly in `.ai/work/`. Forms in `creating` or `pending` state are direct files in `.ai/forms/`, distinguished by YAML status; answered forms remain in `answered/`.

Installer schema 6 and migration guidance, minimal installer directory creation, worktree cleanup checks, README, current wiki, and generated instructions are aligned with this layout.

## Why it matters

A quick listing exposes current work and forms without requiring agents or humans to open lifecycle subdirectories. Existing consumer data remains subject to an explicit agent-led migration that preserves files and resolves collisions deliberately.

## Current state and next steps

Source implementation is in the isolated worktree `.git-worktrees/root-active-work-and-forms`. Source and consumer legacy state folders were empty when inspected. The generated root AGENTS matches its template. The installer suite (50 tests), cleanup suite (4 tests), PowerShell wrapper probe on Linux/NixOS, generator check, and diff whitespace check passed. The user authorized integration into `main`; other active worktrees remain untouched and do not block this branch. After integration, the separately requested consumer migration will record the merged commit as its provenance.
