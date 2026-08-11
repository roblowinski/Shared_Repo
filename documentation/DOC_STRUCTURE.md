# Repository Documentation Folder Structure

Canonical definition of the `docs/` folder layout used across all repositories.
This is the single source of truth. The `setup-doc-structure` skill reads this
file; do not duplicate the category list elsewhere.

## Documentation tiers

Documentation is proportionate to the repository. A single-file utility does not
carry the apparatus of an application, and forcing it to produces scaffolding
that outnumbers the code it describes — folders that stay empty and a manifest
recording that most documents do not apply. Empty structure is not neutral: it
is misleading, and it decays.

Every repository sits at one of three tiers.

| Tier      | Fits                                                                         | Documentation                                                                        |
| --------- | ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| **none**  | A single script or a handful of files. No package layout.                    | No `docs/`, no `README.md`, no `TODO.md`. The module docstring is the documentation. |
| **light** | A packaged tool with tests, still small enough to hold in one's head.        | `README.md` and `TODO.md` at the repository root. No `docs/` tree.                   |
| **full**  | A library or application: multiple modules, real architecture, ongoing work. | The full structure below, plus the applicability evaluation and `DOCSET_STATUS.md`.  |

The tiers correspond to the presets in `../templates/NEW_PROJECT.md`: `script`
is tier none, `tool` is tier light, `standard` and `full` are tier full. One
decision drives both the code scaffold and the documentation obligation.

**Choosing a tier.** Pick the lowest tier that honestly fits, and promote when
the repository outgrows it. Promotion is additive — a repository moving from
none to light gains `README.md` and `TODO.md`, and one moving to full gains the
`docs/` tree and the applicability evaluation. Nothing is discarded, and no
document already written is invalidated by a tier change. Demotion is not a
defined operation: if a repository has documents, it has earned its tier.

Signals that a repository has outgrown tier none: a second developer, a package
layout, a test suite, an installable entry point, or a module docstring that has
grown past roughly a screen.

### Tier none — in-code documentation only

The module docstring carries the full obligation. It follows
`../prompts/docstring_format.md` in the ordinary way, and because the script
stands alone rather than being imported, it must additionally state:

- **Invocation** — the exact command line, including required arguments.
- **Dependencies** — third-party packages required, and how to install them.

`Typical Usage` and `Inputs / Expected Data` in the standard structure already
cover most of this; the requirement is that a reader can run the script knowing
nothing but the file itself.

No other documentation is expected, and none should be created. A tier-none
repository with an empty `docs/` tree is non-conforming, not thorough.

## Layout

The structure below applies at **tier full**. Tiers none and light do not have a
`docs/` tree at all.

At tier full, a repository uses the same seven standard categories, mirrored
under `active/` and `archive/`. An eighth, optional `external_ref`, is added on
demand (see below):

```text
docs/
├── active/
│   ├── audits/
│   ├── docset/
│   ├── journal/
│   ├── plans/
│   ├── reviews/
│   ├── specs/
│   └── todo/
└── archive/
    ├── audits/
    ├── docset/
    ├── journal/
    ├── plans/
    ├── reviews/
    ├── specs/
    └── todo/
```

Each leaf folder contains a `.gitkeep` so the empty structure survives a clone.
Category folders are retained even when thin — a sparse `archive/` folder is
correct, not a filing mistake. This holds **within tier full**, where the empty
folder is a filing affordance for work that is genuinely expected. It is not a
licence to scaffold the tree in a repository that belongs at a lower tier.

## Active vs archive

- **`active/`** holds current, authoritative documents.
- **`archive/`** is a **structured mirror**: when a document is superseded or
  retired, it moves to `archive/<same category>/`, keeping its category. The
  archive is not a flat holding pen and is not category-agnostic.
- Deletion is reserved for genuinely valueless files (exact duplicates, scratch
  output, obsolete material with no historical value) after any useful content
  is salvaged into the appropriate active document. See
  `doc_prompts/02_DOC_CLEANUP_ARCHIVE.md`.

## Categories

| Category       | Holds                                                                                                                                                                                        |
| -------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `specs`        | Specifications and design documents — _what_ is to be built.                                                                                                                                 |
| `plans`        | Implementation plans — _how_ it is to be built, phased.                                                                                                                                      |
| `todo`         | Trackers — the authoritative actionable lists (`TODO.md` and related).                                                                                                                       |
| `reviews`      | Findings on a specific change or contribution (PR, branch, new module), evaluated around its integration. Change-scoped. See below.                                                          |
| `audits`       | Assessment of the code as it stands (whole repo or a subsystem/dimension), independent of any change, against a standard. State-scoped. See below.                                           |
| `docset`       | The standard active document set — the source for a future user manual. Governed by `doc_prompts/01_DOC_STANDARDS.md` and the `04–18` document prompts; do not invent docset structure here. |
| `journal`      | Dated chronological entries: decisions made, narratives expanding a work item, and research done. See below.                                                                                 |
| `external_ref` | _Optional._ Foreign documents captured from other repos, folders, or sources for context — not authored for this repo. Created on demand. See below.                                         |

