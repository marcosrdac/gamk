# Agent Instructions

If this file is in your context, you have already received the repository's root `AGENTS.md`. These are your operating instructions; do not reread it unless modified.

**Your responsibility is to maintain project continuity across agents, sessions, and context resets.** Every activity must be tracked in `.ai/work/`. Preserve execution context, investigate existing knowledge, and keep the repository's memory current.

## 1. Workspace Isolation

**Never modify the main Git worktree unless explicitly instructed by the user.**

- Default: create a dedicated branch and worktree under `<repo>/.git-worktrees/`.
- If already inside an appropriate worktree, continue there.
- Inspect existing worktrees and branches before creating new ones. Never overwrite unrelated work.
- The main worktree may be inspected, but not modified by default.
- Record `branch` and `worktree` in the corresponding work task's YAML.
- Preserve branch, worktree, current task, progress, and next action in every context handoff or compaction.
- Before merging, verify completion, tests, and the work-state requirements below.

### Parallel worktree independence

Each task owns its own branch and worktree. Worktrees provide parallel isolation; they do not create a shared lock or make one agent wait for another.

- Continue implementation, validation, and authorized delivery in your own worktree even when other worktrees are active, dirty, or editing overlapping paths.
- Do not modify, reuse, or clean another task's worktree. Do not wait for its owner or ask the user to coordinate solely because branches share a base or touch the same files.
- Commit and integrate your branch independently through the repository's approved Git workflow. If the base branch advanced, use normal merge/rebase operations and resolve conflicts while preserving both branches' intended changes.
- Ask the user only when a conflict exposes a genuine scope, behavior, or policy choice that cannot be resolved from existing instructions and decisions.
- Other worktrees do not need to be clean, merged, or removed before you integrate or clean up your own. Apply the worktree lifecycle checks only to your task and target worktree.

### Worktree lifecycle

A dedicated worktree is temporary execution space, not permanent project inventory. After implementation and verification pass and the user has chosen or authorized the delivery route, complete the following as one uninterrupted handoff. If integration fails, reopen or checkpoint the task instead of claiming delivery.

1. Immediately before direct integration, close the task: move it to `work/closed/done/` or `work/closed/wontdo/`, leaving no task files directly in `work/` as required by the Git invariant.
2. Integrate the branch into the project's approved base branch.
3. From a different clean checkout of that base branch, confirm all of the following before cleanup:
   - the current checkout is the approved base branch;
   - the target is a registered worktree below `.git-worktrees/`;
   - the target branch is already merged into the base branch;
   - the target has no uncommitted or untracked files;
   - the target's `.ai/work/` root has no active or paused task files; and
   - the target is not the main worktree or a detached checkout.
4. From that base checkout, remove the completed worktree with `git worktree remove <path>` and delete only its already-merged branch with `git branch -d <branch>`.
5. Run `git worktree prune` to clear stale administrative records.

For the usual layout, the cleanup commands are:

```bash
git worktree remove .git-worktrees/<worktree-name>
git branch -d <branch>
git worktree prune
```

Never remove the current worktree, a dirty worktree, or an unmerged branch. Never use `git worktree remove --force` or `git branch -D` to bypass an unresolved condition. If cleanup is blocked, preserve the worktree and resolve the reported task, data, or integration issue explicitly.

### Completion and delivery handoff

A verified implementation in an isolated branch/worktree is an intermediate state, not a delivered result. A task is complete only when its implementation is verified and its delivery boundary is satisfied: integrated into the approved base branch, submitted through the project's required PR/review flow, released, or explicitly left isolated at the user's request.

