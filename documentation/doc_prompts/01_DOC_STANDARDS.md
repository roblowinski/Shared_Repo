# Documentation Standardization and Active Set Planning

## Role

Act as a Documentation Architecture Specialist.

Inspect the repository’s current documentation and develop a plan for converting it into a standardized active documentation set.

Do not delete, archive, move, rename, or rewrite files until the investigation and migration plan are complete.

## Standard Active Document Set

Names and locations are governed by `../DOC_STRUCTURE.md`; the
standard documents are the vocabulary below, named identically in every
repository.

This prompt applies to **tier-full** repositories. Confirm the tier first
(`../DOC_STRUCTURE.md` § Documentation tiers). At tier none there is no docset
and no `docs/` tree — stop and say so. At tier light the obligation is
`README.md` and `TODO.md` only; write those and stop without producing
`DOCSET_STATUS.md`.

At tier full, `README.md` and `TODO.md` are unconditional. For each remaining
(`docset`) document, evaluate applicability against the actual repository — its
code, purpose, inputs, and outputs — and assign one verdict:

- **Present** — warranted; plan or maintain full content.
- **Not applicable** — reasonably expected but does not apply here.
- **Out of scope** — not relevant to this kind of repository.

Record the verdicts in `docs/active/docset/DOCSET_STATUS.md` — one row per
document, with its status and a one-line reason. Do **not** create stub files
for non-applicable documents, and do not fabricate features, outputs, methods,
or workflows to fill a template.

- `README.md`
- `PROGRAM_OVERVIEW.md`
- `QUICKSTART.md`
- `PROGRAM_FEATURES.md`
- `PROGRAM_OUTPUTS.md`
- `INPUT_DATA.md`
- `PROGRAM_WORKFLOWS.md`
- `BATCH_MODE.md`
- `PROGRAM_ARCHITECTURE.md`
- `TECHNICAL_REFERENCE.md`
- `MATHEMATICAL_METHODS.md`
- `DEVELOPMENT_GUIDE.md`
- `PROGRAM_TESTING.md`
- `KNOWN_ISSUES.md`
- `CHANGELOG.md`
- `ROADMAP.md`

A document that does not apply is recorded in the manifest with its reason, not
created as a file and not filled with invented content.

## Objectives

1. Inventory the repository’s documentation-related files.
2. Evaluate each standard document's applicability and assign it Present, Not applicable, or Out of scope; record the verdicts in the docset status manifest.
3. Identify the authoritative document for each major topic.
4. Map useful content from existing files into the standard set.
5. Identify duplicate, obsolete, contradictory, temporary, or unsupported content.
6. Identify documentation gaps that must be filled from current code, tests, configuration, interfaces, inputs, and outputs.
7. Recommend the order in which the standard documents should be created or revised.

## Rules

- Inspect the repository before making recommendations.
- Do not rely on filenames alone to determine a document’s purpose.
- Verify important documentation claims against current repository evidence.
- Preserve useful information, but do not preserve obsolete file structures.
- Give each major topic one authoritative home.
- Use summaries and cross-references elsewhere instead of duplicating detailed content.
- Do not invent features, commands, inputs, outputs, workflows, methods, validation results, or limitations.
- Do not perform deletion or archive cleanup in this task. That belongs to the separate documentation-cleanup prompt.

## Required Output

Provide:

### 1. Current Documentation Inventory

List the relevant files, their apparent purpose, and whether they appear active, overlapping, temporary, obsolete, or uncertain.

### 2. Standard Document Applicability

For each standard document, classify it as:

- Existing and usable.
- Existing but needs revision.
- Missing but applicable (needs full content).
- Not applicable (record in manifest with reason).
- Out of scope (record in manifest with reason).
- Uncertain.

Briefly explain the basis for each classification.

### 3. Proposed Active Documentation Set

List the documents that should make up the repository’s active set and define the primary purpose of each.

### 4. Content-Migration Map

For each existing document, identify:

- Useful content to retain.
- Standard destination.
- Content requiring verification.
- Content that should not be migrated.

### 5. Documentation Gaps and Conflicts

Identify missing topics, duplicate coverage, contradictions, unsupported claims, and matters requiring maintainer confirmation.

### 6. Recommended Implementation Sequence

State the order in which the standard documents should be created or revised so later cleanup can be performed safely.

## Success Criteria

The task is complete when:

- The proposed active documentation set is clear.
- Documents that do not apply are recorded in the docset status manifest with a reason, not stubbed or fabricated.
- Existing useful content has a defined destination.
- Major topics have one authoritative location.
- Gaps, overlap, contradictions, and uncertainty are identified.
- No files have been deleted or archived prematurely.
