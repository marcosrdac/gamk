---
origin: user conversation
work: 20261205_1212_analyses-root-layout
branch: feat/analyses-root-layout
worktree: .git-worktrees/analyses-root-layout
---

# Make the decision layout explicitly flat

The user found a consumer project with `.ai/decisions/closed/done/`, showing that the existing decision filename convention and tree diagram were not sufficiently prohibitive. The shared instructions now state that every decision is a Markdown file directly under `decisions/`, with no lifecycle or nested directories; superseded decisions remain side by side and document their relationship.

README, wiki, generated instructions, and regression tests were synchronized. Existing GAMK decision files were already flat, so no decision migration was needed.
