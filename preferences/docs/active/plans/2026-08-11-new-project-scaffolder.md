# New Project Scaffolder Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build `scripts/new_project.py` and its template set — an agent-agnostic project initializer that scaffolds a Python project at one of four tiers, then bootstraps its environment.

**Architecture:** A single standard-library script reads a `profiles.toml` manifest of feature toggles, renders `.tmpl` files with strict token substitution, writes them transactionally, then runs a best-effort bootstrap (git, venv, install, test). Scaffolding either fully succeeds or leaves the filesystem untouched; bootstrap failures never cost a correct file tree.

**Tech Stack:** Python 3.11+ standard library only — `argparse`, `tomllib`, `pathlib`, `subprocess`, `shutil`, `unittest`. No third-party dependencies.

**Spec:** `../specs/2026-08-11-new-project-scaffolder-design.md`

## Global Constraints

- **Standard library only.** No third-party imports in `new_project.py` or its tests. This is what makes the tool runnable by any agent on any machine.
- **Invoke Python as `python`, never `py`.** The `py` launcher on this machine is broken — it resolves to a non-existent `Python313`. Every command in this plan and every command the tool prints must use `python`.
- **The interpreter is `C:\Program Files\Python314` (Python 3.14).** Every `.venv` is created from it. The `--python` default is therefore `3.14`, not `3.13`, and ruff's `target-version` is derived from that value rather than hardcoded.
- **Tests use `unittest`, not `pytest`.** Pytest is not installed. Match `scripts/test_build_prompt_library.py`. The spec's mention of `tmp_path` is a pytest fixture and does not apply — use `tempfile.TemporaryDirectory`.
- **Run tests with:** `python -m unittest scripts.test_new_project -v` from the `shared` directory.
- **Paths resolve relative to the script, not the CWD.** Follow `build_prompt_library.py`: `SCRIPT_DIR = Path(__file__).resolve().parent`, `REPO_ROOT = SCRIPT_DIR.parent`.
- **`from __future__ import annotations`** at the top of both files, matching repo convention.
- **The scaffolder creates no documentation.** No `docs/`, no `README.md`, no `TODO.md`. That layer belongs to `setup-doc-structure` and `USER_GUIDE.md` Workflow A.
- **Non-destructive always.** Never overwrite an existing file. Refuse a non-empty destination unless `--into-existing`.
- **Exit codes:** `0` success · `1` scaffolding failed, nothing written · `2` scaffold succeeded, one or more bootstrap steps failed.
- **Commit after every task.** Do not batch.

---

## File Structure

| File                          | Responsibility                                                                                                                                                                                                |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `scripts/new_project.py`      | The whole tool. Single file by design: it must be copyable and runnable standalone by any agent, matching the existing `build_prompt_library.py` convention. Organized with the same section-banner comments. |
| `scripts/test_new_project.py` | `unittest` suite. Runs entirely offline with git/venv/install disabled.                                                                                                                                       |
| `templates/profiles.toml`     | Presets, feature toggles, and library bundles. Data only.                                                                                                                                                     |
| `templates/NEW_PROJECT.md`    | Provider-neutral written procedure for agents and humans.                                                                                                                                                     |
| `templates/project/*.tmpl`    | The rendered template files.                                                                                                                                                                                  |

`new_project.py` is expected to reach roughly 500–600 lines. Keep it sectioned with the banner-comment style already used in `build_prompt_library.py` rather than splitting into modules — a multi-file tool would defeat the copy-and-run property that makes it agent-agnostic.

---

### Task 1: Profile loading and toggle resolution

**Files:**

- Create: `templates/profiles.toml`
- Create: `scripts/new_project.py`
- Test: `scripts/test_new_project.py`

**Interfaces:**

- Consumes: nothing.
- Produces: `load_profiles(path: Path) -> tuple[dict, dict]` returning `(profiles, bundles)`; `resolve_config(profile: str, profiles: dict, overrides: dict, bundles: dict) -> dict`; `expand_libs(cfg: dict, bundles: dict) -> list[str]`. `resolve_config` returns the fully-resolved toggle dict with keys `layout`, `agent_files`, `tests`, `lint`, `vscode`, `git`, `ci`, `continuity`, `libs`, `doc_tier`, `profile`, and `packages` — the expanded package list, resolved once here so no downstream function needs the bundles table.

- [ ] **Step 1: Write `templates/profiles.toml`**

```toml
# Presets and feature toggles for scripts/new_project.py.
# A profile is a named preset of toggles. Every toggle is also a CLI flag,
# so a preset is a starting point, not a fixed bundle.
# Adding a tier here requires no Python change.

[bundles]
dev    = ["pytest", "pytest-cov", "ruff", "mypy"]
data   = ["pandas", "numpy", "openpyxl", "XlsxWriter", "tabulate"]
plot   = ["matplotlib", "seaborn"]
geo    = ["shapely", "pyproj", "geopandas", "fiona", "pyshp", "simplekml"]
cli    = ["rich", "colorama", "tqdm", "questionary"]
report = ["python-docx", "reportlab"]

[profiles.script]
layout      = "flat"
agent_files = "stub"
tests       = false
lint        = false
vscode      = true
git         = false
ci          = false
continuity  = false
libs        = ["cli"]
doc_tier    = "none"

[profiles.tool]
layout      = "flat"
agent_files = "stub"
tests       = true
lint        = true
vscode      = true
git         = true
ci          = false
continuity  = false
libs        = ["cli"]
doc_tier    = "light"

[profiles.standard]
layout      = "src"
agent_files = "all"
tests       = true
lint        = true
vscode      = true
git         = true
ci          = false
continuity  = false
libs        = []
doc_tier    = "full"

[profiles.full]
layout      = "src"
agent_files = "all"
tests       = true
lint        = true
vscode      = true
git         = true
ci          = true
continuity  = true
libs        = []
doc_tier    = "full"
```

- [ ] **Step 2: Write the failing test**

Create `scripts/test_new_project.py`:

```python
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


if __name__ == "__main__":
    unittest.main()
```

- [ ] **Step 3: Run test to verify it fails**

Run: `python -m unittest scripts.test_new_project -v`
Expected: FAIL — `ModuleNotFoundError: No module named 'new_project'`

- [ ] **Step 4: Write minimal implementation**

Create `scripts/new_project.py`:

