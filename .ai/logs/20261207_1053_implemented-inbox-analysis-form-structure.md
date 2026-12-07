---
work: 20261207_1048_inbox-forms-analysis-naming
branch: feat/schema9-inbox-analysis-forms
worktree: .git-worktrees/schema9-inbox-analysis-forms
origin: user conversation
---

# Implement schema 9 inbox and analysis-owned forms

Updated the shared consumer contract to stage user-response artifacts in a flat `.ai/inbox/`, require an originating analysis, and organize artifacts under that analysis when the interaction ends. Forms move to the analysis's `forms/` directory after the user finishes responding. Added the descriptive slug rule, updated both work-item template copies, and aligned the source manifest, full installer, minimal installers, README, consumer migration guide, and existing schema expectations with schema 9.

The source had no form documents to relocate. Schema 8 migration instructions now preserve form data and references, create an analysis when an answered form lacks one, document reconstructed uncertainty, and require deliberate collision handling. The generated root `AGENTS.md` and final review remain pending.

This is branch-local implementation work in `.git-worktrees/schema9-inbox-analysis-forms`; no test suite has been run.

## Related records

- [Decision: stage open forms in inbox and archive them with analyses](../decisions/20261207_1053_inbox-analysis-form-lifecycle.md)
- [Implementation task](../work/closed/done/20261207_1048_inbox-forms-analysis-naming.md)
