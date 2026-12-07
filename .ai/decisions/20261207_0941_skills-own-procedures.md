# Skills own reusable procedures

- **Status:** Accepted
- **Origin:** User conversation on 2026-12-07; tracked in `.ai/work/closed/done/20261207_0941_merge-workflows-into-skills.md`.
- **Related:** `.ai/decisions/20261205_1229_skills-as-folders.md`; `.ai/decisions/20261102_2005_git-ai-global-mother-architecture.md`.

## Decision

Use skill packages as the sole category for reusable agent procedures and specialized guidance. A skill's root `SKILL.md` states when the skill applies and contains or routes its procedure. Skill-specific scripts, tests, references, examples, and assets belong in that skill's subdirectories. Rules remain a separate category for mandatory context-specific constraints and may require skills.

When a task matches a skill's declared trigger, the agent must read and follow that skill. Skills without matching triggers remain optional unless a rule or task instruction requires them.

Remove the standalone `workflows/` category from the consumer and global context structures. Schema 6 represents this change. Existing consumers are not rewritten automatically: an agent must preserve each legacy procedure while adapting it into an applicable or dedicated skill, synchronize `skills/INDEX.md`, and update provenance only after user approval and completion.

## Context and rationale

The prior structure separated repeatable procedures from specialized skills and instructed agents to discover them independently. This created extra discovery work and allowed a skill and its referenced workflow to drift. Skill directories already support a self-contained `SKILL.md` plus scripts and other resources, so the procedure and its implementation can live together while retaining an explicit activation trigger.

## Alternatives considered

- Keep workflows and skills separate: rejected because it preserves the discovery and synchronization burden the user asked to remove.
- Remove rules as well: rejected because mandatory constraints have a distinct role from reusable procedures and capabilities.
- Automatically move existing consumer workflows during install: rejected because consumer content is user-maintained and structural changes require an agent-led, user-approved migration.

## Consequences

- Fresh installations no longer create `workflows/`.
- The source schema advances from 5 to 6; migration guidance must account for existing `.ai/workflows/` files and any skill-specific support files.
- Skills must have a clear `When to use` section, and the shared instructions must require every matching skill.
- Mother-only procedures and their exclusive scripts/tests stay in mother-local skill packages and are not copied to consumers.
- This decision supersedes earlier guidance that placed the mother instruction-generation and worktree-cleanup procedures in `.ai/workflows/`. Historical decision and log records remain unchanged.