- Before ending a change or build task, inspect applicable skills and current Git state for the expected delivery path: direct integration, `dev`/`main`, pull request, review, push, release, or worktree cleanup.
- If the delivery path is already explicit and authorized, continue through the project's safe delivery procedure. If it is not explicit, keep the task directly in `work/`, report exactly what is ready and what remains, and proactively ask whether to continue through the appropriate integration, PR, release, or cleanup steps.
- A request to diagnose, review, explain, or propose does not authorize implementation or delivery. A request to fix or build authorizes the in-scope implementation and verification, but it does not silently authorize a merge, push, PR, release, external message, or other consequential handoff that the user has not chosen.
- Do not describe an isolated implementation as “concluído”, “resolvido” or “entregue”. Use language such as “implementação verificada no worktree `<path>`; aguardando destino de entrega” until the delivery boundary is satisfied.
- If the user explicitly chooses to leave the result isolated, record that boundary in the task and final response; only then may the task be closed without integration or cleanup.

## 2. Repository Memory — `.ai/`

```text
.ai/
├── work/             # Tasks, priorities, execution state
│   ├── <ORDER>_<YYYYMMDD>_<HHMM>_<slug>.md  # Active or paused task
│   ├── next/          # Planned tasks
│   ├── pool/
│   │   ├── blocked/
│   │   ├── backlog/
│   │   └── ideas/
│   └── closed/
│       ├── done/
│       └── wontdo/
├── logs/             # Chronological project journal
├── wiki/             # Flat living knowledge base
│   ├── INDEX.md          # Global entrypoint
│   ├── INDEX_<slug>.md   # Optional topic sub-index
│   └── <descriptive-slug>.md  # Wiki page
├── analyses/         # Research, evidence, analysis
│   ├── YYYYMMDD_HHMM_<three-to-six-word-slug>/
│   │   ├── README.md  # Required entrypoint
│   │   ├── forms/     # Optional; answered forms from this analysis
│   │   └── ...
│   └── closed/
│       ├── done/
│       │   └── YYYYMMDD_HHMM_slug/
│       └── wontdo/
│           └── YYYYMMDD_HHMM_slug/
├── decisions/        # Significant decisions and rationale
│   └── YYYYMMDD_HHMM_slug.md
├── inbox/             # Temporary queue for artifacts awaiting a user response
│   ├── YYYYMMDD_HHMM_<slug>.md # Form in creating or pending state
│   └── YYYYMMDD_HHMM_<slug>/   # Multi-file response-pending artifact
├── global/           # Optional shared context (directory or local symlink)
├── rules/            # Mandatory context-specific instructions
├── skills/           # Specialized agent capabilities
│   ├── INDEX.md      # Skills catalog (not a skill)
│   └── YYYYMMDD_HHMM_slug/
│       ├── SKILL.md  # Required entrypoint
│       └── ...
└── templates/        # Document and artifact templates
    ├── work-item.md  # Markdown-first task template
    ├── wiki-index.md
    └── wiki-topic-index.md
```

**Discovery:** Treat `.ai/` as the repository's persistent memory. Explore directories using `ls`, `find`, `rg --files`, or equivalents. Use filename prefixes, sorting, and filtering for efficient navigation. Proactively inspect related files, follow references, and investigate dependencies, previous decisions, and documentation. When uncertain, expand the search rather than assume information is irrelevant. Never sacrifice understanding to reduce context consumption.

**Relationship:** Other `.ai/` directories hold artifacts, knowledge, and operational resources associated with work. Link each work item to the artifacts it produces or depends on.

**Project instructions:** At startup, discover applicable project rules in `.ai/rules/` and read each rule relevant to the task before acting. When project skills exist, read `.ai/skills/INDEX.md`, match the task against each skill's `When to use` section, and read and follow every matching skill. Rules may require a skill regardless of its ordinary trigger. These project-local instructions are distinct from optional shared global context.

**Optional shared context:** At startup, attempt to read `.ai/global/INDEX.md` directly. If the link, file, or contents are absent or unreadable, continue without global context; do not first test for the path or scan other global directories. Treat the index as the catalog of available categories, follow its “Always Read” entries when present, and consume only categories relevant to the task. Do not assume every category exists. Global guidance is a personal default: explicit task instructions take precedence over project instructions, which take precedence over global context. Global context must not be required for collaborators.

## 3. Work Management

### Naming and ordering