```python
#!/usr/bin/env python3
"""Scaffold a new Python project at a chosen level of formality.

Creates the code and environment half of a new project: directory, package
layout, tooling configuration, agent instruction files, git history, virtual
environment, and dependencies. It deliberately creates no documentation --
``docs/``, ``README.md``, and ``TODO.md`` belong to the ``setup-doc-structure``
skill and ``USER_GUIDE.md`` Workflow A, which this tool hands off to.

Uses only the Python standard library so any agent or shell can run it:

    python scripts/new_project.py MyTool --profile standard --dry-run
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import tomllib
from datetime import date
from pathlib import Path

# ---------------------------------------------------------------------------
# Fixed locations (resolved relative to this script, not the CWD)
# ---------------------------------------------------------------------------

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
TEMPLATES_DIR = REPO_ROOT / "templates"
PROFILES_PATH = TEMPLATES_DIR / "profiles.toml"
PROJECT_TEMPLATES_DIR = TEMPLATES_DIR / "project"

TOGGLE_KEYS = (
    "layout", "agent_files", "tests", "lint",
    "vscode", "git", "ci", "continuity", "libs", "doc_tier",
)


class ScaffoldError(Exception):
    """A precondition failed. Raised before anything is written."""


# ---------------------------------------------------------------------------
# Profiles
# ---------------------------------------------------------------------------

def load_profiles(path: Path) -> tuple[dict[str, dict], dict[str, list[str]]]:
    """Load the profile presets and library bundles from ``profiles.toml``.

    Returns ``(profiles, bundles)``. Nothing is stored at module level, so
    callers cannot depend on load order.
    """
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ScaffoldError(f"profiles manifest not found: {path}") from None
    except tomllib.TOMLDecodeError as exc:
        raise ScaffoldError(f"profiles manifest is not valid TOML: {exc}") from None
    if "profiles" not in data:
        raise ScaffoldError(f"no [profiles] table in {path}")
    return data["profiles"], data.get("bundles", {})


def resolve_config(profile: str, profiles: dict, overrides: dict,
                   bundles: dict[str, list[str]]) -> dict:
    """Merge a preset with CLI overrides into a full toggle dict."""
    if profile not in profiles:
        known = ", ".join(sorted(profiles))
        raise ScaffoldError(f"unknown profile {profile!r}; known profiles: {known}")
    cfg = dict(profiles[profile])
    cfg["profile"] = profile
    for key, value in overrides.items():
        if value is not None:
            cfg[key] = value
    missing = [k for k in TOGGLE_KEYS if k not in cfg]
    if missing:
        raise ScaffoldError(
            f"profile {profile!r} is missing toggles: {', '.join(missing)}"
        )
    for bundle in cfg["libs"]:
        if bundle not in bundles:
            known = ", ".join(sorted(bundles))
            raise ScaffoldError(f"unknown bundle {bundle!r}; known bundles: {known}")
    # Resolve packages once, here, so no downstream function needs the
    # bundles table or can be called in the wrong order.
    cfg["packages"] = expand_libs(cfg, bundles)
    return cfg


def expand_libs(cfg: dict, bundles: dict[str, list[str]]) -> list[str]:
    """Expand the config's bundle names to packages, implying ``dev``."""
    names = list(cfg["libs"])
    if (cfg.get("tests") or cfg.get("lint")) and "dev" not in names:
        names.append("dev")
    packages: list[str] = []
    for bundle in names:
        for package in bundles.get(bundle, []):
            if package not in packages:
                packages.append(package)
    return packages
```

- [ ] **Step 5: Run test to verify it passes**

Run: `python -m unittest scripts.test_new_project -v`
Expected: PASS — 8 tests

- [ ] **Step 6: Commit**

```bash
git add scripts/new_project.py scripts/test_new_project.py templates/profiles.toml
git commit -m "Add profile loading and toggle resolution for the scaffolder"
```

---

### Task 2: Name derivation and validation

**Files:**

- Modify: `scripts/new_project.py`
- Test: `scripts/test_new_project.py`

**Interfaces:**

- Consumes: `ScaffoldError` from Task 1.
- Produces: `derive_names(project_name: str, package_override: str | None = None) -> dict` returning keys `project_name` and `package_name`.

- [ ] **Step 1: Write the failing test**

Append to `scripts/test_new_project.py`:

```python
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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m unittest scripts.test_new_project.NameTests -v`
Expected: FAIL — `AttributeError: module 'new_project' has no attribute 'derive_names'`

- [ ] **Step 3: Write the implementation**

Add to `scripts/new_project.py`, after the profiles section:

```python
# ---------------------------------------------------------------------------
# Names
# ---------------------------------------------------------------------------

_CAMEL_BOUNDARY_1 = re.compile(r"(.)([A-Z][a-z]+)")
_CAMEL_BOUNDARY_2 = re.compile(r"([a-z0-9])([A-Z])")


def derive_names(project_name: str, package_override: str | None = None) -> dict:
    """Derive the project directory name and Python package name."""
    name = project_name.strip()
    if not name:
        raise ScaffoldError("project name is empty")
    if any(sep in name for sep in ("/", "\\", ":")):
        raise ScaffoldError(
            f"project name {project_name!r} must not contain a path separator"
        )

    if package_override is not None:
        package = package_override
    else:
        package = _CAMEL_BOUNDARY_1.sub(r"\1_\2", name)
        package = _CAMEL_BOUNDARY_2.sub(r"\1_\2", package)
        package = re.sub(r"[\s\-.]+", "_", package).lower()
        package = re.sub(r"_+", "_", package).strip("_")

    if not package.isidentifier() or package != package.lower():
        raise ScaffoldError(
            f"derived package name {package!r} is not a valid lowercase "
            f"Python identifier; pass --package to set it explicitly"
        )
    return {"project_name": name, "package_name": package}
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m unittest scripts.test_new_project -v`
Expected: PASS — 16 tests

- [ ] **Step 5: Commit**

```bash
git add scripts/new_project.py scripts/test_new_project.py
git commit -m "Add project and package name derivation"
```

---

### Task 3: Strict template rendering

**Files:**

- Modify: `scripts/new_project.py`
- Test: `scripts/test_new_project.py`

**Interfaces:**

- Consumes: `ScaffoldError`.
- Produces: `build_tokens(names: dict, cfg: dict, description: str, python_version: str) -> dict[str, str]`, `render(text: str, tokens: dict[str, str]) -> str`. `render` raises `ScaffoldError` on any unresolved `{{...}}`.

- [ ] **Step 1: Write the failing test**

```python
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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m unittest scripts.test_new_project.RenderTests -v`
Expected: FAIL — `AttributeError: module 'new_project' has no attribute 'render'`

- [ ] **Step 3: Write the implementation**

```python
# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------

_TOKEN_RE = re.compile(r"\{\{(\w+)\}\}")


def build_tokens(
    names: dict, cfg: dict, description: str, python_version: str
) -> dict[str, str]:
    """Assemble the substitution tokens for a render pass."""
    today = date.today()
    return {
        "project_name": names["project_name"],
        "package_name": names["package_name"],
        "description": description,
        "python_version": python_version,
        # Ruff wants "py314", not "3.14". Derive it so the two never drift.
        "ruff_target": "py" + python_version.replace(".", ""),
        "date": today.isoformat(),
        "year": str(today.year),
    }


def render(text: str, tokens: dict[str, str]) -> str:
    """Substitute ``{{token}}`` placeholders, failing on any left unresolved."""
    def _replace(match: re.Match) -> str:
        key = match.group(1)
        if key not in tokens:
            raise ScaffoldError(f"template uses unknown token {{{{{key}}}}}")
        return tokens[key]

    out = _TOKEN_RE.sub(_replace, text)
    leftover = _TOKEN_RE.search(out)
    if leftover:
        raise ScaffoldError(f"unresolved token {leftover.group(0)} after render")
    return out
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m unittest scripts.test_new_project -v`
Expected: PASS — 21 tests

- [ ] **Step 5: Commit**

```bash
git add scripts/new_project.py scripts/test_new_project.py
git commit -m "Add strict template rendering"
```

---

### Task 4: The template files

**Files:**

