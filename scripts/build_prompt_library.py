#!/usr/bin/env python3
"""Build the combined AI prompt library from its canonical category sources.

Canonical, manually-edited sources live in ``ai_prompt_library/`` (category
files, ``README.md``, and ``prompt_cheat_sheet.md``). This script assembles
them into two generated, compatibility-path outputs that must not be hand
edited:

  * ``prompts/ai_prompt_library.md``  — the full combined library
  * ``prompts/prompt_cheatsheet.md``  — a standalone copy of the cheat sheet

Both output paths are fixed because they are ``@``-imported directly by the
global Claude Code configuration; do not rename or relocate them.

Uses only the Python standard library. Run with:

    python scripts/build_prompt_library.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Fixed locations (resolved relative to this script, not the CWD)
# ---------------------------------------------------------------------------

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent

SOURCE_DIR = REPO_ROOT / "ai_prompt_library"
README_PATH = SOURCE_DIR / "README.md"
CHEAT_SHEET_SOURCE_PATH = SOURCE_DIR / "prompt_cheat_sheet.md"

OUTPUT_DIR = REPO_ROOT / "prompts"
COMBINED_OUTPUT_PATH = OUTPUT_DIR / "ai_prompt_library.md"
CHEAT_SHEET_OUTPUT_PATH = OUTPUT_DIR / "prompt_cheatsheet.md"

# ---------------------------------------------------------------------------
# Explicit category order — NOT discovered alphabetically or from a listing.
# ---------------------------------------------------------------------------

CATEGORY_ORDER: list[tuple[str, str]] = [
    ("Architecture & Structure", "architecture_structure.md"),
    ("Correctness & Safety", "correctness_safety.md"),
    ("Engineering Integrity", "engineering_integrity.md"),
    ("Code Quality", "code_quality.md"),
    ("Testing", "testing.md"),
    ("Investigation & Planning", "investigation_planning.md"),
    ("Implementation & Acceptance", "implementation_acceptance.md"),
    ("General Purpose", "general_purpose.md"),
    ("Documentation", "documentation.md"),
    ("Session Orientation", "session_orientation.md"),
    ("Session Handover", "session_handover.md"),
]

GENERATED_NOTICE = """<!--
GENERATED FILE — DO NOT EDIT DIRECTLY.