## The `journal` category

One chronological folder holding three entry types. Filenames sort by date and
stay filterable by type:

```text
YYYY-MM-DD-<type>-<slug>.md
```

`<type>` is one of:

- `decision` — a choice made and its rationale (ADR-style, one per file).
- `narrative` — a note expanding a `todo` line item: what was done and why.
- `research` — investigation and findings, typically before a spec exists.

Every entry opens with a self-identifying header so it remains legible after it
is moved to `archive/journal/`:

```text
**Type:** decision · **Date:** 2026-07-22 · **Related:** TODO#12, [[spec-slug]]
```

Filter examples: `ls docs/active/journal/*-decision-*` lists every decision;
`*-research-*` every investigation.

## The `external_ref` category

An **optional** category for documents captured from elsewhere — other repos,
folders, URLs — that provide useful context but were written for other purposes.
It is not scaffolded by default; the `setup-doc-structure` skill creates
`external_ref/` (under `active/` and `archive/`) only when a repo actually holds
such material, or on request.

External references differ from every other category and are handled
accordingly:

- **Foreign, not authored here.** The docset required-document standard and the
  `YYYY-MM-DD-<slug>` naming convention do not apply. Keep each file's original
  name so it stays recognizable against its source.
- **Snapshots, read-only by norm.** A captured reference is as-of its capture
  date. Do not revise it in place — editing silently forks it from its source.
  If the source changes materially, re-capture rather than patch.
- **Provenance is required.** Each text or Markdown file carries a short
  provenance header; a `REFERENCES.md` index in the folder lists every reference
  at a glance. For formats that cannot hold a header (PDF, data, binary), the
  index is the sole record.
- **User-curated.** Whether a document belongs here is the maintainer's
  knowledge, not something the skill infers. The skill scaffolds the folder on
  request but never auto-files loose documents into it.

Provenance header:

```text
**Source:** <repo / path / URL> · **Captured:** 2026-07-22 · **Why:** <one line>
```

`REFERENCES.md` records the same fields as a table — file, source, captured
date, why — covering every reference including those that cannot carry a header.

## Reviews vs audits

Both hold assessment findings; they differ by **what is assessed**.

- A **review** evaluates a **change** — a PR, feature branch, or newly written
  module. It exists because that change exists, compares against the state
  before it, and informs whether to accept it. Filed as
  `YYYY-MM-DD-<change-slug>-review.md`.
- An **audit** evaluates the **code as it stands** — the whole repo or a
  subsystem/dimension — independent of any change, against a standard or
  checklist, as a point-in-time snapshot. Filed as
  `YYYY-MM-DD-<dimension>-audit.md`, using the type vocabulary below.

**Lens vs activity.** The AI prompt library's `REVIEW_*` prompts are dimension
**lenses** (correctness, architecture, testing, …), not the activity itself. The
scope you point a lens at decides the outcome: a lens on a change produces a
review; the same lens — or the library's full-flow across the repo — produces an
audit. This is why the library's prompts read as audits: they are built around
the repo-wide flow.

**Tie-breaker for the gray zone.** Ask what triggered the assessment and what it
is compared against. A change and its diff → review. A schedule, milestone, or
concern and a standard → audit. Size does not decide it: a large feature-branch
review is still a review; a single-file security audit is still an audit.

## Relationship to the shared documentation library

This file defines **folders**. The prompt library in `doc_prompts/` defines
**docset content and cleanup**, and remains authoritative for its scope:

- `01_DOC_STANDARDS.md` — plans the `docset` active document set.
- `02_DOC_CLEANUP_ARCHIVE.md` — cleanup and archive rationalization, aligned to
  the structured-mirror model defined here.
- `03_SHARED_DOCUMENTATION_PROTOCOL.md` — audit protocol for docset documents.
- `04–18` — one prompt per standard docset document.

The `setup-doc-structure` skill establishes the folders and files loose
documents into categories, then hands docset content to `01`/`04–18` and
deletion cleanup to `02` rather than duplicating them.

Bringing a **non-conforming** repo to the standard is **staged**, so a
mechanical reorganization never silently rewrites content:

1. **Structure** (skill) — folders, filing, naming, the applicability manifest,
   and a content-migration map. No content is rewritten.
2. **Content** (`01` → `04–18`) — build the warranted docset documents from the
   existing content the map identifies, in the standard format, verified and
   approved. Existing docs are sources, retained until their destination is
   confirmed complete.
3. **Cleanup** (`02`) — consolidate what was absorbed, archive prior baselines
   into the mirror, delete genuine junk.

