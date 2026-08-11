"""Standard-library tests for new_project.py.

Run with:

    python -m unittest scripts.test_new_project -v

from the ``shared`` directory.
"""
from __future__ import annotations

import sys
import tomllib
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


class RenderTests(unittest.TestCase):
    def test_substitutes_tokens(self):
        out = np.render("Hello {{project_name}}", {"project_name": "MyTool"})
        self.assertEqual(out, "Hello MyTool")

    def test_repeated_token_substituted_everywhere(self):
        out = np.render("{{a}}-{{a}}", {"a": "x"})
        self.assertEqual(out, "x-x")

    def test_unresolved_token_raises(self):
        with self.assertRaises(np.ScaffoldError) as ctx:
            np.render("Hello {{missing}}", {"project_name": "MyTool"})
        self.assertIn("missing", str(ctx.exception))

    def test_text_without_tokens_passes_through(self):
        self.assertEqual(np.render("plain text", {}), "plain text")

    def test_build_tokens_has_all_documented_keys(self):
        profiles, bundles = np.load_profiles(np.PROFILES_PATH)
        cfg = np.resolve_config("standard", profiles, {}, bundles)
        tokens = np.build_tokens(
            np.derive_names("MyTool"), cfg, "A tool.", "3.14"
        )
        for key in (
            "project_name", "package_name", "description",
            "python_version", "ruff_target", "date", "year",
        ):
            self.assertIn(key, tokens)

    def test_ruff_target_derived_from_python_version(self):
        profiles, bundles = np.load_profiles(np.PROFILES_PATH)
        cfg = np.resolve_config("standard", profiles, {}, bundles)
        tokens = np.build_tokens(np.derive_names("MyTool"), cfg, "A tool.", "3.14")
        self.assertEqual(tokens["ruff_target"], "py314")

    def test_malformed_token_with_spaces_raises(self):
        with self.assertRaises(np.ScaffoldError):
            np.render("Hello {{ spaced }}", {"spaced": "value"})

    def test_malformed_token_with_hyphen_raises(self):
        with self.assertRaises(np.ScaffoldError):
            np.render("Hello {{a-b}}", {"a-b": "value"})

    def test_unterminated_token_raises(self):
        with self.assertRaises(np.ScaffoldError):
            np.render("Hello {{project_name", {})

    def test_triple_braces_raises(self):
        with self.assertRaises(np.ScaffoldError):
            np.render("Hello {{{x}}}", {"x": "value"})

    def test_no_braces_roundtrips_unchanged(self):
        text = "This is a plain template with no markup at all."
        self.assertEqual(np.render(text, {}), text)

    def test_flat_json_object_renders_untouched(self):
        text = '{"default": true, "MD013": false}'
        self.assertEqual(np.render(text, {}), text)

    def test_nested_json_object_renders_untouched(self):
        text = '{"[python]": {"editor.x": "explicit"}}'
        self.assertEqual(np.render(text, {}), text)

    def test_python_fstring_renders_untouched(self):
        text = 'print(f"{name} done")'
        self.assertEqual(np.render(text, {}), text)

    def test_python_dict_renders_untouched(self):
        text = 'd = {"a": 1}'
        self.assertEqual(np.render(text, {}), text)

    def test_token_with_json_braces_renders_both(self):
        text = '{"name": "{{project_name}}"}'
        out = np.render(text, {"project_name": "MyTool"})
        self.assertEqual(out, '{"name": "MyTool"}')


class TemplateFileTests(unittest.TestCase):
    def setUp(self):
        profiles, bundles = np.load_profiles(np.PROFILES_PATH)
        cfg = np.resolve_config("full", profiles, {}, bundles)
        self.tokens = np.build_tokens(
            np.derive_names("MyTool"), cfg, "A tool.", "3.14"
        )

    def test_every_template_renders(self):
        templates = sorted(np.PROJECT_TEMPLATES_DIR.glob("*.tmpl"))
        self.assertGreater(len(templates), 0, "no templates found")
        for path in templates:
            with self.subTest(template=path.name):
                out = np.render(path.read_text(encoding="utf-8"), self.tokens)
                self.assertNotIn("{{", out)

    def test_json_templates_parse(self):
        import json
        for name in ("markdownlint.json.tmpl", "vscode-settings.json.tmpl"):
            with self.subTest(template=name):
                text = (np.PROJECT_TEMPLATES_DIR / name).read_text(encoding="utf-8")
                json.loads(np.render(text, self.tokens))

    def test_pyproject_template_parses(self):
        text = (np.PROJECT_TEMPLATES_DIR / "pyproject.toml.tmpl").read_text(
            encoding="utf-8"
        )
        parsed = tomllib.loads(np.render(text, self.tokens))
        self.assertEqual(parsed["project"]["name"], "MyTool")


class FilePlanTests(unittest.TestCase):
    def setUp(self):
        self.profiles, self.bundles = np.load_profiles(np.PROFILES_PATH)
        self.names = np.derive_names("MyTool")

    def plan_for(self, profile, **overrides):
        cfg = np.resolve_config(profile, self.profiles, overrides, self.bundles)
        return dict(np.build_file_plan(cfg, self.names)), cfg

    def test_script_profile_is_minimal(self):
        plan, _ = self.plan_for("script")
        self.assertIn("my_tool.py", plan)
        self.assertIn("AGENTS.md", plan)
        self.assertIn(".gitignore", plan)
        self.assertIn(".vscode/settings.json", plan)
        self.assertNotIn("pyproject.toml", plan)
        self.assertNotIn("CLAUDE.md", plan)

    def test_no_profile_creates_documentation(self):
        for profile in ("script", "tool", "standard", "full"):
            plan, _ = self.plan_for(profile)
            with self.subTest(profile=profile):
                self.assertNotIn("README.md", plan)
                self.assertNotIn("TODO.md", plan)
                self.assertFalse(
                    [p for p in plan if p.startswith("docs/")],
                    "scaffolder must not create docs/",
                )

    def test_standard_uses_src_layout_and_all_agent_files(self):
        plan, _ = self.plan_for("standard")
        self.assertIn("src/my_tool/__init__.py", plan)
        self.assertIn("src/my_tool/__main__.py", plan)
        self.assertIn("AGENTS.md", plan)
        self.assertIn("CLAUDE.md", plan)
        self.assertIn(".github/copilot-instructions.md", plan)

    def test_full_adds_ci_and_continuity(self):
        plan, _ = self.plan_for("full")
        self.assertIn(".github/workflows/ci.yml", plan)
        self.assertIn(".ai/PROJECT_STATE.md", plan)
        self.assertIn(".ai/SESSION_LOG.md", plan)

    def test_script_with_tests_override_gains_tests(self):
        plan, _ = self.plan_for("script", tests=True)
        self.assertTrue([p for p in plan if p.startswith("tests/")])

    def test_agent_files_none_writes_no_agent_files(self):
        plan, _ = self.plan_for("standard", agent_files="none")
        self.assertNotIn("AGENTS.md", plan)
        self.assertNotIn("CLAUDE.md", plan)

    def test_every_planned_template_exists(self):
        for profile in ("script", "tool", "standard", "full"):
            plan, _ = self.plan_for(profile)
            for dest, template in plan.items():
                if template:
                    with self.subTest(profile=profile, dest=dest):
                        self.assertTrue(
                            (np.PROJECT_TEMPLATES_DIR / template).is_file(),
                            f"missing template {template}",
                        )


if __name__ == "__main__":
    unittest.main()