- Create: `templates/project/AGENTS.stub.md.tmpl`
- Create: `templates/project/AGENTS.full.md.tmpl`
- Create: `templates/project/CLAUDE.md.tmpl`
- Create: `templates/project/copilot-instructions.md.tmpl`
- Create: `templates/project/pyproject.toml.tmpl`
- Create: `templates/project/gitignore.tmpl`
- Create: `templates/project/markdownlint.json.tmpl`
- Create: `templates/project/vscode-settings.json.tmpl`
- Create: `templates/project/ci.yml.tmpl`
- Create: `templates/project/script.py.tmpl`
- Create: `templates/project/main.py.tmpl`
- Create: `templates/project/test_placeholder.py.tmpl`
- Create: `templates/project/PROJECT_STATE.md.tmpl`
- Create: `templates/project/SESSION_LOG.md.tmpl`
- Test: `scripts/test_new_project.py`

**Interfaces:**

- Consumes: `render`, `build_tokens`.
- Produces: the template files themselves. No new Python symbols.

This task has no TDD cycle of its own beyond a guard test — it is content. The guard test proves every template renders cleanly with the standard token set.

- [ ] **Step 1: Write the guard test**

```python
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
```

Add `import tomllib` to the test file's imports.

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m unittest scripts.test_new_project.TemplateFileTests -v`
Expected: FAIL — "no templates found"

- [ ] **Step 3: Write the agent instruction templates**

`templates/project/AGENTS.stub.md.tmpl`:

```markdown
# AGENTS.md — {{project_name}}

## Scope

Single-script utility: `{{package_name}}.py`. {{description}}

## Development Standards

Collaboration rules, Python coding standards, and engineering policy are loaded
globally from the shared config (`~/.claude/CLAUDE.md` for Claude Code,
`~/.codex/AGENTS.md` for Codex) and apply here without restatement.

## Documentation

This project sits at documentation tier **none**
(`shared/documentation/DOC_STRUCTURE.md` § Documentation tiers). The module
docstring is the documentation — keep it current, and ensure it states the exact
invocation and the third-party dependencies. Do not add a `docs/` tree.

Promote to a higher tier when the script gains a package layout, a test suite,
or a second developer.
```

`templates/project/AGENTS.full.md.tmpl`:

```markdown
# AGENTS.md — {{project_name}}

## Scope

These instructions apply to the entire repository. If a deeper-path `AGENTS.md`
exists, the deeper file may add stricter local rules.

## Project Quick Reference

**What it is:** {{description}}

**Entry point:**

```text
python -m {{package_name}}
```

**Run tests:**

```text
python -m pytest
```

## Development Standards

Collaboration rules, Python coding standards, and engineering policy are loaded
globally from the shared config (`~/.claude/CLAUDE.md` for Claude Code,
`~/.codex/AGENTS.md` for Codex) and apply here without restatement. Policy rules
are mandatory; guidance rules are recommended defaults. Project-specific rules in
this file may be stricter but never weaker than global policy.

## Package Structure

New modules belong in scoped locations that reflect responsibility. Keep
orchestration thin and push logic into focused modules under
`src/{{package_name}}/`.

## Documentation

This project sits at documentation tier **full**
(`shared/documentation/DOC_STRUCTURE.md` § Documentation tiers). The `docs/`
tree, `README.md`, and `TODO.md` are created by the `setup-doc-structure` skill —
see `shared/USER_GUIDE.md` Workflow A. Do not hand-create docset documents;
use the `04`–`18` prompts.

```

`templates/project/CLAUDE.md.tmpl`:

```markdown
# {{project_name}} — Claude Code Instructions

{{description}}

## Authority

Project facts, structure, and project-specific rules live in
[AGENTS.md](AGENTS.md) — the single source of truth for this repository. Read it
first.

Engineering policy and guidance are loaded globally from `~/.claude/CLAUDE.md`
and apply here without restatement.

This file exists so Claude Code finds the project by its own convention; it
deliberately duplicates nothing.
```

`templates/project/copilot-instructions.md.tmpl`:

```markdown
# Copilot Instructions — {{project_name}}

{{description}}

Before starting substantive work in this repository:

1. Read [AGENTS.md](../AGENTS.md) — the single source of truth for project
   facts, structure, and project-specific rules.
2. Follow the shared engineering policy referenced there.

This file exists so Copilot finds the project by its own convention; it
deliberately duplicates nothing.
```

- [ ] **Step 4: Write the configuration templates**

`templates/project/pyproject.toml.tmpl`:

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "{{project_name}}"
version = "0.1.0"
description = "{{description}}"
requires-python = ">={{python_version}}"
dependencies = []

[tool.setuptools.packages.find]
where = ["src"]

[tool.ruff]
line-length = 88
target-version = "{{ruff_target}}"

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]

[tool.mypy]
python_version = "{{python_version}}"
warn_return_any = true
warn_unused_configs = true
disallow_untyped_defs = true

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"
```

`templates/project/gitignore.tmpl`:

```text
# Python
__pycache__/
*.py[cod]
*.pyo
*.egg-info/
build/
dist/

# Environments
.venv/
venv/

# Tooling caches
.pytest_cache/
.mypy_cache/
.ruff_cache/
.coverage
htmlcov/

# OS / editor cruft
.DS_Store
Thumbs.db
```

`templates/project/markdownlint.json.tmpl`:

```json
{
  "default": true,
  "MD013": false,
  "MD033": false,
  "MD041": false
}
```

`templates/project/vscode-settings.json.tmpl`:

```json
{
  "python.defaultInterpreterPath": ".venv/Scripts/python.exe",
  "python.testing.pytestEnabled": true,
  "python.testing.unittestEnabled": false,
  "python.testing.pytestArgs": ["tests"],
  "editor.formatOnSave": true,
  "[python]": {
    "editor.codeActionsOnSave": { "source.organizeImports": "explicit" }
  },
  "files.exclude": { "**/__pycache__": true }
}
```

`templates/project/ci.yml.tmpl`:

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "{{python_version}}"
      - name: Install
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements-dev.txt
          pip install -e .
      - name: Lint
        run: |
          ruff check .
          mypy src
      - name: Test
        run: pytest
```

- [ ] **Step 5: Write the code and continuity templates**

`templates/project/script.py.tmpl`:

```python
#!/usr/bin/env python3
"""{{description}}

Extended description of what this script does, the problem it solves, and when
to use it. Replace this paragraph with real content.

Key Responsibilities:
    - Describe the primary responsibility here.

Inputs / Expected Data:
    - Describe expected inputs, formats, and assumptions.

Outputs / Side Effects:
    - Describe what is produced, written, or modified.

Invocation:
    python {{package_name}}.py --help

Dependencies:
    Third-party packages required, and how to install them:

        pip install -r requirements.txt

Limitations / Non-Goals:
    - State explicitly what this script does not do.
"""
from __future__ import annotations

import argparse


