# Consumer installation and safety

GAMK separates read-only planning from installation. The installer inspects a consumer project before writing and refuses known existing agent context or occupied destinations; `--yes` does not bypass that preflight.

## Modes

- `plan` reports the target, source revision, detected context, and an agent-led migration prompt without changing files.
- Full `install` adds shared instructions and templates, records `.ai/global-manifest.json`, and creates the consumer's local `.ai/global` link.
- Local installation adds shared instructions and templates and records provenance, but does not create `.ai/global`.
- Global-only installation creates or repairs only the local `.ai/global` link.
- The Python-free copy installers bootstrap a genuinely empty project with shared instructions, the work-item and wiki index templates, and standard directories. They do not create provenance or a global link and do not perform migration-aware detection.
- `status` compares consumer provenance and, when applicable, the linked source checkout. `repair-link` repairs a broken or stale symlink after checking the destination.

## Write boundaries

- Existing root instructions, `.ai/` context, or occupied template destinations stop installation before writes. Use `plan` to review the target's own context and decide on a migration.
- The installer never rewrites a consumer's `AGENTS.md` or existing `.ai/` tree.
- Consumer installation is refused against the canonical mother repository. Global-only operations inspect only the requested link destination; link repair refuses to replace a real file or directory.
- The installer does not edit `.gitignore`, `.git/info/exclude`, or the Git index. The consumer's machine-specific `.ai/global` link should be ignored locally before committing.

For exact command syntax and options, see the [README command reference](../../README.md#command-reference). The implementation is in [`scripts/install.py`](../../scripts/install.py), especially `preflight`, `install`, `status`, and `repair_link`.
