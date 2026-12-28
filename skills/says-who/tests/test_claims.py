"""Tests for claims.py: it must find the lines worth questioning and refuse verdicts without proof."""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
TOOL = SKILL / "scripts" / "claims.py"
HEADER = "| Where | Rule | If wrong | Verdict | Proof | Change |\n|---|---|---|---|---|---|\n"


def run(command, text):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "SKILL.md"
        path.write_text(text, encoding="utf-8")
        result = subprocess.run([sys.executable, "-B", str(TOOL), command, str(path)], capture_output=True, text=True)
        return result.returncode, result.stdout + result.stderr


class ListLines(unittest.TestCase):
    def test_finds_numbers_comparisons_and_authority(self):
        _, out = run("list", "# T\n- Stop after 15 clicks.\n- A big prize is better than a small one.\n- Best practice: write early.\n- Say hello.\n")
        for line in (2, 3, 4):
            self.assertIn(f"SKILL.md:{line} ", out)
        self.assertNotIn("SKILL.md:5 ", out)

    def test_reads_italian_too(self):
        _, out = run("list", "# T\n- Fermati dopo quindici clic, al massimo.\n- Un premio grande è meglio di uno piccolo.\n"
                             "- Buona pratica: scrivi presto.\n- Non rispondere mai di sera.\n- Saluta.\n")
        for line in (2, 3, 4, 5):
            self.assertIn(f"SKILL.md:{line} ", out)
        self.assertNotIn("SKILL.md:6 ", out)

    def test_skips_front_matter_code_headings_and_step_numbers(self):
        _, out = run("list", "---\nversion: 3\n---\n## Step 2\n```\nx = 5\n```\n1. Greet the customer.\n")
        self.assertTrue(out.strip().startswith("0 lines"), out)

    def test_marks_sources_and_declared_choices(self):
        _, out = run("list", "- At least 5 cases (https://example.org).\n- At most 12 questions, our choice.\n")
        self.assertIn("has a source", out)
        self.assertIn("declared choice", out)


class AddedNumbers(unittest.TestCase):
    def test_shows_only_the_numbers_the_improvement_brought_in(self):
        with tempfile.TemporaryDirectory() as folder:
            old, new = Path(folder) / "old", Path(folder) / "new"
            for path in (old, new):
                path.mkdir()
            (old / "SKILL.md").write_text("- Stop after 15 clicks.\n- Ask 8 questions.\n- Overbook up to 20 minutes.\n"
                                          "- Nobody waits over 15 minutes.\n```\nWe keep 20 euros.\n```\n", encoding="utf-8")
            (new / "SKILL.md").write_text("- Stop after 3 / rate clicks.\n- Ask 8 questions.\n- Overbook up to 15 minutes.\n"
                                          "- Nobody waits over 15 minutes.\n- Say hello.\n```\nWe keep 40 euros.\n```\n", encoding="utf-8")
            (new / "evidence.md").write_text("| a | b | c | wrong | calculation: 0.94^15 = 39.5% | d |\n", encoding="utf-8")
            result = subprocess.run([sys.executable, "-B", str(TOOL), "added", str(old), str(new)], capture_output=True, text=True)
        self.assertIn("SKILL.md:1 [new: 3]", result.stdout)
        self.assertIn("SKILL.md:3 [new: 15 minutes]", result.stdout)
        self.assertIn("SKILL.md:7 [new: 40 euros]", result.stdout)
        self.assertIn("\n3 changed lines", result.stdout)


class CheckTable(unittest.TestCase):
    def test_accepts_verdicts_with_proof(self):
        for row in (
            "| a:1 | rule | harm | wrong | calculation: 0.94^15 = 39.5% | stop after 3 / rate |",
            "| a:1 | rule | harm | confirmed | Smith 2023, https://example.org/x | none |",
            "| a:1 | rule | harm | choice | declared by the author | none |",
            "| a:1 | rule | harm | no data | how to check: count replies by weekday | labelled |",
        ):
            code, out = run("check", HEADER + row + "\n")
            self.assertEqual(code, 0, row + out)

    def test_refuses_missing_proof(self):
        for row in (
            "| a:1 | rule | harm | wrong | everybody knows it | changed |",
            "| a:1 | rule | harm | confirmed | https://example.org/2024/x | none |",
            "| a:1 | rule | harm | wrong | Smith 2023, https://example.org/x | - |",
            "| a:1 | rule | harm | not checked | no time | none |",
            "| a:1 | rule | harm | true | Smith 2023, https://example.org/x | none |",
            "| a:1 | rule | - | choice | the author's | none |",
        ):
            code, out = run("check", HEADER + row + "\n")
            self.assertEqual(code, 1, row + out)

    def test_missing_or_empty_table(self):
        self.assertEqual(run("check", "nothing here\n")[0], 2)
        self.assertEqual(run("check", HEADER)[0], 1)

    def test_the_example_in_the_skill_passes(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        table = re.search(r"```markdown\n(\| Where.*?)```", text, re.S).group(1)
        code, out = run("check", table)
        self.assertEqual(code, 0, out)


if __name__ == "__main__":
    unittest.main()