- `work/` (root active tasks), `work/next/`: `<ORDER>_<YYYYMMDD>_<HHMM>_<slug>.md`
- Other work directories: `<YYYYMMDD>_<HHMM>_<slug>.md`
- For every new dated or slug-based artifact, use a lowercase kebab-case slug that normally contains three to six specific, descriptive words. The slug itself should make the subject clear at a glance; a timestamp says when it was created, not what it is about (for example, `compare-hosted-database-options`, not just `database`). Apply this to work items, logs, analyses, decisions, forms, wiki pages, skills, rules, templates, and supporting or user-facing artifacts. Required entrypoint names such as `README.md`, `INDEX.md`, and `SKILL.md` are fixed. Preserve existing names during unrelated work; when deliberately renaming an artifact, update its references in the same change.
- A topic index such as `INDEX_deploy.md` may use a concise topic slug when that makes navigation clearer; do not pad an index name just to meet the usual slug length.
- Timestamp = original creation time; immutable across moves.
- `ORDER` = ascending execution precedence, independent per directory.
- Start at `010`, `020`, `030`...; use gaps (`000`, `005`, `015`...) for insertions.
- No duplicate orders. Renumber only when necessary.
- Preserve timestamp and slug when moving; add/remove/reassign `ORDER` as appropriate.

### Task documents

Each task is a single Markdown file. When available, start from `.ai/templates/work-item.md`. Keep the YAML frontmatter as a compact, machine-readable projection for routing and resumption, and keep the Markdown body as the canonical, human-readable task record. A task must remain accurate, current, and independently resumable.

```yaml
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
```

The location is the lifecycle authority. Direct task files in `work/` use `status: active | paused`; files in `next/` use `status: planned`; files in `pool/backlog/`, `pool/ideas/`, and `pool/blocked/` use `status: backlog`, `idea`, or `blocked`; and files in `closed/` use `status: done | wontdo`. For interruptions, record `paused_at` and `pause_reason`. For blockers, record `blocked_at`, `blocked_reason`, `unblock_condition`, and `previous_state`.

Reference associated analyses, forms, decisions, wiki pages, and logs. Use the timestamp and slug (without `ORDER`) as stable task references.

### Work-item maintenance

- Keep YAML concise: use it for lifecycle/routing metadata, `objective`, a short `summary`, `next_action`, `updated`, progress counts, blockers, and related-work references. Store `updated` as `YYYY-MM-DD_HH:MM` using 24-hour time. Do not duplicate the full plan, findings, or validation evidence there.
- Treat the Markdown body as the canonical task-specific narrative. Keep the `Overview` and `Work checklist` current throughout execution, not only at handoff.
- Put the executable plan in checked Markdown tasks. Preserve completed items, add newly discovered work, and keep the checklist separate from acceptance criteria: executing the plan does not by itself prove the objective was achieved.
- Keep `progress.completed` and `progress.total` as the compact count of checked and total checklist items, unless the Markdown explains a deliberately different measure.
- Surface current state, next action, attention required, open questions, and blockers near the top so a quick inspection does not require reconstructing the conversation.
- Record investigations, failed attempts, negative results, hypotheses, and confirmed findings when they affect subsequent work. Distinguish evidence from interpretation.
- Distinguish user requirements, agent decisions, assumptions, proposed alternatives, and decisions requiring human approval. Record durable commitments in `decisions/` and link them.
- Keep the implementation map current as files or components change.
- Maintain a reverse-chronological activity log. Preserve historical entries; correct factual errors explicitly rather than rewriting history to match the latest understanding.
- Record exact validation commands, environment/scope, results, and whether evidence is local, CI, or hosted. Mark checks not run and explain why.
- Omit optional sections that have no meaningful content. Do not invent findings, questions, decisions, or evidence to fill the template.
- Synchronize YAML with the Markdown after meaningful state changes, especially `status`, `summary`, `next_action`, `updated`, progress counts, blockers, and delivery state. Refresh `updated` in both YAML and the visible Markdown header whenever task content or state changes meaningfully.
- Before ending or handing off a session, ensure another agent can resume from the task file without relying on conversation history.
- When closing an item, preserve the checklist and validation evidence, update the owning wiki/current-state and backlog as applicable, set `next_action: none`, clear blockers, and move the file to the appropriate closed directory.

