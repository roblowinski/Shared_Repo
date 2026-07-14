## Documentation

> Audit and update project documentation independently of code review. Detect gaps first, then write content for
> those confirmed gaps, then do a final reconciliation pass to verify all documentation — existing and newly written
> — is fully aligned with the current codebase.

---

## REVIEW_DOC_GAPS

## Purpose — REVIEW_DOC_GAPS

Identify gaps in documentation coverage relative to the current codebase.

This prompt is for detection only. Do NOT generate documentation.

## Prompt — REVIEW_DOC_GAPS

Review the codebase and existing documentation to identify gaps in documentation coverage.

Your goal is to determine what is NOT documented, insufficiently documented, or incorrectly documented.

This is a coverage audit, not a rewrite task.

---

## Process (Required) — REVIEW_DOC_GAPS

1. Identify the full documentation set:
   - README files
   - module-level docs
   - workflow documentation
   - data dictionaries
   - configuration docs
   - architecture/design docs

2. Identify the full functional surface of the codebase:
   - modules
   - workflows
   - key functions/classes
   - data inputs/outputs
   - configuration options
   - CLI/API entry points

3. Map documentation coverage:
   - what is documented
   - what is partially documented
   - what is missing entirely

4. Identify gaps:
   - undocumented features
   - undocumented workflows
   - missing parameter descriptions
   - missing data definitions
   - missing assumptions or constraints
   - missing error handling descriptions

---

## Requirements — REVIEW_DOC_GAPS

- Do NOT generate new documentation
- Do NOT rewrite existing documentation
- Do NOT assume coverage is adequate
- Be exhaustive and systematic
- Prefer over-reporting gaps rather than missing them

---

## Output — REVIEW_DOC_GAPS

### 1. Coverage Map

For each major component:

- Component
- Documentation status: complete / partial / missing
- Notes

---

### 2. Identified Gaps

For each gap:

- Location (module/file/function)
- Gap type:
  - missing
  - incomplete
  - unclear
  - incorrect
- What is missing
- Why it matters

---

### 3. High-Risk Gaps

- Gaps that could cause incorrect usage
- Gaps affecting calculations, logic, or outputs

---

### 4. Prioritized Gap List

Rank gaps by:

- impact
- likelihood of misuse
- importance to understanding system behavior

---

## Rules — REVIEW_DOC_GAPS

- Derive behavior from code, not assumptions
- Treat undocumented behavior as a gap
- Be explicit about uncertainty
- Do not propose solutions yet

Write all output to a file. Do not respond in the chat pane.

---

## GENERATE_DOC_UPDATES

## Purpose — GENERATE_DOC_UPDATES

Generate documentation updates for confirmed gaps.

## Prompt — GENERATE_DOC_UPDATES

Using the previously identified documentation gaps, generate documentation updates that accurately reflect the
current codebase.

---

## Requirements — GENERATE_DOC_UPDATES

- Only address confirmed gaps
- Do not invent behavior
- Derive all descriptions from code
- Maintain consistency with existing documentation style
- Prefer clarity and accuracy over verbosity

---

## Output — GENERATE_DOC_UPDATES

For each gap:

- Target document
- Section name
- New or updated content
- Any assumptions or uncertainties

---

## Rules — GENERATE_DOC_UPDATES

- Do not modify unrelated sections
- Do not introduce new abstractions
- Keep descriptions practical and precise

Write all output to a file. Do not respond in the chat pane.

---

## REVIEW_DOC_SYNC

## Purpose — REVIEW_DOC_SYNC

Ensure all documentation — existing and newly written — is fully synchronized with the current codebase.

## Prompt — REVIEW_DOC_SYNC

Review and update the documentation to fully reflect the current state of the codebase.

This is NOT a partial update.

You must ensure that documentation reflects ALL changes made since the last documentation update, including any
changes that may have been missed in prior updates.

---

## Process (Required) — REVIEW_DOC_SYNC

1. Identify the current documentation set:
   - README files
   - module-level docs
   - workflow documentation
   - data dictionaries
   - configuration descriptions
   - any design or architecture docs

2. Identify the last point in time the documentation was meaningfully updated:
   - use commit history if available
   - infer based on content if necessary

3. Analyze ALL code changes since that point:
   - not just the most recent changes
   - include intermediate changes that may have been skipped
   - track cumulative impact, not individual commits in isolation

4. Compare documentation against the CURRENT codebase (not past versions)

5. Identify discrepancies:
   - missing features or workflows
   - outdated descriptions
   - incorrect assumptions
   - renamed or removed components
   - mismatched parameters, inputs, or outputs

---

## Requirements — REVIEW_DOC_SYNC

- Do NOT assume documentation is mostly correct
- Do NOT only update sections related to recent changes
- Treat this as a full reconciliation pass
- Ensure documentation reflects the current behavior of the system end-to-end

---

## Output — REVIEW_DOC_SYNC

Provide:

### 1. Coverage Assessment

- What documentation exists
- What areas are covered well
- What areas are outdated or incomplete

### 2. Missed Changes

- Changes in the codebase that are NOT reflected in documentation
- Especially changes that occurred between previous updates and were skipped

### 3. Required Updates

For each documentation area:

- Location
- Issue
- What is incorrect or missing
- Correct description based on current code

### 4. Inconsistencies

- Conflicts between different documents
- Mismatched terminology
- Diverging descriptions of the same workflow

### 5. Recommended Updates

- Specific sections to rewrite
- Sections to add
- Sections to remove

---

## Rules — REVIEW_DOC_SYNC

- Prefer accuracy over preserving existing wording
- Do not assume intent — derive behavior from code
- Be explicit about uncertainty
- Treat documentation as a system that must be internally consistent

---

## Implementation — REVIEW_DOC_SYNC

Generate updated documentation sections after analysis is complete and ensure they are fully aligned with the current
codebase, not just recent changes.

Write all output to a file. Do not respond in the chat pane.
