---
work: 20261205_1157_apply-gamk-gamked-project
branch: task/apply-gamk-gamked-project
worktree: .git-worktrees/apply-gamk-gamked-project
origin: user conversation — user asked to apply GAMK to `~/tmp/gamked-project`
---

# GAMK applied to `gamked-project`

The target directory was empty. The migration-aware plan found no known agent/context signals or occupied destinations, so the authorized full install proceeded. It created the consumer `AGENTS.md`, the schema-3 provenance manifest, the standard `.ai/` directory structure, and a local `.ai/global` symlink to this GAMK checkout.

The installer reported success, and `status` confirmed the target is current at source commit `240295d73d0b9013f6d473fdf21cdec979e61c8e`, schema 3. The target's ignore files and Git index were not changed. Before committing consumer changes, the user should ignore `.ai/global` locally because it is an absolute, machine-local symlink.

The consumer install is complete. This activity's tracking records remain in the isolated source worktree pending the user's choice of source-repository delivery route; no merge, push, or cleanup was performed.
