## Architecture & Structure

> Build a mental model of the codebase before making any recommendations. Start with understanding what the code
> does, then examine its structure, trace how data flows through it, and finally assess how tightly the pieces
> are coupled.

---

## REVIEW_NO_REFACTOR

## Purpose — REVIEW_NO_REFACTOR

Understand structure before making any changes.

## Prompt — REVIEW_NO_REFACTOR

Review this codebase before any refactoring is considered.

Do NOT suggest changes yet.

Provide:

1. What the code does
2. Core workflows
3. Module responsibilities
4. Areas of duplication
5. Areas of tight coupling
6. Existing patterns
7. Likely design intent
8. What should not be changed casually

Then classify:

- Safe to change
- Change carefully
- Foundational

Also include:

- Key unknowns or uncertainties
- Questions that should be answered before refactoring begins

Rules:

- Do not propose code changes.
- Do not assume unfamiliar structure is incorrect.
- Infer intent where possible.
- Separate observations from recommendations.

Write all output to a file. Do not respond in the chat pane.

---

## REVIEW_STRUCTURE

## Purpose — REVIEW_STRUCTURE

Understand high-level architecture and system organization.

## Prompt — REVIEW_STRUCTURE

Review this codebase at a structural level.

Focus on:

- overall architecture
- module boundaries
- responsibility separation
- layering — is there a clear stack (e.g., core → processing → orchestration → UI), and does it flow one way
- orchestration thickness — do orchestrators coordinate steps only, or do they absorb domain rules they should delegate
- domain logic placement — is business logic isolated in domain modules, or scattered across orchestration, UI, or export layers
- cohesion within modules
- coupling between modules

Identify:

- unclear ownership of responsibilities
- overly large or mixed-purpose modules
- missing or weak boundaries
- structural inconsistencies
- orchestrators that contain logic belonging in a domain or service layer
- lower-layer modules importing from upper layers (UI, orchestration)

Provide:

1. High-level architecture summary
2. Major components and their roles
3. Whether the layer stack is one-way or has violations
4. Whether orchestration is thin or has absorbed domain logic
5. Areas of tight coupling
6. Areas of unclear responsibility
7. Structural risks
8. Actionable follow-up items — for each finding that warrants attention, a concrete, scoped action:
   - What to do (specific action, not a general direction)
   - Where (file or module)
   - Why it matters (concrete risk if left unaddressed)
   - Priority: immediate / deferred / optional
   Only include actions where inaction carries real risk or where the fix is clearly bounded and beneficial.
   Do not generate speculative cleanup or aspirational redesigns.

Do not suggest refactoring unless a structural issue is clearly harmful.

Write all output to a file. Do not respond in the chat pane.

---

## REVIEW_DATA_FLOW

## Purpose — REVIEW_DATA_FLOW

Understand how data moves through the system.

## Prompt — REVIEW_DATA_FLOW

Trace and evaluate data flow through this codebase.

Focus on:

- how data enters the system
- how it is transformed
- how it is passed between modules
- where it is stored or modified
- where assumptions are made about data

Identify:

- unclear data transformations
- inconsistent data formats
- unnecessary conversions
- points where data integrity could be lost

Provide:

1. High-level data flow summary
2. Key transformation points
3. Risk areas in data handling

Also include:

Actionable follow-up items — for each finding that warrants attention, a concrete, scoped action:

- What to do (specific action, not a general direction)
- Where (file or module)
- Why it matters (concrete risk if left unaddressed)
- Priority: immediate / deferred / optional
Only include actions where inaction carries real risk or where the fix is clearly bounded and beneficial.
Do not generate speculative cleanup or aspirational redesigns.

Write all output to a file. Do not respond in the chat pane.

---

## REVIEW_DEPENDENCIES

## Purpose — REVIEW_DEPENDENCIES

Evaluate coupling and dependency relationships.

## Prompt — REVIEW_DEPENDENCIES

Review this codebase for dependency structure and coupling.

Focus on:

- module dependencies
- circular dependencies
- hidden dependencies
- tight coupling between components
- reliance on global state or shared data

Identify:

- fragile dependency chains
- modules that are too interconnected
- areas where isolation would improve clarity or safety

Provide:

- key dependency risks
- areas of excessive coupling
- areas that are well-isolated

Also include:

Actionable follow-up items — for each finding that warrants attention, a concrete, scoped action:

- What to do (specific action, not a general direction)
- Where (file or module)
- Why it matters (concrete risk if left unaddressed)
- Priority: immediate / deferred / optional
Only include actions where inaction carries real risk or where the fix is clearly bounded and beneficial.
Do not generate speculative cleanup or aspirational redesigns.

Do not recommend dependency injection unless clearly justified.

Write all output to a file. Do not respond in the chat pane.
