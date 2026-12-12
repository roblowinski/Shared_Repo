# shared — Cross-Repo AI Engineering Standards and Tooling

Canonical home for engineering policy, prompt libraries, and the tooling that maintains them.

These assets are shared across projects. The global Claude Code configuration (`~/.claude/CLAUDE.md`) `@`-imports applicable files from this repo, so changes to imported rules or generated prompt files can take effect across every participating repository.

Because changes here may have an all-repo impact, shared assets must remain deliberate, traceable, and grounded in a clear source-of-truth model.

## Current Purpose

This repo currently provides:

- Mandatory cross-repository engineering and AI-collaboration rules.
- A canonical, hand-edited AI prompt library.
- Generated prompt-library outputs consumed at stable paths.
- Standard-library Python tooling that builds and validates those generated outputs.
- Tests protecting the prompt-library generation contract.

The repo is intended to grow into a broader provider-neutral toolkit supporting Claude Code, Codex, GitHub Copilot, and other AI engineering tools where practical.

See `ROADMAP.md` for planned enhancements, adoption sequencing, and guiding principles.

---

## Current Layout

| Path                                    | What it holds                                                                                            | Edit?                  |
| --------------------------------------- | -------------------------------------------------------------------------------------------------------- | ---------------------- |
| `rules/`                                | Mandatory engineering policy, workflow, collaboration, and guidance documents                            | ✅ Source of truth-     |
| `ai_prompt_library/`                    | Canonical prompt sources, category files, `README.md`, and `prompt_cheat_sheet.md`                       | ✅ Source of truth -    |
| `documentation/`                        | Documentation folder standard (`DOC_STRUCTURE.md`) and the documentation prompt library (`doc_prompts/`) | ✅ Source of truth -    |
| `USER_GUIDE.md`                         | How to use the shared assets on a project (new-repo and cleanup workflows)                               | ✅ Source of truth   -  |
| `prompts/docstring_format.md`           | Hand-authored docstring-format guidance                                                                  | ✅ Source of truth   -  |
| `prompts/ai_prompt_library_additons.md` | Hand-authored prompt-library additions document                                                          | ✅ Source of truth   -  |
| `prompts/ai_prompt_library.md`          | Generated combined prompt library                                                                        | ❌ Do not hand-edit     |
| `prompts/prompt_cheatsheet.md`          | Generated prompt cheat sheet                                                                             | ❌ Do not hand-edit     |
| `scripts/build_prompt_library.py`       | Builds and validates the generated prompt-library outputs                                                | ✅ Code                 |
| `scripts/test_build_prompt_library.py`  | Tests the prompt-library build behavior                                                                  | ✅ Code                 |
| `temp/`                                 | Local scratch drafts and temporary material                                                              | Local only; Git-ignore |
| `ROADMAP.md`                            | Deferred tasks, future enhancements, adoption sequence, and guiding principles                           | ✅ Planning document    |

Paths used by global configuration or generated-output consumers must not be renamed or relocated without first identifying and updating every consumer.

---

## Source → Generated Contract

The prompt library follows a strict source-to-generated build contract:

```text
ai_prompt_library/*   ──build──▶   prompts/ai_prompt_library.md
(canonical sources)                 prompts/prompt_cheatsheet.md
                                    (generated outputs)
```

The files under `ai_prompt_library/` are the canonical hand-edited sources.

The following files are generated:

```text
prompts/ai_prompt_library.md
prompts/prompt_cheatsheet.md
```

Never hand-edit the generated files. Edit the applicable canonical source and rebuild.

### Build the prompt library

From the repository root, run:

```bash
python scripts/build_prompt_library.py
```

The build process:

- Enforces the configured category order.
- Rejects duplicate prompt identifiers.
- Regenerates the combined prompt library.
- Regenerates the prompt cheat sheet.
- Verifies that every required prompt heading appears verbatim in the generated output.
- Adds or preserves the applicable DO-NOT-EDIT notice in generated files.

After rebuilding, inspect the result:

```bash
git diff -- ai_prompt_library prompts
```

The diff should include the intended source changes and the corresponding regenerated outputs.

### Why generated files are committed

The generated files are committed because the global Claude Code configuration imports them directly from fixed paths.

Nothing currently runs the build automatically. Therefore, generated outputs must be present and synchronized in the repository.

After editing any prompt-library source:

1. Run the build.
2. Review the generated diff.
3. Run the tests.
4. Commit the canonical source changes and regenerated outputs together.

Do not commit a source change without its corresponding generated files.

---

## Tests

Run the current test suite from the repository root:

```bash
python scripts/test_build_prompt_library.py
```

The tests validate the prompt-library build behavior and protect against drift or malformed generated output.

Before completing a change to the prompt library or build tooling, run:

```bash
python scripts/build_prompt_library.py
python scripts/test_build_prompt_library.py
git diff
```

A clean rebuild followed by no unexpected diff is the basic synchronization check.

---

## Editing Rules

### Canonical files

Canonical files are edited directly and reviewed normally.

Examples include:

```text
rules/*
ai_prompt_library/*
prompts/docstring_format.md
prompts/ai_prompt_library_additons.md
scripts/*
ROADMAP.md
README.md
```

### Generated files

Generated files must only be changed by their build process.

Current generated files:

```text
prompts/ai_prompt_library.md
prompts/prompt_cheatsheet.md
```

If a generated file is incorrect:

1. Identify the canonical source or build logic responsible.
2. Correct the source or build logic.
3. Rebuild.
4. Run the tests.
5. Review the resulting diff.

Do not fix the generated file directly.

### Imported paths

