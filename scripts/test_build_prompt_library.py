"""Standard-library tests for build_prompt_library.py.

Run with:

    python -m unittest scripts.test_build_prompt_library -v

from the ``shared`` directory, or:

    python scripts/test_build_prompt_library.py
"""
from __future__ import annotations

import re
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
BUILD_SCRIPT = SCRIPT_DIR / "build_prompt_library.py"
COMBINED_OUTPUT = REPO_ROOT / "prompts" / "ai_prompt_library.md"
CHEATSHEET_OUTPUT = REPO_ROOT / "prompts" / "prompt_cheatsheet.md"

sys.path.insert(0, str(SCRIPT_DIR))
import build_prompt_library as bpl  # noqa: E402

REPRESENTATIVE_PROMPTS = [
    "REVIEW_NO_REFACTOR",
    "REVIEW_CORRECTNESS",
    "REVIEW_ENGINEERING_CALCULATIONS",
    "INVESTIGATE_DEFECT",
    "PLAN_IMPLEMENTATION",
    "IMPLEMENT_APPROVED_PLAN",
    "VERIFY_IMPLEMENTATION",
    "REVIEW_DOC_SYNC",
    "REPO_STATUS_REPORT",
    "HANDOFF_GENERATE",
]


def run_build() -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(BUILD_SCRIPT)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )


class BuildScriptTests(unittest.TestCase):
    def test_build_runs_successfully(self):
        result = run_build()
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("Wrote combined library", result.stdout)

    def test_output_exists_at_original_location(self):
        run_build()
        self.assertTrue(COMBINED_OUTPUT.is_file())
        self.assertTrue(CHEATSHEET_OUTPUT.is_file())

    def test_output_not_empty(self):
        run_build()
        self.assertGreater(COMBINED_OUTPUT.stat().st_size, 0)

    def test_deterministic_across_two_runs(self):
        run_build()
        first = COMBINED_OUTPUT.read_bytes()
        first_cs = CHEATSHEET_OUTPUT.read_bytes()
        run_build()
        second = COMBINED_OUTPUT.read_bytes()
        second_cs = CHEATSHEET_OUTPUT.read_bytes()
        self.assertEqual(first, second, "Combined output differed between two runs")
        self.assertEqual(first_cs, second_cs, "Cheat sheet output differed between two runs")

    def test_generated_notice_present(self):
        run_build()
        text = COMBINED_OUTPUT.read_text(encoding="utf-8")
        self.assertIn("GENERATED FILE — DO NOT EDIT DIRECTLY.", text)
        cs_text = CHEATSHEET_OUTPUT.read_text(encoding="utf-8")
        self.assertIn("GENERATED FILE — DO NOT EDIT DIRECTLY.", cs_text)

    def test_no_placeholder_markers_remain(self):
        run_build()
        text = COMBINED_OUTPUT.read_text(encoding="utf-8")
        self.assertNotIn("BEGIN:GLOBAL_HEADER", text)
        self.assertNotIn("BEGIN:GLOBAL_FOOTER", text)
        self.assertNotIn("[TODO]", text)
        self.assertNotIn("[PLACEHOLDER]", text)

    def test_representative_prompts_are_exact_text_searchable(self):
        run_build()
        text = COMBINED_OUTPUT.read_text(encoding="utf-8")
        for name in REPRESENTATIVE_PROMPTS:
            with self.subTest(prompt=name):
                self.assertIn(f"## {name}\n", text)

    def test_no_duplicate_prompt_identifiers(self):
        run_build()
        text = COMBINED_OUTPUT.read_text(encoding="utf-8")
        identifiers = bpl.PROMPT_HEADING_RE.findall(text)
        duplicates = {x for x in identifiers if identifiers.count(x) > 1}
        self.assertEqual(duplicates, set())

    def test_category_order_matches_spec(self):
        run_build()
        text = COMBINED_OUTPUT.read_text(encoding="utf-8")
        expected_order = [name for name, _file in bpl.CATEGORY_ORDER]
        positions = []
        for name in expected_order:
            match = re.search(rf"^## {re.escape(name)}$", text, re.MULTILINE)
            self.assertIsNotNone(match, f"category heading missing: {name}")
            positions.append(match.start())
        self.assertEqual(positions, sorted(positions),
                          "category headings are not in the expected order")

    def test_prompt_order_within_category_preserved(self):
        # Investigation & Planning must list INVESTIGATE_DEFECT before
        # PLAN_IMPLEMENTATION, per the required category content order.
        run_build()
        text = COMBINED_OUTPUT.read_text(encoding="utf-8")
        idx_investigate = text.index("## INVESTIGATE_DEFECT\n")
        idx_plan = text.index("## PLAN_IMPLEMENTATION\n")
        self.assertLess(idx_investigate, idx_plan)

        idx_implement = text.index("## IMPLEMENT_APPROVED_PLAN\n")
        idx_verify = text.index("## VERIFY_IMPLEMENTATION\n")
        self.assertLess(idx_implement, idx_verify)

    def test_all_original_prompt_identifiers_present(self):
        run_build()
        text = COMBINED_OUTPUT.read_text(encoding="utf-8")
        all_expected = []
        for _display_name, filename in bpl.CATEGORY_ORDER:
            content = (bpl.SOURCE_DIR / filename).read_text(encoding="utf-8")
            all_expected.extend(bpl.PROMPT_HEADING_RE.findall(content))
        self.assertEqual(len(all_expected), 27, "unexpected total prompt count in sources")
        for identifier in all_expected:
            with self.subTest(prompt=identifier):
                self.assertIn(f"## {identifier}\n", text)


class ValidationFailureTests(unittest.TestCase):
    """Exercise the library's validation logic directly (no file mutation)."""

    def test_missing_source_file_raises(self):
        with self.assertRaises(bpl.BuildError):
            bpl.read_text(bpl.SOURCE_DIR / "does_not_exist.md")

    def test_marker_extraction_raises_when_missing(self):
        with self.assertRaises(bpl.BuildError):
            bpl.extract_marker_block("no markers here", "GLOBAL_HEADER", "test")

    def test_prompt_heading_regex_excludes_category_and_subheadings(self):
        sample = (
            "## Code Quality\n"
            "## REVIEW_DUPLICATION\n"
            "## Purpose — REVIEW_DUPLICATION\n"
            "## Source of Authority — REVIEW_ENGINEERING_CALCULATIONS\n"
        )
        self.assertEqual(bpl.PROMPT_HEADING_RE.findall(sample), ["REVIEW_DUPLICATION"])


if __name__ == "__main__":
    unittest.main()
