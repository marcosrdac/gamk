---
origin: user conversation
work: 20261205_1212_analyses-root-layout
branch: feat/analyses-root-layout
worktree: .git-worktrees/analyses-root-layout
---

# Simplify the analysis directory layout

The source previously stored analyses under `analyses/doing`, `analyses/done`, and `analyses/wontdo`, which hid active work and separated terminal states at the top level. The implementation changes the live contract to root-level active analysis folders and `closed/done` plus `closed/wontdo` archives.

The shared instructions now require one folder per analysis, a root `README.md`, and whole-folder moves. The installers and wrappers create the new closed destinations, the structural schema moves to 4, and existing source analyses were preserved under `closed/done` with their relative references corrected. Existing consumer migrations remain explicit and user-approved.

Validation is in progress; the generator check and 48 installer tests have passed. The remaining work is final static/reference review, task closure, integration authorization, and completed-worktree cleanup.
