# Docset Status

Applicability manifest for the standard document set, per
`../../../documentation/DOC_STRUCTURE.md` § Applicability and the docset status
manifest. This manifest is the record of intentional absence — documents marked
**Not applicable** or **Out of scope** are deliberately not created, not
overlooked.

**Repository tier:** full
**Last evaluated:** 2026-08-11

This repository is an asset library — engineering rules, a prompt library,
documentation standards, templates, and one build script. It is not a program.
Most program-shaped documents therefore do not apply.

| Document | Status | Reason |
| --- | --- | --- |
| `README.md` | Unconditional | Repo root. Not evaluated. |
| `TODO.md` | Unconditional | `docs/active/todo/`. Not evaluated. |
| `ROADMAP.md` | Present | Exists and is maintained. Held at repo root by decision rather than in `docset/` — see Exceptions. |
| `DEVELOPMENT_GUIDE.md` | Present | The source → generated contract is real and easy to violate; currently only implicit in `README.md`. Content pass pending. |
| `PROGRAM_OVERVIEW.md` | Not applicable | `README.md` and `USER_GUIDE.md` already orient the reader. |
| `QUICKSTART.md` | Not applicable | `USER_GUIDE.md` serves this role. |
| `PROGRAM_WORKFLOWS.md` | Not applicable | `USER_GUIDE.md` Workflows A and B are exactly this. |
| `PROGRAM_OUTPUTS.md` | Not applicable | `README.md` documents the generated artifacts and the source → generated contract. |
| `PROGRAM_ARCHITECTURE.md` | Not applicable | The asset table in `README.md` covers the layout. |
| `PROGRAM_TESTING.md` | Not applicable *(provisional)* | One test file today. Revisit when the scaffolder's test suite lands. |
| `CHANGELOG.md` | Not applicable *(provisional)* | `ROADMAP.md` Phase 6 plans versioning, releases, and a changelog — warranted later, not now. |
| `KNOWN_ISSUES.md` | Not applicable | Nothing tracked; `TODO.md` covers current work. |
| `PROGRAM_FEATURES.md` | Out of scope | No feature set — the repo is documents and prompts. |
| `INPUT_DATA.md` | Out of scope | Consumes no data. |
| `BATCH_MODE.md` | Out of scope | No batch or non-interactive operation. |
| `TECHNICAL_REFERENCE.md` | Out of scope | No API surface. |
| `MATHEMATICAL_METHODS.md` | Out of scope | No algorithms or numerical methods. |

## Provisional verdicts

Two verdicts are expected to change once `scripts/new_project.py` and its test
suite land, per `../specs/2026-08-11-new-project-scaffolder-design.md`:

- `PROGRAM_TESTING.md` — a real test suite may warrant it.
- `CHANGELOG.md` — warranted at Phase 6, not before.

The evaluation is re-runnable; re-run it rather than editing verdicts ad hoc.

## Exceptions to standard location

- **`ROADMAP.md`** sits at the repository root rather than
  `docs/active/docset/`. Deliberate: it is a landing-page document, and
  visibility was judged to outweigh strict conformance.
- **`USER_GUIDE.md`** sits at the repository root and is not a standard docset
  name. Its content maps to `QUICKSTART` and `PROGRAM_WORKFLOWS`, which are both
  recorded Not applicable on its account. Folding it into the standard
  vocabulary would be a content pass through `01_DOC_STANDARDS.md` and the
  `04`–`18` prompts, not a file move.
