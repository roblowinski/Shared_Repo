# shared — cross-repo AI engineering standards & tooling

Canonical home for engineering policy, prompt libraries, and the tooling that
maintains them. These assets are shared across **all** projects: the global
Claude Code config (`~/.claude/CLAUDE.md`) `@`-imports files from here, so a
change in this repo takes effect in every repository.

## Layout

| Path | What it holds | Edit? |
|------|---------------|-------|
| `rules/` | Mandatory engineering policy, workflow, collaboration, and guidance docs | ✅ source of truth |
| `ai_prompt_library/` | Canonical, hand-edited prompt sources (category files, `README.md`, `prompt_cheat_sheet.md`) | ✅ source of truth |
| `prompts/docstring_format.md`, `prompts/ai_prompt_library_additons.md` | Hand-authored prompt docs | ✅ source of truth |
| `prompts/ai_prompt_library.md`, `prompts/prompt_cheatsheet.md` | **Generated** by the build script | ❌ do not hand-edit |
| `scripts/` | `build_prompt_library.py` + tests | ✅ code |
| `temp/` | Scratch drafts — **git-ignored**, local only | n/a |

## The source → generated contract

The prompt library has a build step. **Edit the sources, then rebuild** — never
hand-edit the generated outputs:

```
ai_prompt_library/*   ──build──▶   prompts/ai_prompt_library.md
(canonical sources)                 prompts/prompt_cheatsheet.md
                                    (generated; carry a DO-NOT-EDIT notice)
```

```bash
python scripts/build_prompt_library.py
```

The build validates category order, rejects duplicate prompt identifiers, and
integrity-checks that every prompt heading appears verbatim in the output.

> **Why the generated files are committed:** `prompts/ai_prompt_library.md` and
> `prompts/prompt_cheatsheet.md` are `@`-imported directly by the global Claude
> Code config at fixed paths. Nothing runs the build automatically, so the
> generated files must be present in the repo. Their paths must not be renamed
> or relocated. After editing any prompt source, run the build and commit both
> the source and the regenerated outputs together.

## Tests

```bash
python scripts/test_build_prompt_library.py
```

## Growth

This repo is intended to expand into a broader shared toolkit applicable to all
repositories — e.g. reusable hooks, skills/slash commands, and shared config
fragments — added as sibling directories (`hooks/`, `skills/`, `configs/`) as
they materialize.
