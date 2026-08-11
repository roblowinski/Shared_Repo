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
    """Substitute ``{{token}}`` placeholders.

    Raises on malformed markup and on unknown tokens. Ordinary braces are
    left alone: JSON and Python templates are full of them.
    """
    def _replace(match: re.Match) -> str:
        key = match.group(1)
        if key not in tokens:
            raise ScaffoldError(f"template uses unknown token {{{{{key}}}}}")
        return tokens[key]

    # Every "{{" must open a well-formed token. This catches "{{ spaced }}",
    # "{{a-b}}", an unterminated "{{", and "{{{x}}}" (whose first "{{" does
    # not start a valid match) without rejecting ordinary braces.
    index = text.find("{{")
    while index != -1:
        if not _TOKEN_RE.match(text, index):
            start = max(0, index - 20)
            raise ScaffoldError(
                f"malformed template markup near {text[start:index + 20]!r}"
            )
        index = text.find("{{", index + 2)

    return _TOKEN_RE.sub(_replace, text)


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