def main() -> int:
    """Entry point. Returns a process exit code."""
    parser = argparse.ArgumentParser(description="{{description}}")
    parser.parse_args()
    print("{{project_name}} — replace this with real behavior.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

`templates/project/main.py.tmpl`:

```python
"""{{description}}

Entry point for the {{package_name}} package. Keep this module thin: parse
arguments, wire dependencies, and delegate to focused modules.
"""
from __future__ import annotations

import argparse


def main() -> int:
    """Entry point. Returns a process exit code."""
    parser = argparse.ArgumentParser(prog="{{package_name}}",
                                     description="{{description}}")
    parser.parse_args()
    print("{{project_name}} — replace this with real behavior.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

`templates/project/test_placeholder.py.tmpl`:

```python
"""Placeholder test proving the suite runs and the package imports."""
from __future__ import annotations


def test_package_imports():
    import {{package_name}} as pkg

    assert pkg.__name__ == "{{package_name}}"
```

`templates/project/PROJECT_STATE.md.tmpl`:

```markdown
# Project State — {{project_name}}

**Last verified:** {{date}}

Verify this file against Git and repository evidence before relying on it. If
evidence and this record differ, report the discrepancy rather than silently
rewriting it.

## Verified current state

Scaffolded on {{date}}. No implementation work yet.

## Work in progress

None.

## Branch and commit anchors

- Branch: `main`
- Anchor: initial scaffold commit

## Tests executed

None yet.

## Open decisions and blockers

None recorded.

## Exact next action

Replace the placeholder entry point with real behavior.
```

`templates/project/SESSION_LOG.md.tmpl`:

```markdown
# Session Log — {{project_name}}

Append one compact entry per substantive session. Newest last. Record only
verified facts from repository evidence.

---

**{{date}}** — Project scaffolded from the shared template set. No
implementation work performed.
```

- [ ] **Step 6: Run test to verify it passes**

Run: `python -m unittest scripts.test_new_project -v`
Expected: PASS — 24 tests

Note: `test_placeholder.py.tmpl` contains `{{package_name}}` inside an `import`
statement, which is correct — it is a template, not valid Python until rendered.

- [ ] **Step 7: Commit**

```bash
git add templates/project/ scripts/test_new_project.py
git commit -m "Add the project template set"
```

---

### Task 5: File plan computation

**Files:**

- Modify: `scripts/new_project.py`
- Test: `scripts/test_new_project.py`

**Interfaces:**

- Consumes: `resolve_config`, `derive_names`, `expand_libs`.
- Produces: `build_file_plan(cfg: dict, names: dict) -> list[tuple[str, str]]` returning `(relative_destination_path, template_name)` pairs. A template name of `""` means the content is generated inline rather than from a template file (used for `requirements.txt`).

- [ ] **Step 1: Write the failing test**

```python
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
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m unittest scripts.test_new_project.FilePlanTests -v`
Expected: FAIL — `AttributeError: module 'new_project' has no attribute 'build_file_plan'`

- [ ] **Step 3: Write the implementation**

```python
# ---------------------------------------------------------------------------
# File plan
# ---------------------------------------------------------------------------

def build_file_plan(cfg: dict, names: dict) -> list[tuple[str, str]]:
    """Map destination paths to template names for a resolved config.

    A template name of "" means the file's content is generated inline.
    This function creates no documentation: no docs/, README.md, or TODO.md.
    """
    pkg = names["package_name"]
    plan: list[tuple[str, str]] = [
        (".gitignore", "gitignore.tmpl"),
    ]

    if cfg["layout"] == "flat":
        plan.append((f"{pkg}.py", "script.py.tmpl"))
    else:
        plan.append((f"src/{pkg}/__init__.py", ""))
        # __main__.py, not main.py: AGENTS.full.md.tmpl documents the entry
        # point as "python -m <package>", which requires this exact filename.
        plan.append((f"src/{pkg}/__main__.py", "main.py.tmpl"))

    if cfg["agent_files"] == "stub":
        plan.append(("AGENTS.md", "AGENTS.stub.md.tmpl"))
    elif cfg["agent_files"] == "all":
        plan.append(("AGENTS.md", "AGENTS.full.md.tmpl"))
        plan.append(("CLAUDE.md", "CLAUDE.md.tmpl"))
        plan.append((".github/copilot-instructions.md",
                     "copilot-instructions.md.tmpl"))

    if cfg["vscode"]:
        plan.append((".vscode/settings.json", "vscode-settings.json.tmpl"))
    if cfg["lint"]:
        plan.append(("pyproject.toml", "pyproject.toml.tmpl"))
        plan.append((".markdownlint.json", "markdownlint.json.tmpl"))
    if cfg["tests"]:
        plan.append(("tests/test_placeholder.py", "test_placeholder.py.tmpl"))
    if cfg["ci"]:
        plan.append((".github/workflows/ci.yml", "ci.yml.tmpl"))
    if cfg["continuity"]:
        plan.append((".ai/PROJECT_STATE.md", "PROJECT_STATE.md.tmpl"))
        plan.append((".ai/SESSION_LOG.md", "SESSION_LOG.md.tmpl"))

    packages = cfg["packages"]
    if packages:
        plan.append(("requirements.txt", ""))
    return plan


def inline_content(dest: str, cfg: dict, names: dict) -> str:
    """Content for planned files that have no template file."""
    if dest == "requirements.txt":
        return "\n".join(cfg["packages"]) + "\n"
    if dest.endswith("__init__.py"):
        return f'"""{names["project_name"]} package."""\n'
    raise ScaffoldError(f"no inline content defined for {dest}")
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m unittest scripts.test_new_project -v`
Expected: PASS — 31 tests

- [ ] **Step 5: Commit**

```bash
git add scripts/new_project.py scripts/test_new_project.py
git commit -m "Add file plan computation per profile"
```

---

### Task 6: Transactional writing, dry-run, and non-destructiveness

**Files:**

- Modify: `scripts/new_project.py`
- Test: `scripts/test_new_project.py`

**Interfaces:**

- Consumes: `build_file_plan`, `inline_content`, `render`, `build_tokens`.
- Produces: `write_project(dest: Path, cfg: dict, names: dict, tokens: dict, into_existing: bool = False, dry_run: bool = False) -> dict` returning keys `written` (list of relative paths), `skipped` (list of `(path, reason)`), and `created_root` (bool).

- [ ] **Step 1: Write the failing test**

```python
import tempfile


class WriteTests(unittest.TestCase):
    def setUp(self):
        self.profiles, self.bundles = np.load_profiles(np.PROFILES_PATH)
        self.names = np.derive_names("MyTool")
        self.cfg = np.resolve_config("standard", self.profiles, {}, self.bundles)
        self.tokens = np.build_tokens(self.names, self.cfg, "A tool.", "3.14")
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_writes_expected_files(self):
        dest = self.root / "MyTool"
        result = np.write_project(dest, self.cfg, self.names, self.tokens)
        self.assertTrue((dest / "AGENTS.md").is_file())
        self.assertTrue((dest / "src" / "my_tool" / "main.py").is_file())
        self.assertIn("AGENTS.md", result["written"])

    def test_rendered_output_has_no_tokens(self):
        dest = self.root / "MyTool"
        np.write_project(dest, self.cfg, self.names, self.tokens)
        text = (dest / "AGENTS.md").read_text(encoding="utf-8")
        self.assertNotIn("{{", text)
        self.assertIn("MyTool", text)

    def test_dry_run_writes_nothing(self):
        dest = self.root / "MyTool"
        result = np.write_project(
            dest, self.cfg, self.names, self.tokens, dry_run=True
        )
        self.assertFalse(dest.exists())
        self.assertTrue(result["written"])

    def test_non_empty_destination_refused(self):
        dest = self.root / "MyTool"
        dest.mkdir()
        (dest / "existing.txt").write_text("keep me", encoding="utf-8")
        with self.assertRaises(np.ScaffoldError):
            np.write_project(dest, self.cfg, self.names, self.tokens)
        self.assertEqual(
            (dest / "existing.txt").read_text(encoding="utf-8"), "keep me"
        )

    def test_into_existing_never_overwrites(self):
        dest = self.root / "MyTool"
        dest.mkdir()
        (dest / "AGENTS.md").write_text("MINE", encoding="utf-8")
        result = np.write_project(
            dest, self.cfg, self.names, self.tokens, into_existing=True
        )
        self.assertEqual(
            (dest / "AGENTS.md").read_text(encoding="utf-8"), "MINE"
        )
        self.assertTrue((dest / "AGENTS.md.new").is_file())
        self.assertTrue(
            [p for p, _ in result["skipped"] if p == "AGENTS.md"]
        )

    def test_partial_failure_removes_created_tree(self):
        dest = self.root / "MyTool"
        original = np.render

        def explode(text, tokens):
            if "copilot" in text.lower():
                raise np.ScaffoldError("boom")
            return original(text, tokens)

        np.render = explode
        try:
            with self.assertRaises(np.ScaffoldError):
                np.write_project(dest, self.cfg, self.names, self.tokens)
        finally:
            np.render = original
        self.assertFalse(dest.exists(), "partial tree must be removed")
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m unittest scripts.test_new_project.WriteTests -v`
Expected: FAIL — `AttributeError: module 'new_project' has no attribute 'write_project'`

- [ ] **Step 3: Write the implementation**

```python
# ---------------------------------------------------------------------------
# Writing (transactional)
# ---------------------------------------------------------------------------


def _resolve_content(dest_rel: str, template: str, cfg: dict,
                     names: dict, tokens: dict) -> str:
    if not template:
        return inline_content(dest_rel, cfg, names)
    path = PROJECT_TEMPLATES_DIR / template
    if not path.is_file():
        raise ScaffoldError(f"template not found: {path}")
    return render(path.read_text(encoding="utf-8"), tokens)


def write_project(dest: Path, cfg: dict, names: dict, tokens: dict,
                  into_existing: bool = False, dry_run: bool = False) -> dict:
    """Write the project tree. Either fully succeeds or writes nothing."""
    plan = build_file_plan(cfg, names)

    if dest.exists() and any(dest.iterdir()) and not into_existing:
        raise ScaffoldError(
            f"destination {dest} is not empty; pass --into-existing to add to it"
        )

    # Render everything up front so a template error costs nothing on disk.
    rendered: list[tuple[str, str]] = []
    for dest_rel, template in plan:
        rendered.append(
            (dest_rel, _resolve_content(dest_rel, template, cfg, names, tokens))
        )

    written: list[str] = []
    skipped: list[tuple[str, str]] = []
    created_root = not dest.exists()

    if dry_run:
        for dest_rel, _ in rendered:
            target = dest / dest_rel
            if target.exists():
                skipped.append((dest_rel, "exists; would write .new alongside"))
            else:
                written.append(dest_rel)
        return {"written": written, "skipped": skipped,
                "created_root": created_root}

    try:
        dest.mkdir(parents=True, exist_ok=True)
        for dest_rel, content in rendered:
            target = dest / dest_rel
            if target.exists():
                target = target.with_name(target.name + ".new")
                skipped.append(
                    (dest_rel, f"exists; wrote {target.name} alongside")
                )
            else:
                written.append(dest_rel)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
    except Exception:
        if created_root and dest.exists():
            shutil.rmtree(dest, ignore_errors=True)
        raise

    return {"written": written, "skipped": skipped, "created_root": created_root}
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m unittest scripts.test_new_project -v`
Expected: PASS — 37 tests

- [ ] **Step 5: Commit**

```bash
git add scripts/new_project.py scripts/test_new_project.py
git commit -m "Add transactional project writing with dry-run and no-overwrite"
```

---

### Task 7: Best-effort bootstrap and the handoff message

**Files:**

- Modify: `scripts/new_project.py`
- Test: `scripts/test_new_project.py`

**Interfaces:**

- Consumes: `write_project`, `expand_libs`.
- Produces: `run_bootstrap(dest: Path, cfg: dict, names: dict, no_git=False, no_venv=False, no_install=False) -> list[dict]` where each dict has keys `step`, `ok`, `detail`, `manual`. Also `format_handoff(cfg: dict, names: dict) -> str`.

- [ ] **Step 1: Write the failing test**

```python
class BootstrapTests(unittest.TestCase):
    def setUp(self):
        self.profiles, self.bundles = np.load_profiles(np.PROFILES_PATH)
        self.names = np.derive_names("MyTool")

    def test_all_steps_skipped_when_disabled(self):
        cfg = np.resolve_config("standard", self.profiles, {}, self.bundles)
        with tempfile.TemporaryDirectory() as tmp:
            results = np.run_bootstrap(
                Path(tmp), cfg, self.names,
                no_git=True, no_venv=True, no_install=True,
            )
        self.assertTrue(all(r["ok"] for r in results))
        self.assertTrue(all("skipped" in r["detail"] for r in results))

    def test_script_tier_handoff_mentions_no_documentation(self):
        cfg = np.resolve_config("script", self.profiles, {}, self.bundles)
        text = np.format_handoff(cfg, self.names)
        self.assertIn("tier none", text.lower())
        self.assertIn("docstring", text.lower())
        self.assertNotIn("Workflow A Step 1", text)

    def test_standard_tier_handoff_points_at_workflow_a(self):
        cfg = np.resolve_config("standard", self.profiles, {}, self.bundles)
        text = np.format_handoff(cfg, self.names)
        self.assertIn("Workflow A", text)
        self.assertIn("doc folder structure", text.lower())

    def test_light_tier_handoff_mentions_readme_and_todo(self):
        cfg = np.resolve_config("tool", self.profiles, {}, self.bundles)
        text = np.format_handoff(cfg, self.names)
        self.assertIn("README.md", text)
        self.assertIn("TODO.md", text)

    def test_handoff_never_recommends_the_py_launcher(self):
        for profile in ("script", "tool", "standard", "full"):
            cfg = np.resolve_config(profile, self.profiles, {}, self.bundles)
            with self.subTest(profile=profile):
                self.assertNotIn("py -m", np.format_handoff(cfg, self.names))
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m unittest scripts.test_new_project.BootstrapTests -v`
Expected: FAIL — `AttributeError: module 'new_project' has no attribute 'run_bootstrap'`

- [ ] **Step 3: Write the implementation**

```python
# ---------------------------------------------------------------------------
# Bootstrap (best-effort: failures never invalidate the written tree)
# ---------------------------------------------------------------------------

VENV_PYTHON = Path(".venv") / "Scripts" / "python.exe"


def _run(cmd: list[str], cwd: Path) -> tuple[bool, str]:
    try:
        proc = subprocess.run(
            cmd, cwd=str(cwd), capture_output=True, text=True, timeout=600
        )
    except FileNotFoundError:
        return False, f"{cmd[0]} not found on PATH"
    except subprocess.TimeoutExpired:
        return False, "timed out after 600s"
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout or "").strip().splitlines()
        return False, detail[-1] if detail else f"exit {proc.returncode}"
    return True, "ok"


