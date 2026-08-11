"""Standard-library tests for new_project.py.

Run with:

    python -m unittest scripts.test_new_project -v

from the ``shared`` directory.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent

sys.path.insert(0, str(SCRIPT_DIR))
import new_project as np  # noqa: E402


class ProfileTests(unittest.TestCase):
    def setUp(self):
        self.profiles, self.bundles = np.load_profiles(np.PROFILES_PATH)

    def test_all_four_presets_load(self):
        self.assertEqual(
            sorted(self.profiles), ["full", "script", "standard", "tool"]
        )

    def test_script_preset_is_minimal(self):
        cfg = np.resolve_config("script", self.profiles, {}, self.bundles)
        self.assertEqual(cfg["layout"], "flat")
        self.assertEqual(cfg["agent_files"], "stub")
        self.assertEqual(cfg["doc_tier"], "none")
        self.assertFalse(cfg["tests"])
        self.assertFalse(cfg["git"])

    def test_full_preset_enables_ci_and_continuity(self):
        cfg = np.resolve_config("full", self.profiles, {}, self.bundles)
        self.assertTrue(cfg["ci"])
        self.assertTrue(cfg["continuity"])
        self.assertEqual(cfg["doc_tier"], "full")

    def test_override_beats_preset(self):
        cfg = np.resolve_config("script", self.profiles, {"tests": True}, self.bundles)
        self.assertTrue(cfg["tests"])
        self.assertEqual(cfg["layout"], "flat")

    def test_unknown_profile_raises(self):
        with self.assertRaises(np.ScaffoldError):
            np.resolve_config("nope", self.profiles, {}, self.bundles)

    def test_libs_expand_from_bundles(self):
        cfg = np.resolve_config("script", self.profiles, {"libs": ["data"]}, self.bundles)
        self.assertIn("pandas", cfg["packages"])

    def test_unknown_bundle_raises(self):
        with self.assertRaises(np.ScaffoldError):
            np.resolve_config("script", self.profiles, {"libs": ["nosuch"]}, self.bundles)

    def test_dev_bundle_implied_by_tests(self):
        cfg = np.resolve_config("standard", self.profiles, {}, self.bundles)
        self.assertIn("pytest", cfg["packages"])


class NameTests(unittest.TestCase):
    def test_camel_case_becomes_snake_package(self):
        names = np.derive_names("MyTool")
        self.assertEqual(names["project_name"], "MyTool")
        self.assertEqual(names["package_name"], "my_tool")

    def test_consecutive_capitals_handled(self):
        self.assertEqual(np.derive_names("DSSPad")["package_name"], "dss_pad")

    def test_hyphens_and_spaces_become_underscores(self):
        self.assertEqual(np.derive_names("my-cool tool")["package_name"], "my_cool_tool")

    def test_package_override_wins(self):
        names = np.derive_names("MyTool", package_override="custom_pkg")
        self.assertEqual(names["package_name"], "custom_pkg")

    def test_path_separator_rejected(self):
        with self.assertRaises(np.ScaffoldError):
            np.derive_names("foo/bar")

    def test_leading_digit_rejected(self):
        with self.assertRaises(np.ScaffoldError):
            np.derive_names("9lives")

    def test_empty_name_rejected(self):
        with self.assertRaises(np.ScaffoldError):
            np.derive_names("   ")

    def test_invalid_package_override_rejected(self):
        with self.assertRaises(np.ScaffoldError):
            np.derive_names("MyTool", package_override="not-valid")


if __name__ == "__main__":
    unittest.main()