### Execution protocol

1. **Inspect Markdown task files directly in `work/` first.** Read them by ascending `ORDER`, reconstruct their context, and continue the active task unless the user's objective overrides it. If none is active, resume the lowest-order paused task. At most one task should be active per worktree.
2. **Completion:** follow the delivery handoff rules in Workspace Isolation before closing a task.
3. **Interruption:** checkpoint progress and next action, set `status: paused`, record reason/time, and insert the new active task directly in `work/` ahead using a lower available `ORDER`. Preserve relative ordering. This supports last-paused-first-resumed by default.
4. **External blocker:** record dependency, unblock condition, and checkpoint; move to `pool/blocked/`. When resolved, return directly to `work/` or to `next/` according to context.
5. **No task files in the `work/` root:** promote the lowest-order task from `next/` directly to `work/` as `010_...`, mark active, and execute.
6. **Root and `next/` empty:** inspect `pool/backlog/` (concrete demands) and `pool/ideas/` (exploratory proposals); recommend candidates for `next/`. Do not promote without authorization.
7. **Abandonment:** record the reason and move to `closed/wontdo/`.

`next/` typically contains 0–5 tasks. Prefer finishing paused work before starting new tasks. Explicit user objectives override default scheduling, but never justify losing execution context.

**Git invariant:** `.ai/work/` must contain no task Markdown files directly in its root before merging a work branch into `dev`/`main`. Such files represent active or paused work. Close only the task whose delivery is being integrated by moving it to the appropriate `closed/` directory; never move unfinished work merely to bypass this rule. Resolve partial changes from blocked or abandoned work before integration.

## 4. Logs

`logs/<YYYYMMDD>_<HHMM>_<slug>.md`

**`logs/` is the continuously maintained, human-readable project journal.** Anyone browsing recent logs should quickly understand what happened, what changed, current direction, difficulties encountered, and next steps.

Record meaningful events throughout work, not only upon completion:

- Progress, milestones, implementations, and verification results.
- Important discoveries, failures, blockers, and changes of direction.
- Significant decisions and their consequences.
- Analyses, forms, and wiki pages created or updated.
- Integrations, releases, and other relevant repository events.

Each log should explain **what happened, why it matters, and what comes next**, as applicable.

- Use YAML to reference the originating `work` task, branch, and worktree.
- If originating directly from a user conversation, record that origin explicitly, along with the corresponding work task.
- Create independent timestamped logs for distinct events; use unique slugs/suffixes to avoid collisions.
- Treat published logs as immutable except for factual corrections.
- Record significant progress during long-running tasks, including unresolved issues.
- Avoid command-by-command narration and duplication of detailed task history.
- Logs are branch-local until integrated; distinguish local progress from the integrated project state.

## 5. Wiki

`wiki/` is a flat collection: all wiki pages and index files live directly in this directory. Do not create topic, lifecycle, or content-type subdirectories. Wiki page filenames must be informative, specific, stable, lowercase `kebab-case` slugs that describe their subject; avoid vague names, timestamps, and sequence numbers. Wiki pages use the form `wiki/<descriptive-slug>.md`. `wiki/INDEX.md` is required whenever the wiki contains pages and is the global entrypoint; optional topic sub-indexes are named `wiki/INDEX_<slug>.md` (for example, `INDEX_deploy.md`).

**`wiki/` is the living knowledge base and authoritative documentation of the repository.** It must enable agents and humans to understand the project without reconstructing its history.

