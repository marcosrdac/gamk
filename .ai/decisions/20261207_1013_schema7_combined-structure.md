---
status: accepted
origin: User-authorized integration of parallel schema changes
related_work:
  - .ai/work/closed/done/20261207_0941_merge-workflows-into-skills.md
related_decisions:
  - .ai/decisions/20261207_0936_root-active-work-and-forms.md
  - .ai/decisions/20261207_0941_skills-own-procedures.md
---

# Use schema 7 for the combined GAMK structure

## Decision

The combined structure uses schema 7. The root-level active work/forms change was integrated into `main` as schema 6 while the isolated workflow-to-skill change also used schema 6 from its previous base. Schema 7 represents both changes together and prevents a consumer installed from the new base from being mistaken for a current schema 7 installation.

Schema 6 consumers already have active tasks and open forms at their container roots. Their required migration is to reconcile legacy `workflows/` procedures and their supporting files into skill packages. Schema 5 and earlier may also need the work/forms layout migration and any other applicable legacy structure changes. Consumer provenance changes to schema 7 only after the user-approved migration is complete.

## Rationale

Schema numbers identify the complete installed structure, so parallel changes cannot independently claim the same next schema version. Retaining schema 6 would make schema 6 consumers appear current even though their separate `workflows/` category remains unmigrated.

## Consequences

- The source manifest, installer, migration prompt, tests, README, wiki, and consumer instructions must all describe schema 7.
- Schema 5 migration guidance combines the root-level work/forms move with workflow-to-skill reconciliation.
- Schema 6 migration guidance keeps the root-level work/forms layout and applies the workflow-to-skill migration.
- Existing consumer content remains agent-led and user-approved; installers do not rewrite it automatically.

This decision updates the schema assignment in [the root active work and forms decision](20261207_0936_root-active-work-and-forms.md) and [the skills-own-procedures decision](20261207_0941_skills-own-procedures.md); their structural decisions remain in effect.
