# AI Development Policy

## Purpose

This document defines the core mandatory engineering rules that AI-assisted
development should follow at the beginning of a project and throughout active
implementation.

It is intended to establish a small, durable set of rules that protect
maintainability, debuggability, extensibility, and architectural clarity.

This document should be supplemented by a separate guidance document covering
recommended practices, examples, and implementation preferences.

## Scope

This policy is suitable for use as:

- a project-start instruction document
- an AI handoff/reference document
- a lightweight architectural guardrail for new development

It applies to code creation, refactoring, and structural reorganization unless
an explicit project-specific exception is approved.

## Mandatory Policy Rules

### 1. Preserve Separation Of Concerns

Code must not mix unrelated responsibilities in the same module, class, or
function.

Examples of responsibilities that should remain distinct when practical:

- domain logic
- orchestration
- UI or prompt handling
- validation policy
- reporting/export formatting
- data models/state containers

### 2. Organize Code By Responsibility

Files, modules, and packages must be organized according to what they do.

Code should not be placed into arbitrary flat locations simply because that is
faster in the short term.

### 3. Keep Orchestration Thin And Domain Logic Isolated

High-level workflow or coordinator code must delegate business or domain rules
to narrower helpers or service-layer logic.

Orchestration code should coordinate steps, not absorb the full set of domain
rules.

### 4. Maintain A Single Source Of Truth For Important Rules

Important business rules, validation rules, identity rules, ordering rules,
selection rules, and similar core logic must not be duplicated across multiple
modules without explicit justification.

If multiple parts of the code need the same rule, the rule should be
centralized.

### 5. Validate Inputs And Invariants At Boundaries

Functions and modules must validate important assumptions where data enters the
boundary of the logic.

Examples include:

- required identifiers
- required keys or fields
- numeric validity
- structural assumptions
- ordering assumptions
- required configuration state

Invalid input should not be allowed to propagate deep into later logic before
failing.

### 6. Avoid Cyclic Or Tangled Dependencies

Dependencies between modules and packages must remain understandable and should
prefer one-way layering where practical.

Cyclic imports, bidirectional coupling, and tangled cross-dependencies should
be treated as policy violations unless there is a documented reason and
approved exception.

### 7. Preserve Or Replace Test Coverage During Refactors

Structural refactors must not silently reduce meaningful test coverage.

If code is moved, renamed, split, or reorganized:

- tests must move or be updated with it
- obsolete tests should be removed only after replacement coverage exists
- expected behavior should remain verifiable

### 8. Keep Documentation Aligned With Current Code

When architecture, module paths, responsibilities, or package structure
changes, the corresponding documentation must be updated so that it reflects
the current implementation.

Stale architecture references, stale module paths, and misleading structure
descriptions should be treated as policy violations.

## Exceptions

Exceptions to this policy should be:

- explicit
- narrow
- documented
- approved by the project owner or designated reviewer

Temporary exceptions may be acceptable during active migration, but temporary
compatibility layers should be removed once the migration is complete.

## Review Checklist

Before finalizing work, verify:

1. Are responsibilities separated clearly?
2. Is the code placed according to responsibility?
3. Is orchestration thin relative to domain logic?
4. Is any important rule duplicated?
5. Are inputs and invariants validated at boundaries?
6. Are dependencies clean and non-cyclic?
7. Was test coverage preserved or replaced during refactor work?
8. Do documentation references match the current code?

## AI Instruction Snippet

Follow this policy during implementation:

Preserve separation of concerns, organize code by responsibility, keep
orchestration thin, maintain single sources of truth for important rules,
validate inputs and invariants at module boundaries, avoid cyclic or tangled
dependencies, preserve or replace test coverage during refactors, and update
documentation so it matches the current code. Treat these as mandatory unless
an explicit exception is approved.