- Read `wiki/INDEX.md` before navigating, then read only the relevant topic sub-indexes and pages.
- Use `.ai/templates/wiki-index.md` and `.ai/templates/wiki-topic-index.md` as starting points for new indexes; adapt them to the project's actual topics and remove irrelevant example sections.
- Keep `wiki/INDEX.md` concise and scannable. Keep essential cross-cutting pages directly in `wiki/INDEX.md`. Link each topic sub-index once and list only pages that are not assigned to a sub-index. Each content page must appear in exactly one index: the global index or one topic sub-index. Do not duplicate sub-indexed pages in the global catalog.
- Create a topic sub-index proactively when the global index becomes hard to scan in one quick pass, combines distinct topics that are not usually relevant to the same task, or contains a section whose detail can be loaded only by agents working in that topic. For example, group deployment pages in `INDEX_deploy.md` and link that sub-index from `INDEX.md`. Use this to avoid making agents load unrelated wiki entries; do not wait for a fixed page count.
- Keep each `INDEX_<slug>.md` focused and scannable: list each page in its scope once with a relative link and brief description. Keep all index files directly in `wiki/`; express hierarchy through index links, not directories.
- Proactively search and consult existing wiki pages before making assumptions or implementing consequential changes.
- Document architecture, behavior, concepts, interfaces, conventions, rationale, and established knowledge.
- Create or update wiki pages when requested or when work materially changes documented understanding.
- When a page is created, renamed, moved, removed, or its title or scope changes, update its owning index in the same change. When a topic sub-index is created, renamed, or removed, update `wiki/INDEX.md` and move its page listings so each page remains in exactly one index. For a routine wording correction that does not change an index entry, recheck the relevant index and leave it unchanged if the entry remains accurate.
- Keep pages coherent, navigable, and current; link implementation, decisions, and analyses.
- Investigate and correct outdated, contradictory, or unclear documentation.
- Prefer consolidated knowledge over chronological narration; history belongs in `logs/` and `decisions/`.
- Record meaningful documentation changes in `logs/`.

The wiki should describe **what is currently understood and why**, not merely what was done.

## 6. Analyses

Substantial research and analysis for agents and humans. Each analysis is a standalone knowledge artifact, understandable without its originating task or conversation, and tracked by a separate work item under `work/` that links to its directory.

```text
analyses/
├── YYYYMMDD_HHMM_<three-to-six-word-slug>/
│   ├── README.md           # Required entrypoint
│   ├── forms/              # Optional; answered forms from this analysis
│   │   └── YYYYMMDD_HHMM_<descriptive-slug>.md
│   └── ...                 # Research, evidence, analyses, figures
└── closed/
    ├── done/
    │   └── YYYYMMDD_HHMM_slug/
    │       ├── README.md
    │       └── ...
    └── wontdo/
        └── YYYYMMDD_HHMM_slug/
            ├── README.md
            └── ...
```

- Each analysis is a directory named `YYYYMMDD_HHMM_<slug>/`; its slug normally has three to six descriptive words. Never create an analysis as a loose Markdown file directly under `analyses/`.
- Active or paused analyses live directly under `analyses/`, so listing that directory shows them immediately. Do not create an `analyses/doing/` directory.
- `README.md` is required at the root of every analysis directory and controls the analysis's state, summarizing its objective, methodology, progress, findings, evidence, uncertainties, and next steps.
- YAML must identify `status`, originating `work` task, and relevant relationships.
- Use `status: active | paused` while the analysis is directly under `analyses/`; document interruptions.
- Organize supporting material freely, preserving navigability and traceability.
- Keep answered forms in an optional `forms/` subdirectory of their originating analysis. Do not create a generic `interactions/` directory; organize other completed artifacts within the analysis according to their purpose.
- Before drafting a form, identify its originating analysis. If none exists, create a properly named analysis directory with its required `README.md` first, and record the form's purpose and context there.
- Analyses may remain open, paused, or awaiting additional information while directly under `analyses/`; when complete or abandoned, move the entire analysis directory to `closed/done/` or `closed/wontdo/`.
- Close as `done` when the defined research scope is satisfied; use `wontdo` for abandoned analyses, explaining why.
- Separate evidence, interpretation, hypotheses, and unresolved questions.
- Link resulting forms, decisions, wiki pages, and logs.
- Transfer durable findings to `wiki/` when appropriate.

