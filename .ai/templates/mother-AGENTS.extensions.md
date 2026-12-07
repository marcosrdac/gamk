## Mother repository extensions

These instructions apply only to the canonical GAMK source repository. They are generated into the repository-root `AGENTS.md` and are never installed into consumer projects.

### Load mother-specific operating context

At startup, after the shared project context map:

1. Read `.ai/global/INDEX.md` when present and load relevant optional global context. Do not assume that global context contains mandatory entries.
2. Read every applicable mother-local rule in `.ai/rules/` before acting in its domain. These are repository-specific instructions; do not treat them as consumer defaults or copy them into the consumer template.
3. Read `.ai/skills/INDEX.md` when mother-local skills exist, then read and follow every skill whose `When to use` section matches the task. Applicable rules may require a skill explicitly.
4. Keep consumer-shared context in `.ai/templates/project/` and mother-only instructions in `.ai/`. Do not duplicate shared text in these extensions.

### Maintain generated agent instructions

When changing the shared consumer instructions or these mother-only extensions, follow `.ai/skills/20261102_2005_agents-parity/SKILL.md`. The consumer template is the source for shared content; regenerate the root `AGENTS.md` with the generator packaged inside that skill. Do not hand-edit generated root content.
