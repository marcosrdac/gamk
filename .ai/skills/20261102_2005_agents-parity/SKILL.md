# Keeping mother and consumer AGENTS aligned

## When to use

Read and follow this skill whenever changing or reviewing the consumer instruction template `.ai/templates/project/AGENTS.md`, the mother-only extension `.ai/templates/mother-AGENTS.extensions.md`, or the generated root `AGENTS.md`. The mother-local AGENTS parity rule makes this skill mandatory for changes to the root file or consumer template.

This skill belongs to the canonical GAMK source repository and is not installed into consumer projects.

## Purpose

Maintain one shared instruction contract between this repository's root `AGENTS.md` and `.ai/templates/project/AGENTS.md`, while allowing intentional, user-approved differences for work that only applies to the mother repository.

## Default rule

`.ai/templates/project/AGENTS.md` is the canonical source for shared instructions. Do not edit root `AGENTS.md` by hand; generate it from the consumer template plus `.ai/templates/mother-AGENTS.extensions.md` with `.ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py`. Mother-only instructions belong in `.ai/`, never under `global/`. The consumer template must not acquire private paths, mother-only project facts, mother-only rule/skill filenames, or requirements to install personal global context. Consumers discover optional shared guidance via `.ai/global/INDEX.md`; follow its “Always Read” entries, including mandatory rules, and relevant available directory categories.

## Procedure

1. Read `.ai/rules/20261102_2005_agents-parity.md` and inspect the consumer template and mother extensions.
2. Put common instructions in `.ai/templates/project/AGENTS.md`. Put instructions that apply only to this canonical source repository in `.ai/templates/mother-AGENTS.extensions.md`. Do not put mother-only instructions under `global/` or duplicate shared text in the extension.
3. Do not hand-edit the generated root `AGENTS.md`.
4. From the repository root, run `nix shell nixpkgs#python3 --command python3 .ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py`.
5. Run the same command with `--check`; confirm it reports the root file is up to date.
6. Review the generated diff. Confirm shared text occurs once, mother-only content is only in root output, and no private path, credential, or mother-only filename leaked into the consumer template.
7. Run the relevant regression checks and `git diff --check`.

## Mother-only adaptations

If a task appears to require a mother-only difference:

1. Identify the exact proposed difference and why consumer projects should not receive it.
2. Explain the behavior and maintenance cost of keeping the files different.
3. Ask the user whether to approve the mother-only change before editing either instruction file.
4. If approved, record the rationale in `.ai/decisions/`, add it to `.ai/templates/mother-AGENTS.extensions.md`, and regenerate root `AGENTS.md` using this skill's procedure.
5. If not approved or unresolved, keep it out of the mother extensions and move repository-specific guidance into `.ai/rules/` or an applicable skill.

## Verification

Before completing a task that changes either source, run the generator and its `--check` mode, inspect the generated diff, and check that consumer output contains no mother-only extensions. The installer must treat an existing consumer `AGENTS.md` as a migration signal and must never replace or merge it automatically.

## Maintenance

The generator runs for deliberate instruction updates, never as part of routine installation. If the generator or template model changes, update the relevant regression checks and this skill in the same task.