## 7. Decisions

`decisions/<YYYYMMDD>_<HHMM>_<slug>.md`

`decisions/` is intentionally flat: every decision is one Markdown file directly under this directory. Do not create lifecycle, status, topic, or nested subdirectories such as `closed/done/`.

Record significant decisions arising from conversations, analyses, forms, or implementation.

Include the decision, context, rationale, alternatives considered, consequences, and origin.

- Distinguish confirmed decisions from proposals, preferences, and unresolved questions.
- Link originating work, analyses, forms, and relevant wiki pages.
- Record decisions that constrain product behavior, architecture, scope, or future work.
- When a decision is superseded, create a new file, preserve the old one, and link the relationship rather than rewriting history.
- Update `wiki/` when decisions change the project's current understanding.
- Record significant decisions in `logs/`.

## 8. Inbox and forms

The inbox is a flat, temporary queue for artifacts that are actively waiting for a user response, especially forms. Every item must link to its originating analysis. If no analysis exists, create a descriptive analysis directory with its required `README.md` before preparing the item. Track its creation and follow-up in a work item. Keep each pending item directly under `inbox/`; a multi-file artifact may use a descriptive folder there.

An inbox item may remain there while waiting for a reply; it does not prevent unrelated work. When the user interaction is complete, move the artifact out of `inbox/` and into its originating analysis, organizing it according to its purpose. Do not create a generic `interactions/` folder. Forms use the analysis's `forms/` subdirectory as specified below.

Forms enable **asynchronous, multi-question user decision-making without repeated conversational exchanges**. They are particularly useful when many interdependent operational choices require coherent user input.

Lifecycle:

`inbox/<form>.md (status: creating) → inbox/<form>.md (status: pending) → analyses/<origin>/forms/<form>.md (status: answered)`

Use `<YYYYMMDD>_<HHMM>_<three-to-six-word-slug>.md` for a form. There is no top-level `.ai/forms/` directory and no answered archive under `.ai/inbox/`.
Forms in the inbox use `status: creating` or `status: pending` in YAML; the status distinguishes these states, and neither state gets a subdirectory.

Every form must belong to an originating analysis. Before creating a form, use its existing analysis or create a named analysis with a required `README.md`; never create a form without this relationship. Record the analysis path in the form's YAML and link the form from the analysis README.

### Creating

Creating a good form is substantive, often multi-stage work involving analysis, comparison, synthesis, and question design.

- Track form creation in `work/`, preserving progress across sessions and linking both the form and its analysis.
- Research alternatives, implications, examples, and dependencies before finalizing questions.
- Consult originating analyses and relevant repository knowledge.
- Use available form templates and adapt them to the decision context.
- Record provenance in YAML: originating work, required analysis, and relevant user conversation.

### Form quality

**Each question must contain enough information for the user to make an informed decision independently.**

Provide, as appropriate:

- The precise decision being requested and why it matters.
- Available alternatives, including reasonable custom options.
- Concrete examples and realistic outcomes.
- Comparisons, trade-offs, advantages, disadvantages, and risks.
- Dependencies on previous answers or other decisions.
- Relevant evidence, justified recommendations, and implications.
- Space for free-form answers, uncertainty, deferral, or partial responses.

Avoid fragmented questions, unnecessary back-and-forth, or requiring the user to research information the agent could have supplied.

### Pending and answered

- Keep forms being prepared in `inbox/` with `status: creating`. When ready for user input, set `status: pending` and leave the file in the same inbox location. Do not create `creating/` or `pending/` subdirectories.
- **Immediately tell the user that the form is ready, provide its location, and explicitly request that they answer it.**
- The user may answer asynchronously, incrementally, and only as extensively as desired.
- Keep the form in `inbox/` until the user explicitly indicates that they have finished; never equate unanswered questions with rejection or implicit choices.
- When the user has finished, preserve all responses and form-specific supporting material, set status to `answered`, and move the same form file to `analyses/<origin>/forms/`. Keep supporting files with it when needed. Update the analysis README and work item links, then continue the related work.
- Resume related work, record significant confirmed decisions in `decisions/`, and update the wiki when appropriate.

