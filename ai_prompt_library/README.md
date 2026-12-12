# AI Prompt Library — Canonical Sources

## Purpose

This directory holds the **canonical, manually-edited source** for the AI prompt library. Prompts are split into
one Markdown file per focus-area category so each category can be edited independently.

The combined, single-file library that Claude actually reads —
`C:\__PROJECTS\Scripts\Python\shared\prompts\ai_prompt_library.md` — is a **generated artifact**. It is assembled
from the files in this directory by `scripts/build_prompt_library.py`. The standalone cheat sheet at
`C:\__PROJECTS\Scripts\Python\shared\prompts\prompt_cheatsheet.md` is also generated, from
`prompt_cheat_sheet.md` in this directory.

Both generated files are referenced directly (by their existing paths) from the global
`C:\Users\<user>\.claude\CLAUDE.md` via `@`-import, which is how Claude loads the prompt library into context
automatically at the start of every session. **Those two paths must never change** — that is the entire mechanism
by which prompt-name-only lookup (e.g. typing `REVIEW_CORRECTNESS`) keeps working.

## Rule: category files are the source of truth

- Edit prompt text **only** in the category files below, `README.md` (for shared header/footer content), or
  `prompt_cheat_sheet.md`.
- **Never** hand-edit `shared/prompts/ai_prompt_library.md` or `shared/prompts/prompt_cheatsheet.md` directly —
  they are overwritten every time the build script runs, and any manual edit there will be silently lost (and
  will diverge from the canonical source in the meantime).

## Category files and order

The build script assembles categories in this fixed order (defined explicitly in the script, not discovered
alphabetically):

| #   | Category                    | File                           |
| --- | --------------------------- | ------------------------------ |
| 1   | Architecture & Structure    | `architecture_structure.md`    |
| 2   | Correctness & Safety        | `correctness_safety.md`        |
| 3   | Engineering Integrity       | `engineering_integrity.md`     |
| 4   | Code Quality                | `code_quality.md`              |
| 5   | Testing                     | `testing.md`                   |
| 6   | Investigation & Planning    | `investigation_planning.md`    |
| 7   | Implementation & Acceptance | `implementation_acceptance.md` |
| 8   | General Purpose             | `general_purpose.md`           |
| 9   | Documentation               | `documentation.md`             |
| 10  | Session Orientation         | `session_orientation.md`       |
| 11  | Session Handover            | `session_handover.md`          |

Each category file contains, in this order: the `## Category Name` heading, the category narrative blockquote, a
`---` separator, and every prompt belonging to that category (in intended sequence, each ending with the standard
"Write all output to a file..." line, `---`-separated from the next prompt). Do **not** add a trailing separator
after the last prompt in a category file — the build script inserts separators between blocks itself.

## Shared content embedded in this README

The build script extracts two fixed blocks from this file by HTML-comment markers and inserts them into the
generated combined library:

- `GLOBAL_HEADER` — the library title, overview, design principles, and the global output-delivery rule. Appears
  first in the generated file (with the generated-file notice inserted just after the title).
- `GLOBAL_FOOTER` — final global usage notes. Appears last in the generated file, after all categories.

Do not edit the marker comments themselves; edit only the content between them.

<!-- BEGIN:GLOBAL_HEADER -->
## AI Prompt Library

## Overview

A collection of reusable prompts for reviewing, investigating, planning, implementing, verifying, and documenting
codebases. Prompts are organized into focus-area groups. Each group covers a distinct concern; prompts within a
group are ordered from broad to specific.

Design principles:

- Prefer clarity over cleverness
- Prefer explicit code over abstraction
- Be conservative and evidence-based
- Avoid over-engineering
- Focus on practical improvements, not theoretical perfection

These prompts define **how the AI should think**, not how tools access files.

**Output delivery:** Every prompt in this library must write its full output to a file. Do not respond in the chat
pane. Do not summarize findings in chat. The file is the deliverable.
<!-- END:GLOBAL_HEADER -->

