---
status: accepted
origin: User
work: 20261207_1048_inbox-forms-analysis-naming
related_work:
  - .ai/work/closed/done/20261207_1048_inbox-forms-analysis-naming.md
---

# Stage open forms in inbox and archive them with analyses

## Decision

Schema 9 uses `.ai/inbox/` as a flat, temporary queue for artifacts actively awaiting a user response, especially forms. Forms use `status: creating` or `status: pending` there. Every inbox item has an originating analysis; if none exists, create a descriptive analysis directory with its required `README.md` before preparing the item.

When the user interaction is complete, move the artifact into its originating analysis and organize it according to its purpose. When the user explicitly finishes answering a form, preserve the same form and its supporting material and move it to `analyses/<origin>/forms/` with `status: answered`. Do not create a top-level `.ai/forms/`, an answered archive under `.ai/inbox/`, or a generic `interactions/` folder inside an analysis.

New dated or slug-based artifacts normally use three to six specific, descriptive lowercase kebab-case words. Their slug should identify the subject without relying on the timestamp. Fixed entrypoint filenames remain unchanged.

## Rationale

Open items should be immediately visible in a small inbox. Once a user finishes responding, the form's useful context, interpretation, and follow-up work belong with the analysis that produced it. Requiring an analysis before form drafting preserves that provenance and gives the form a durable home from the start.

## Consequences

- Schema 9 creates `.ai/inbox/` instead of a top-level `.ai/forms/` lifecycle.
- Existing schema 8 consumer forms require an explicit, agent-led migration that preserves content, responses, filenames, and references; provenance changes only after user-approved migration work is complete.
- An answered form with no analysis reference requires creating an analysis and documenting any reconstructed context and uncertainty.
- The shared `AGENTS.md` contract, installers, source manifest, README, wiki, and templates must describe the same lifecycle and naming rule.

## Related work

- [Inbox, forms, analysis, and naming task](../work/closed/done/20261207_1048_inbox-forms-analysis-naming.md)