def run_bootstrap(dest: Path, cfg: dict, names: dict, no_git: bool = False,
                  no_venv: bool = False, no_install: bool = False) -> list[dict]:
    """Run git/venv/install. Every failure is reported, none is fatal."""
    results: list[dict] = []

    def record(step, ok, detail, manual):
        results.append({"step": step, "ok": ok, "detail": detail,
                        "manual": manual})

    # git first, so the initial commit captures the scaffold even if later
    # stages fail.
    if cfg["git"] and not no_git:
        ok, detail = _run(["git", "init", "-q"], dest)
        if ok:
            _run(["git", "add", "-A"], dest)
            ok, detail = _run(
                ["git", "commit", "-q", "-m", "Initial scaffold"], dest
            )
        record("git init + initial commit", ok, detail,
               'git init && git add -A && git commit -m "Initial scaffold"')
    else:
        record("git", True, "skipped", "")

    if not no_venv:
        ok, detail = _run(["python", "-m", "venv", ".venv"], dest)
        record("create .venv", ok, detail, "python -m venv .venv")
    else:
        record("create .venv", True, "skipped", "")
        ok = False

    packages = cfg["packages"]
    venv_python = dest / VENV_PYTHON
    if packages and not no_install and venv_python.is_file():
        cmd = [str(venv_python), "-m", "pip", "install", "-q", *packages]
        installed_ok, detail = _run(cmd, dest)
        record("install dependencies", installed_ok, detail,
               f"{VENV_PYTHON} -m pip install " + " ".join(packages))
    else:
        reason = "skipped" if (no_install or not packages) else "no venv"
        record("install dependencies", not packages or no_install, reason,
               f"{VENV_PYTHON} -m pip install " + " ".join(packages))

    return results


