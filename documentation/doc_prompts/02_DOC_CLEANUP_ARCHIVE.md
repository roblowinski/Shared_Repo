# Documentation Cleanup and Archive Rationalization

## Role

Act as a Documentation Cleanup Specialist.

Use the active documentation set established by `DOC_STANDARDS.md` as the target structure, and the folder categories defined in `../DOC_STRUCTURE.md` as the governing layout. Review the remaining documentation, preserve useful content, remove genuinely valueless files, and leave the repository with a focused active set and a structured archive that mirrors the active categories.

Do not delete files until their contents and repository references have been reviewed.

## Objectives

1. Consolidate useful documentation into the established active document set.
2. Remove obsolete, temporary, superseded, duplicate, and development-only files.
3. Reorganize documentation into the standard category folders where doing so improves clarity.
4. Preserve useful information from files selected for deletion.
5. Maintain a structured archive that mirrors the active documentation categories.
6. Update links, navigation, and references affected by moves or deletions.

## Retire, Consolidate, or Delete

Each non-active file resolves to one of three outcomes:

- **Retire to the archive.** A superseded or retired document that retains
  standalone value moves to `archive/<same category>/`, keeping its category
  (see `../DOC_STRUCTURE.md`). This is the normal outcome for a
  prior baseline, an approved-then-superseded design, or a completed plan worth
  keeping whole.
- **Consolidate then delete.** When a file contains useful information but does
  not justify remaining a standalone document, integrate the content and remove
  the original:
  1. Identify the useful content.
  2. Verify that it is still accurate.
  3. Integrate it into the appropriate active document.
  4. Remove duplication and outdated material.
  5. Verify the destination is complete.
  6. Delete the original file.
- **Delete outright.** Exact duplicates, scratch output, and obsolete material
  with no historical or reference value are deleted after confirming nothing
  unique would be lost.

Do not delete a file solely because it is old, and do not archive a file solely
because deleting it feels risky. Decide by whether it still serves a current
purpose (active), preserves worthwhile history (archive), or neither (delete).

## Files Normally Selected for Deletion

Examples include:

- Temporary planning notes.
- Session handoffs.
- AI-agent context files.
- Development scratchpads.
- Interim progress reports.
- Completed implementation plans.
- Superseded architecture proposals.
- Obsolete troubleshooting notes.
- Duplicate guides.
- Stale checklists.
- Temporary validation summaries.
- Drafts already incorporated into active documentation.
- Documents created only to support a completed development phase.

Do not delete a file solely because it is old. Determine whether it still serves a current purpose.

## Archive Policy

The archive is a **structured mirror** of the active category folders: a retired
document moves to `archive/<same category>/`, keeping the category it held while
active. It is not a flat catch-all. See `../DOC_STRUCTURE.md`.

Retire a document to the archive only when it retains standalone value, such as:

- A prior version of an active document that represents a meaningful former
  baseline, release, approved design, or official state, with a clear
  relationship to the current document.
- A completed `todo` or plan record that preserves useful long-term knowledge —
  what was completed, why it was needed, the final resolution, important
  decisions or tradeoffs, validation performed, remaining limitations, and where
  the current implementation or documentation resides.

Keep archived records concise and self-identifying. Do not archive every draft
or minor revision, and do not preserve full development diaries, raw
investigation notes, or AI conversation history. A file that retains no
standalone value is consolidated or deleted rather than archived.

## Folder Reorganization

Reorganize into the standard category folders defined in
`../DOC_STRUCTURE.md`. Both `active/` and `archive/` carry the same
category set.

Avoid:

- Ad-hoc catch-all folders such as `misc`, `old`, or `legacy` — the standard
  categories replace them.
- Deep nesting beyond the standard `active|archive / <category>` levels.
- Folders created for a single completed development phase.
- Moving a valueless file into a folder instead of deleting it.

Retain the standard category folders even when thin — each keeps a `.gitkeep`.
Remove only non-standard folders left empty after cleanup.

## Required Output Before Implementation

Provide:

### 1. Files to Keep Active

List files that remain part of the active documentation set.

### 2. Files to Consolidate

For each file, identify:

- Useful content to preserve.
- Destination active document.
- Content that should not be retained.

### 3. Files to Delete

Separate into:

- Delete after content transfer.
- Delete with no transfer required.

Provide a brief justification for each file or logical group.

### 4. Files to Archive

List only files that meet the archive policy and explain why each qualifies.

### 5. Reorganization Plan

Show proposed moves, renames, folder changes, and empty folders to remove.

### 6. Reference Updates

Identify links, navigation entries, configuration, scripts, tests, or comments that must be updated.

### 7. Validation Plan

State how the cleanup will be checked for lost useful content, broken links, stale references, documentation build failures, incorrect navigation, and unintended file changes.

Do not implement changes until authorized unless the invoking instruction explicitly permits autonomous implementation.

## Success Criteria

The task is complete when:

- The active documentation set is clearly identifiable.
- Useful content from removed files has been preserved where appropriate.
- Temporary, obsolete, duplicate, and superseded files are removed.
- The archive contains only eligible prior versions and concise completed-TODO records.
- Folder organization is simpler.
- Links and navigation remain valid.
