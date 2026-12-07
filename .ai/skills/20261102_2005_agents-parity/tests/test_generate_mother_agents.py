"""Regression tests for the mother instruction generator packaged with this skill."""

from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path


REPOSITORY = next(
    parent for parent in Path(__file__).resolve().parents
    if (parent / ".ai/templates/project/AGENTS.md").is_file()
)
GENERATOR = REPOSITORY / ".ai/skills/20261102_2005_agents-parity/scripts/generate_mother_agents.py"


class MotherAgentsGeneratorTests(unittest.TestCase):
    def invoke_generator(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(GENERATOR), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_generation_is_deterministic_and_separates_extensions(self):
        result = self.invoke_generator()
        self.assertEqual(result.returncode, 0, result.stderr)
        generated = (REPOSITORY / "AGENTS.md").read_text(encoding="utf-8")
        template = (REPOSITORY / ".ai/templates/project/AGENTS.md").read_text(encoding="utf-8")
        extension = (REPOSITORY / ".ai/templates/mother-AGENTS.extensions.md").read_text(encoding="utf-8").strip()

        self.assertTrue(generated.startswith(template.rstrip() + "\n\n"))
        self.assertEqual(generated.count("# Agent Instructions"), 1)
        self.assertTrue(generated.endswith(extension + "\n"))
        self.assertIn("mother-local rule", generated)
        self.assertIn("canonical GAMK source repository", generated)
        self.assertNotIn("Mother repository extensions", template)
        self.assertNotIn(".ai/rules/20261102_2005_agents-parity.md", template)

        check = self.invoke_generator("--check")
        self.assertEqual(check.returncode, 0, check.stderr)

        (REPOSITORY / "AGENTS.md").write_text("stale\n", encoding="utf-8")
        stale = self.invoke_generator("--check")
        self.assertEqual(stale.returncode, 1)
        self.assertEqual((REPOSITORY / "AGENTS.md").read_text(encoding="utf-8"), "stale\n")
        repaired = self.invoke_generator()
        self.assertEqual(repaired.returncode, 0, repaired.stderr)


if __name__ == "__main__":
    unittest.main()