Files imported by global AI configuration have a broader impact than ordinary documentation.

Before changing an imported rule or prompt:

1. Identify the intended behavior change.
2. Check whether the change conflicts with other shared instructions.
3. Keep the change as narrow as practical.
4. Rebuild generated consumers when required.
5. Review the all-repo impact.
6. Run applicable validation.
7. Commit the source and generated changes together.

---

## Cross-Agent Direction

Although the current consumption model is centered on Claude Code `@`-imports, the shared engineering policy should remain provider-neutral wherever possible.

The intended distinction is:

- Shared engineering policy defines the required behavior.
- Provider-specific files adapt that policy to Claude Code, Codex, or GitHub Copilot.
- Individual project repositories record their own live implementation state.
- Git state, inspected code, and test results remain authoritative over AI chat history.

The planned cross-agent continuity system will standardize how projects record:

- Current objective.
- Verified current state.
- Completed work.
- Work in progress.
- Branch and commit anchors.
- Uncommitted changes.
- Tests executed and their results.
- Open decisions and blockers.
- Exact next action.
- Last AI provider and session reference.

The canonical policy and templates will live in this repo. Each participating project will own its instantiated project-state and session-log files because those files describe that project’s code and Git history.

The roadmap intentionally calls for piloting this workflow manually before adding scripts, hooks, skills, or dashboards.

---

## Planned Growth

Future additions may include sibling directories such as:

```text
hooks/
skills/
configs/
templates/
```

Potential future capabilities include:

- Cross-agent project continuity standards.
- Project-state and AI-session-log templates.
- Safe project initialization and validation tooling.
- A cross-repository project dashboard.
- Claude Code session-start and handoff hooks.
- Reusable skills and slash commands.
- Shared formatter, linter, type-checker, documentation, and CI configuration.
- Provider-specific instruction adapters.
- Versioning, releases, and a changelog.
- CI checks protecting shared rules, templates, and generated assets.

These directories and capabilities should be added only when their corresponding use case is concrete. Planned paths must not be treated as existing until they are actually implemented.

See `ROADMAP.md` for the proposed sequence and decision triggers.

---

## Consumption Model

The current consumption model is direct reference through the global Claude Code configuration:

```text
~/.claude/CLAUDE.md
        │
        └── @-imports selected files from this repo
```

This provides a simple single source of truth, but changes can take effect across multiple repositories without a separate project-level update.

As the repo gains more consumers, different asset types may require different consumption models:

- Mandatory policy may remain directly referenced or become version-pinned.
- Provider-specific adapters may be generated.
- Project-local state will be instantiated from canonical templates.
- Shared Python tooling may eventually become an installable package.
- Configuration fragments may be referenced, generated, pinned, or intentionally copied.

No more complex distribution model should be introduced until a concrete second consumer demonstrates the need.

---

## Adding a New Shared Asset

Before adding a new shared asset, determine:

1. What concrete cross-repository problem does it solve?
2. Is it policy, a prompt, a template, configuration, executable tooling, or generated output?
3. Where is its single canonical source?
4. How will consumers receive it?
5. Does it require generation?
6. How will generation be validated?
7. Does it introduce a third-party dependency?
8. What is the all-repo blast radius?
9. How can a consumer determine which version it is using?
10. What tests or checks are proportionate to the risk?

If an asset is generated, the same change must establish:

- Its canonical source.
- A reproducible build step.
- Validation.
- A DO-NOT-EDIT notice.
- Documentation of whether the generated output is committed.

---

## Dependencies

The current Python tooling is intended to remain standard-library-only.

A virtual environment or dependency manifest is not required while there are no third-party dependencies.

When the first third-party dependency is introduced, the same change should:

1. Add or update `pyproject.toml`.
2. Declare the dependency.
3. Document environment setup.
4. Document the supported Python version.
5. Add any necessary lock or requirements file.
6. Update the test instructions.

Avoid adding dependencies for behavior that can be implemented clearly and safely with the standard library.

---

## Change Discipline

A change in this repo may affect work in repositories that did not otherwise change.

Use the following discipline:

1. Edit the canonical source.
2. Rebuild any generated outputs.
3. Run applicable tests.
4. Inspect the complete diff.
5. Consider the all-repo impact.
6. Update documentation when behavior or consumption changes.
7. Commit related sources, generated outputs, tests, and documentation together.
8. Once versioning is introduced, record material changes in the changelog and release history.

Changes should remain small enough to review and reverse confidently.

---

## Guiding Principles

1. **Single source of truth.**
   Every shared asset has exactly one canonical home.

2. **Source → generated is sacred.**
   Never hand-edit generated output. Edit its source and rebuild.

3. **All-repo blast radius.**
   Treat changes to imported rules, prompts, templates, and tooling with corresponding care.

4. **Add tooling only when it earns its place.**
   Stay standard-library and configuration-light until a concrete need justifies more machinery.

5. **Shared policy, local state.**
   Standards and templates live here; each project records its own current implementation state.

6. **Repository evidence outranks chat history.**
   Git state, inspected code, tests, and reproducible commands determine verified project state.

7. **Facts before decisions.**
   Investigate and verify existing behavior before changing it.

8. **Manual workflow before automation.**
   Prove a workflow through actual use before encoding it in hooks, scripts, or skills.

9. **Provider-neutral core.**
   Provider-specific adapters may implement shared policy, but should not redefine it independently.

10. **Safe and observable tooling.**
    Shared tooling should default to non-destructive behavior and report exactly what it changed.

11. **Reproducibility over convenience when impact grows.**
    As the number of consumers increases, prefer traceable versions and deliberate adoption over silent global changes.
