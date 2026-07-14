# AI Development Guidance

## Purpose

This document supplements `AI_Development_Policy.md` with recommended
engineering practices, implementation guidance, and practical heuristics.

Policy defines what must be followed. Guidance explains what is usually a good
idea and why.

Not every item in this document should be treated as mandatory in all cases.
These are recommended patterns to improve maintainability, readability,
debuggability, and consistency.

## Recommended Structural Practices

### 1. Prefer Responsibility-Based Package Structure

Common responsibility groupings include:

- `models`
- `services`
- `handlers`
- `ui`
- `validation`
- `reporting`
- `processing`
- `core`

Use the structure that best reflects the real responsibilities in the project.

### 2. Prefer Small, Focused Modules

A module should usually own one responsibility area.

If a file grows to contain unrelated concepts, split it before the structure
becomes difficult to navigate.

### 3. Prefer Small, Focused Functions

Functions should usually do one thing clearly.

If a function validates many unrelated concerns, transforms data through
multiple conceptual stages, and performs side effects all in one place, it is
often too broad.

### 4. Refactor Early When Structure Starts To Drift

If a new area is clearly outgrowing its original shape, refactor before the
structure becomes expensive to change.

Examples:

- split a crowded module
- add subpackages
- align tests with runtime layout
- remove transitional compatibility layers

## Recommended Modeling Practices

### 5. Prefer Explicit Domain Models

When data represents a stable concept, prefer typed domain models over loose,
shape-changing dictionaries.

Examples:

- state
- configuration
- result contracts
- validation decisions
- selection candidates
- review or approval contracts

Typed models improve clarity, testing, and refactoring safety.

### 6. Name Things By Domain Meaning

Names should describe what the code means, not accidental implementation
details.

Useful naming patterns often include:

- `resolve_...`
- `validate_...`
- `build_...`
- `...Resolution`
- `...Decision`
- `...Candidate`
- `...Contract`

Avoid vague names like:

- `helper`
- `data`
- `misc`
- `temp`
- `process_thing`

### 7. Favor Explicitness Over Cleverness

Prefer code that is easy to read and reason about.

Prefer:

- explicit names
- explicit validation
- explicit branches
- explicit return contracts

Avoid:

- opaque compactness
- hidden side effects
- overly clever abstractions
- fragile assumptions

## Recommended Dependency Practices

### 8. Prefer One-Way Layering

A healthy dependency shape often looks like:

- core/domain modules at the bottom
- specialized processing or policy modules above core
- orchestration above lower layers
- UI above orchestration or services

This is not mandatory in every codebase, but it is often a strong default.

### 9. Define Public APIs Deliberately

Do not treat every helper as a stable public surface.

Expose package-level APIs only when there is a real caller need. Keep internal
helpers internal unless stability across modules is intentionally required.

### 10. Use Temporary Shims Sparingly

Compatibility facades or shims can be useful during migrations, but they
should be temporary unless long-term compatibility is a real requirement.

Remove them once callers are migrated.

## Recommended Validation And Error Practices

### 11. Make Invariants Visible In Code

If a workflow depends on an invariant, represent it in code through explicit
validation or structured contracts rather than relying on developer memory.

### 12. Keep Error Behavior Intentional

For narrow helper-layer contract failures, standard exceptions may be
acceptable.

For broader runtime flows, consider structured exceptions or structured
validation outputs when they improve:

- user messaging
- logging
- recovery behavior
- debugging

Do not create a large custom exception hierarchy unless the workflow truly
needs it.

## Recommended Testing Practices

### 13. Mirror Runtime Structure In Tests

When practical, organize tests to resemble the runtime package structure.

This improves discoverability, ownership, and maintenance.

### 14. Test Rules Directly

If a rule can be tested in isolation, test it directly instead of only through
high-level integration paths.

For important rules, aim to include:

- a normal-path test
- one or more edge-case tests
- a failure-path test

### 15. Keep Tests Focused

Each test should prove one behavior clearly.

Tests that verify many unrelated behaviors at once are harder to debug and
maintain.

## Recommended Documentation Practices

### 16. Keep Documentation Roles Distinct

Different documents should serve different purposes.

Examples:

- trackers record what needs to be done
- narrative records explain what was done and what problems occurred
- policy documents define mandatory rules
- guidance documents explain recommended practices

### 17. Record Problems, Not Just Successes

If a permission issue, edge case, migration obstacle, or design constraint is
encountered, document it.

That history can save substantial future investigation time.

### 18. Keep Documentation Current

When code moves, names change, or structure changes, update documentation
references promptly so they remain trustworthy.

## Recommended Refactoring Practices

### 19. Prefer Incremental, Verifiable Changes

Large changes are easier to review and troubleshoot when broken into smaller,
verifiable steps.

This is especially useful for:

- structural refactors
- data model changes
- domain-rule changes
- workflow rewiring

### 20. Avoid Broad Unnecessary Rewrites

Do not rewrite large working areas just to make them look different.

Prefer:

- targeted edits
- narrow refactors
- compatibility-aware migration

Broad rewrites should be used only when justified.

## Practical Heuristics

Before adding a new file, function, or package, ask:

1. Does this belong to an existing responsibility area?
2. Is this domain logic, orchestration, validation, review, reporting, or UI?
3. Am I creating a second source of truth for an existing concept?
4. Will these dependencies still make sense after the next few changes?
5. Would a future maintainer know where to find this logic?

If the last two answers are no, revise the structure before adding more code.

## AI Instruction Snippet

Follow good engineering guidance during implementation. Organize code by real
responsibility, prefer small focused modules and functions, use explicit domain
models for stable concepts, name things by domain meaning, favor explicitness
over cleverness, keep tests focused and aligned with runtime structure, keep
documentation current, and prefer incremental refactors over broad rewrites.