<!-- BEGIN:GLOBAL_FOOTER -->
## Notes

- These prompts define reasoning style, not tool behavior.
- Scope (repo/module/file/function) should be provided externally.
- Use snippets or instructions to control where the AI looks.
- The HANDOFF_RECEIVE prompts are companion notes pasted into the new session alongside the handover document;
  they govern behavior rather than producing a file, so the output-delivery rule does not apply to them.
<!-- END:GLOBAL_FOOTER -->

## Cheat sheet

`prompt_cheat_sheet.md` in this directory is the canonical source for the prompt-name index, quick guidance, and
full audit-flow guidance. It is:

1. embedded into the generated combined library (`ai_prompt_library.md`), and
2. copied verbatim (with the generated-file notice added) to the standalone compatibility path
   `shared/prompts/prompt_cheatsheet.md`, because that path is directly `@`-imported by the global CLAUDE.md.

Edit only `ai_prompt_library/prompt_cheat_sheet.md`. Do not hand-edit `shared/prompts/prompt_cheatsheet.md`.

## How to edit or add a prompt

1. Open the category file that owns the prompt (see table above). If adding a new prompt, put it in the correct
   category file, in the correct sequence relative to its neighbors, following the existing prompt format
   (`## PROMPT_NAME`, `## Purpose — PROMPT_NAME`, `## Prompt — PROMPT_NAME`, ..., ending with the standard
   "Write all output to a file. Do not respond in the chat pane." line).
2. Prompt identifiers must be unique across the entire library and must use the existing `## PROMPT_NAME` heading
   format (all-caps, underscores) so the build script's validation and Claude's exact-text lookup both keep
   working.
3. If you add a new prompt, also add it to `prompt_cheat_sheet.md` (the index and any relevant Quick Guidance /
   Full Audit Flow entries).

## How to rebuild the combined library

From the `shared` directory (or anywhere, since the script locates files relative to itself):

```text
python scripts/build_prompt_library.py
```

This regenerates both `shared/prompts/ai_prompt_library.md` and `shared/prompts/prompt_cheatsheet.md` from the
canonical sources in this directory. The script is deterministic — running it twice in a row with no source
changes produces byte-identical output.

## How category order is controlled

Category order is an explicit ordered list defined inside `scripts/build_prompt_library.py`
(`CATEGORY_ORDER`). It is **not** discovered alphabetically or by directory listing. To change category order,
edit that list — do not rely on renaming files to force a different order.

## How to validate the generated output

The build script performs validation automatically on every run and fails (nonzero exit, clear message) if:

- a required category source file, `README.md`, or `prompt_cheat_sheet.md` is missing;
- a category file's heading doesn't match its expected category name;
- any prompt identifier appears more than once across all category files;
- the `GLOBAL_HEADER` or `GLOBAL_FOOTER` markers are missing from `README.md`;
- the generated output would be empty.

On success it prints the output path(s) and the total number of prompts generated. Run it after every edit and
review the diff of the regenerated `ai_prompt_library.md` / `prompt_cheatsheet.md` before committing.

## Maintenance workflow

```text
1. Edit the appropriate category source file.
2. Run the build script.
3. Review the generated diff.
4. Verify prompt inventory and lookup.
5. Commit both the source change and regenerated combined file.
```

## Claude lookup behavior (unchanged)

Prompt-name-only lookup (typing just `REVIEW_CORRECTNESS`, `INVESTIGATE_DEFECT`, etc.) continues to work exactly
as before, because Claude reads the **generated** `shared/prompts/ai_prompt_library.md` — the same path it has
always read, still `@`-imported by the global CLAUDE.md, still containing the full text of every prompt under its
existing `## PROMPT_NAME` heading. Splitting the canonical source into category files does not require Claude to
search multiple files, specify a category, or run the build script itself — the user-facing workflow is
unchanged.
