---
status: active
branch: feat/example
worktree: .git-worktrees/example
origin: user conversation
objective: <observable outcome>
summary: <brief current-state summary>
next_action: <immediate next action>
updated: YYYY-MM-DD_HH:MM
progress:
  completed: 0
  total: 0
blockers: []
related_work: []
---

# <Outcome-oriented title>

Name this task file with the applicable work-directory prefix and a lowercase kebab-case slug of normally three to six specific, descriptive words. The slug should identify the work at a glance; the timestamp does not replace the description.

Name this task file with the applicable work-directory prefix and a lowercase kebab-case slug of normally three to six specific, descriptive words. The slug should identify the work at a glance; the timestamp does not replace the description.

> **Status:** `active` · **Updated:** `YYYY-MM-DD_HH:MM` · **Progress:** `0/0`

## Overview

**Objective:** <what should become true?>

**Motivation:** <why does this work matter?>

**Current state:** <where are we now, what works, and what remains unresolved?>

**Next action:** <what should happen immediately?>

**Attention required:** <what needs human attention, or `None.`>

## Work checklist

Maintain this as the canonical execution plan. Keep completed items checked, add newly discovered work, and do not copy the checklist into YAML.

### Investigation

- [ ] <reproduce or establish the initial state>
- [ ] <inspect relevant implementation and dependencies>
- [ ] <identify constraints, risks, and possible approaches>

### Implementation

- [ ] <concrete implementation step>
- [ ] <concrete implementation step>

### Validation and delivery

- [ ] <required validation>
- [ ] <documentation or integration step>
- [ ] <required delivery or release step>

## Open questions and blockers

Distinguish unresolved questions, assumptions, external blockers, and decisions requiring human approval. Use IDs such as `Q01` when cross-references help.

| ID | Question or blocker | Status | Next step |
| --- | --- | --- | --- |
| Q01 | <unresolved question or blocker> | Open | <how to resolve it> |

## Findings and investigations

Record meaningful discoveries, including negative results. Separate observation, evidence, interpretation, and hypothesis.

<!-- Add one subsection per finding, using IDs such as F01. Omit this section when no finding is worth preserving. -->

### F01 — <finding title>

- **Status:** Confirmed / Hypothesis / Rejected
- **Observation:** <what was observed>
- **Evidence:** <file, command, output, experiment, or reference>
- **Implication:** <why this matters for the task>

## Ideas and alternatives

Preserve useful approaches without treating them as accepted requirements.

| ID | Approach | Trade-offs | Disposition |
| --- | --- | --- | --- |
| I01 | <possible approach> | <benefits and limitations> | Exploring |

## Decisions

Record task-specific decisions here and link durable commitments in `.ai/decisions/`. Mark proposals and unresolved choices explicitly.

<!-- Add one subsection per decision, using IDs such as D01. Omit this section when no decision is worth preserving. -->

### D01 — <decision title>

- **Decision:** <what was chosen>
- **Rationale:** <why>
- **Alternatives:** <what was considered>
- **Source:** User / Agent / Existing requirement
- **Status:** Proposed / Accepted / Superseded

## Scope and constraints

**In scope**

- <specific behavior or deliverable>

**Out of scope**

- <nearby work explicitly deferred or owned elsewhere>

**Constraints**

- <compatibility, runtime, security, data, or release constraint>

## Implementation map

Keep this map current as files or architecture change. For work not yet started, name likely inspection points rather than claiming confirmed implementation locations.

| Path or component | Role in this task | State |
| --- | --- | --- |
| `<path>` | <relevant behavior or planned change> | To inspect |

## Acceptance criteria

Keep execution steps separate from the outcome that proves the task succeeded.

- [ ] <observable outcome>
- [ ] <regression or boundary that must remain true>
- [ ] <required evidence, documentation, integration, or release outcome>

## Validation evidence

Record the exact command or evidence, environment/scope, result, and whether it is local, CI, or hosted evidence. Clearly mark checks not run and why.

| Check | Command or evidence | Result |
| --- | --- | --- |
| <validation name> | `<command>` | Not run |

## Activity log

Newest entries first. Record meaningful changes, discoveries, failures, decisions, and handoffs—not every command.

<!-- Add one entry per meaningful activity using the structure below. Preserve historical entries. -->

### YYYY-MM-DD — <activity summary>

- **Work:** <what was done>
- **Result:** <what changed or was learned>
- **Evidence:** <commit, files, commands, or references>
- **Remaining:** <unfinished work or new concerns>

## Related resources

- <path to related work, analysis, decision, wiki page, form, or log>
