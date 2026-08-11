# Shared Documentation Audit Protocol

Apply this protocol whenever using one of the individual documentation prompts in this library.

## Core Rules

- Inspect the repository before editing the target document.
- Verify important claims against current code, tests, configuration, interfaces, inputs, and outputs.
- Do not invent behavior, commands, features, formats, methods, validation results, or limitations.
- Give each topic one authoritative document.
- Remove duplicated detail and use concise summaries with cross-references elsewhere.
- Preserve the target document’s defined purpose and audience.
- Do not modify unrelated documentation or source code.
- Identify uncertainty instead of resolving it through assumption.
- Present findings and a revision plan before implementation unless explicitly authorized to proceed autonomously.
- After implementation, verify links, examples, paths, commands, terminology, and agreement with current repository behavior.

## Standard Audit Output

Provide:

1. Current-state assessment.
2. Missing content.
3. Stale, incorrect, duplicated, or misplaced content.
4. Repository evidence used for verification.
5. Proposed section structure.
6. Content movement or cross-reference plan.
7. Items requiring maintainer confirmation.
8. Validation plan.

## Implementation Standard

When authorized:

1. Correct inaccuracies.
2. Add only verified missing content.
3. Move misplaced content to its authoritative location.
4. Replace duplicated detail with links where appropriate.
5. Standardize terminology and headings.
6. Update affected links and navigation.
7. Validate the final document against the repository.