Canonical prompt sources are stored in the ai_prompt_library/ directory.
Run the prompt-library build script after editing a source file.
-->"""

# A prompt identifier heading is an all-caps, underscore-only "## " heading,
# e.g. "## REVIEW_CORRECTNESS". Category headings ("## Code Quality") and
# prompt subheadings ("## Purpose — REVIEW_CORRECTNESS") never match this,
# since both contain lowercase letters, spaces, or punctuation.
PROMPT_HEADING_RE = re.compile(r"^## ([A-Z][A-Z0-9_]*)$", re.MULTILINE)


class BuildError(Exception):
    """Raised for any validation failure. Caller exits nonzero on this."""


def read_text(path: Path) -> str:
    if not path.is_file():
        raise BuildError(f"Required source file is missing: {path}")
    # Universal newline handling normalizes CRLF/LF to "\n" on read.
    return path.read_text(encoding="utf-8")


def extract_marker_block(text: str, marker: str, source_label: str) -> str:
    begin = f"<!-- BEGIN:{marker} -->"
    end = f"<!-- END:{marker} -->"
    start_idx = text.find(begin)
    end_idx = text.find(end)
    if start_idx == -1 or end_idx == -1 or end_idx < start_idx:
        raise BuildError(
            f"{source_label} is missing the {marker} marker block "
            f"({begin} ... {end})"
        )
    block = text[start_idx + len(begin) : end_idx]
    return block.strip("\n")


def load_category(display_name: str, filename: str) -> tuple[str, list[str]]:
    """Return (category_content, prompt_identifiers) for one category file."""
    path = SOURCE_DIR / filename
    content = read_text(path).strip("\n")
    expected_heading = f"## {display_name}"
    first_line = content.splitlines()[0] if content else ""
    if first_line != expected_heading:
        raise BuildError(
            f"{filename}: expected category heading '{expected_heading}' "
            f"as the first line, found '{first_line}'"
        )
    identifiers = PROMPT_HEADING_RE.findall(content)
    if not identifiers:
        raise BuildError(f"{filename}: no prompt identifiers found in category "
                          f"'{display_name}'")
    return content, identifiers


def build() -> tuple[str, str, int]:
    """Return (combined_output, cheatsheet_output, total_prompt_count)."""
    if not SOURCE_DIR.is_dir():
        raise BuildError(f"Canonical source directory is missing: {SOURCE_DIR}")

    readme_text = read_text(README_PATH)
    global_header = extract_marker_block(readme_text, "GLOBAL_HEADER", "README.md")
    global_footer = extract_marker_block(readme_text, "GLOBAL_FOOTER", "README.md")

    cheat_sheet_text = read_text(CHEAT_SHEET_SOURCE_PATH).strip("\n")
    if not cheat_sheet_text.startswith("# "):
        raise BuildError(
            f"{CHEAT_SHEET_SOURCE_PATH.name}: expected content to start with an "
            f"'# ' title heading"
        )

    all_identifiers: list[str] = []
    category_blocks: list[str] = []
    prompts_per_category: dict[str, int] = {}

    seen_categories: set[str] = set()
    for display_name, filename in CATEGORY_ORDER:
        if display_name in seen_categories:
            raise BuildError(f"Category '{display_name}' is listed more than once "
                              f"in CATEGORY_ORDER")
        seen_categories.add(display_name)

        content, identifiers = load_category(display_name, filename)
        category_blocks.append(content)
        prompts_per_category[display_name] = len(identifiers)
        all_identifiers.extend(identifiers)

    duplicates = sorted({x for x in all_identifiers if all_identifiers.count(x) > 1})
    if duplicates:
        raise BuildError(
            f"Duplicate prompt identifier(s) found across category files: "
            f"{', '.join(duplicates)}"
        )

    total_prompt_count = len(all_identifiers)
    if total_prompt_count == 0:
        raise BuildError("No prompts were found in any category file")

    # --- assemble combined library -----------------------------------
    header_lines = global_header.splitlines()
    title_line = header_lines[0]
    rest_of_header = "\n".join(header_lines[1:]).strip("\n")

    cheat_sheet_embedded = "## " + cheat_sheet_text[2:]  # demote "# " -> "## "

    parts = [
        title_line,
        "",
        GENERATED_NOTICE,
        "",
        rest_of_header,
        "",
        "---",
        "",
        cheat_sheet_embedded,
        "",
        "---",
        "",
        "\n\n---\n\n".join(category_blocks),
        "",
        "---",
        "",
        global_footer,
        "",
    ]
    combined_output = "\n".join(parts)
    combined_output = re.sub(r"\n{3,}", "\n\n", combined_output).strip("\n") + "\n"

    # --- assemble standalone cheat-sheet compatibility copy ------------
    cheat_lines = cheat_sheet_text.splitlines()
    cheat_title = cheat_lines[0]
    cheat_rest = "\n".join(cheat_lines[1:]).strip("\n")
    cheatsheet_output = "\n".join([cheat_title, "", GENERATED_NOTICE, "", cheat_rest])
    cheatsheet_output = cheatsheet_output.strip("\n") + "\n"

    # sanity: every identifier must be exactly-text-searchable in the output
    for identifier in all_identifiers:
        needle = f"## {identifier}\n"
        if needle not in combined_output:
            raise BuildError(
                f"Post-build integrity check failed: '{identifier}' heading not "
                f"found verbatim in generated combined output"
            )

    return combined_output, cheatsheet_output, total_prompt_count, prompts_per_category


def main() -> int:
    try:
        combined_output, cheatsheet_output, total_prompt_count, per_category = build()
    except BuildError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    COMBINED_OUTPUT_PATH.write_text(combined_output, encoding="utf-8", newline="\n")
    CHEAT_SHEET_OUTPUT_PATH.write_text(cheatsheet_output, encoding="utf-8", newline="\n")

    print(f"Wrote combined library: {COMBINED_OUTPUT_PATH} ({total_prompt_count} prompts)")
    print(f"Wrote cheat sheet copy: {CHEAT_SHEET_OUTPUT_PATH}")
    for display_name, _filename in CATEGORY_ORDER:
        print(f"  {display_name}: {per_category[display_name]} prompt(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