The applicability evaluation governs throughout: only warranted documents are
built, so conforming to the standard never fragments a repo whose existing docs
already suffice.

## Document names and types

Two kinds of category. **Singleton** categories hold one canonically-named
document. **Collection** categories hold many per-effort documents governed by a
filename convention.

### Standard document set

Document **names and locations** are fixed below, so a document of a given kind
is named identically in every repository that has it. This set is a **tier-full**
concern; see _Documentation tiers_ above for what smaller repositories carry.

Within tiers light and full, two are unconditional — `README.md` and `TODO.md`.
The rest are `docset` members whose presence is decided by evaluation, not
assumed (see _Applicability_ below), and exist only at tier full.

| Document                  | Location              | Purpose                                    |
| ------------------------- | --------------------- | ------------------------------------------ |
| `README.md`               | repo root             | Orientation. Root by rendering convention. |
| `TODO.md`                 | `docs/active/todo/`   | Authoritative work tracker.                |
| `PROGRAM_OVERVIEW.md`     | `docs/active/docset/` | What the repo is and does.                 |
| `QUICKSTART.md`           | `docs/active/docset/` | Getting started quickly.                   |
| `PROGRAM_FEATURES.md`     | `docs/active/docset/` | Capabilities.                              |
| `PROGRAM_OUTPUTS.md`      | `docs/active/docset/` | What it produces.                          |
| `INPUT_DATA.md`           | `docs/active/docset/` | Inputs it consumes.                        |
| `PROGRAM_WORKFLOWS.md`    | `docs/active/docset/` | How it is used end to end.                 |
| `BATCH_MODE.md`           | `docs/active/docset/` | Batch / non-interactive operation.         |
| `PROGRAM_ARCHITECTURE.md` | `docs/active/docset/` | Structure and layering.                    |
| `TECHNICAL_REFERENCE.md`  | `docs/active/docset/` | Reference detail.                          |
| `MATHEMATICAL_METHODS.md` | `docs/active/docset/` | Algorithms and methods.                    |
| `DEVELOPMENT_GUIDE.md`    | `docs/active/docset/` | How to work in the repo.                   |
| `PROGRAM_TESTING.md`      | `docs/active/docset/` | How testing works and runs.                |
| `KNOWN_ISSUES.md`         | `docs/active/docset/` | Current limitations.                       |
| `CHANGELOG.md`            | `docs/active/docset/` | Change history.                            |
| `ROADMAP.md`              | `docs/active/docset/` | Forward direction.                         |

Document **content** for the `docset` members is governed by
`doc_prompts/01_DOC_STANDARDS.md` and the `04–18` prompts. This table governs each
document's **name and location**; `01` governs what each contains.

### Applicability and the docset status manifest

Standard documents are not created everywhere by default. An evaluation assigns
each `docset` document one of three verdicts against the actual repository — its
code, purpose, inputs, and outputs:

- **Present** — warranted; the full document exists and is maintained.
- **Not applicable** — a reader might reasonably expect it, but it does not apply here.
- **Out of scope** — not relevant to this kind of repository at all.

The verdicts are recorded in one manifest, `docs/active/docset/DOCSET_STATUS.md`
— one row per standard document, with its status and a one-line reason. This
makes every absence provably intentional **without creating stub files**: a
repository with no batch mode records that once in the manifest rather than
carrying a hollow `BATCH_MODE.md`.

The `setup-doc-structure` skill performs this evaluation using the applicability
logic of `doc_prompts/01_DOC_STANDARDS.md`, writes the manifest, and creates only the
warranted documents. It is re-runnable as a repository evolves. Within tiers
light and full, `README.md` and `TODO.md` are unconditional and are never
evaluated away. The evaluation itself runs only at tier full.

### Collection filename convention

`specs`, `plans`, `reviews`, and `audits` hold per-effort documents named:

```text
YYYY-MM-DD-<slug>-<category>.md
```

- `specs` → `2026-07-22-frame-recovery-spec.md`
- `plans` → `2026-07-22-frame-recovery-plan.md`
- `reviews`→ `2026-07-22-<change-slug>-review.md`
- `audits` → `2026-07-22-<audit-type>-audit.md`

Date-first sorts chronologically; the category suffix self-identifies the file
once moved. (`journal` uses its own `YYYY-MM-DD-<type>-<slug>.md` form, defined
above.)

### Audit and review type vocabulary

`audits` (repo-wide assessments) use a controlled type drawn from the AI prompt
library's focus areas, so audits are findable by type:

- `architecture`
- `correctness-safety`
- `engineering-integrity`
- `code-quality`
- `testing`
- `documentation`

Example: `2026-07-22-correctness-safety-audit.md`. `reviews` (scoped to a
specific change rather than the whole repo) may reuse the same vocabulary in the
slug but are named for the change under review.
