# GAMK architecture and operations

## Purpose and source layout

This repository is GAMK — Git Agent Memory Kit. It preserves a reusable `.ai/` continuity structure and acts as the canonical source/installer for consumer projects. The generated consumer `AGENTS.md` template is local at `.ai/templates/project/`; reusable personal context lives under root `global/`. The source repository's `.ai/global -> ../global` is a tracked relative symlink. A consumer instead has a local absolute `.ai/global` symlink to this checkout; it is machine-specific and should not be committed.

## Consumer manifest

`.ai/global-manifest.json` records the `gamk-consumer` format, installation mode, schema version, source URL (with URL credentials stripped), and full source base commit. It must not contain machine-specific absolute paths. A missing source origin is represented as `null`. Local mode intentionally has no personal `.ai/global` link. The installer still reads the legacy `git-ai-global-consumer` identifier for compatibility.

Schema 7 keeps active analyses directly under `.ai/analyses/`, completed analyses under `.ai/analyses/closed/done/`, abandoned analyses under `.ai/analyses/closed/wontdo/`, and active or paused tasks directly under `.ai/work/`. Forms being created or awaiting input are files directly under `.ai/forms/` with YAML status; answered forms remain under `.ai/forms/answered/`. Reusable procedures and specialized guidance are skill packages with required `SKILL.md` entrypoints cataloged by `.ai/skills/INDEX.md`; skill-specific scripts, tests, and supporting material stay inside each skill folder. New installations do not create a separate `workflows/` category. Existing consumer schemas 2 through 6 are not rewritten automatically: an agent-led, user-approved migration must preserve existing content and apply each relevant layout change. Schema 6 already has the root-level work/forms layout and needs workflow procedures reconciled into skills; schema 5 and earlier may need both migrations. Update provenance only after migration is complete.

The reason for consolidating procedures into skill packages, and the requirement to follow a skill when its declared trigger matches, is recorded in [the skills-own-procedures decision](../decisions/20261207_0941_skills-own-procedures.md).
The schema 7 version assignment after the parallel changes were integrated is recorded in [the combined-structure decision](../decisions/20261207_1013_schema7_combined-structure.md).

Decisions use a separate flat structure: each `.ai/decisions/<YYYYMMDD>_<HHMM>_<slug>.md` file sits directly under `decisions/`. Do not introduce `closed/`, status, topic, or other nested directories there; superseded decisions remain in place and document their relationship to newer decisions.

## Commands and safety

- `.ai/templates/project/AGENTS.md` is canonical shared content. `.ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py` generates root `AGENTS.md` by appending `.ai/templates/mother-AGENTS.extensions.md`; shared text is not duplicated. Mother-only content, including the extension, maintenance rule, and procedure-specific skill packages, stays under `.ai/` and never under `global/`. The extension tells mother agents to read applicable local `.ai/rules/` and every skill whose `When to use` trigger matches. The agents-parity skill governs deliberate instruction updates, not routine installs. Shared startup attempts to read `.ai/global/INDEX.md` directly, tolerates a missing or unreadable link/file, and consults only relevant categories named by the index. Global context has no mandatory entries by default.
- `scripts/copy-install.sh TARGET` (Bash) and `scripts/copy-install.ps1 TARGET` (PowerShell) provide a Python-free minimal first install for new projects. They copy consumer `AGENTS.md`, the work-item template, and standard directories; they do not create provenance/global links or perform full migration detection. They refuse common pre-existing context signals.
- `.ai/templates/work-item.md` is the reusable Markdown-first task template installed into consumers. Its YAML frontmatter is a compact routing/resumption summary; its Markdown body carries the human-readable checklist, current state, questions, findings, decisions, validation, and activity history.
- `plan [TARGET]` is read-only and prints target paths, source commit/schema, findings, and migration instructions. A missing subcommand in the Bash wrapper defaults to `plan`.
- `status [TARGET]` is read-only and compares `.ai/global-manifest.json` with the source manifest and Git checkout reachable through `.ai/global`. It reports `current`, `not installed`, or `attention required`; the latter covers missing/broken links, invalid provenance, schema differences, and source commit/URL divergence. A manifest recorded as local mode normally has no link and skips checkout comparison. Status exits nonzero only for attention-required cases and never modifies consumer files.
- `install [TARGET]` defaults to full installation; `--mode local` installs shared project context without the global link; `--mode global` or an exact `.ai/global` destination installs only that link. `--yes` never bypasses preflight.
- Full installation detects known root/nested agent instructions/configuration, an existing `.ai/`, and occupied generated destinations. Any signal blocks the operation before writes and points to `plan`. Ordinary project files alone are not interpreted as conflicts.
- Link-only operations inspect only the link destination. Repair replaces broken/stale symlinks but refuses to replace a real file or directory.
- The installer never modifies `.gitignore`, `.git/info/exclude`, or the Git index. It tells the user to ignore the local link before committing.
- The installer refuses to run consumer installation against the mother repository; `plan-mother`/`init-mother` maintain its relative link.

## Worktree lifecycle

Worktrees are temporary execution spaces. A verified implementation in a feature worktree is an intermediate state, not a delivered result. Every project using GAMK receives the same handoff rule through the shared `AGENTS.md` template: inspect the project's delivery path, keep the task active while integration/PR/release/cleanup is awaiting a user choice, and ask proactively instead of presenting the isolated branch as complete. After the route is authorized, close the task as required by the Git invariant, integrate the branch, verify that the worktree is clean and has no active or paused task files directly under `.ai/work/`, remove it from another base checkout, delete only the merged branch with `git branch -d`, and run `git worktree prune`. Dirty, active, detached, current, or unmerged worktrees are preserved rather than force-removed.

Each task's worktree is independent. Agents continue, verify, and integrate their own branches while other worktrees remain active or dirty. Shared paths are handled through ordinary Git merge/rebase conflict resolution; another task's worktree is not a prerequisite or a reason to ask the user to coordinate. Cleanup checks apply to the task's own worktree only.

The mother repository provides `.ai/skills/20261102_2321_finish-completed-worktree/SKILL.md` and its `scripts/finish-worktree.py` helper for a dry-run-first implementation of those checks. Its tests live in the same skill package.

## Migration and upgrades

Existing project instructions and `.ai/` trees are never overwritten. `plan` provides a prompt for the target repository's own agent to inspect local context, explain changes and tradeoffs, preserve legacy content, and integrate an existing `AGENTS.md` responsibly. After the user approves and migration work completes, rerun install and pass preflight again.

For future schema upgrades, `.ai/skills/20261102_2005_structural-upgrade/SKILL.md` requires comparing source diffs, recorded provenance, and actual target state, then asking approval for every structural change. No automatic upgrade is allowed.

## Known platform status

Linux behavior is covered by `scripts/test_install.py`. Bash syntax and wrapper invocation have been tested. Windows PowerShell argument forwarding and symlink/junction fallback have not been tested on a Windows host; Windows support remains unverified.

PowerShell Core can be probed reproducibly on NixOS with `.ai/skills/20261102_2239_powershell-wrapper-validation/SKILL.md` and its local runner. That probe covers parsing, argument forwarding, no-write blocking, and Linux-side wrapper behavior, but it does not replace native Windows validation of NTFS links, permissions, or `cmd.exe` junction fallback.

## Deferred

- Native Windows installer validation: `.ai/work/pool/backlog/20261102_2246_validate-native-windows-installers.md`.
- Git submodule distribution alternative: `.ai/work/next/010_20261102_2005_study-submodule-global-source.md`.