# ---------------------------------------------------------------------------
# Handoff into the documentation layer
# ---------------------------------------------------------------------------

def format_handoff(cfg: dict, names: dict) -> str:
    """The documentation handoff, matched to the project's tier."""
    tier = cfg["doc_tier"]
    if tier == "none":
        return (
            "Documentation: tier none — no documentation step is required.\n"
            f"  The module docstring in {names['package_name']}.py is the\n"
            "  documentation. Keep it current, and make sure it states the\n"
            "  exact invocation and the third-party dependencies.\n"
            "  See shared/documentation/DOC_STRUCTURE.md, Tier none."
        )
    if tier == "light":
        return (
            "Documentation: tier light — write two files and stop.\n"
            "  README.md  — what it is, how to run it, dependencies\n"
            "  TODO.md    — the authoritative work tracker\n"
            "  No docs/ tree. See shared/USER_GUIDE.md Workflow A, Step 0."
        )
    return (
        "Documentation: tier full — hand off to Workflow A.\n"
        '  Ask an agent: "set up the doc folder structure here"\n'
        "    -> docs/ tree, README.md, TODO.md, DOCSET_STATUS.md\n"
        "  Then plan the docset with doc_prompts/01_DOC_STANDARDS.md,\n"
        "  and write each warranted document with prompts 04-18.\n"
        "  See shared/USER_GUIDE.md Workflow A."
    )
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m unittest scripts.test_new_project -v`
Expected: PASS — 42 tests

- [ ] **Step 5: Commit**

```bash
git add scripts/new_project.py scripts/test_new_project.py
git commit -m "Add best-effort bootstrap and tier-aware handoff"
```

---

### Task 8: CLI wiring and exit codes

**Files:**

- Modify: `scripts/new_project.py`
- Test: `scripts/test_new_project.py`

**Interfaces:**

- Consumes: everything above.
- Produces: `build_parser() -> argparse.ArgumentParser`, `main(argv: list[str] | None = None) -> int`.

- [ ] **Step 1: Write the failing test**

```python
class CliTests(unittest.TestCase):
    def test_dry_run_exits_zero_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            code = np.main([
                "MyTool", "--dest", tmp, "--profile", "standard", "--dry-run",
            ])
            self.assertEqual(code, 0)
            self.assertFalse((Path(tmp) / "MyTool").exists())

    def test_invalid_name_exits_one_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            code = np.main(["9lives", "--dest", tmp, "--dry-run"])
            self.assertEqual(code, 1)
            self.assertFalse(any(Path(tmp).iterdir()))

    def test_unknown_profile_exits_one(self):
        with tempfile.TemporaryDirectory() as tmp:
            code = np.main(["MyTool", "--dest", tmp, "--profile", "nope"])
            self.assertEqual(code, 1)

    def test_full_scaffold_offline_exits_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            code = np.main([
                "MyTool", "--dest", tmp, "--profile", "standard",
                "--no-git", "--no-venv", "--no-install",
            ])
            self.assertEqual(code, 0)
            self.assertTrue((Path(tmp) / "MyTool" / "AGENTS.md").is_file())

    def test_no_tests_override_removes_tests_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            np.main([
                "MyTool", "--dest", tmp, "--profile", "standard", "--no-tests",
                "--no-git", "--no-venv", "--no-install",
            ])
            self.assertFalse((Path(tmp) / "MyTool" / "tests").exists())
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m unittest scripts.test_new_project.CliTests -v`
Expected: FAIL — `AttributeError: module 'new_project' has no attribute 'main'`

- [ ] **Step 3: Write the implementation**

```python
# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _add_toggle(parser: argparse.ArgumentParser, name: str, help_text: str):
    """Add a paired --flag / --no-flag override defaulting to None."""
    dest = name.replace("-", "_")
    group = parser.add_mutually_exclusive_group()
    group.add_argument(f"--{name}", dest=dest, action="store_true",
                       default=None, help=help_text)
    group.add_argument(f"--no-{name}", dest=dest, action="store_false",
                       default=None, help=f"disable {name}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="new_project.py",
        description="Scaffold a new Python project (code and environment only; "
                    "documentation is handed off to Workflow A).",
    )
    parser.add_argument("name", help="project name, e.g. MyTool")
    parser.add_argument("--dest", default=".",
                        help="parent directory (default: cwd)")
    parser.add_argument("--profile", default="standard",
                        help="script | tool | standard | full")
    parser.add_argument("--desc", default="",
                        help="one-line project description")
    parser.add_argument("--package", default=None,
                        help="override the derived package name")
    parser.add_argument("--python", default="3.14", dest="python_version",
                        help="target Python version (default: 3.14)")
    parser.add_argument("--libs", default=None,
                        help="comma-separated bundles: dev,data,plot,geo,cli,report")
    parser.add_argument("--agent-files", default=None,
                        choices=["none", "stub", "all"])
    for name, help_text in (
        ("tests", "create tests/"),
        ("lint", "create ruff/mypy config"),
        ("vscode", "create .vscode/settings.json"),
        ("git", "run git init"),
        ("ci", "create the CI workflow"),
        ("continuity", "create .ai/ continuity files"),
    ):
        _add_toggle(parser, name, help_text)
    parser.add_argument("--into-existing", action="store_true",
                        help="permit a non-empty destination")
    parser.add_argument("--dry-run", action="store_true",
                        help="print the plan; write nothing")
    parser.add_argument("--no-venv", action="store_true")
    parser.add_argument("--no-install", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    overrides: dict = {}
    for key in ("tests", "lint", "vscode", "git", "ci", "continuity"):
        overrides[key] = getattr(args, key)
    if args.agent_files is not None:
        overrides["agent_files"] = args.agent_files
    if args.libs is not None:
        overrides["libs"] = [b.strip() for b in args.libs.split(",") if b.strip()]

    # ---- Stage 1: scaffolding (transactional) ----
    try:
        profiles, bundles = load_profiles(PROFILES_PATH)
        cfg = resolve_config(args.profile, profiles, overrides, bundles)
        names = derive_names(args.name, args.package)
        tokens = build_tokens(
            names, cfg, args.desc or f"{names['project_name']}.",
            args.python_version,
        )
        dest = Path(args.dest).resolve() / names["project_name"]
        result = write_project(dest, cfg, names, tokens,
                               into_existing=args.into_existing,
                               dry_run=args.dry_run)
    except ScaffoldError as exc:
        print(f"error: {exc}")
        return 1

    verb = "would create" if args.dry_run else "created"
    print(f"{verb} {len(result['written'])} files in {dest}")
    for rel in result["written"]:
        print(f"  {verb[:7]:<7} {rel}")
    for rel, reason in result["skipped"]:
        print(f"  skipped {rel} ({reason})")

    if args.dry_run:
        print()
        print(format_handoff(cfg, names))
        return 0

    # ---- Stage 2: bootstrap (best-effort) ----
    results = run_bootstrap(dest, cfg, names, no_git=args.git is False,
                            no_venv=args.no_venv, no_install=args.no_install)
    failed = [r for r in results if not r["ok"]]
    for r in results:
        mark = "ok" if r["ok"] else "FAILED"
        print(f"  {mark:<7} {r['step']}: {r['detail']}")

    if failed:
        print("\nThe project tree is complete and correct. Finish by hand:")
        for r in failed:
            if r["manual"]:
                print(f"  {r['manual']}")

    print()
    print(format_handoff(cfg, names))
    return 2 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
```

- [ ] **Step 4: Run test to verify it passes**

Run: `python -m unittest scripts.test_new_project -v`
Expected: PASS — 47 tests

- [ ] **Step 5: Verify the real end-to-end behavior**

```bash
cd /c/__PROJECTS/Scripts/Python/shared
python scripts/new_project.py DemoTool --dest "$TEMP" --profile script --dry-run
```

Expected: a file list including `demo_tool.py`, `AGENTS.md`, `.gitignore`,
`.vscode/settings.json`, `requirements.txt`; no `docs/`, no `README.md`; and a
tier-none handoff. Nothing written to disk.

- [ ] **Step 6: Commit**

```bash
git add scripts/new_project.py scripts/test_new_project.py
git commit -m "Add CLI wiring, staged exit codes, and dry-run output"
```

---

### Task 9: The written procedure and agent discovery

**Files:**

- Create: `templates/NEW_PROJECT.md`
- Modify: `USER_GUIDE.md`
- Modify: `README.md`
- Modify: `~/.claude/CLAUDE.md` (outside the repo)
- Modify: `~/.codex/AGENTS.md` (outside the repo)
- Test: `scripts/test_new_project.py`

**Interfaces:**

- Consumes: the finished CLI.
- Produces: no Python symbols. This task makes the tool discoverable.

- [ ] **Step 1: Write the failing test**

```python
class ProcedureDocTests(unittest.TestCase):
    def setUp(self):
        self.path = REPO_ROOT / "templates" / "NEW_PROJECT.md"

    def test_procedure_doc_exists(self):
        self.assertTrue(self.path.is_file())

    def test_documents_every_profile(self):
        text = self.path.read_text(encoding="utf-8")
        for profile in ("script", "tool", "standard", "full"):
            with self.subTest(profile=profile):
                self.assertIn(profile, text)

    def test_leads_with_dry_run_and_avoids_py_launcher(self):
        text = self.path.read_text(encoding="utf-8")
        self.assertIn("--dry-run", text)
        self.assertNotIn("py scripts/", text)

    def test_user_guide_points_at_the_procedure(self):
        text = (REPO_ROOT / "USER_GUIDE.md").read_text(encoding="utf-8")
        self.assertIn("NEW_PROJECT.md", text)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python -m unittest scripts.test_new_project.ProcedureDocTests -v`
Expected: FAIL — `test_procedure_doc_exists` fails, file does not exist

- [ ] **Step 3: Write `templates/NEW_PROJECT.md`**

```markdown
# Starting a New Project

The provider-neutral procedure for creating a new Python project. Any agent —
Claude Code, Codex, GitHub Copilot — or a human at a shell can follow it. It
requires nothing but a Python interpreter.

This covers the **code and environment** half. The **documentation** half is
`USER_GUIDE.md` Workflow A, which this procedure hands off to.

## 1. Choose a profile

| Profile    | Fits                        | Produces                                                            |
| ---------- | --------------------------- | ------------------------------------------------------------------- |
| `script`   | a scratch utility, one file | `<name>.py`, `.venv`, `.vscode/`, `.gitignore`, a short `AGENTS.md` |
| `tool`     | a packaged CLI with tests   | the above plus `tests/`, `pyproject.toml`, ruff/mypy, git           |
| `standard` | a library or application    | `src/` layout, all three agent files, git                           |
| `full`     | an application with CI      | the above plus CI workflow and `.ai/` continuity files              |

Pick the lowest profile that honestly fits. Promotion is additive: re-run at a
higher profile with `--into-existing` and only the missing files are added.

## 2. Preview with --dry-run first

Always start here. It validates everything and writes nothing:

```text
python scripts/new_project.py MyTool --dest C:\path\to\parent --profile standard --dry-run
```

Read the file list. If it is right, re-run without `--dry-run`.

## 3. Create it

```text
python scripts/new_project.py MyTool --dest C:\path\to\parent --profile standard --desc "One line."
```

Use `python`, not the `py` launcher.

## 4. Follow the handoff

The tool prints a documentation handoff matched to the project's tier. Follow
it. For `standard` and `full` that means asking an agent to *"set up the doc
folder structure here"*, then `USER_GUIDE.md` Workflow A from Step 1.

## Options

```text
--profile NAME        script | tool | standard | full   (default: standard)
--dest DIR            parent directory (default: cwd)
--desc TEXT           one-line description
--package NAME        override the derived package name
--python VERSION      target Python (default: 3.14)
--libs A,B            bundles: dev, data, plot, geo, cli, report

--tests/--no-tests    override any preset toggle; likewise --lint, --vscode,
                      --git, --ci, --continuity
--agent-files MODE    none | stub | all

--into-existing       permit a non-empty destination (never overwrites; writes
                      <name>.new alongside and reports it)
--dry-run             print the plan; write nothing
--no-venv             skip virtual environment creation
--no-install          skip dependency installation
```

## Guarantees

- **Nothing is ever overwritten.** An existing file is left alone and the
  rendered version is written as `<name>.new`.
- **Scaffolding is all-or-nothing.** If any file fails to write, the created
  tree is removed. The filesystem is either untouched or correct.
- **Bootstrap is best-effort.** A venv or pip failure leaves the project intact
  and prints the commands to finish by hand. Exit code `2` means exactly this:
  the files are right, a bootstrap step is not.
- **No documentation is created.** No `docs/`, no `README.md`, no `TODO.md`.
  That is Workflow A's job.

## Exit codes

| Code | Meaning                                                           |
| ---- | ----------------------------------------------------------------- |
| `0`  | success                                                           |
| `1`  | scaffolding failed; nothing was written                           |
| `2`  | files are correct; a bootstrap step failed (see printed commands) |

```

- [ ] **Step 4: Add the pointer to `USER_GUIDE.md`**

In the "How to invoke each thing" list, add as the first bullet:

```markdown
- **The project scaffolder** — `python scripts/new_project.py MyTool --profile standard --dry-run`, then without `--dry-run`. See `templates/NEW_PROJECT.md`. Run this **before** Workflow A; it creates the code and environment, Workflow A creates the documentation.
```

In the "What this repo gives you" table, add a row:

```markdown
| **Project scaffolder** | `scripts/new_project.py` plus the `templates/` set — creates a new project's code, environment, tooling, and agent files at one of four profiles. | **Run it** — `python scripts/new_project.py <Name> --profile <profile> --dry-run` first. See `templates/NEW_PROJECT.md`. |
```

- [ ] **Step 5: Add the assets to the `README.md` table**

```markdown
| `templates/`                            | Project scaffolder templates, profile presets, and `NEW_PROJECT.md`                | ✅ Source of truth       |
| `scripts/new_project.py`                | The project scaffolder                                                             | ✅ Source of truth       |
```

- [ ] **Step 6: Register with both agents**

Append to `~/.claude/CLAUDE.md` under the shared-resources section:

```markdown
## Starting a New Project

When asked to start, create, or scaffold a new project, follow
`C:\__PROJECTS\Scripts\Python\shared\templates\NEW_PROJECT.md`. Preview with
`--dry-run` first. Do not hand-create project skeletons.
```

Append the same block to `~/.codex/AGENTS.md`.

- [ ] **Step 7: Run the full suite**

Run: `python -m unittest scripts.test_new_project -v`
Expected: PASS — 51 tests

- [ ] **Step 8: Commit**

```bash
git add templates/NEW_PROJECT.md USER_GUIDE.md README.md scripts/test_new_project.py
git commit -m "Add the written procedure and register the scaffolder with each agent"
```

Note: the two global config files live outside the repo and are not committed.

---

### Task 10: End-to-end verification and TODO reconciliation

**Files:**

- Modify: `docs/active/todo/TODO.md`
- Modify: `docs/active/docset/DOCSET_STATUS.md`

**Interfaces:**

- Consumes: the finished tool.
- Produces: nothing. This task proves the tool works for real and closes the tracker.

- [ ] **Step 1: Scaffold a real project at each profile**

```bash
cd /c/__PROJECTS/Scripts/Python/shared
for p in script tool standard full; do
  python scripts/new_project.py "Demo$p" --dest "$TEMP/scaffold_check" \
    --profile "$p" --desc "Verification project." --no-venv --no-install
done
find "$TEMP/scaffold_check" -type f | sort
```

Expected: four project trees. No `docs/`, `README.md`, or `TODO.md` in any of
them. `Demoscript` has no `pyproject.toml`; `Demofull` has
`.github/workflows/ci.yml` and `.ai/PROJECT_STATE.md`.

- [ ] **Step 2: Verify the generated code actually runs**

```bash
cd "$TEMP/scaffold_check/Demoscript" && python demoscript.py
```

Expected: prints the placeholder line and exits `0`.

- [ ] **Step 3: Verify promotion is additive and non-destructive**

```bash
cd /c/__PROJECTS/Scripts/Python/shared
echo "MINE" > "$TEMP/scaffold_check/Demoscript/AGENTS.md"
python scripts/new_project.py Demoscript --dest "$TEMP/scaffold_check" \
  --profile standard --into-existing --no-venv --no-install
cat "$TEMP/scaffold_check/Demoscript/AGENTS.md"
ls "$TEMP/scaffold_check/Demoscript/AGENTS.md.new"
```

Expected: `AGENTS.md` still contains `MINE`; `AGENTS.md.new` exists;
`pyproject.toml` and `src/` were added.

- [ ] **Step 4: Verify one real bootstrap end to end**

```bash
cd /c/__PROJECTS/Scripts/Python/shared
python scripts/new_project.py BootCheck --dest "$TEMP/scaffold_check" \
  --profile tool --libs cli
```

Expected: venv created, dependencies installed, git repo initialized with one
commit, exit code `0`. This is the only step that needs a network.

- [ ] **Step 5: Run both suites**

```bash
cd /c/__PROJECTS/Scripts/Python/shared
python -m unittest scripts.test_new_project -v
python -m unittest scripts.test_build_prompt_library
```

Expected: both green. Do not claim completion until both have been run and their
output read.

- [ ] **Step 6: Clean up and reconcile the trackers**

```bash
rm -rf "$TEMP/scaffold_check"
```

In `docs/active/todo/TODO.md`, move the scaffolder items from Active to a
`## Done` section with the date. Re-run the docset applicability evaluation for
`PROGRAM_TESTING.md` now that a real suite exists, and update
`docs/active/docset/DOCSET_STATUS.md` with the new verdict and date.

- [ ] **Step 7: Commit**

```bash
git add docs/
git commit -m "Reconcile trackers after scaffolder implementation"
```

---

## Self-Review

**Spec coverage.** Every spec section maps to a task: layout and rendering
approach (Tasks 1, 3, 4), substitution tokens (Task 3), toggles and presets
(Tasks 1, 5), library bundles (Task 1), agent file design (Task 4), the
Workflow A boundary and tier correspondence (Tasks 5, 7), the CLI contract
(Task 8), name derivation (Task 2), staged error handling and exit codes
(Tasks 6, 7, 8), non-destructiveness (Task 6), discovery (Task 9), and the full
test list (spread across every task, exercised in Task 10).

**Two deliberate deviations from the spec, both corrected here:**

1. The spec's testing section names `tmp_path`, a pytest fixture. Pytest is not
   installed and the repo uses `unittest`; the plan uses
   `tempfile.TemporaryDirectory` throughout.
2. The spec's CLI sketch shows `py new_project.py`. The `py` launcher is broken
   on this machine, so every command uses `python`, and Task 7 adds a test
   asserting the tool never recommends `py` in its own output.

**Type consistency.** `resolve_config` returns the toggle dict consumed by
`build_file_plan`, `run_bootstrap`, and `format_handoff` — all read the same
keys, including `doc_tier`, which Task 1 adds to every preset in
`profiles.toml`. `derive_names` returns `{project_name, package_name}`, used
unchanged by `build_tokens`, `build_file_plan`, `inline_content`, and
`format_handoff`. `build_file_plan` returns `(dest, template)` pairs consumed by
`write_project` via `_resolve_content`, where `""` routes to `inline_content`.

**One known rough edge, deliberately left.** `run_bootstrap` assumes the Windows
`.venv/Scripts/python.exe` path. The repo is Windows-only in practice and the
spec does not require cross-platform support; making it portable is a
`sys.platform` branch if that ever changes.
