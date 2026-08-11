# New Project Scaffolder — Design Spec

**Date:** 2026-08-11
**Status:** Approved, pending implementation plan
**Implements:** `ROADMAP.md` §C ("Project scaffolding") and Phase 3 ("Add the safe
project initializer"); `README.md` ("Safe project initialization and validation
tooling")

---

## Problem

`USER_GUIDE.md` Workflow A already standardizes the **documentation half** of
starting a repository: doc folder structure, the docset applicability
evaluation, the `04`–`18` content prompts, and the prompt library carrying each
stage of the work thereafter.

The **code and environment half** has no equivalent. Creating the project
directory, virtual environment, dependency set, package layout, `pyproject.toml`,
lint configuration, agent instruction files, and initial git history is an
unwritten, manually repeated process. Workflow A assumes a repository that
already exists.

The consequence is visible in the portfolio. Newer repositories (`usgs_fetch`,
`beachfill`, `FDR_Screening_Tool`, `ConceptualBeachRecovery`) converged on a
consistent shape by hand. Older ones (`DSS_Pad`, `FileBackup`, `Hypack2Shape`,
`TideAnalysis`, `ExtractXS_PDF`) have none of it. The convention exists only as
precedent, which means it is re-derived, drifts, and is applied inconsistently.

A second gap: the shape that emerged by hand assumes a substantial project. There
is no defined starting point for a single-file utility that needs a virtual
environment and editor config but no package layout, test suite, or documentation
set.

## Goals

1. One command produces a correctly structured project at a chosen level of
   formality, from a scratch script to a full application.
2. The tool is runnable by any agent — Claude Code, Codex, GitHub Copilot — or by
   hand, with no agent-specific dependency.
3. Generated projects are agent-neutral: no repository is usable by only one
   assistant.
4. Existing canonical standards are referenced, never duplicated.
5. The tool cannot destroy existing work.
6. The tool hands off cleanly to Workflow A rather than competing with it.

## Non-goals

- **Anything in the documentation layer.** The `docs/` tree, `README.md`,
  `TODO.md`, `DOCSET_STATUS.md`, the applicability evaluation, and all docset
  content belong to `setup-doc-structure` and Workflow A. The scaffolder does not
  create them and has no `--docs` flag. See "Boundary with Workflow A".
- Replacing or restating the shared rules files. They are loaded globally.
- Migrating existing repositories. Retrofitting is possible via `--into-existing`
  but is not the design target.
- A project registry, dashboard, or state validator. Those are separate ROADMAP
  phases.

---

## Architecture

### Layout

```text
shared/
├── templates/
│   ├── NEW_PROJECT.md          # provider-neutral written procedure
│   ├── profiles.toml           # presets + feature toggles + library bundles
│   └── project/                # template source files
│       ├── AGENTS.full.md.tmpl
│       ├── AGENTS.stub.md.tmpl
│       ├── CLAUDE.md.tmpl
│       ├── copilot-instructions.md.tmpl
│       ├── pyproject.toml.tmpl
│       ├── gitignore.tmpl
│       ├── markdownlint.json.tmpl
│       ├── vscode-settings.json.tmpl
│       ├── ci.yml.tmpl
│       ├── main.py.tmpl
│       ├── script.py.tmpl
│       ├── test_placeholder.py.tmpl
│       ├── PROJECT_STATE.md.tmpl
│       └── SESSION_LOG.md.tmpl
└── scripts/
    ├── new_project.py
    └── test_new_project.py
```

`templates/` and the existing `scripts/` match the sibling directories named
under `README.md` §"Planned Growth".

### Approach: template files plus a stdlib renderer

Template files are ordinary readable files carrying `{{token}}` placeholders,
rendered by `string.Template`-style substitution in `new_project.py`. Standard
library only.

Rejected alternatives:

- **Cookiecutter.** Adds a third-party dependency, a second config format, and a
  competing mental model. It also expects to own the whole flow, which conflicts
  with the staged transactional-then-best-effort bootstrap behavior and with
  handing off to Workflow A.
- **Generation from inline Python string constants.** Editing prose would mean
  editing Python with escaped braces inside a large script. This is the option
  that rots.

The chosen approach keeps prose editable without touching code, keeps profile
changes to a data file, and runs anywhere bare Python runs — which is what makes
it genuinely agent-agnostic.

### Substitution tokens

| Token                | Source                         | Example              |
| -------------------- | ------------------------------ | -------------------- |
| `{{project_name}}`   | positional argument            | `MyTool`             |
| `{{package_name}}`   | derived, `--package` overrides | `my_tool`            |
| `{{description}}`    | `--desc`, else placeholder     | `Fetches tide data.` |
| `{{python_version}}` | `--python`, else `3.14`        | `3.14`               |
| `{{ruff_target}}`    | derived from `python_version`  | `py314`              |
| `{{date}}`           | today, ISO                     | `2026-08-11`         |
| `{{year}}`           | today                          | `2026`               |

Rendering is strict: any unresolved `{{...}}` left in output is a bug and fails
the run.

---

## Feature toggles and profiles

Every element of the skeleton is an independent toggle. A profile is a named
preset of toggles in `profiles.toml`. Every toggle is also a CLI flag, so a
preset is a starting point rather than a fixed bundle
(`--profile script --tests`). Adding a tier is a `profiles.toml` entry and
requires no Python change.

### Toggles

| Toggle        | Values                    | Effect                                       |
| ------------- | ------------------------- | -------------------------------------------- |
| `layout`      | `flat` \| `src`           | `<name>.py` at root, or `src/<package>/`     |
| `agent_files` | `none` \| `stub` \| `all` | see below                                    |
| `tests`       | bool                      | `tests/` with a placeholder test             |
| `lint`        | bool                      | ruff + mypy config, `.markdownlint.json`     |
| `vscode`      | bool                      | `.vscode/settings.json`                      |
| `git`         | bool                      | `git init` + initial commit                  |
| `ci`          | bool                      | `.github/workflows/ci.yml`                   |
| `continuity`  | bool                      | `.ai/PROJECT_STATE.md`, `.ai/SESSION_LOG.md` |
| `libs`        | list                      | dependency bundles to install                |

### Presets

|                        | `script`        | `tool`       | `standard`  | `full`   |
| ---------------------- | --------------- | ------------ | ----------- | -------- |
| *intent*               | scratch utility | packaged CLI | library/app | app + CI |
| `layout`               | flat            | flat         | src         | src      |
| `agent_files`          | stub            | stub         | all         | all      |
| `.venv` + libs         | ✓               | ✓            | ✓           | ✓        |
| `vscode`, `.gitignore` | ✓               | ✓            | ✓           | ✓        |
| `tests`                |                 | ✓            | ✓           | ✓        |
| `lint` + `pyproject`   |                 | ✓            | ✓           | ✓        |
| `git`                  |                 | ✓            | ✓           | ✓        |
| `ci`, `continuity`     |                 |              |             | ✓        |

`script` is deliberately minimal: a `.py`, a `.venv` with usual libraries,
`.vscode/`, `.gitignore`, and a short `AGENTS.md` stub. No package layout, no
git.

No preset creates documentation. Every tier ends by pointing at Workflow A.

`continuity` appears only in `full`. ROADMAP Phase 2 calls for piloting that
workflow manually before spreading it, and `beachfill` is currently the only
pilot. Restricting it to the top tier keeps adoption opt-in.

### Promotion path

Because toggles are independent, writes are non-destructive, and `--into-existing`
is supported, promoting a project is re-running at a higher tier. Existing files
are never overwritten, so `script` → `tool` → `standard` adds only what is
missing.

### Library bundles

Derived from a tally of `requirements*.txt` across the portfolio.

| Bundle   | Packages                                            |
| -------- | --------------------------------------------------- |
| `dev`    | pytest, pytest-cov, ruff, mypy                      |
| `data`   | pandas, numpy, openpyxl, XlsxWriter, tabulate       |
| `plot`   | matplotlib, seaborn                                 |
| `geo`    | shapely, pyproj, geopandas, fiona, pyshp, simplekml |
| `cli`    | rich, colorama, tqdm, questionary                   |
| `report` | python-docx, reportlab                              |

Selected with `--libs data,plot`. Bundles are defined in `profiles.toml` and
edited without touching code. `dev` is implied wherever `tests` or `lint` is on.

---

## Generated agent files

All of `AGENTS.md`, `CLAUDE.md`, and `.github/copilot-instructions.md` are written
whenever `agent_files = all`. This is the core of the agent-agnostic requirement
and follows what `beachfill` and `FDR_Screening_Tool` already do.

`AGENTS.md` carries the substance: project identity, entry point, how to run
tests, structure, project-specific rules. `CLAUDE.md` and
`copilot-instructions.md` are thin pointers — project identity, then a reference
to `AGENTS.md` and the shared rules. Project facts have exactly one home.

No generated file restates the four shared rules files. Both `~/.claude/CLAUDE.md`
and `~/.codex/AGENTS.md` already load them globally; templates reference them by
path and stop.

At `agent_files = stub`, only a short `AGENTS.md` is written — enough to keep
agent behavior consistent in a throwaway project.

---

## Boundary with Workflow A

`USER_GUIDE.md` Workflow A Step 1 has the `setup-doc-structure` skill create the
`docs/` tree, `README.md`, `TODO.md`, and `docs/active/docset/DOCSET_STATUS.md`,
then run the applicability evaluation. That is the established, canonical owner of
the documentation layer.

The scaffolder therefore **creates nothing in that layer** — no `docs/`, no
`README.md`, no `TODO.md`. Implementing folder creation here would mean two
implementations of one job, which is the divergence the single-source-of-truth
rule exists to prevent. A consequence worth stating plainly: a freshly scaffolded
project has no `README.md` until Workflow A runs.

### Tier correspondence

`DOC_STRUCTURE.md` § Documentation tiers defines three documentation tiers, which
map one-to-one onto the presets here:

| Preset | Documentation tier | Workflow A produces |
| --- | --- | --- |
| `script` | none | nothing; the module docstring carries it |
| `tool` | light | `README.md`, `TODO.md` |
| `standard`, `full` | full | the `docs/` tree, `DOCSET_STATUS.md`, docset |

The scaffolder passes its preset through in the handoff message so the tier is
carried rather than re-derived. At `script` the handoff states that no
documentation step is required and points at the tier-none docstring
requirements instead of at Workflow A.

The two halves compose as a sequence:

```text
new_project.py          →  directory, venv, libraries, package layout,
(code + environment)       pyproject, lint config, agent files, git init
        │
        ▼
Workflow A Step 1       →  docs/ tree, README.md, TODO.md, DOCSET_STATUS.md
(setup-doc-structure)
        │
        ▼
Workflow A Steps 2–3    →  applicability evaluation, then doc_prompts 04–18
        │
        ▼
Workflow A Steps 4–5    →  build the project using the prompt library
```

Every run ends by printing the handoff — the exact phrasing to give an agent for
Step 1, and a pointer to `USER_GUIDE.md` Workflow A. The handoff text is the only
place the scaffolder references the documentation layer, and it names Workflow A
rather than restating it.

Because the scaffolder no longer touches `docs/`, it does not read
`DOC_STRUCTURE.md` at all. The category list stays defined in exactly one file
and consumed by exactly one tool.

---

## Discovery: how each agent learns this exists

| Agent       | Mechanism                                                                |
| ----------- | ------------------------------------------------------------------------ |
| Claude Code | one line in `~/.claude/CLAUDE.md` pointing at `templates/NEW_PROJECT.md` |
| Codex       | one line in `~/.codex/AGENTS.md`, same target                            |
| Copilot     | per-repo, via the generated `.github/copilot-instructions.md`            |

`NEW_PROJECT.md` is the provider-neutral written procedure: when to use the tool,
how to choose a profile, the full flag reference, the instruction to lead with
`--dry-run`, and the handoff into Workflow A. No agent-specific wrapper is
required, and no logic lives in it that is not also in the tool.

It is positioned as the step **before** `USER_GUIDE.md` Workflow A, and
`USER_GUIDE.md` gains a pointer to it so the two read as one sequence rather than
two competing entry points.

---

## CLI contract

```text
py new_project.py <Name> [options]

  --dest DIR            parent directory (default: cwd)
  --profile NAME        script | tool | standard | full   (default: standard)
  --desc TEXT           one-line description
  --package NAME        override derived package name
  --python VERSION      target Python (default: 3.14)
  --libs A,B            dependency bundles

  toggle overrides      --tests/--no-tests, --git/--no-git, --ci/--no-ci,
                        --lint/--no-lint, --vscode/--no-vscode,
                        --continuity/--no-continuity, --agent-files MODE

  --no-venv             skip virtual environment creation
  --no-install          skip dependency installation
  --into-existing       permit a non-empty destination
  --dry-run             print the plan; write nothing
```

Name derivation: `MyTool` produces directory `MyTool` and package `my_tool`.
Invalid names — not a valid Python identifier after derivation, or a path
separator in the name — fail before any write.

---

## Execution stages and error handling

Two tiers of guarantee.

**Stage 1 — scaffolding is transactional.** All preconditions are validated
before any write: name validity, destination state, template presence, profile
existence, and bundle-name validity. If a write fails partway, the
created tree is removed and the failure reported. The filesystem is either
untouched or correct.

**Stage 2 — bootstrap is best-effort.** `git init`, venv creation, dependency
installation, and the initial test run happen after the tree is complete and
committed. Any failure is reported with the exact command to run by hand, and the
project is left intact. A pip timeout must never cost a correct file tree.

Ordering is deliberate: `git init` and the initial commit precede venv creation,
so the commit captures the scaffold even if later stages fail.

Exit codes: `0` success, `1` scaffolding failure (nothing written), `2` scaffold
succeeded with one or more bootstrap steps failed.

### Non-destructiveness

Per ROADMAP Phase 3, the initializer must preserve existing project instructions
and refuse destructive overwrites.

- A non-empty destination is refused unless `--into-existing` is passed.
- Under `--into-existing`, an existing file is **never** overwritten. The
  rendered content is written alongside as `<name>.new` and reported in the
  summary for manual reconciliation.
- `--dry-run` performs full validation and prints the complete file tree and
  every command that would run, writing nothing.

---

## Testing

`scripts/test_new_project.py`, matching the existing
`test_build_prompt_library.py` convention. All tests run against `tmp_path` with
venv, install, and git disabled, so the suite stays fast and offline.

Coverage:

- Name derivation, including invalid names and `--package` override.
- Each preset produces exactly its declared file set.
- CLI flags override preset toggles.
- Rendered output contains no unresolved `{{...}}`.
- No preset creates `docs/`, `README.md`, or `TODO.md` at any tier.
- Every run emits the Workflow A handoff, including `--dry-run`.
- Non-empty destination is refused without `--into-existing`.
- Under `--into-existing`, existing files survive and `.new` files appear.
- `--dry-run` writes nothing.
- A simulated write failure removes the partial tree.
- A simulated bootstrap failure leaves the tree intact and exits `2`.
- Generated `pyproject.toml` parses; generated JSON files parse.

---

## Open items deferred

- Retrofitting existing repositories beyond what `--into-existing` provides.
- The state validator and cross-repository dashboard (ROADMAP Phases 3–4).
- Any Claude-specific skill wrapper. Deliberately omitted: it would create a
  capability available to one agent only.