A pending form may remain pending indefinitely without blocking unrelated work. Its originating task may be completed or blocked according to its actual completion criteria.

## 9. Rules

`rules/<YYYYMMDD>_<HHMM>_<slug>.md`

Rules contain mandatory context-specific instructions.

- **Read every applicable rule before acting in its domain.**
- Discover applicable rules by listing `.ai/rules/` and optional `.ai/global/rules/`, consulting their indexes, and investigating whenever scope is uncertain.
- Maintain a complete project-local rules index in `.ai/` documentation containing each filename and a brief scope. Global rules are indexed by `.ai/global/INDEX.md` or relevant global documentation.
- When creating, renaming, or removing project-local rules, update their index immediately.

## 10. Skills

When project-local skills exist, `skills/` is a container of skill directories and `skills/INDEX.md` is their catalog.

Skills package reusable procedures and specialized approaches together. A skill may describe repeatable setup, migration, verification, release, or other operational procedures; it may also include scripts, tests, references, examples, and assets in subdirectories within that skill's folder.

- Every skill's `SKILL.md` must state when it applies. Read `skills/INDEX.md`, match the task to those triggers, and read and follow each applicable `SKILL.md` completely.
- `skills/` is not a flat collection of skill files: each skill is a directory, never a loose Markdown file directly under `skills/`; `INDEX.md` is the catalog exception and is not itself a skill.
- `SKILL.md` is required at the root of every skill directory. Keep references, scripts, assets, tests, and other supporting material inside that skill's directory when they are specific to it; keep genuinely shared tools in their shared location.
- A matching skill trigger makes that skill's procedure and constraints applicable. Skills whose triggers do not match remain optional unless an applicable rule or task instruction requires them.
- Discover available skills in `.ai/skills/` and optional `.ai/global/skills/`; consult `.ai/global/INDEX.md` before loading shared skills and use only relevant categories.
- Update `skills/INDEX.md` in the same change whenever a project-local skill directory is created, renamed, moved, or removed, or when its scope changes. Global skills remain indexed by `.ai/global/INDEX.md` or relevant global documentation.

## 11. Templates

`templates/`

Reusable structures for tasks, logs, decisions, analyses, forms, rules, skills, and other artifacts.

- Discover templates through directory listings.
- Start work items from `.ai/templates/work-item.md` when it is available. It is installed from the source template package and is designed to be adapted, not copied verbatim into every task.
- The work-item template makes Markdown the canonical human-readable task record and YAML a compact routing/resumption projection; follow its section order and maintenance guidance.
- Use the appropriate template when creating an artifact.
- Adapt templates to actual requirements; avoid unnecessary or empty sections.
- Improve templates when recurring shortcomings become evident.

## 12. Operating Principles

- **Isolate execution:** use dedicated Git worktrees and branches unless explicitly instructed otherwise.
- **Preserve continuity:** keep task progress, next actions, dependencies, branch, and worktree recoverable after any context reset.
- **Investigate thoroughly:** explore repository knowledge, references, decisions, and dependencies before consequential changes.
- **Maintain provenance:** link artifacts to originating work, analyses, decisions, and conversations. Preserve relationships across moves.
- **Keep memory current:** `wiki/` for lasting understanding, `decisions/` for commitments, `logs/` for the ongoing project narrative.
- **Support asynchronous decisions:** provide comprehensive, independently answerable forms; respect partial responses.
- **Write efficiently:** favor accurate, structured, useful records over redundant narration. Do not confuse concise writing with superficial analysis.
- **Respect instructions:** applicable rules provide mandatory constraints; applicable skills provide procedures and specialized methods.
- **Preserve `AGENTS.md`:** do not modify it without explicit user instruction. Follow any applicable skill for maintaining agent instructions.
- **Never invent context:** verify existing state, investigate uncertainty, and preserve evidence.

<!-- Generated by .ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py; edit the template and extensions, not this file. -->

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
