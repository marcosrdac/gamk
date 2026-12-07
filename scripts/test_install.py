"""Regression tests for safe plan/install/repair behavior."""

import contextlib
import io
import json
import re
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent))
import install


REPOSITORY = Path(__file__).resolve().parents[1]


class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.workspace = Path(self.temp.name)

    def project(self, name="consumer", git=True):
        root = self.workspace / name
        root.mkdir()
        if git:
            subprocess.run(["git", "init", "--quiet", str(root)], check=True)
        return root

    def snapshot(self, root):
        return sorted(
            (path.relative_to(root).as_posix(), path.is_symlink(), path.readlink().as_posix() if path.is_symlink() else None)
            for path in root.rglob("*")
        )

    def invoke(self, command, target, *extra):
        output = subprocess.run(
            [sys.executable, str(REPOSITORY / "scripts" / "install.py"), command, str(target), *extra],
            capture_output=True,
            text=True,
            check=False,
        )
        return output

    def invoke_cli(self, command, target=None, *extra):
        args = [sys.executable, str(REPOSITORY / "scripts" / "install.py"), command]
        if target is not None:
            args.append(str(target))
        args.extend(extra)
        return subprocess.run(args, capture_output=True, text=True, check=False)

    def test_plan_is_read_only_and_contains_paths_commit_and_migration_instructions(self):
        root = self.project()
        (root / "AGENTS.md").write_text("existing instructions\n")
        before = self.snapshot(root)

        result = self.invoke("plan", root)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.snapshot(root), before)
        self.assertIn(str(root / "AGENTS.md"), result.stdout)
        self.assertIn(install.source_identity(REPOSITORY)[0], result.stdout)
        self.assertIn("do not replace it wholesale", result.stdout)
        self.assertIn(str(REPOSITORY / ".ai" / "templates" / "project" / "AGENTS.md"), result.stdout)
        self.assertIn("Analysis-layout migration:", result.stdout)
        self.assertIn("Preserve each analysis directory", result.stdout)
        self.assertIn("Skills-layout migration:", result.stdout)
        self.assertIn("Treat `skills/` as a container of skill directories", result.stdout)
        self.assertIn("move each loose project-local skill Markdown file", result.stdout)
        self.assertIn("Every migrated or newly created skill directory must contain `SKILL.md`", result.stdout)
        self.assertIn("Wiki-index migration (schema 7 to 8):", result.stdout)
        self.assertIn("Inbox-and-analysis forms migration (schema 8 to 9):", result.stdout)
        self.assertIn("Move creating and pending form Markdown files from `.ai/forms/` to `.ai/inbox/`", result.stdout)
        self.assertIn("Move answered forms and their form-specific supporting material from `.ai/forms/answered/`", result.stdout)
        self.assertIn("Update consumer provenance to schema 9", result.stdout)
        self.assertIn("do not write schema 8 provenance as an intermediate state", result.stdout)
        self.assertIn("Work-and-forms layout migration (schemas 5 and earlier):", result.stdout)
        self.assertIn("Move each Markdown file from `work/doing/` to `work/`", result.stdout)
        self.assertIn("Creating and pending forms now live directly in `forms/`", result.stdout)
        self.assertIn("Procedure-to-skill migration (schema 6 to 7):", result.stdout)
        self.assertIn("For schema 5 or 6, or any existing `.ai/workflows/`", result.stdout)
        self.assertIn("Do not delete or rewrite legacy workflow files", result.stdout)
        self.assertIn("Update the consumer `AGENTS.md` context map", result.stdout)

    def test_root_and_consumer_agents_are_aligned(self):
        root = (REPOSITORY / "AGENTS.md").read_text(encoding="utf-8")
        template = (REPOSITORY / ".ai" / "templates" / "project" / "AGENTS.md").read_text(encoding="utf-8")
        self.assertEqual(template.count("**Project instructions:**"), 1)
        self.assertEqual(root.count("**Project instructions:**"), 1)
        self.assertIn("analyses/", root)
        self.assertIn("analyses/", template)
        self.assertNotIn("investigations/", root)
        self.assertNotIn("investigations/", template)
        for shared_contract in (
            "**Optional shared context:**",
            "A dedicated worktree is temporary execution space, not permanent project inventory.",
            "Never remove the current worktree, a dirty worktree, or an unmerged branch.",
            "explicit task instructions take precedence over project instructions",
            "**Discovery:** Treat `.ai/` as the repository's persistent memory.",
            "Every activity must be tracked in `.ai/work/`.",
            "**Project instructions:** At startup, discover applicable project rules in `.ai/rules/`",
            "Read `wiki/INDEX.md` before navigating",
            "`wiki/INDEX.md` is required whenever the wiki contains pages",
            "Wiki page filenames must be informative, specific, stable, lowercase `kebab-case` slugs",
            "Keep essential cross-cutting pages directly in `wiki/INDEX.md`",
            "Each content page must appear in exactly one index",
            "Use `.ai/templates/wiki-index.md` and `.ai/templates/wiki-topic-index.md`",
            "update its owning index in the same change",
            "Each analysis is a directory named `YYYYMMDD_HHMM_<slug>/`",
            "Active or paused analyses live directly under `analyses/`",
            "Every form must belong to an originating analysis",
            "When the user has finished, preserve all responses and form-specific supporting material, set status to `answered`, and move the same form file to `analyses/<origin>/forms/`",
            "three to six specific, descriptive words",
            "move the entire analysis directory to `closed/done/` or `closed/wontdo/`",
            "`decisions/` is intentionally flat",
            "every decision is one Markdown file directly under this directory",
            "`skills/` is a container of skill directories",
            "`skills/` is not a flat collection of skill files",
            "each skill is a directory, never a loose Markdown file directly under `skills/`",
            "Markdown body as the canonical, human-readable task record",
            "Keep the `Overview` and `Work checklist` current",
            "Keep `progress.completed` and `progress.total`",
            "Synchronize YAML with the Markdown",
            "Start work items from `.ai/templates/work-item.md`",
            "## 3. Work Management",
            "## 4. Logs",
            "## 5. Wiki",
            "## 6. Analyses",
            "## 7. Decisions",
            "## 8. Inbox and forms",
            "## 9. Rules",
            "Every skill's `SKILL.md` must state when it applies",
            "read and follow each applicable `SKILL.md` completely",
            "## 10. Skills",
            "## 11. Templates",
            "## 12. Operating Principles",
        ):
            with self.subTest(shared_contract=shared_contract):
                self.assertIn(shared_contract, root)
                self.assertIn(shared_contract, template)

    def test_agents_require_delivery_handoff_before_claiming_completion(self):
        for path in (
            REPOSITORY / "AGENTS.md",
            REPOSITORY / ".ai" / "templates" / "project" / "AGENTS.md",
        ):
            text = path.read_text(encoding="utf-8")
            for contract in (
                "A task is complete only when its implementation is verified and its delivery boundary is satisfied",
                "If the delivery path is already explicit and authorized, continue through the project's safe delivery procedure.",
                "If it is not explicit, keep the task directly in `work/`",
                "Inspect Markdown task files directly in `work/` first.",
                "Do not create `creating/` or `pending/` subdirectories.",
                "A request to fix or build authorizes the in-scope implementation and verification",
                "If the user explicitly chooses to leave the result isolated",
            ):
                with self.subTest(path=path, contract=contract):
                    self.assertIn(contract, text)

    def test_documented_ai_tree_matches_lifecycle_layout(self):
        for path in (
            REPOSITORY / "AGENTS.md",
            REPOSITORY / ".ai" / "templates" / "project" / "AGENTS.md",
        ):
            text = path.read_text(encoding="utf-8")
            tree = text.split("```text\n", 1)[1].split("```", 1)[0].split(".ai/\n", 1)[1]
            analyses = tree.split("├── analyses/", 1)[1].split("├── decisions/", 1)[0]
            decisions = tree.split("├── decisions/", 1)[1].split("├── inbox/", 1)[0]
            inbox = tree.split("├── inbox/", 1)[1].split("├── global/", 1)[0]
            work = tree.split("├── work/", 1)[1].split("├── logs/", 1)[0]
            skills = tree.split("├── skills/", 1)[1].split("└── templates/", 1)[0]
            templates = tree.split("└── templates/", 1)[1]

            with self.subTest(path=path, section="work"):
                self.assertIn("<ORDER>_<YYYYMMDD>_<HHMM>_<slug>.md", work)
                self.assertIn("next/", work)
                self.assertIn("pool/", work)
                self.assertIn("closed/", work)
                self.assertNotIn("doing/", work)
            with self.subTest(path=path, section="inbox"):
                self.assertIn("YYYYMMDD_HHMM_<slug>.md", inbox)
                self.assertIn("creating or pending state", inbox)
                self.assertNotIn("answered/", inbox)
                self.assertNotIn("forms/", inbox)

            with self.subTest(path=path, section="analyses"):
                for line in (
                    "│   ├── YYYYMMDD_HHMM_<three-to-six-word-slug>/",
                    "│   │   ├── README.md",
                    "│   │   ├── forms/",
                    "│   │   └── ...",
                    "│   └── closed/",
                    "│       ├── done/",
                    "│       │   └── YYYYMMDD_HHMM_slug/",
                    "│       └── wontdo/",
                    "│           └── YYYYMMDD_HHMM_slug/",
                ):
                    self.assertIn(line, analyses)
                self.assertNotIn("doing/", analyses)
                self.assertNotIn("│   ├── done/", analyses)
                self.assertNotIn("│   ├── wontdo/", analyses)
            with self.subTest(path=path, section="decisions"):
                self.assertIn("│   └── YYYYMMDD_HHMM_slug.md", decisions)
                self.assertNotIn("doing/", decisions)
                self.assertNotIn("closed/", decisions)
                self.assertNotIn("│   ├──", decisions)
            with self.subTest(path=path, section="skills"):
                for line in (
                    "│   ├── INDEX.md",
                    "│   └── YYYYMMDD_HHMM_slug/",
                    "│       ├── SKILL.md",
                    "│       └── ...",
                ):
                    self.assertIn(line, skills)
            with self.subTest(path=path, section="templates"):
                self.assertIn("    ├── work-item.md", templates)
                self.assertIn("    ├── wiki-index.md", templates)
                self.assertIn("    └── wiki-topic-index.md", templates)

    def test_work_item_template_is_markdown_first_and_machine_summary_is_compact(self):
        path = REPOSITORY / ".ai" / "templates" / "project" / ".ai" / "templates" / "work-item.md"
        text = path.read_text(encoding="utf-8")
        source_link = REPOSITORY / ".ai" / "templates" / "work-item.md"
        self.assertTrue(source_link.is_symlink())
        self.assertEqual(source_link.resolve(), path.resolve())

        for section in (
            "# <Outcome-oriented title>",
            "## Overview",
            "## Work checklist",
            "## Open questions and blockers",
            "## Findings and investigations",
            "## Ideas and alternatives",
            "## Decisions",
            "## Scope and constraints",
            "## Implementation map",
            "## Acceptance criteria",
            "## Validation evidence",
            "## Activity log",
            "## Related resources",
        ):
            with self.subTest(section=section):
                self.assertIn(section, text)
        self.assertIn("status: active", text)
        self.assertIn("summary: <brief current-state summary>", text)
        self.assertIn("progress:\n  completed: 0\n  total: 0", text)
        self.assertNotIn("acceptance_evidence:", text)

    def test_wiki_indexes_are_flat_complete_and_have_one_owner_per_page(self):
        wiki = REPOSITORY / ".ai" / "wiki"
        root_index = wiki / "INDEX.md"
        topic_indexes = sorted(wiki.glob("INDEX_*.md"))
        content_pages = sorted(
            path for path in wiki.glob("*.md")
            if path.name != "INDEX.md" and not path.name.startswith("INDEX_")
        )
        self.assertTrue(root_index.is_file())
        self.assertTrue(content_pages)
        self.assertTrue(topic_indexes)

        owners = {}
        topic_links = {}
        for index_path in (root_index, *topic_indexes):
            index_text = index_path.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)#]+\.md)\)", index_text):
                target_path = Path(target)
                with self.subTest(index=index_path.name, target=target):
                    self.assertEqual(target_path.name, target, "wiki indexes link only to flat sibling files")
                    self.assertTrue((wiki / target_path).is_file(), f"broken wiki index link: {target}")
                if target.startswith("INDEX_"):
                    self.assertEqual(index_path.name, "INDEX.md", "topic indexes link directly from the root")
                    topic_links.setdefault(target, []).append(index_path.name)
                else:
                    owners.setdefault(target, []).append(index_path.name)

        self.assertEqual(set(owners), {page.name for page in content_pages})
        for core_page in ("gamk-source-and-consumer-model.md", "platform-support-and-validation.md"):
            with self.subTest(core_page=core_page):
                self.assertEqual(owners.get(core_page), ["INDEX.md"])
        for page in content_pages:
            with self.subTest(page=page.name):
                self.assertRegex(page.name, r"^[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
                self.assertEqual(len(owners.get(page.name, [])), 1)
        for topic_index in topic_indexes:
            with self.subTest(topic_index=topic_index.name):
                self.assertRegex(topic_index.name, r"^INDEX_[a-z0-9]+(?:-[a-z0-9]+)*\.md$")
                self.assertEqual(topic_links.get(topic_index.name), ["INDEX.md"])

    def test_mother_extension_names_local_rules_and_skill(self):
        text = (REPOSITORY / ".ai/templates/mother-AGENTS.extensions.md").read_text(encoding="utf-8")
        self.assertIn("canonical GAMK source repository", text)
        self.assertIn("Read every applicable mother-local rule in `.ai/rules/`", text)
        self.assertIn(".ai/skills/20261102_2005_agents-parity/SKILL.md", text)
        self.assertIn("never installed into consumer projects", text)

    def test_consumer_agents_describe_global_directory_and_symlink_loading(self):
        text = (REPOSITORY / ".ai" / "templates" / "project" / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("attempt to read `.ai/global/INDEX.md` directly", text)
        self.assertIn("do not first test for the path or scan other global directories", text)
        self.assertIn("follow its “Always Read” entries when present", text)
        self.assertIn("must not be required for collaborators", text)
        global_index = (REPOSITORY / "global" / "INDEX.md").read_text(encoding="utf-8")
        self.assertIn("## Category status", global_index)
        self.assertIn("Do not read a category marked `empty`", global_index)
        self.assertIn("Keep this catalog current", global_index)
        self.assertNotIn("GAMK", global_index)
        for redundant_guidance in (
            "Read this index first",
            "Project-local instructions take precedence",
            "explicit task or user instructions",
            "## Load When Relevant",
        ):
            with self.subTest(redundant_guidance=redundant_guidance):
                self.assertNotIn(redundant_guidance, global_index)
        for distribution_term in ("consumer", "symlink", "linked", "copied"):
            with self.subTest(distribution_term=distribution_term):
                self.assertNotIn(distribution_term, global_index.lower())
        self.assertNotIn("workflows/", global_index)
        for category in ("rules", "skills", "hosts"):
            with self.subTest(index_category=category):
                self.assertIn(f"| `{category}/` | `empty` |", global_index)
                actual = [
                    path for path in (REPOSITORY / "global" / category).rglob("*")
                    if path.is_file() and path.name != ".gitkeep"
                ]
                self.assertFalse(actual, f"global index says {category}/ is empty, but found {actual}")
        self.assertNotIn("## Always Read", global_index)
        self.assertNotIn("system-maintenance.md", global_index)
        self.assertNotIn("context-loading.md", global_index)
        self.assertFalse((REPOSITORY / "global" / "rules" / "system-maintenance.md").exists())
        self.assertFalse((REPOSITORY / "global" / "rules" / "context-loading.md").exists())
        self.assertFalse((REPOSITORY / "global" / "workflows").exists())
        for category in ("rules", "skills", "hosts"):
            with self.subTest(global_category=category):
                self.assertTrue((REPOSITORY / "global" / category).is_dir())
        local_rules = (REPOSITORY / ".ai" / "rules" / "INDEX.md").read_text(encoding="utf-8")
        self.assertIn("20261103_0057_gamk-maintenance.md", local_rules)
        self.assertIn("not consumer defaults", (REPOSITORY / ".ai" / "rules" / "20261103_0057_gamk-maintenance.md").read_text(encoding="utf-8"))

    def test_consumer_agents_do_not_embed_mother_only_skill_or_rule_names(self):
        text = (REPOSITORY / ".ai" / "templates" / "project" / "AGENTS.md").read_text(encoding="utf-8")
        self.assertNotIn(".ai/workflows/", text)
        self.assertNotIn("20261102_2005_agents-parity.md", text)
        self.assertNotIn("20261102_2005_structural-upgrade.md", text)
        self.assertNotIn("20261102_2321_finish-completed-worktree.md", text)
        self.assertNotIn("finish-worktree.py", text)
        self.assertNotIn("GAMK", text)
        self.assertIn("optional `.ai/global/rules/`", text)
        self.assertIn("Global skills remain indexed by `.ai/global/INDEX.md`", text)
        self.assertIn("attempt to read `.ai/global/INDEX.md` directly", text)
        self.assertIn("Do not assume every category exists.", text)
        self.assertNotIn("canonical source repository may maintain a local index", text)

    def test_worktree_cleanup_is_shared_and_tool_independent(self):
        text = (REPOSITORY / ".ai" / "templates" / "project" / "AGENTS.md").read_text(encoding="utf-8")
        for shared_contract in (
            "A dedicated worktree is temporary execution space, not permanent project inventory.",
            "Worktrees provide parallel isolation; they do not create a shared lock or make one agent wait for another.",
            "Do not wait for its owner or ask the user to coordinate solely because branches share a base or touch the same files.",
            "Commit and integrate your branch independently through the repository's approved Git workflow.",
            "Other worktrees do not need to be clean, merged, or removed before you integrate or clean up your own.",
            "the target branch is already merged into the base branch",
            "the target has no uncommitted or untracked files",
            "the target's `.ai/work/` root has no active or paused task files",
            "git worktree remove .git-worktrees/<worktree-name>",
            "git branch -d <branch>",
            "git worktree prune",
            "Never use `git worktree remove --force` or `git branch -D`",
        ):
            with self.subTest(shared_contract=shared_contract):
                self.assertIn(shared_contract, text)

        extension = (REPOSITORY / ".ai/templates/mother-AGENTS.extensions.md").read_text(encoding="utf-8")
        self.assertNotIn("finish-completed-worktree", extension)
        self.assertNotIn("finish-worktree.py", extension)

    def test_install_fails_before_any_write_for_existing_agents_or_ai_directory(self):
        for signal in ("agents", "ai"):
            with self.subTest(signal=signal):
                root = self.project(signal)
                if signal == "agents":
                    (root / "AGENTS.md").write_text("owner instructions\n")
                else:
                    (root / ".ai").mkdir()
                    (root / ".ai" / "keep.md").write_text("keep\n")
                before = self.snapshot(root)

                result = self.invoke("install", root)

                self.assertEqual(result.returncode, 2)
                self.assertIn("No files were changed", result.stderr)
                self.assertIn("plan", result.stderr)
                self.assertEqual(self.snapshot(root), before)

    def test_known_agent_configuration_blocks_install(self):
        root = self.project()
        (root / ".cursor" / "rules").mkdir(parents=True)
        (root / ".cursor" / "rules" / "project.mdc").write_text("rule\n")
        before = self.snapshot(root)

        result = self.invoke_cli("install", root, "--mode", "full")

        self.assertEqual(result.returncode, 2)
        self.assertIn(".cursor/rules", result.stderr)
        self.assertEqual(self.snapshot(root), before)

    def test_non_ai_destination_collision_is_found_before_writes(self):
        root = self.project()
        (root / "README.md").write_text("existing project readme\n")
        before = self.snapshot(root)
        result = install.preflight(install.Target(root, root / ".ai"), "full")
        self.assertFalse(result.signals)
        self.assertEqual(self.snapshot(root), before)

    def test_clean_install_creates_structure_manifest_and_local_symlink_without_git_mutations(self):
        root = self.project()
        result = self.invoke("install", root)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue((root / "AGENTS.md").is_file())
        self.assertTrue((root / ".ai" / "work").is_dir())
        self.assertFalse((root / ".ai" / "work" / "doing").exists())
        self.assertTrue((root / ".ai" / "inbox").is_dir())
        self.assertFalse((root / ".ai" / "forms").exists())
        self.assertTrue((root / ".ai" / "analyses").is_dir())
        self.assertTrue((root / ".ai" / "analyses" / "closed" / "done").is_dir())
        self.assertTrue((root / ".ai" / "analyses" / "closed" / "wontdo").is_dir())
        work_item = root / ".ai" / "templates" / "work-item.md"
        self.assertTrue(work_item.is_file())
        self.assertIn("## Work checklist", work_item.read_text(encoding="utf-8"))
        for template_name in ("wiki-index.md", "wiki-topic-index.md"):
            with self.subTest(template=template_name):
                self.assertTrue((root / ".ai" / "templates" / template_name).is_file())
        self.assertFalse((root / ".ai" / "analyses" / "doing").exists())
        self.assertFalse((root / ".ai" / "analyses" / "done").exists())
        self.assertFalse((root / ".ai" / "analyses" / "wontdo").exists())
        self.assertFalse((root / ".ai" / "investigations").exists())
        self.assertFalse((root / ".ai" / "templates" / "project" / "AGENTS.md").exists())
        self.assertEqual((root / ".ai" / "global").resolve(), REPOSITORY / "global")
        manifest = json.loads((root / ".ai" / "global-manifest.json").read_text())
        self.assertEqual(manifest["format"], install.CONSUMER_MANIFEST_FORMAT)
        self.assertEqual(manifest["base_commit"], install.source_identity(REPOSITORY)[0])
        self.assertEqual(manifest["schema_version"], install.SCHEMA_VERSION)
        self.assertFalse((root / ".ai" / "workflows").exists())
        self.assertEqual(manifest["installation_mode"], "full")
        self.assertNotIn(str(REPOSITORY), json.dumps(manifest))
        self.assertEqual(manifest["source_url"], install.source_identity(REPOSITORY)[1])
        self.assertFalse((root / ".gitignore").exists())
        self.assertEqual(
            subprocess.run(["git", "-C", str(root), "status", "--short"], capture_output=True, text=True).stdout.count(".gitignore"),
            0,
        )
        self.assertIn("ignore `.ai/global`", result.stdout)

    def test_schema_9_layout_has_root_work_inbox_wiki_templates_and_no_workflows(self):
        self.assertEqual(install.SCHEMA_VERSION, 9)
        self.assertIn("work", install.PROJECT_DIRECTORIES)
        self.assertIn("inbox", install.PROJECT_DIRECTORIES)
        self.assertNotIn("forms", install.PROJECT_DIRECTORIES)
        self.assertNotIn("forms/answered", install.PROJECT_DIRECTORIES)
        self.assertNotIn("work/doing", install.PROJECT_DIRECTORIES)
        self.assertNotIn("forms/creating", install.PROJECT_DIRECTORIES)
        self.assertNotIn("forms/pending", install.PROJECT_DIRECTORIES)
        self.assertNotIn("workflows", install.PROJECT_DIRECTORIES)
        self.assertIn("analyses/closed/done", install.PROJECT_DIRECTORIES)
        self.assertIn("analyses/closed/wontdo", install.PROJECT_DIRECTORIES)
        self.assertNotIn("analyses/doing", install.PROJECT_DIRECTORIES)
        self.assertNotIn("analyses/done", install.PROJECT_DIRECTORIES)
        self.assertNotIn("analyses/wontdo", install.PROJECT_DIRECTORIES)
        for wrapper in (
            REPOSITORY / "scripts" / "copy-install.sh",
            REPOSITORY / "scripts" / "copy-install.ps1",
        ):
            text = wrapper.read_text(encoding="utf-8")
            self.assertIn("inbox", text)
            self.assertNotIn("forms/answered", text)
            self.assertIn("analyses/closed/done", text)
            self.assertIn("analyses/closed/wontdo", text)
            self.assertNotIn("analyses/doing", text)
            self.assertNotIn("analyses/done", text)
            self.assertNotIn("analyses/wontdo", text)
            self.assertNotIn("workflows", text)

    def test_source_analysis_folders_are_root_active_or_closed_complete_directories(self):
        analysis_root = REPOSITORY / ".ai" / "analyses"
        self.assertFalse((analysis_root / "doing").exists())
        self.assertFalse((analysis_root / "done").exists())
        self.assertFalse((analysis_root / "wontdo").exists())
        self.assertFalse(any(path.is_file() for path in analysis_root.iterdir()))

        for child in analysis_root.iterdir():
            if child.name == "closed":
                continue
            with self.subTest(active_analysis=child):
                self.assertTrue(child.is_dir())
                self.assertTrue((child / "README.md").is_file())

        closed = analysis_root / "closed"
        for state in ("done", "wontdo"):
            state_dir = closed / state
            self.assertTrue(state_dir.is_dir())
            for child in state_dir.iterdir():
                if child.name == ".gitkeep":
                    continue
                with self.subTest(closed_analysis=child, state=state):
                    self.assertTrue(child.is_dir())
                    self.assertTrue((child / "README.md").is_file())

    def test_source_skills_are_directories_with_skill_entrypoints(self):
        skills_root = REPOSITORY / ".ai" / "skills"
        index = skills_root / "INDEX.md"
        self.assertTrue(index.is_file())
        index_text = index.read_text(encoding="utf-8")
        for child in skills_root.iterdir():
            if child.name == "INDEX.md":
                continue
            with self.subTest(skill=child):
                self.assertTrue(child.is_dir())
                skill = child / "SKILL.md"
                self.assertTrue(skill.is_file())
                self.assertIn("## When to use", skill.read_text(encoding="utf-8"))
                self.assertIn(f"]({child.name}/SKILL.md)", index_text)

    def test_mother_skills_keep_their_exclusive_supporting_scripts(self):
        self.assertTrue((REPOSITORY / ".ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py").is_file())
        self.assertTrue((REPOSITORY / ".ai/skills/20261102_2005_agents-parity/tests/test_generate_mother_agents.py").is_file())
        self.assertTrue((REPOSITORY / ".ai/skills/20261102_2239_powershell-wrapper-validation/scripts/test_powershell_wrappers.py").is_file())
        self.assertTrue((REPOSITORY / ".ai/skills/20261102_2321_finish-completed-worktree/scripts/finish-worktree.py").is_file())
        self.assertTrue((REPOSITORY / ".ai/skills/20261102_2321_finish-completed-worktree/tests/test_finish_worktree.py").is_file())
        self.assertFalse((REPOSITORY / "scripts/generate_mother_agents.py").exists())
        self.assertFalse((REPOSITORY / "scripts/test_powershell_wrappers.py").exists())
        self.assertFalse((REPOSITORY / "scripts/finish-worktree.py").exists())
        self.assertFalse((REPOSITORY / "scripts/test_finish_worktree.py").exists())

    def test_status_reports_not_installed_without_writing(self):
        root = self.project()
        before = self.snapshot(root)

        result = self.invoke_cli("status", root)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Status: not installed", result.stdout)
        self.assertEqual(self.snapshot(root), before)

    def test_status_reports_current_after_install_without_writing(self):
        root = self.project()
        installed = self.invoke("install", root)
        self.assertEqual(installed.returncode, 0, installed.stderr)
        before = self.snapshot(root)
        manifest_before = (root / install.MANIFEST).read_text(encoding="utf-8")

        result = self.invoke_cli("status", root)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Status: current", result.stdout)
        self.assertEqual(self.snapshot(root), before)
        self.assertEqual((root / install.MANIFEST).read_text(encoding="utf-8"), manifest_before)

    def test_status_reports_advanced_source_without_writing(self):
        root = self.project()
        installed = self.invoke("install", root)
        self.assertEqual(installed.returncode, 0, installed.stderr)
        manifest_path = root / install.MANIFEST
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        parent = subprocess.run(
            ["git", "-C", str(REPOSITORY), "rev-parse", "HEAD^"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        manifest["base_commit"] = parent
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        before = self.snapshot(root)
        manifest_before = manifest_path.read_text(encoding="utf-8")

        result = self.invoke_cli("status", root)

        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("global source has advanced", result.stdout)
        self.assertEqual(self.snapshot(root), before)
        self.assertEqual(manifest_path.read_text(encoding="utf-8"), manifest_before)

    def test_status_reports_schema_mismatch_without_writing(self):
        root = self.project()
        installed = self.invoke("install", root)
        self.assertEqual(installed.returncode, 0, installed.stderr)
        manifest_path = root / install.MANIFEST
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["schema_version"] = install.SCHEMA_VERSION + 1
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        before = self.snapshot(root)

        result = self.invoke_cli("status", root)

        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("structural schema differs", result.stdout)
        self.assertEqual(self.snapshot(root), before)

    def test_status_reports_missing_global_link_without_writing(self):
        root = self.project()
        installed = self.invoke("install", root)
        self.assertEqual(installed.returncode, 0, installed.stderr)
        link = root / ".ai" / "global"
        link.unlink()
        before = self.snapshot(root)

        result = self.invoke_cli("status", root)

        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("global link is missing", result.stdout)
        self.assertEqual(self.snapshot(root), before)

    def test_status_accepts_local_mode_without_global_link(self):
        root = self.project()
        installed = self.invoke_cli("install", root, "--mode", "local")
        self.assertEqual(installed.returncode, 0, installed.stderr)
        manifest = json.loads((root / install.MANIFEST).read_text(encoding="utf-8"))
        self.assertEqual(manifest["installation_mode"], "local")
        self.assertFalse((root / ".ai" / "global").exists())
        before = self.snapshot(root)

        result = self.invoke_cli("status", root)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Status: current", result.stdout)
        self.assertIn("local mode", result.stdout)
        self.assertEqual(self.snapshot(root), before)

    def test_status_reports_disconnected_global_source_without_writing(self):
        root = self.project()
        installed = self.invoke_cli("install", root, "--mode", "local")
        self.assertEqual(installed.returncode, 0, installed.stderr)
        copied_global = self.workspace / "global-copy"
        shutil.copytree(REPOSITORY / "global", copied_global)
        link = root / ".ai" / "global"
        link.symlink_to(copied_global, target_is_directory=True)
        before = self.snapshot(root)

        result = self.invoke_cli("status", root)

        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("source checkout identity is unavailable", result.stdout)
        self.assertEqual(self.snapshot(root), before)

    def test_status_is_forwarded_by_shell_wrapper(self):
        root = self.project()
        installed = subprocess.run(
            ["bash", str(REPOSITORY / "scripts" / "install.sh"), "install", str(root)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(installed.returncode, 0, installed.stderr)

        result = subprocess.run(
            ["bash", str(REPOSITORY / "scripts" / "install.sh"), "status", str(root)],
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Status: current", result.stdout)

    def test_local_mode_does_not_create_global_link(self):
        root = self.project()
        result = self.invoke_cli("install", root, "--mode", "local")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((root / ".ai" / "global").exists())
        self.assertTrue((root / ".ai" / "global-manifest.json").exists())

    def test_manifest_records_source_url_when_source_has_origin(self):
        root = self.project()
        with patch.object(install, "source_identity", return_value=("abc123", "https://example.invalid/gamk.git")):
            result = install.preflight(install.Target(root, root / ".ai"))
            self.assertEqual(result.source_url, "https://example.invalid/gamk.git")

    def test_current_and_legacy_manifest_identifiers_are_readable(self):
        source = install.source_manifest(REPOSITORY)
        self.assertEqual(source["format"], install.SOURCE_MANIFEST_FORMAT)
        self.assertEqual(source["repository_name"], install.PROJECT_SLUG)

        legacy_global = self.workspace / "legacy-global"
        legacy_global.mkdir()
        (legacy_global / "manifest.json").write_text(
            json.dumps({
                "format": install.LEGACY_SOURCE_MANIFEST_FORMAT,
                "schema_version": install.SCHEMA_VERSION,
                "repository_name": install.LEGACY_REPOSITORY_NAME,
            }),
            encoding="utf-8",
        )
        self.assertEqual(
            install.source_manifest_from_global(legacy_global)["repository_name"],
            install.LEGACY_REPOSITORY_NAME,
        )

        legacy_consumer = self.workspace / "legacy-consumer.json"
        legacy_consumer.write_text(
            json.dumps({
                "format": install.LEGACY_CONSUMER_MANIFEST_FORMAT,
                "schema_version": install.SCHEMA_VERSION,
                "source_url": None,
                "base_commit": "abc123",
            }),
            encoding="utf-8",
        )
        self.assertEqual(
            install.consumer_manifest(legacy_consumer)["format"],
            install.LEGACY_CONSUMER_MANIFEST_FORMAT,
        )

    def test_source_url_credentials_are_not_persisted(self):
        with patch.object(install, "run_git") as git:
            git.side_effect = [
                subprocess.CompletedProcess([], 0, "abc123\n", ""),
                subprocess.CompletedProcess([], 0, "https://token:secret@example.invalid/repo.git\n", ""),
            ]
            self.assertEqual(
                install.source_identity(REPOSITORY)[1],
                "https://example.invalid/repo.git",
            )

    def test_exact_global_destination_only_installs_link(self):
        root = self.project()
        link = root / ".ai" / "global"
        result = self.invoke_cli("install", link, "--mode", "global")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(link.resolve(), REPOSITORY / "global")
        self.assertFalse((root / "AGENTS.md").exists())
        self.assertFalse((root / ".ai" / "global-manifest.json").exists())

    def test_global_link_install_is_idempotent_when_link_already_matches(self):
        root = self.project()
        link = root / ".ai" / "global"
        link.parent.mkdir()
        link.symlink_to(REPOSITORY / "global", target_is_directory=True)
        result = self.invoke_cli("install", link, "--mode", "global")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(link.resolve(), REPOSITORY / "global")

    def test_global_mode_refuses_occupied_destination_without_mutation(self):
        root = self.project()
        link = root / ".ai" / "global"
        link.mkdir(parents=True)
        (link / "owned.txt").write_text("keep\n")
        before = self.snapshot(root)
        result = self.invoke_cli("install", link, "--mode", "global")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(self.snapshot(root), before)

    def test_mother_commands_are_read_only_and_refuse_missing_link(self):
        link = REPOSITORY / ".ai" / "global"
        self.assertTrue(link.is_symlink())
        self.assertEqual(os.readlink(link), "../global")
        for command in ("plan-mother", "init-mother"):
            result = self.invoke_cli(command)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(link.is_symlink())
            self.assertEqual(os.readlink(link), "../global")

        copied_source = self.workspace / "source-copy"
        shutil.copytree(REPOSITORY, copied_source, symlinks=True,
                        ignore=shutil.ignore_patterns(".git", "__pycache__"))
        missing_link = copied_source / ".ai" / "global"
        missing_link.unlink()
        for command in ("plan-mother", "init-mother"):
            result = subprocess.run(
                [sys.executable, str(copied_source / "scripts" / "install.py"), command],
                cwd=self.workspace,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(missing_link.exists())
            self.assertFalse(missing_link.is_symlink())

    def test_repair_link_repairs_broken_symlink_and_refuses_real_directory(self):
        root = self.project()
        link = root / ".ai" / "global"
        link.parent.mkdir()
        link.symlink_to(root / "missing", target_is_directory=True)

        result = self.invoke_cli("repair-link", root / ".ai" / "global")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(link.resolve(), REPOSITORY / "global")

        link.unlink()
        link.mkdir()
        before = self.snapshot(root)
        refused = self.invoke_cli("repair-link", root / ".ai" / "global")
        self.assertEqual(refused.returncode, 1)
        self.assertIn("Refusing to replace", refused.stderr)
        self.assertEqual(self.snapshot(root), before)

    def test_install_rolls_back_new_files_if_link_creation_fails(self):
        root = self.project()
        before = self.snapshot(root)
        target = install.resolve_target(root, root)
        result = install.preflight(target, "full")
        with patch.object(install, "create_link", side_effect=OSError("simulated link failure")):
            with self.assertRaisesRegex(OSError, "simulated link failure"):
                install.install(target, result, "full")
        self.assertEqual(self.snapshot(root), before)

    def test_preflight_detects_manifest_directory_collision(self):
        root = self.project()
        (root / ".ai" / "global-manifest.json").mkdir(parents=True)
        result = install.preflight(install.Target(root, root / ".ai"))
        self.assertTrue(any(signal.path == root / ".ai" / "global-manifest.json" for signal in result.signals))

    def test_repair_link_preflight_does_not_block_on_existing_project_context(self):
        root = self.project()
        (root / "AGENTS.md").write_text("existing\n")
        (root / ".ai").mkdir()
        target = install.resolve_target(root, root)
        result = install.preflight(target, "repair")
        self.assertFalse(result.signals)
        link = root / ".ai" / "global"
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(install.repair_link(target, result), 0)
        self.assertTrue(link.is_symlink())

    def test_repair_link_blocks_existing_non_symlink_without_creating_ai_dir(self):
        root = self.project()
        target = install.resolve_target(root, root)
        (root / ".ai").write_text("not a directory")
        before = self.snapshot(root)
        result = self.invoke_cli("repair-link", root)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.snapshot(root), before)

    def test_installing_into_mother_refuses_without_mutation(self):
        target = install.Target(REPOSITORY, REPOSITORY / ".ai", "project")
        result = install.preflight(target)
        self.assertTrue(any("mother repository" in signal.reason for signal in result.signals))

    def test_installing_into_mother_never_creates_absolute_consumer_link(self):
        target = install.Target(REPOSITORY, REPOSITORY / ".ai", "project")
        result = install.preflight(target)
        before = sorted(path.relative_to(REPOSITORY).as_posix() for path in REPOSITORY.rglob("*") if ".git" not in path.parts)
        self.assertEqual(install.install(target, result, "full"), 2)
        after = sorted(path.relative_to(REPOSITORY).as_posix() for path in REPOSITORY.rglob("*") if ".git" not in path.parts)
        self.assertEqual(after, before)

    def test_install_fails_before_writing_when_global_link_destination_is_occupied(self):
        root = self.project()
        (root / ".ai").mkdir()
        (root / ".ai" / "global").mkdir()
        before = self.snapshot(root)
        result = self.invoke_cli("install", root, "--mode", "full")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(self.snapshot(root), before)

    def test_preflight_detects_top_level_known_agent_files(self):
        root = self.project()
        (root / "CLAUDE.md").write_text("instructions\n")
        signals = install.collect_signals(install.Target(root, root / ".ai", "project"), REPOSITORY)
        self.assertTrue(any(signal.path == root / "CLAUDE.md" for signal in signals))

    def test_preflight_detects_nested_agents_file(self):
        root = self.project()
        nested = root / "packages" / "api" / "AGENTS.md"
        nested.parent.mkdir(parents=True)
        nested.write_text("nested instructions\n")
        signals = install.collect_signals(install.Target(root, root / ".ai", "project"), REPOSITORY)
        self.assertTrue(any(signal.path == nested for signal in signals))

    def test_target_resolution_accepts_ai_dir_and_global_destination(self):
        root = self.project()
        self.assertEqual(install.resolve_target(root / ".ai", root).ai_dir, root / ".ai")
        resolved = install.resolve_target(root / ".ai" / "global", root)
        self.assertEqual(resolved.root, root)
        self.assertEqual(resolved.kind, "global")

    def test_global_only_mode_does_not_require_project_template_signal_clearance(self):
        root = self.project()
        (root / "AGENTS.md").write_text("existing project instructions\n")
        result = self.invoke_cli("install", root, "--mode", "global")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((root / "AGENTS.md").read_text(), "existing project instructions\n")
        self.assertEqual((root / ".ai" / "global").resolve(), REPOSITORY / "global")

    def test_local_mode_blocks_existing_agents_and_manifest_destinations(self):
        for relative in ("AGENTS.md", ".ai/global-manifest.json"):
            with self.subTest(relative=relative):
                root = self.project(relative.replace("/", "_"))
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("owner data\n")
                before = self.snapshot(root)
                result = self.invoke_cli("install", root, "--mode", "local")
                self.assertEqual(result.returncode, 2)
                self.assertEqual(self.snapshot(root), before)

    def test_no_subcommand_invokes_read_only_plan_through_shell_wrapper(self):
        root = self.project()
        result = subprocess.run(
            ["bash", str(REPOSITORY / "scripts" / "install.sh"), str(root)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("No known migration signals", result.stdout)

    def test_python_free_copy_installer_copies_minimal_files_and_refuses_existing_context(self):
        root = self.project()
        copied = subprocess.run(
            ["bash", str(REPOSITORY / "scripts" / "copy-install.sh"), str(root)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(copied.returncode, 0, copied.stderr)
        self.assertTrue((root / "AGENTS.md").is_file())
        self.assertTrue((root / ".ai" / "work").is_dir())
        self.assertFalse((root / ".ai" / "work" / "doing").exists())
        self.assertTrue((root / ".ai" / "inbox").is_dir())
        self.assertFalse((root / ".ai" / "forms").exists())
        self.assertTrue((root / ".ai" / "templates" / "work-item.md").is_file())
        self.assertTrue((root / ".ai" / "templates" / "wiki-index.md").is_file())
        self.assertTrue((root / ".ai" / "templates" / "wiki-topic-index.md").is_file())
        self.assertFalse((root / ".ai" / "global-manifest.json").exists())

        other = self.project("copy-conflict")
        (other / "AGENTS.md").write_text("keep\n")
        before = self.snapshot(other)
        refused = subprocess.run(
            ["bash", str(REPOSITORY / "scripts" / "copy-install.sh"), str(other)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(refused.returncode, 2)
        self.assertIn("No files were copied", refused.stderr)
        self.assertEqual(self.snapshot(other), before)

    def test_subprocess_never_auto_merges_existing_agents_even_with_yes(self):
        root = self.project()
        original = "user-owned\n"
        (root / "AGENTS.md").write_text(original)
        result = self.invoke("install", root, "--yes")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((root / "AGENTS.md").read_text(), original)


if __name__ == "__main__":
    unittest.main()
