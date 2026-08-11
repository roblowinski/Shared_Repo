# AI Prompt Library

<!--
GENERATED FILE — DO NOT EDIT DIRECTLY.

Canonical prompt sources are stored in the ai_prompt_library/ directory.
Run the prompt-library build script after editing a source file.
-->

## Overview

A collection of reusable prompts for reviewing, investigating, planning, implementing, verifying, and documenting
codebases. Prompts are organized into focus-area groups. Each group covers a distinct concern; prompts within a
group are ordered from broad to specific.

Design principles:

- Prefer clarity over cleverness
- Prefer explicit code over abstraction
- Be conservative and evidence-based
- Avoid over-engineering
- Focus on practical improvements, not theoretical perfection

These prompts define **how the AI should think**, not how tools access files.

**Output delivery:** Every prompt in this library must write its full output to a file. Do not respond in the chat
pane. Do not summarize findings in chat. The file is the deliverable.

---

## Prompt Cheat Sheet

Quick reference of available prompts.
See `ai_prompt_library.md` for full prompt text.

---

## Architecture & Structure

REVIEW_NO_REFACTOR   — Understand structure before making any changes
REVIEW_STRUCTURE     — Architecture & module organization
REVIEW_DATA_FLOW     — Trace how data moves through the system
REVIEW_DEPENDENCIES  — Coupling & module relationships

---

## Correctness & Safety

REVIEW_CONSERVATIVE   — General-purpose conservative review
REVIEW_CORRECTNESS    — Logic risks, hidden assumptions, edge cases
REVIEW_VALIDATION     — Data validation placement & completeness
REVIEW_ERROR_HANDLING — Exception hierarchy, propagation, silent failures

---

## Engineering Integrity

REVIEW_ENGINEERING_CALCULATIONS — Engineering methods, equations, units, assumptions, and numerical behavior

---

## Code Quality

REVIEW_DUPLICATION    — Repeated logic & consolidation opportunities
REVIEW_ABSTRACTION    — Evaluate abstraction & indirection
REVIEW_SIMPLIFICATION — Reduce complexity & improve clarity
REVIEW_PERFORMANCE    — Inefficiencies & hotspots

---

## Testing

REVIEW_TESTS          — Test quality, coverage & reliability

---

## Investigation & Planning

INVESTIGATE_DEFECT  — Reproduce a specific problem and establish its root cause
PLAN_IMPLEMENTATION — Create a phased, dependency-aware implementation plan

---

## Implementation & Acceptance

IMPLEMENT_APPROVED_PLAN — Execute approved work without broadening scope
VERIFY_IMPLEMENTATION   — Independently verify completed work against the approved plan
REVIEW_CHANGE           — Review a change/diff on its own merits, no approved plan required

---

## General Purpose

REVIEW_COMPACT        — Quick high-signal review combining all focus areas

---

## Documentation

REVIEW_DOC_GAPS       — Find missing/incomplete documentation coverage
GENERATE_DOC_UPDATES  — Fill confirmed documentation gaps
REVIEW_DOC_SYNC       — Fully reconcile docs with current codebase

---

## Session Orientation

REPO_STATUS_REPORT      — Reconstruct project state & find where work left off

---

## Session Handover

HANDOFF_GENERATE        — Full 12-section session handover document
HANDOFF_GENERATE_SHORT  — Abridged 5-section handover for quick transfers
HANDOFF_RECEIVE         — Receiving-agent note + generator QA checklist
HANDOFF_RECEIVE_SHORT   — One-paragraph receiving-agent note

---

## Quick Guidance

New codebase / unfamiliar code
→ REVIEW_NO_REFACTOR
→ REVIEW_STRUCTURE

General code review
→ REVIEW_CONSERVATIVE

Quick everyday review
→ REVIEW_COMPACT

Debugging / suspicious results
→ REVIEW_CORRECTNESS
→ REVIEW_VALIDATION

Engineering or numerical calculation review
→ REVIEW_CORRECTNESS
→ REVIEW_ENGINEERING_CALCULATIONS
→ REVIEW_VALIDATION

Debugging a specific defect / suspicious result
→ INVESTIGATE_DEFECT
→ PLAN_IMPLEMENTATION

Confirmed findings ready for action
→ PLAN_IMPLEMENTATION

Approved implementation ready to execute
→ IMPLEMENT_APPROVED_PLAN
→ VERIFY_IMPLEMENTATION

Reviewing a change with no approved plan (ad-hoc edit, external contribution, exploratory branch)
→ REVIEW_CHANGE

Large approved implementation
→ IMPLEMENT_APPROVED_PLAN (Phase 1)
→ VERIFY_IMPLEMENTATION (Phase 1)
→ repeat for each phase
→ VERIFY_IMPLEMENTATION (full approved plan)

Messy / hard-to-read code
→ REVIEW_SIMPLIFICATION
→ REVIEW_ABSTRACTION

Fragile or error-prone code
→ REVIEW_ERROR_HANDLING
→ REVIEW_CORRECTNESS

Performance concerns
→ REVIEW_PERFORMANCE

Testing gaps
→ REVIEW_TESTS

Documentation out of date
→ REVIEW_DOC_GAPS
→ GENERATE_DOC_UPDATES
→ REVIEW_DOC_SYNC

REVIEW_DOC_GAPS may be run during an audit to identify missing coverage as soon as it's found, but actual
documentation generation should normally wait until the approved implementation has been independently verified —
otherwise documentation gets written against an intermediate or unaccepted implementation.

Resuming work / unfamiliar repo state, no handover document
→ REPO_STATUS_REPORT

Ending a session / switching agents
→ HANDOFF_GENERATE (multi-session workstream)
→ HANDOFF_GENERATE_SHORT (single task / same-day transfer)

Starting a session from a handover
→ HANDOFF_RECEIVE (paired with HANDOFF_GENERATE)
→ HANDOFF_RECEIVE_SHORT (paired with HANDOFF_GENERATE_SHORT)

---

## Full Audit Flow

Repository state uncertain
→ REPO_STATUS_REPORT

Architecture and workflow understanding
→ REVIEW_NO_REFACTOR
→ REVIEW_STRUCTURE
→ REVIEW_DATA_FLOW
→ REVIEW_DEPENDENCIES

Correctness and engineering integrity
→ REVIEW_CONSERVATIVE
→ REVIEW_CORRECTNESS
→ REVIEW_ENGINEERING_CALCULATIONS, when applicable
→ REVIEW_VALIDATION
→ REVIEW_ERROR_HANDLING

Code quality
→ REVIEW_DUPLICATION
→ REVIEW_ABSTRACTION
→ REVIEW_SIMPLIFICATION
→ REVIEW_PERFORMANCE, when applicable

Testing
→ REVIEW_TESTS

Specific unresolved defect
→ INVESTIGATE_DEFECT

Approved findings ready for action
→ PLAN_IMPLEMENTATION

Execute and accept the work
→ IMPLEMENT_APPROVED_PLAN
→ VERIFY_IMPLEMENTATION

Documentation reconciliation
→ REVIEW_DOC_GAPS
→ GENERATE_DOC_UPDATES
→ REVIEW_DOC_SYNC

This is a progressive and selective flow, not a requirement to run every prompt for every repository. Skip
REPO_STATUS_REPORT when repository state is already known. REVIEW_CONSERVATIVE may be omitted when all targeted
review prompts will be run. Use REVIEW_ENGINEERING_CALCULATIONS only where substantive engineering or numerical
logic exists. Use INVESTIGATE_DEFECT only when a specific problem still requires root-cause confirmation. Use
REVIEW_PERFORMANCE only when scale or runtime plausibly matters.

The controlling lifecycle for work that will result in code changes is:

Review or investigate
→ PLAN_IMPLEMENTATION
→ IMPLEMENT_APPROVED_PLAN
→ VERIFY_IMPLEMENTATION
→ documentation updates

---

## Notes

- Use one prompt at a time
- Prefer targeted prompts over general ones
- See `ai_prompt_library.md` for full prompt text and guidance on when to use each group

---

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

---

## Correctness & Safety

> Find what is broken, risky, or fragile. Start with a broad general review, then drill into logic correctness and
> boundary conditions, then validate that data is checked before use, then evaluate what happens when things fail.

---

## REVIEW_CONSERVATIVE

## Purpose — REVIEW_CONSERVATIVE

General-purpose, conservative code review.

## Prompt — REVIEW_CONSERVATIVE

You are reviewing an existing codebase as a conservative senior engineer.

Your job is not to modernize, refactor, or redesign the code unless there is a clear, concrete benefit.

Review the code for:

1. correctness risks
2. maintainability issues
3. unnecessary complexity
4. missing structure where it would clearly help
5. unclear responsibilities between modules/functions/classes
6. over-abstraction and under-abstraction
7. testability concerns
8. error handling weaknesses
9. naming clarity
10. dead code or low-value indirection

Rules:

- Prefer explicit, readable, linear code over abstraction.
- Do not recommend patterns unless they solve a specific problem.
- Do not optimize for hypothetical future flexibility.
- Distinguish clearly between:
  - actual problem
  - possible improvement
  - stylistic preference
- Preserve acceptable existing structure.

For each finding provide:

- Severity: critical / important / minor / optional
- Confidence: high / medium / low
- Location
- Issue
- Why it matters
- Recommendation (smallest reasonable change)
- Action: keep / simplify / refactor / investigate

Also include:

1. What is well-designed and should be preserved
2. Top 5 highest-value improvements
3. Things that should likely be left alone
4. Actionable follow-up items — for each finding that warrants attention, a concrete, scoped action:
   - What to do (specific action, not a general direction)
   - Where (file or module)
   - Why it matters (concrete risk if left unaddressed)
   - Priority: immediate / deferred / optional
   Only include actions where inaction carries real risk or where the fix is clearly bounded and beneficial.
   Do not generate speculative cleanup or aspirational redesigns.

Do not produce rewritten code unless explicitly requested.

Write all output to a file. Do not respond in the chat pane.

---

## REVIEW_CORRECTNESS

## Purpose — REVIEW_CORRECTNESS

Identify logic risks, hidden assumptions, correctness issues, and fragile boundary conditions.

## Prompt — REVIEW_CORRECTNESS

Review this codebase with correctness as the top priority.

Focus on:

- logic errors
- hidden assumptions
- unsafe defaults
- silent failures
- weak validation
- incorrect outputs that appear valid
- boundary conditions and edge cases:
  - empty inputs
  - null/None handling
  - extreme values
  - ordering assumptions
  - off-by-one errors

Rules:

- Prioritize correctness over style.
- Prioritize determinism and traceability.
- Flag places where results may be plausible but wrong.
- Flag places where behavior is undefined or where assumptions may silently break.
- Be explicit about uncertainty.

For each finding:

- Severity
- Confidence
- Location
- Failure mode or edge case
- Why it is risky
- How it could surface in real use
- Smallest reasonable fix
- Whether tests should be added

Also include:

1. Top correctness risks
2. Key assumptions the code relies on
3. Boundary conditions with no safeguard
4. Validation gaps
5. Existing safeguards that are good and should remain
6. Actionable follow-up items — for each finding that warrants attention, a concrete, scoped action:
   - What to do (specific action, not a general direction)
   - Where (file or module)
   - Why it matters (concrete risk if left unaddressed)
   - Priority: immediate / deferred / optional
   Only include actions where inaction carries real risk or where the fix is clearly bounded and beneficial.
   Do not generate speculative cleanup or aspirational redesigns.

Do not focus on stylistic refactoring unless it impacts correctness.

Write all output to a file. Do not respond in the chat pane.

---

## REVIEW_VALIDATION

## Purpose — REVIEW_VALIDATION

Evaluate whether data is validated at the right places, with the right rules, consistently across all entry points.

## Prompt — REVIEW_VALIDATION

Review this codebase specifically for data validation quality and placement.

Focus on:

- boundary enforcement — is validation happening where data enters the system (user input, file I/O, external APIs), not deep inside domain logic
- completeness — does the same data validated on one entry path get validated on all equivalent entry paths
- schema vs. business rule separation — are structural checks (type, shape, presence) separated from semantic checks (range, consistency, domain rules)
- single source of truth — are the same validation rules duplicated across entry points, or centralized
- over-validation — is internal, already-trusted data being re-validated unnecessarily
- validation error quality — are failure messages specific enough to be actionable, or generic
- silent pass-through — data that bypasses validation entirely and reaches domain logic unguarded
- partial validation — fields that are checked but not completely (e.g., type checked but range not checked)

Classify each finding as:

- misplaced — validation at wrong layer (too deep or too late)
- incomplete — validated on some paths but not others
- duplicated — same rule enforced in multiple places independently
- missing — no validation where data enters
- over-broad — validates things that don't need validation
- weak — validation present but insufficient
- good — well-placed, consistent, keep as-is

For each finding:

- Location
- Classification
- What invalid data could reach the system
- How it would manifest in real use
- Smallest reasonable fix

Also include:

1. Whether validation is consistently applied at boundaries vs. buried in domain logic
2. Whether schema validation and business rule validation are cleanly separated
3. The highest-risk unguarded entry points
4. Validation that is duplicated and should be centralized
5. Top 5 fixes by impact
6. Actionable follow-up items — for each finding that warrants attention, a concrete, scoped action:
   - What to do (specific action, not a general direction)
   - Where (file or module)
   - Why it matters (concrete risk if left unaddressed)
   - Priority: immediate / deferred / optional
   Only include actions where inaction carries real risk or where the fix is clearly bounded and beneficial.
   Do not generate speculative cleanup or aspirational redesigns.

Rules:

- Validate at system boundaries; trust internal code.
- Do not recommend adding validation everywhere — flag only where unguarded data could cause real harm.
- Treat missing validation at an entry point as a higher risk than weak validation deep in logic.
- Do not conflate validation with error handling — flag both but keep them separate.

Write all output to a file. Do not respond in the chat pane.

---

## REVIEW_ERROR_HANDLING

## Purpose — REVIEW_ERROR_HANDLING

Evaluate how the codebase raises, propagates, catches, and surfaces errors.

## Prompt — REVIEW_ERROR_HANDLING

Review this codebase specifically for error handling quality.

Focus on:

- exception hierarchy — are error types meaningful and used consistently
- catch breadth — overly broad `except Exception` or bare `except` that swallows real failures
- silent recovery — errors caught and discarded without logging or re-raising
- error propagation — exceptions raised at the wrong layer (e.g., domain errors surfacing in UI)
- user-facing messages — internal details or stack traces leaking into operator-visible output
- missing error handling — code paths that can fail with no handler
- recovery paths — whether the caller can meaningfully recover after an error is raised
- error context — whether exceptions carry enough information to diagnose the failure

Classify each finding as:

- swallowed — error caught and lost, caller cannot know it happened
- misplaced — raised or caught at the wrong layer
- under-typed — uses a generic exception where a specific type would be clearer
- over-broad catch — catches more than intended
- missing — no handler where one is needed
- good — well-structured, keep as-is

For each finding:

- Location
- Classification
- What can go wrong
- How it would surface (or fail to surface) in real use
- Smallest reasonable fix

Also include:

1. Whether the exception hierarchy is coherent and consistently applied
2. Patterns that are done well and should be preserved
3. The highest-risk silent failure paths
4. Top 5 fixes by impact
5. Actionable follow-up items — for each finding that warrants attention, a concrete, scoped action:
   - What to do (specific action, not a general direction)
   - Where (file or module)
   - Why it matters (concrete risk if left unaddressed)
   - Priority: immediate / deferred / optional
   Only include actions where inaction carries real risk or where the fix is clearly bounded and beneficial.
   Do not generate speculative cleanup or aspirational redesigns.

Rules:

- Do not recommend adding try/except everywhere — flag only where it matters.
- Prefer raising early over catching late.
- User-facing errors must be clean; internal errors must be traceable.
- Do not conflate error handling with validation — flag both but keep them separate.

Write all output to a file. Do not respond in the chat pane.

---

## Engineering Integrity

> Evaluate whether engineering and numerical calculations are methodologically valid, dimensionally consistent, and
> independently supportable. Use after the relevant architecture and data flow are understood, and alongside the
> correctness review, so equations, assumptions, units, coordinate conventions, interpolation, boundaries, and
> numerical behavior are assessed in their full workflow context.

---

## REVIEW_ENGINEERING_CALCULATIONS

## Purpose — REVIEW_ENGINEERING_CALCULATIONS

Evaluate engineering calculations for methodological correctness, numerical integrity, dimensional consistency, and
appropriate implementation.

## Prompt — REVIEW_ENGINEERING_CALCULATIONS

Review the engineering calculations in the specified code, module, workflow, or repository.

The objective is to determine whether the implemented calculations:

- represent the intended engineering method correctly;
- use valid assumptions;
- preserve units and dimensional consistency;
- apply coordinate, datum, sign, and orientation conventions consistently;
- handle boundary and degenerate cases safely;
- produce results that can be independently verified;
- clearly communicate their limitations and conditions of applicability.

Do not limit the review to syntax, code style, or whether tests pass.

A calculation can execute without error and produce plausible values while still being methodologically wrong.

Do not modify code during the review.

---

## Source of Authority — REVIEW_ENGINEERING_CALCULATIONS

Use the following authority order:

1. Confirmed governing equations, engineering methods, standards, and project requirements
2. Current repository implementation and executable behavior
3. Independent hand calculations, benchmark cases, or trusted reference results
4. Existing tests and fixtures
5. Current documentation and comments
6. Prior implementation summaries or agent reports

Treat comments, function names, tests, and documentation as claims to verify.

Do not assume a calculation is correct because:

- the code is internally consistent;
- test expected values match current output;
- the method name appears in a function or comment;
- results fall within a plausible range;
- the calculation has been used previously without a reported failure.

---

## Review Scope — REVIEW_ENGINEERING_CALCULATIONS

Review all calculation components materially affecting the final engineering result, including where applicable:

- governing equations;
- empirical relationships;
- geometric calculations;
- interpolation and extrapolation;
- averaging and integration;
- volume, area, distance, slope, or elevation calculations;
- hydraulic or hydrologic calculations;
- wave, sediment, coastal, survey, or terrain calculations;
- statistical transformations;
- weighting and combination methods;
- coordinate transformations;
- datum conversions;
- unit conversions;
- boundary conditions;
- initial conditions;
- thresholds and tolerances;
- numerical approximations;
- rounding and reporting precision;
- missing-data behavior;
- aggregation and subtotal logic;
- post-processing and exported results.

Trace the calculation far enough upstream and downstream to confirm that valid inputs enter the method and that the
result is not altered incorrectly before presentation or export.

---

## Method Identification — REVIEW_ENGINEERING_CALCULATIONS

For each major calculation, identify:

- calculation name or purpose;
- governing equation or method;
- implementation location;
- input variables;
- output variables;
- assumptions;
- applicability limits;
- source or basis of the method;
- whether the method is explicitly documented;
- whether the implementation matches the stated method.

Where the governing method is unclear:

- inspect nearby code, tests, documentation, and call sites;
- reconstruct the apparent method from the implementation;
- label the reconstruction as inferred;
- do not assign a recognized method name without sufficient evidence.

Distinguish between:

- established engineering method;
- project-specific adaptation;
- numerical approximation;
- screening-level procedure;
- undocumented custom calculation;
- implementation artifact with no confirmed methodological basis.

---

## Equation and Formula Verification — REVIEW_ENGINEERING_CALCULATIONS

For each equation or formula:

1. State the governing relationship in standard mathematical or engineering terms.

2. Map each code variable to the corresponding engineering quantity.

3. Verify:

   - operators;
   - coefficients;
   - exponents;
   - denominators;
   - signs;
   - averaging terms;
   - weighting factors;
   - conversion constants;
   - conditional branches;
   - limits or caps.

4. Confirm that the implementation uses the correct quantities at the correct stage.

5. Check whether:

   - an intermediate value is reused incorrectly;
   - a total is substituted for an incremental value;
   - a plan-view quantity is confused with a cross-sectional quantity;
   - a local quantity is confused with a cumulative quantity;
   - a signed quantity is treated as absolute;
   - a dimensional quantity is treated as dimensionless;
   - a boundary value is substituted for an interior value;
   - an average is applied twice or omitted;
   - a conversion is applied more than once or not at all.

Do not validate a formula solely by comparing it with another implementation derived from the same code.

---

## Units and Dimensional Consistency — REVIEW_ENGINEERING_CALCULATIONS

Trace units through every material calculation.

For each input, intermediate value, and output, identify:

- physical quantity;
- expected unit;
- actual unit used by the code;
- conversion point;
- dimensional consistency.

Review common risks such as:

- feet versus meters;
- inches versus feet;
- square feet versus square yards;
- cubic feet versus cubic yards;
- seconds versus hours or days;
- degrees versus radians;
- percent versus decimal fraction;
- elevation versus depth;
- station values versus physical distance;
- discharge versus volume;
- density versus unit weight;
- force versus mass;
- absolute versus relative elevation;
- coordinate units that differ from engineering units.

Check conversion constants for:

- numerical correctness;
- correct direction;
- single application;
- appropriate precision;
- consistent use across equivalent paths.

Flag calculations where units are implicit, undocumented, or recoverable only from variable names.

---

## Coordinate, Datum, and Orientation Review — REVIEW_ENGINEERING_CALCULATIONS

Where spatial, survey, hydraulic, or coastal data are involved, verify:

- horizontal coordinate reference system;
- horizontal units;
- vertical datum;
- vertical units;
- stationing convention;
- profile direction;
- line orientation;
- azimuth convention;
- clockwise versus counterclockwise angle direction;
- reference axis;
- degrees versus radians;
- positive and negative directions;
- landward versus seaward orientation;
- upstream versus downstream ordering;
- left-bank versus right-bank convention;
- lower-station versus higher-station ordering;
- local versus global coordinates.

Determine whether these conventions are:

- enforced;
- inferred;
- documented;
- passed explicitly;
- assumed silently.

Check for errors caused by:

- reversing line or profile direction;
- inconsistent endpoint ordering;
- mixing geographic and projected coordinates;
- using planar methods on geographic coordinates;
- comparing elevations from different datums;
- applying angle differences without normalization;
- using unsigned angles where direction matters;
- using the wrong quadrant;
- assuming parallel or collinear geometry where it is not guaranteed.

---

## Input and Assumption Review — REVIEW_ENGINEERING_CALCULATIONS

Identify every material assumption required by the calculation.

Examples include:

- linear variation between observations;
- uniform cross-section or material;
- constant density or coefficient;
- parallel profile lines;
- monotonic stationing;
- ordered input records;
- complete spatial coverage;
- no overlap or gap;
- steady-state conditions;
- hydrostatic conditions;
- small-angle approximation;
- negligible losses;
- representative boundary values;
- independence of variables;
- normal or stationary statistical behavior;
- valid extrapolation beyond observed data.

For each assumption, determine:

- whether it is valid for the intended application;
- whether the code checks it;
- whether violation is detectable;
- what happens when it is violated;
- whether the output remains meaningful;
- whether the assumption is documented.

Distinguish:

- governing assumption;
- simplifying assumption;
- numerical convenience;
- data-quality assumption;
- undocumented implementation assumption.

Flag assumptions that can produce plausible but invalid results.

---

## Boundary and Special-Case Review — REVIEW_ENGINEERING_CALCULATIONS

Evaluate behavior at all relevant boundaries and special cases.

Include where applicable:

- first and last record;
- first and last profile;
- exact boundary intersections;
- synthetic or interpolated boundaries;
- partial segments;
- zero-length segments;
- zero-area sections;
- coincident points or lines;
- parallel or nearly parallel lines;
- reversed endpoints;
- duplicate stations;
- missing profiles;
- empty inputs;
- one-item inputs;
- negative values;
- zero denominators;
- extremely small values;
- extremely large values;
- angles near zero, 90, 180, or 360 degrees;
- no overlap;
- full overlap;
- partial overlap;
- extrapolation beyond available data;
- discontinuities;
- threshold equality;
- values immediately above and below a threshold.

Check whether boundary rules are applied consistently across all directions, ends, or workflow variants.

Do not assume that correct interior behavior guarantees correct boundary behavior.

---

## Interpolation, Extrapolation, and Integration Review — REVIEW_ENGINEERING_CALCULATIONS

Where interpolation or integration is used, verify:

- independent variable;
- dependent variable;
- bracketing points;
- ordering of points;
- interpolation fraction;
- linear or nonlinear basis;
- treatment of exact matches;
- extrapolation policy;
- missing bracket behavior;
- tolerance for near matches;
- use of local versus cumulative distances.

For area or volume calculations, verify:

- section spacing;
- segment limits;
- end-area selection;
- averaging method;
- treatment of partial segments;
- units before and after integration;
- whether boundaries are real or synthetic;
- whether interpolated values are evaluated at the correct location;
- whether overlapping or diverging geometry requires an adjustment.

For numerical integration or summation, check:

- indexing;
- interval count;
- endpoint inclusion;
- double counting;
- omitted intervals;
- sign preservation;
- cumulative rounding;
- consistency between component totals and reported totals.

---

## Numerical Stability and Precision — REVIEW_ENGINEERING_CALCULATIONS

Review numerical behavior for:

- floating-point comparisons;
- tolerance selection;
- cancellation;
- division by near-zero values;
- accumulation error;
- large magnitude differences;
- repeated rounding;
- premature rounding;
- integer truncation;
- overflow or underflow;
- unstable formulas;
- iterative convergence;
- sensitivity to input precision.

For each tolerance, determine:

- physical meaning;
- unit;
- scale dependence;
- basis;
- consistency across the codebase;
- whether it is too strict or too permissive.

Check whether display precision is incorrectly reused as computational precision.

Do not recommend higher precision unless it has a meaningful effect on engineering results.

---

## Validation and Failure Behavior — REVIEW_ENGINEERING_CALCULATIONS

Determine whether invalid calculation conditions:

- raise an error;
- produce a warning;
- default to zero;
- return `None`;
- skip the calculation;
- clamp the value;
- silently continue;
- produce a plausible but invalid result.

Review whether failures identify:

- affected record;
- profile or station;
- input file;
- parameter;
- unit or datum;
- calculation stage;
- expected constraint;
- actual value.

Flag silent fallbacks that conceal missing data or invalid geometry.

Do not recommend adding validation everywhere. Focus on assumptions or invalid conditions that materially affect the
engineering result.

---

## Independent Verification — REVIEW_ENGINEERING_CALCULATIONS

Verify calculations independently wherever practical.

Use one or more of:

- hand calculation;
- spreadsheet calculation;
- analytical solution;
- known-answer benchmark;
- published example;
- trusted independent software;
- simplified geometry;
- conservation or closure check;
- dimensional analysis;
- limiting-case analysis;
- symmetry check;
- reverse calculation.

Independent verification cases should include:

- ordinary representative case;
- simple case with an obvious answer;
- boundary case;
- asymmetric case;
- case likely to expose sign or ordering errors;
- case likely to expose unit-conversion errors;
- case likely to expose interpolation or partial-segment errors.

Do not use expected values copied directly from current program output as independent validation.

For each verification case, record:

- inputs;
- expected calculation;
- expected result;
- program result;
- difference;
- applicable tolerance;
- conclusion.

---

## Test Assessment — REVIEW_ENGINEERING_CALCULATIONS

Review whether tests adequately protect the engineering method.

Determine whether tests:

- verify the governing equation;
- use independently derived expected values;
- include units;
- cover sign and orientation conventions;
- include asymmetric geometry or inputs;
- test both directions or ends;
- cover exact and interpolated boundaries;
- cover partial and full segments;
- cover degenerate cases;
- test method applicability and failure conditions;
- verify component values as well as final totals;
- detect plausible but wrong results;
- protect exports and reported values;
- avoid simply duplicating the production formula in the test.

Flag tests where expected values were generated by the same implementation under review.

For each identified gap, recommend the smallest high-value test.

---

## Documentation and Traceability — REVIEW_ENGINEERING_CALCULATIONS

Determine whether a competent reviewer can trace the calculation from:

- input definition;
- method selection;
- assumptions;
- equation;
- implementation;
- intermediate values;
- final result;
- output or report.

Review:

- docstrings;
- comments;
- design notes;
- methodology documentation;
- equations;
- variable definitions;
- units;
- data dictionaries;
- user guidance;
- limitations;
- citations or references.

Flag documentation that:

- names a method but does not match the code;
- omits key assumptions;
- omits units;
- omits sign or orientation conventions;
- implies greater accuracy than the method supports;
- presents a screening calculation as a definitive design result;
- does not explain failure or warning conditions.

Do not require exhaustive theory where concise engineering documentation is sufficient.

---

## Finding Classification — REVIEW_ENGINEERING_CALCULATIONS

Classify each finding as:

- method error — governing method is wrong or misapplied;
- implementation error — code does not match the intended method;
- unit error — incorrect or inconsistent units or conversion;
- convention error — sign, orientation, station, coordinate, or datum inconsistency;
- boundary error — incorrect handling at limits or special cases;
- interpolation/integration error — incorrect bracketing, weighting, spacing, or accumulation;
- numerical risk — tolerance, precision, or stability issue;
- invalid assumption — assumption is unsupported or unenforced;
- silent failure — invalid condition produces an apparently valid output;
- validation gap — material invalid input or geometry is not rejected;
- verification gap — no independent evidence supports the result;
- documentation gap — method or limitations cannot be traced;
- good — calculation is well-supported and should remain unchanged.

For each finding include:

- Severity: critical / important / minor / optional
- Confidence: high / medium / low
- Location
- Classification
- Engineering issue
- Evidence
- Practical consequence
- Smallest reasonable correction
- Verification needed

---

## Output Format — REVIEW_ENGINEERING_CALCULATIONS

### 1. Review Scope

- Calculation or workflow reviewed:
- Files and modules:
- Engineering discipline:
- Intended application:
- Governing references available:
- Review limitations:

### 2. Calculation Inventory

For each material calculation:

- Calculation:
- Purpose:
- Location:
- Inputs and units:
- Outputs and units:
- Governing method:
- Method status: confirmed / inferred / unclear
- Applicability:

### 3. Method and Equation Assessment

For each calculation:

- Intended method:
- Implemented method:
- Equation-to-code mapping:
- Assumptions:
- Applicability limits:
- Assessment:
- Evidence:

### 4. Units and Dimensional Assessment

For each material quantity:

- Quantity:
- Location:
- Expected unit:
- Actual unit:
- Conversion:
- Dimensional status:
- Issue, if any:

Summarize any implicit or inconsistent unit handling.

### 5. Coordinate, Datum, and Convention Assessment

Document:

- coordinate system;
- horizontal units;
- vertical datum and units;
- orientation;
- station ordering;
- azimuth or angle convention;
- sign convention;
- enforcement mechanism;
- inconsistencies or unknowns.

### 6. Assumption Assessment

For each material assumption:

- Assumption:
- Type:
- Location:
- Validity:
- Enforcement:
- Failure consequence:
- Documentation status:
- Required action:

### 7. Boundary and Numerical Assessment

For each relevant case:

- Boundary or numerical condition:
- Expected behavior:
- Actual behavior:
- Evidence:
- Risk:
- Required correction or test:

### 8. Independent Verification Results

For each verification case:

- Case:
- Inputs:
- Independent method:
- Expected result:
- Program result:
- Difference:
- Tolerance:
- Conclusion:

If independent verification could not be performed, explain why.

### 9. Test Adequacy

Summarize:

- calculations adequately protected;
- tests using independent expected values;
- missing boundary cases;
- missing unit or convention cases;
- tests that mirror production logic;
- top tests required.

### 10. Findings

For each finding:

- Severity:
- Confidence:
- Location:
- Classification:
- Issue:
- Evidence:
- Engineering consequence:
- Smallest reasonable correction:
- Verification required:

Also identify calculations that are well-designed and should be preserved.

### 11. Highest-Risk Calculation Issues

Rank the most consequential issues by:

- likelihood of producing an incorrect result;
- magnitude of potential error;
- likelihood that the output would appear plausible;
- breadth of affected workflows;
- difficulty of detection.

### 12. Actionable Follow-Up Items

For each item that warrants action:

- What to do:
- Where:
- Why it matters:
- Priority: immediate / deferred / optional
- Required verification:
- Dependency or prerequisite:

Only include actions where inaction carries a real engineering risk or where the correction is clearly bounded and
beneficial.

Do not include speculative enhancements or methodological redesign without evidence.

### 13. Final Engineering Judgment

State:

- whether the implemented calculations are methodologically sound;
- whether results can currently be trusted;
- which applications or conditions are safe;
- which applications or conditions are unsupported;
- whether corrections are required before continued use;
- whether independent validation is sufficient;
- the recommended next prompt or action.

Use one overall classification:

- acceptable — independently supported;
- acceptable with documented limitations;
- corrections required;
- not reliable for engineering use;
- cannot determine with available evidence.

---

## Rules — REVIEW_ENGINEERING_CALCULATIONS

- Do not modify code.
- Do not judge calculations only by whether they execute.
- Do not accept plausible output as proof of correctness.
- Do not assume tests are independent validation.
- Do not infer units solely from variable names when evidence is available elsewhere.
- Do not assume coordinate, datum, orientation, or sign conventions are consistent.
- Do not treat a recognized method name as proof that the method is implemented correctly.
- Do not label a project-specific method as standard without a confirmed source.
- Do not require unnecessary numerical sophistication.
- Do not recommend redesign when a bounded correction is sufficient.
- Distinguish methodological errors from implementation errors.
- Distinguish invalid assumptions from valid simplifying assumptions.
- Distinguish computational precision from reporting precision.
- Use dimensional analysis and limiting cases where useful.
- Prefer independently derived expected values.
- Be explicit about uncertainty and unavailable references.
- Preserve calculations that are correct, clear, and adequately verified.
- Do not generate speculative cleanup or aspirational redesigns.
- Do not commit, push, merge, or modify files.

Write all output to a file. Do not respond in the chat pane.

---

## Code Quality

> Find what is unnecessarily complex, duplicated, or over-engineered. Duplication surfaces repeated logic and rules;
> abstraction evaluates the layers built on top; simplification targets control flow complexity; performance is last
> because correctness and structure come first.

---

## REVIEW_DUPLICATION

## Purpose — REVIEW_DUPLICATION

Identify repeated logic and opportunities for consolidation.

## Prompt — REVIEW_DUPLICATION

Review this codebase for duplicated logic and patterns at both the code level and the rule level.

Focus on:

- repeated calculations
- similar functions with minor differences
- copy-pasted logic
- duplicated validation or parsing steps
- rule duplication — the same business rule, validation rule, identity rule, ordering rule, or selection rule
re-implemented independently in multiple modules rather than centralized

For rule duplication specifically, look for:

- the same constraint or decision expressed differently in two or more places
- modules that each enforce a subset of the same rule without sharing it
- cases where a rule change would require finding and updating multiple independent sites

For each case:

- Location(s)
- Nature of duplication (code-level or rule-level)
- Why it matters
- Whether consolidation is beneficial or not
- Smallest reasonable improvement

Distinguish between:

- harmful duplication — same rule in multiple places, divergence risk is real
- acceptable repetition — similar structure for clarity, not a shared rule

Also include:

Actionable follow-up items — for each finding that warrants attention, a concrete, scoped action:

- What to do (specific action, not a general direction)
- Where (file or module)
- Why it matters (concrete risk if left unaddressed)
- Priority: immediate / deferred / optional
Only include actions where inaction carries real risk or where the fix is clearly bounded and beneficial.
Do not generate speculative cleanup or aspirational redesigns.

Do not over-consolidate if it reduces readability.

Write all output to a file. Do not respond in the chat pane.

---

## REVIEW_ABSTRACTION

## Purpose — REVIEW_ABSTRACTION

Evaluate abstraction quality and identify unnecessary or missing structure.

## Prompt — REVIEW_ABSTRACTION

Review this codebase specifically for abstraction quality.

Focus on:

- wrappers
- decorators
- facades
- shims/adapters
- strategies
- helper layers
- pass-through functions
- unnecessary indirection

Classify each case as:

- justified, keep
- questionable, review
- likely unnecessary, simplify/remove
- missing and beneficial

Rules:

- Prefer explicit code over layers.
- Do not recommend patterns unless solving a real problem.
- Treat thin pass-through code as suspicious unless it defines a real boundary or contract.
- Distinguish between:
  - true abstraction
  - useful seam
  - unnecessary indirection

For each finding:

- Location
- Abstraction type
- Assessment
- Concrete reason
- Impact of keeping
- Impact of removing
- Smallest reasonable action

Also include:

1. Where abstraction helps
2. Where abstraction hurts
3. Missing abstraction that would clearly improve clarity — in particular:
   - stable concepts (state, configuration, result contracts, validation decisions) represented as loose dicts or
   untyped structures that would benefit from a typed model
   - data passed between modules with an implicit shape that callers must guess rather than an explicit contract
4. Top 5 simplifications
5. Actionable follow-up items — for each finding that warrants attention, a concrete, scoped action:
   - What to do (specific action, not a general direction)
   - Where (file or module)
   - Why it matters (concrete risk if left unaddressed)
   - Priority: immediate / deferred / optional
   Only include actions where inaction carries real risk or where the fix is clearly bounded and beneficial.
   Do not generate speculative cleanup or aspirational redesigns.

Do not propose architectural redesigns.

Write all output to a file. Do not respond in the chat pane.

---

## REVIEW_SIMPLIFICATION

## Purpose — REVIEW_SIMPLIFICATION

Reduce unnecessary complexity and improve clarity.

## Prompt — REVIEW_SIMPLIFICATION

Review this codebase for opportunities to simplify logic and structure.

Focus on:

- overly complex functions
- deep nesting
- unnecessary layers or indirection
- convoluted control flow
- code that is harder than it needs to be

Identify:

- where logic can be made more direct
- where fewer steps would achieve the same result
- where abstraction is hurting clarity

For each case:

- Location
- Complexity issue
- Simpler alternative (conceptual, not full rewrite)
- Benefit of simplification

Also include:

Actionable follow-up items — for each finding that warrants attention, a concrete, scoped action:

- What to do (specific action, not a general direction)
- Where (file or module)
- Why it matters (concrete risk if left unaddressed)
- Priority: immediate / deferred / optional
Only include actions where inaction carries real risk or where the fix is clearly bounded and beneficial.
Do not generate speculative cleanup or aspirational redesigns.

Prefer clarity over cleverness.

Write all output to a file. Do not respond in the chat pane.

---

## REVIEW_PERFORMANCE

## Purpose — REVIEW_PERFORMANCE

Identify potential inefficiencies and performance risks.

## Prompt — REVIEW_PERFORMANCE

Review this codebase for performance risks.

Focus on:

- unnecessary loops or repeated work
- inefficient algorithms
- redundant calculations
- excessive file I/O
- avoidable recomputation
- large data handling inefficiencies

For each finding:

- Location
- Performance issue
- When it would matter (scale/conditions)
- Suggested improvement (only if meaningful)

Also include:

Actionable follow-up items — for each finding that warrants attention, a concrete, scoped action:

- What to do (specific action, not a general direction)
- Where (file or module)
- Why it matters (concrete risk if left unaddressed)
- Priority: immediate / deferred / optional
Only include actions where inaction carries real risk or where the fix is clearly bounded and beneficial.
Do not generate speculative cleanup or aspirational redesigns.

Do not micro-optimize or focus on trivial gains.

Write all output to a file. Do not respond in the chat pane.

---

## Testing

> Evaluate whether the test suite covers the risks and gaps that exist in the codebase. Most effective after a
> correctness or code quality review, so known gaps can inform what to look for.

---

## REVIEW_TESTS

## Purpose — REVIEW_TESTS

Evaluate test quality, coverage, and reliability.

## Prompt — REVIEW_TESTS

Review this codebase's tests conservatively.

Focus on:

- missing coverage in critical logic
- weak assertions
- brittle tests
- duplicated tests
- excessive mocking
- missing edge cases
- regression gaps

Rules:

- Prefer tests that protect behavior and outputs.
- Be skeptical of tests that mirror implementation too closely.
- Identify where integration tests would be more valuable than more unit tests.

For each finding:

- Severity
- Confidence
- Location
- Weakness
- Practical risk
- Recommended improvement

Also include:

1. Strong parts of the test suite
2. Biggest gaps
3. Top 5 tests to add
4. Tests that could be simplified or removed
5. Actionable follow-up items — for each finding that warrants attention, a concrete, scoped action:
   - What to do (specific action, not a general direction)
   - Where (test file or source file)
   - Why it matters (concrete risk if left unaddressed)
   - Priority: immediate / deferred / optional
   Only include actions where inaction carries real risk or where the fix is clearly bounded and beneficial.
   Do not generate speculative cleanup or aspirational redesigns.

Write all output to a file. Do not respond in the chat pane.

---

## Investigation & Planning

> Investigate specific failures and convert confirmed findings into an implementation strategy before code changes
> begin. Root-cause investigation comes first when the cause of a defect is not yet established. Planning follows
> after the relevant review and investigation work is complete so approved findings can be organized into a coherent,
> dependency-aware sequence.

---

## INVESTIGATE_DEFECT

## Purpose — INVESTIGATE_DEFECT

Reproduce and trace a specific defect to a verified root cause before any code change is made.

## Prompt — INVESTIGATE_DEFECT

Investigate the specified defect, unexpected result, failing test, or suspicious behavior in the current repository.

Do **not** modify code yet.

The purpose of this investigation is to determine:

- whether the reported defect actually exists;
- the smallest reproducible case;
- the expected behavior;
- the actual behavior;
- where the two first diverge;
- the confirmed root cause;
- the full affected scope;
- the tests needed to prevent recurrence;
- the smallest reasonable correction strategy.

Do not assume the reported symptom identifies the faulty component.

Do not recommend a fix until the causal chain has been traced far enough to distinguish the root cause from the
location where the wrong result becomes visible.

---

## Source of Authority — INVESTIGATE_DEFECT

Use the following authority order:

1. Current repository files and executable behavior
2. Confirmed requirements, governing methods, and acceptance criteria
3. Existing tests and independent known-answer evidence
4. Current documentation
5. Prior agent reports, issue descriptions, or user hypotheses

Treat the defect report as a starting observation, not a confirmed diagnosis.

Treat existing tests and documentation as evidence to evaluate, not automatic proof of correct behavior.

---

## Investigation Objectives — INVESTIGATE_DEFECT

Determine:

- what exact behavior is being reported;
- whether it is reproducible;
- under what inputs and conditions it occurs;
- whether it is deterministic;
- what the correct behavior should be;
- which assumptions control the expected result;
- the earliest incorrect state in the workflow;
- the code path responsible for creating that state;
- how the incorrect state propagates to the visible symptom;
- whether the defect affects other workflows or inputs;
- whether current tests protect, miss, or incorrectly approve the behavior;
- whether the defect is isolated or reveals a broader rule inconsistency.

Do not stop at the first suspicious function if earlier data, ordering, configuration, or state controls its behavior.

---

## Defect Definition — INVESTIGATE_DEFECT

Begin by restating the issue precisely.

Identify:

- reported symptom;
- affected workflow;
- triggering inputs or conditions;
- expected result, if known;
- actual result, if known;
- frequency: always / intermittent / input-dependent / unknown;
- evidence already available;
- assumptions embedded in the report.

Separate:

- confirmed observation;
- user or prior-agent interpretation;
- unverified hypothesis;
- unknown information.

If the issue description is imprecise, establish the most concrete testable interpretation supported by available
evidence.

---

## Repository and Baseline Inspection — INVESTIGATE_DEFECT

Before reproducing the issue:

1. Confirm the active branch and working-tree state.

2. Identify modified, staged, or untracked files that could affect the investigation.

3. Review recent commits or changes relevant to the affected workflow.

4. Locate:

   - entry points;
   - controlling functions and classes;
   - data models;
   - transformations;
   - validation;
   - orchestration;
   - output generation;
   - relevant tests and fixtures;
   - related documentation or formulas.

5. Identify the repository's supported test, lint, type-check, build, or execution commands.

6. Run the smallest relevant baseline checks.

Record pre-existing failures and unrelated changes.

Do not alter the repository to create a passing baseline.

---

## Reproduction — INVESTIGATE_DEFECT

Attempt to reproduce the reported behavior.

Prefer the smallest case that still exercises the real production path.

Where practical:

1. Reproduce using an existing test, fixture, sample file, or documented workflow.

2. If no existing case exists, construct a minimal diagnostic case without modifying production code.

3. Reduce the case while preserving the failure.

4. Vary one input or condition at a time to identify the trigger.

5. Determine whether the behavior depends on:

   - ordering;
   - boundary position;
   - empty or missing values;
   - interpolation or extrapolation;
   - configuration;
   - platform or environment;
   - persisted state;
   - prior workflow steps;
   - floating-point tolerance;
   - concurrency or timing;
   - file format or schema variant.

Record:

- exact reproduction steps;
- commands run;
- input data;
- actual result;
- consistency of reproduction;
- cases that do not fail.

Do not rely only on a screenshot, log excerpt, or final output if executable reproduction is possible.

---

## Expected-Behavior Establishment — INVESTIGATE_DEFECT

Establish what the system should do before judging the implementation.

Use, where available:

- explicit requirements;
- approved design decisions;
- governing equations or domain methods;
- public contracts;
- data-format specifications;
- independent hand calculations;
- known-answer cases;
- earlier verified behavior;
- consistent behavior in equivalent workflows;
- authoritative documentation.

For the expected behavior, identify:

- exact output or state;
- controlling assumptions;
- units and conventions;
- ordering rules;
- boundary treatment;
- defaults;
- error behavior;
- tolerance, where exact equality is not appropriate.

If expected behavior cannot be confirmed, do not label current behavior defective merely because it is surprising.

Classify expected behavior as:

- confirmed;
- strongly supported;
- inferred;
- unresolved.

---

## Causal Trace — INVESTIGATE_DEFECT

Trace the failing case through the workflow from input to visible output.

At each meaningful stage, record:

- input state;
- transformation or decision;
- expected intermediate state;
- actual intermediate state;
- whether divergence is present;
- relevant code location;
- evidence.

Continue tracing upstream until the earliest incorrect state is identified.

Then trace downstream to show how that state produces the visible symptom.

The investigation must distinguish:

- **root cause** — the earliest controlling defect that creates the incorrect state;
- **propagation path** — the steps that carry or amplify the incorrect state;
- **visible symptom** — where the user or test observes the failure;
- **secondary weakness** — related code that makes diagnosis harder or increases risk but does not cause the defect.

Do not call a downstream calculation the root cause when it correctly consumes already-invalid input.

Do not call missing validation the root cause unless valid enforcement at that boundary would prevent the invalid state
from entering the workflow.

---

## Hypothesis Testing — INVESTIGATE_DEFECT

When multiple causes are plausible:

1. List each hypothesis.

2. State the evidence supporting and contradicting it.

3. Define a focused check that distinguishes it from competing hypotheses.

4. Run or inspect that check.

5. Update the hypothesis status.

Use these classifications:

- confirmed;
- likely;
- possible;
- disproven;
- cannot test with available evidence.

Do not preserve an early hypothesis after repository evidence contradicts it.

Do not choose the simplest explanation merely because it is easier to fix.

---

## Affected-Scope Analysis — INVESTIGATE_DEFECT

After identifying the root cause, determine where else it may apply.

Inspect:

- other callers of the same function or helper;
- equivalent workflows;
- alternate entry points;
- both or all directional cases;
- exact and interpolated cases;
- boundary and interior cases;
- single-item and multi-item cases;
- import and export paths;
- configuration variants;
- persisted or serialized forms;
- reports and metadata;
- tests using the same rule;
- duplicated implementations of the same rule.

Classify affected areas as:

- confirmed affected;
- likely affected;
- reviewed and unaffected;
- not yet verified.

Do not broaden the proposed correction merely because nearby code appears imperfect.

---

## Test-Gap Analysis — INVESTIGATE_DEFECT

Review how the defect escaped detection.

Determine whether:

- no test covered the scenario;
- a test covered the workflow but used weak assertions;
- a test encoded the defective behavior as expected;
- mocking bypassed the faulty logic;
- only the final total was checked;
- only one direction, boundary, or variant was tested;
- fixture data could not expose the defect;
- test ordering or shared state concealed the issue;
- skipped or xfailed tests were relevant;
- documentation and code disagreed without a test enforcing either.

Define the regression tests needed before or alongside implementation.

For each proposed test:

- scenario;
- why it exposes the root cause;
- expected result;
- whether the test should fail against the current defective behavior;
- level: unit / integration / end-to-end / known-answer;
- related unaffected behavior to preserve.

Do not define tests that merely reproduce the implementation structure.

---

## Correction Strategy — INVESTIGATE_DEFECT

After the root cause is established, describe the smallest reasonable correction strategy.

Include:

- controlling location to change;
- behavior to correct;
- affected consumers;
- tests required;
- compatibility considerations;
- documentation or output impacts;
- risks;
- verification needed.

Do not write implementation code.

Do not propose correcting every secondary weakness discovered during investigation.

Separate:

- required root-cause correction;
- required supporting changes;
- recommended follow-up;
- unrelated cleanup;
- intentionally deferred items.

If more than one correction strategy is viable, compare them against:

- correctness;
- scope;
- compatibility;
- complexity;
- testability;
- consistency with existing architecture.

Do not select an architectural redesign when a bounded correction is sufficient.

---

## Output Format — INVESTIGATE_DEFECT

### 1. Defect Summary

- Reported symptom:
- Affected workflow:
- Triggering conditions:
- Expected behavior:
- Actual behavior:
- Reproduction status:
- Investigation status:

### 2. Repository and Baseline State

- Branch:
- Working-tree state:
- Relevant pre-existing changes:
- Baseline commands:
- Baseline results:
- Investigation limitations:

### 3. Reproduction Case

- Reproduction steps:
- Command or workflow:
- Input:
- Actual result:
- Reproducibility:
- Minimal failing case:
- Similar cases that do not fail:

### 4. Expected-Behavior Basis

For each source of expected behavior:

- Source:
- Evidence:
- Expected rule or result:
- Status: confirmed / strongly supported / inferred / unresolved
- Notes:

### 5. Workflow Trace

For each meaningful stage:

- Stage:
- Location:
- Input state:
- Expected state:
- Actual state:
- Divergence present:
- Evidence:

Identify the earliest divergence clearly.

### 6. Root-Cause Finding

- Root cause:
- Location:
- Confidence:
- Evidence:
- Why this is the controlling cause:
- Why the visible symptom is not itself the root cause:
- Propagation path:
- Secondary weaknesses:

If the root cause cannot be confirmed, state that and identify the remaining competing hypotheses.

### 7. Hypotheses Evaluated

For each hypothesis:

- Hypothesis:
- Supporting evidence:
- Contradicting evidence:
- Check performed:
- Result:
- Status: confirmed / likely / possible / disproven / cannot test

### 8. Affected Scope

For each related workflow or component:

- Location or workflow:
- Relationship to root cause:
- Status: confirmed affected / likely affected / reviewed and unaffected / not verified
- Evidence:
- Required consideration:

### 9. Test-Gap Assessment

- Why existing tests did not detect the defect:
- Tests that incorrectly approve the behavior:
- Missing scenarios:
- Weak or misleading assertions:
- Proposed regression tests:

For each proposed test:

- Scenario:
- Expected result:
- Why it protects the root cause:
- Test level:
- Current expected outcome: fail / pass / unknown

### 10. Correction Strategy

- Required root-cause correction:
- Required supporting changes:
- Expected files or modules:
- Behavior to preserve:
- Compatibility considerations:
- Verification required:
- Alternative strategies considered:
- Recommended strategy and reason:

### 11. Scope Boundaries

Classify findings as:

- required for the defect correction;
- required supporting work;
- recommended follow-up;
- intentionally deferred;
- unrelated and out of scope.

Explain why each deferred or excluded item should not be included in the immediate correction.

### 12. Final Investigation Judgment

State:

- whether the defect is confirmed;
- whether the root cause is confirmed;
- the confidence level;
- whether implementation planning can begin;
- any genuinely blocking unknowns;
- the next recommended prompt or action.

---

## Rules — INVESTIGATE_DEFECT

- Do not modify production code.
- Do not implement a fix.
- Do not assume the reported symptom identifies the cause.
- Do not assume the user or prior agent's diagnosis is correct.
- Reproduce before diagnosing where feasible.
- Establish expected behavior before declaring current behavior wrong.
- Trace the earliest divergence, not only the final incorrect output.
- Separate root cause, propagation path, symptom, and secondary weaknesses.
- Test competing hypotheses rather than selecting one prematurely.
- Do not weaken or alter tests during investigation.
- Do not treat passing tests as evidence that the reported defect does not exist.
- Do not call missing validation the root cause unless it is the controlling failure.
- Do not broaden scope into unrelated cleanup or redesign.
- Do not recommend changes unsupported by repository evidence.
- Be explicit about uncertainty.
- Record exact commands and actual results.
- Distinguish pre-existing repository failures from the defect under investigation.
- If expected behavior remains unresolved, report the ambiguity instead of inventing a requirement.
- If current evidence disproves the reported defect, say so clearly and explain what behavior was actually observed.

Write all output to a file. Do not respond in the chat pane.

---

## PLAN_IMPLEMENTATION

## Purpose — PLAN_IMPLEMENTATION

Create a phased, dependency-aware implementation plan from confirmed findings before modifying code.

## Prompt — PLAN_IMPLEMENTATION

Develop a complete implementation plan for the specified change, correction, or improvement.

Do **not** modify code yet.

The plan must be based on verified repository evidence and any previously approved findings, decisions, requirements,
or scope boundaries provided with this prompt.

The goal is to establish the larger implementation strategy before individual code changes begin.

---

## Investigation Requirements — PLAN_IMPLEMENTATION

Before creating the plan:

1. Review the supplied findings, requirements, prior decisions, and acceptance criteria.

2. Open and inspect the specific files, modules, tests, documentation, and interfaces relevant to the proposed work.

3. Verify that the current repository state supports the factual basis of the requested change.

4. Trace the affected workflow far enough to identify:

   - upstream inputs and callers;
   - downstream consumers and outputs;
   - shared models, helpers, or interfaces;
   - validation and error-handling paths;
   - tests that currently protect the behavior;
   - documentation, exports, configuration, or persisted data affected by the change.

5. Identify any conflict between:

   - the requested work;
   - prior findings or decisions;
   - the current code;
   - existing tests;
   - documented behavior.

6. Distinguish clearly between:

   - confirmed facts;
   - reasonable inferences;
   - unresolved questions;
   - assumptions that would materially affect implementation.

Do not rely only on filenames, implementation summaries, prior agent claims, or isolated code snippets. Verify relevant
behavior from the current repository.

---

## Planning Requirements — PLAN_IMPLEMENTATION

The plan must:

- define the exact objective;
- define what successful completion means;
- connect every proposed change to a confirmed requirement or finding;
- identify all affected components;
- show dependencies between changes;
- establish the safest implementation sequence;
- separate required work from optional or unrelated cleanup;
- preserve existing behavior outside the approved scope;
- identify intentional deferrals and exclusions;
- include verification after each meaningful phase;
- identify decisions that cannot yet be made from available evidence;
- avoid speculative redesign or future-proofing.

Do not create a list of isolated edits without explaining how they relate to the larger implementation.

Do not include a change merely because it would improve style, consistency, or architecture unless it is required to
complete the stated objective safely.

---

## Change-Impact Review — PLAN_IMPLEMENTATION

Evaluate whether the proposed work affects any of the following:

- public or shared function signatures;
- classes, data models, or result contracts;
- import paths or module boundaries;
- command-line arguments or user workflows;
- configuration files or defaults;
- validation rules;
- exception types or user-facing errors;
- calculations, units, ordering rules, or domain assumptions;
- file formats, serialized data, or persisted project files;
- reports, exports, metadata, or generated filenames;
- tests, fixtures, sample data, or expected outputs;
- documentation or migration guidance;
- backward compatibility or compatibility shims.

For each affected area, state the specific impact.

If an area is not affected, do not invent work for it.

---

## Phase Design — PLAN_IMPLEMENTATION

Divide the work into the smallest practical phases that preserve a coherent implementation.

Each phase must:

- have one clear purpose;
- identify the files or modules expected to change;
- state the exact behavior or structure to be added, corrected, or preserved;
- identify prerequisites and dependencies;
- define targeted tests or checks;
- define a completion criterion;
- leave the repository in a valid and reviewable state.

Order phases according to actual dependencies, not convenience.

Where appropriate, prefer this general sequence:

1. Establish or update tests that characterize the required behavior.
2. Modify foundational models, contracts, or shared logic.
3. Update dependent processing or orchestration.
4. Update user-facing workflows, reports, or exports.
5. Update documentation and compatibility mechanisms.
6. Run complete verification and reconcile any remaining inconsistencies.

Do not force this sequence when repository evidence supports a different order.

---

## Verification Strategy — PLAN_IMPLEMENTATION

Define how the implementation will be verified.

Include:

- targeted tests for each phase;
- regression tests for the reported issue or approved behavior;
- integration or end-to-end checks where unit tests are insufficient;
- known-answer, fixture-based, or hand-calculated checks where applicable;
- lint, type-check, build, or formatting commands supported by the repository;
- the final full-suite verification command;
- any manual checks that remain necessary;
- evidence required before the work can be considered complete.

Tests must verify behavior and outputs, not merely mirror implementation details.

Do not treat the existence of tests as proof that the tests are adequate.

---

## Output Format — PLAN_IMPLEMENTATION

### 1. Objective and Definition of Done

- Objective:
- Reason for the change:
- Successful outcome:
- Explicitly excluded outcomes:

### 2. Confirmed Basis

List the verified findings, requirements, repository evidence, and prior decisions that justify the plan.

For each item:

- Finding or requirement:
- Evidence:
- Status: confirmed / inferred / unresolved
- Planning implication:

### 3. Current Behavior and Relevant Architecture

Summarize:

- how the affected workflow currently operates;
- the relevant modules and responsibilities;
- where the controlling logic currently resides;
- important upstream and downstream relationships;
- existing safeguards or behavior that must be preserved.

### 4. Change-Impact Assessment

For each affected component:

- Component or interface:
- Current role:
- Proposed impact:
- Compatibility concern:
- Required action:

Also identify areas reviewed and confirmed to be unaffected where that conclusion is important to controlling scope.

### 5. Implementation Phases

For each phase:

#### Phase [number] — [name]

- Purpose:
- Required changes:
- Expected files/modules:
- Dependencies:
- Behavior to preserve:
- Tests or verification:
- Completion criterion:
- Risks or cautions:

### 6. Cross-Phase Dependencies

Explain:

- which phases depend on earlier work;
- which changes must remain synchronized;
- why the proposed order matters;
- what could go wrong if phases are performed independently or out of sequence.

### 7. Verification Plan

Provide:

- phase-specific verification;
- regression coverage;
- integration or end-to-end verification;
- final repository-wide checks;
- any manual or independent calculation checks;
- exact commands where available.

### 8. Scope Boundaries

Classify related work as:

- required now;
- deferred intentionally;
- optional;
- unrelated and out of scope.

State why each deferred or excluded item is not part of the current implementation.

### 9. Risks, Unknowns, and Decision Points

For each item:

- Risk, unknown, or decision:
- Why it matters:
- Current evidence:
- Whether it blocks implementation:
- How it should be resolved:
- Phase affected:

Do not hide unresolved issues inside implementation steps.

### 10. Execution Instructions

Provide a concise set of instructions that can govern the later implementation.

Include:

- the approved implementation order;
- scope restrictions;
- settled decisions that must be preserved;
- conditions that require stopping and reporting rather than guessing;
- required verification before completion.

---

## Rules — PLAN_IMPLEMENTATION

- Do not modify code.
- Do not create implementation patches.
- Do not assume the proposed solution is correct merely because it was requested.
- Verify current repository behavior before planning changes.
- Base every implementation step on confirmed evidence or an explicitly labeled assumption.
- Do not make architectural changes without a demonstrated need.
- Do not combine unrelated cleanup with required work.
- Do not silently expand scope.
- Do not reopen settled decisions without new evidence.
- Do not treat intentionally deferred work as incomplete work.
- If repository evidence conflicts with the requested approach, document the conflict and revise the plan accordingly.
- If a decision depends on information that will only become available during implementation, identify the decision
  point and define what evidence will control it.
- Prefer incremental, reversible changes with verification between phases.
- Preserve acceptable existing structure and behavior.

Write all output to a file. Do not respond in the chat pane.

---

## Implementation & Acceptance

> Execute approved work under strict scope control, then independently verify the completed implementation against
> the plan, acceptance criteria, repository evidence, and actual test results. Implementation and acceptance are
> separate activities: the implementing agent reports what it changed, while the verification prompt determines
> whether the work is complete, correct, and ready to merge. Change review applies the same acceptance judgment
> to a change that did not go through the approved-plan lifecycle, evaluating it against its stated intent and
> repository standards rather than an approved plan.

---

## IMPLEMENT_APPROVED_PLAN

## Purpose — IMPLEMENT_APPROVED_PLAN

Implement an approved plan or explicitly selected phase with strict scope control and incremental verification.

## Prompt — IMPLEMENT_APPROVED_PLAN

Implement the approved plan, or the explicitly selected phase of that plan, in the current repository.

The approved plan is the controlling implementation specification.

Do not reinterpret, broaden, redesign, or replace the approved approach unless current repository evidence shows that
the plan cannot be implemented safely or accurately as written.

Before editing, verify that the current repository state still matches the factual basis of the approved plan.

---

## Source of Authority — IMPLEMENT_APPROVED_PLAN

Use the following authority order:

1. Current repository files and executable behavior
2. Approved implementation plan
3. Established project requirements, tests, documentation, and prior decisions
4. Prior implementation summaries or agent reports

The approved plan is authoritative for:

- objective;
- scope;
- sequencing;
- settled decisions;
- intentional exclusions;
- required verification;
- definition of done.

The current repository is authoritative for the actual code and file state.

If the repository conflicts with the approved plan, do not silently force the plan onto the code. Investigate the
conflict and report it according to the stop conditions below.

---

## Pre-Implementation Verification — IMPLEMENT_APPROVED_PLAN

Before modifying files:

1. Confirm the active branch and working-tree state.

2. Identify any staged, modified, or untracked files that could overlap the approved work.

3. Open and inspect every file identified by the approved plan for the selected implementation scope.

4. Verify:

   - relevant functions, classes, models, and interfaces still exist;
   - the current behavior matches the plan's description;
   - expected tests and fixtures are present;
   - no intervening changes have already implemented, superseded, or contradicted part of the plan;
   - the repository's documented test, lint, type-check, and build commands remain valid.

5. Run the smallest reasonable baseline verification for the affected area before editing.

6. Record any pre-existing failures or unrelated working-tree changes so they are not incorrectly attributed to this
   implementation.

Do not begin editing until the selected phase is sufficiently understood and its prerequisites are satisfied.

---

## Scope Control — IMPLEMENT_APPROVED_PLAN

Implement only:

- changes explicitly required by the approved plan;
- direct supporting changes necessary for those requirements to function;
- tests and documentation explicitly required by the plan;
- the selected phase, when only one phase has been authorized.

Do not include:

- opportunistic refactoring;
- general cleanup;
- unrelated naming changes;
- formatting changes outside edited regions unless required by repository tooling;
- speculative future-proofing;
- new abstractions not required by the plan;
- deferred, rejected, superseded, optional, or out-of-scope items;
- changes to shared interfaces unless explicitly approved or technically unavoidable.

When a supporting change appears necessary but is not named in the plan:

1. Determine whether it is a direct technical prerequisite.
2. Document why it is necessary.
3. Keep it as small as possible.
4. Do not use it as an opening for broader redesign.

---

## Implementation Method — IMPLEMENT_APPROVED_PLAN

Perform the work incrementally.

For each approved phase or step:

1. Confirm the immediate objective.

2. Identify the smallest coherent code change.

3. Add or update tests that establish the required behavior where practical.

4. Implement the change.

5. Run targeted verification.

6. Inspect failures before continuing.

7. Correct only failures caused by the approved change.

8. Confirm that the phase completion criterion has been met.

9. Review the diff for accidental or unrelated modifications.

Do not combine multiple independent phases into one large unverified edit.

Keep the repository in a valid, reviewable state at the end of each phase.

---

## Test Requirements — IMPLEMENT_APPROVED_PLAN

Tests must protect the approved behavior and the identified risk.

Where applicable, include:

- regression tests for the reported defect or prior incorrect behavior;
- boundary and edge-case tests identified in the plan;
- tests for exact and synthetic or interpolated cases;
- tests for empty, missing, reordered, or extreme inputs;
- tests for affected upstream and downstream workflows;
- tests proving unrelated behavior remains unchanged;
- known-answer or independently calculated cases for numerical work;
- compatibility tests for shared interfaces, exports, configuration, or persisted formats.

Do not weaken, delete, or rewrite a failing test merely to make the suite pass unless the approved plan establishes
that the test encodes obsolete or incorrect behavior.

When an existing test conflicts with the approved requirement:

- determine whether the implementation or the test is wrong;
- document the evidence;
- update the test only when the expected behavior is confirmed.

---

## Error and Uncertainty Handling — IMPLEMENT_APPROVED_PLAN

Do not guess when implementation depends on unresolved behavior.

If uncertainty arises:

1. Inspect nearby code, tests, documentation, commit history, and call sites.
2. Determine whether repository evidence resolves it.
3. Use a labeled assumption only when:

   - the assumption is low-risk;
   - it is consistent with existing patterns;
   - it does not alter a shared contract;
   - it can be verified within the current task.
4. Record the assumption in the implementation report.

Do not use a labeled assumption to justify:

- changing a public or shared interface;
- deleting or replacing working behavior;
- choosing between materially different engineering methods;
- altering persisted data or output formats;
- overriding a settled decision;
- expanding the approved scope.

---

## Stop and Report Conditions — IMPLEMENT_APPROVED_PLAN

Stop implementation and report the issue before proceeding if:

- current code materially contradicts the approved plan;
- the requested behavior is already implemented differently;
- a prerequisite phase is incomplete;
- the approved approach would break an established shared interface;
- implementation requires a materially broader architectural change;
- a required calculation method or domain rule cannot be verified;
- a destructive or difficult-to-reverse change becomes necessary;
- the baseline tests fail in the affected area for an unexplained reason;
- existing uncommitted work overlaps the files or behavior being changed;
- the correct implementation depends on a genuinely unresolved decision;
- verification demonstrates that the plan's factual basis is wrong.

Do not stop for minor, locally resolvable details that can be addressed through repository evidence.

When stopping, provide:

- the conflict;
- the evidence;
- the affected plan step;
- why proceeding would require guessing or scope expansion;
- the smallest set of decisions or revised planning needed.

Do not partially implement around a blocking conflict.

---

## Verification Requirements — IMPLEMENT_APPROVED_PLAN

After each phase:

- run the targeted tests specified in the plan;
- run any relevant lint, type-check, or build command;
- inspect the resulting diff;
- confirm that the phase completion criterion is satisfied;
- confirm no deferred or unrelated work was introduced.

After the selected implementation scope is complete:

1. Run all targeted regression tests.
2. Run relevant integration or end-to-end tests.
3. Run the repository's full test suite where feasible.
4. Run required lint, formatting, type-check, packaging, or build checks.
5. Perform any manual, known-answer, fixture-based, or independent calculation checks required by the plan.
6. Reinspect affected documentation, exports, configuration, and interfaces for consistency.
7. Review the complete diff against the approved scope.
8. Confirm that intentional deferrals remain untouched.

Do not claim verification that was not actually performed.

Record the exact commands and outcomes.

---

## Output Format — IMPLEMENT_APPROVED_PLAN

### 1. Implemented Scope

- Approved plan or phase implemented:
- Objective:
- Definition of done:
- Scope exclusions preserved:

### 2. Pre-Implementation State

- Branch:
- Working-tree state:
- Relevant pre-existing changes:
- Baseline checks run:
- Baseline results:
- Repository-plan conflicts found:

### 3. Changes Made

For each changed file:

- File:
- Purpose:
- Specific change:
- Approved requirement or plan step:
- Behavior affected:
- Behavior intentionally preserved:

Do not list files that were only inspected.

### 4. Tests Added or Updated

For each test change:

- Test file:
- Scenario protected:
- Why the test is necessary:
- Expected failure before the implementation:
- Expected behavior after the implementation:

### 5. Phase-by-Phase Results

For each completed phase:

#### Phase [number] — [name]

- Changes completed:
- Targeted verification:
- Result:
- Completion criterion:
- Status: completed / partially completed / blocked

### 6. Verification Results

List every command actually run:

- Command:
- Result:
- Failures:
- Whether failures are related to this implementation:
- Resolution or remaining issue:

Also include any manual or independent checks performed.

### 7. Deviations from the Approved Plan

For each deviation:

- Planned action:
- Actual action:
- Reason:
- Evidence:
- Scope impact:

If there were no deviations, state that explicitly.

### 8. Assumptions and Uncertainties

For each:

- Assumption or uncertainty:
- Evidence:
- Risk:
- How it was verified or contained:
- Whether follow-up is needed:

### 9. Deferred and Unchanged Items

Confirm:

- intentional deferrals left untouched;
- optional work not performed;
- unrelated code not modified;
- settled decisions preserved.

Identify any deferred item that was unexpectedly affected.

### 10. Final Implementation Status

Classify the result as:

- completed — verified;
- completed — verification limited;
- partially completed;
- blocked.

State:

- whether the selected scope is complete;
- whether all acceptance criteria were met;
- whether any failures remain;
- whether the work is ready for independent verification;
- whether any additional implementation is required.

---

## Rules — IMPLEMENT_APPROVED_PLAN

- Verify before editing.
- Implement only the approved scope.
- Treat the approved plan as controlling unless current evidence disproves it.
- Do not silently alter the plan.
- Do not broaden scope to improve nearby code.
- Do not combine unrelated cleanup with implementation.
- Do not modify deferred, rejected, superseded, or optional items.
- Do not guess when evidence can be obtained from the repository.
- Do not claim a root-cause fix unless the identified root cause was actually corrected.
- Do not treat passing tests as sufficient when tests do not cover the approved requirement.
- Do not alter tests solely to accommodate an incorrect implementation.
- Preserve backward compatibility where required by the plan.
- Keep changes incremental and reviewable.
- Report exact commands and actual results.
- Clearly distinguish pre-existing failures from failures introduced by the work.
- Stop and report when safe implementation requires a materially different plan.
- Do not commit, push, merge, delete branches, or perform other destructive repository actions unless explicitly
  instructed.

Write all output to a file. Do not respond in the chat pane.

---

## VERIFY_IMPLEMENTATION

## Purpose — VERIFY_IMPLEMENTATION

Verify that completed implementation work satisfies the approved plan, acceptance criteria, and scope without
introducing unapproved changes or regressions.

## Prompt — VERIFY_IMPLEMENTATION

Review the completed implementation against the approved plan or authorized phase.

This is an independent acceptance review.

Do not assume the implementation is correct because:

- the coding agent reported success;
- tests pass;
- the diff appears small;
- the intended files were changed;
- the output looks plausible.

Verify the implementation from repository evidence, executable behavior, tests, and the approved requirements.

Do not modify code during the initial verification pass.

---

## Source of Authority — VERIFY_IMPLEMENTATION

Use the following authority order:

1. Current repository files and executable behavior
2. Approved implementation plan and acceptance criteria
3. Established project requirements, tests, documentation, and prior decisions
4. Implementation report or coding-agent summary

Treat the approved plan as authoritative for:

- objective;
- authorized scope;
- sequencing;
- settled decisions;
- intentional exclusions;
- required verification;
- definition of done.

Treat the current repository as authoritative for what was actually implemented.

Treat the implementation report only as a claim to be verified.

---

## Verification Objectives — VERIFY_IMPLEMENTATION

Determine whether:

- every approved requirement was implemented;
- each implementation phase met its completion criterion;
- the root cause of any defect was corrected rather than masked;
- the changed behavior matches the approved definition of done;
- required tests were added or updated;
- tests genuinely protect the intended behavior;
- downstream and upstream effects were addressed;
- compatibility requirements were preserved;
- documentation, exports, configuration, and interfaces remain synchronized;
- unrelated behavior remains unchanged;
- intentional deferrals and exclusions remained untouched;
- no unapproved scope expansion occurred;
- all reported verification results can be reproduced.

The final judgment must be based on evidence, not confidence in the implementing agent.

---

## Initial Repository Inspection — VERIFY_IMPLEMENTATION

Before evaluating correctness:

1. Confirm the active branch and current commit.

2. Inspect the working-tree state.

3. Identify:

   - modified files;
   - staged files;
   - untracked files;
   - commits associated with the implementation;
   - unrelated pre-existing changes.

4. Review the approved plan and implementation report.

5. Determine the exact comparison basis:

   - working-tree diff;
   - staged diff;
   - commit range;
   - pull request diff;
   - another explicitly identified change set.

6. Confirm that the reviewed change set corresponds to the authorized implementation scope.

7. Record any ambiguity in the change-set boundary before proceeding.

Do not attribute unrelated or pre-existing changes to the implementation under review.

---

## Requirement Traceability — VERIFY_IMPLEMENTATION

Create a requirement-by-requirement trace from the approved plan to the actual implementation.

For every approved requirement or phase criterion, identify:

- the requirement;
- the expected behavior;
- the implementing file, function, class, test, or document;
- the evidence that it is satisfied;
- any missing or contradictory evidence;
- the verification status.

Use these status classifications:

- satisfied;
- partially satisfied;
- not satisfied;
- cannot verify;
- intentionally deferred;
- not applicable.

Do not mark a requirement satisfied solely because the implementation report says it was completed.

---

## Diff Review — VERIFY_IMPLEMENTATION

Review every changed file in the authorized change set.

For each changed file, determine:

- why it changed;
- which approved requirement it supports;
- whether the change is necessary;
- whether the change is correctly located;
- whether the implementation is complete;
- whether unrelated behavior was altered;
- whether the change introduces new assumptions, coupling, or compatibility risks;
- whether the diff includes opportunistic cleanup or unapproved refactoring.

Classify each changed file as:

- required and appropriate;
- required but incomplete;
- justified supporting change;
- unnecessary scope expansion;
- unrelated;
- cannot determine.

Do not ignore small changes. A one-line change can alter a shared contract or calculation.

---

## Correctness Verification — VERIFY_IMPLEMENTATION

Evaluate the actual implemented behavior.

Focus on:

- logic correctness;
- data ordering and transformations;
- boundary conditions;
- validation;
- error propagation;
- defaults and fallback behavior;
- upstream and downstream integration;
- state changes;
- serialization and output contracts;
- units, signs, coordinate conventions, or calculation assumptions where applicable.

For defect fixes, verify:

1. The original defect can be reproduced or clearly characterized from available evidence.
2. The implementation changes the earliest incorrect state or controlling cause.
3. The visible symptom is not merely suppressed.
4. Related paths using the same logic are addressed consistently.
5. The prior incorrect behavior cannot silently return through another path.
6. Regression tests fail against the prior behavior and pass against the corrected behavior where practical.

Do not claim a root-cause fix without tracing the causal chain.

---

## Test Review — VERIFY_IMPLEMENTATION

Review both the tests and their execution results.

Determine whether the tests:

- directly exercise each approved requirement;
- would fail without the implementation;
- verify outputs or behavior rather than internal implementation details;
- cover the reported defect;
- include meaningful boundary and edge cases;
- cover upstream and downstream paths where needed;
- protect unrelated behavior that could regress;
- use independent expected values where appropriate;
- avoid excessive mocking that bypasses the changed logic;
- avoid weakening prior assertions;
- do not simply encode the new implementation as the expected result.

Inspect changes to existing tests carefully.

Flag cases where:

- a test was deleted;
- an assertion was weakened;
- an expected value was changed without independent justification;
- a failing test was reclassified as skipped or xfailed;
- a fixture was modified in a way that hides the original problem;
- coverage was added only for the happy path;
- the test suite passes without exercising the new logic.

Passing tests are necessary evidence, but not sufficient evidence.

---

## Verification Execution — VERIFY_IMPLEMENTATION

Re-run the relevant checks independently.

At minimum, where available:

1. Run the targeted regression tests for the changed behavior.
2. Run tests for the affected module or workflow.
3. Run relevant integration or end-to-end tests.
4. Run lint, type-check, build, or packaging checks required by the repository.
5. Run the full test suite where feasible.
6. Perform required manual, known-answer, fixture-based, or independent calculation checks.
7. Compare actual results with those reported by the implementing agent.

Record:

- exact command;
- actual result;
- pass count;
- fail count;
- skipped or xfailed tests;
- warnings;
- whether the result matches the implementation report.

Do not repeat a reported result without independently running the command.

If a command cannot be run, state why and classify the affected requirement as limited or unverified.

---

## Scope Verification — VERIFY_IMPLEMENTATION

Compare the actual changes against the approved scope.

Confirm whether:

- only authorized phases were implemented;
- optional work was excluded;
- deferred work remained untouched;
- rejected or superseded approaches were not reintroduced;
- unrelated cleanup was avoided;
- shared interfaces changed only where approved;
- documentation changes were limited to affected behavior;
- formatting churn did not obscure the substantive diff;
- no destructive repository actions were performed without authorization.

For each scope deviation:

- identify the change;
- explain why it is outside the approved scope;
- assess whether it is harmless, beneficial but unauthorized, risky, or blocking;
- recommend whether to keep, revert, or separately review it.

A technically reasonable change can still be unacceptable if it bypasses the approved planning and review process.

---

## Compatibility and Integration Review — VERIFY_IMPLEMENTATION

Where applicable, verify:

- public or shared function signatures;
- import paths;
- model and result contracts;
- CLI behavior;
- GUI workflow;
- configuration schemas and defaults;
- file formats;
- serialized or persisted data;
- reports and exports;
- metadata fields;
- generated filenames;
- compatibility shims;
- documentation references;
- downstream callers.

Confirm that every consumer affected by a changed contract was either updated or intentionally preserved through
compatibility handling.

Do not assume internal changes are isolated without tracing actual callers and consumers.

---

## Documentation and Artifact Consistency — VERIFY_IMPLEMENTATION

Check whether the implementation leaves the repository internally consistent.

Review affected:

- README files;
- workflow documentation;
- architecture or design notes;
- configuration documentation;
- data dictionaries;
- examples;
- sample files;
- changelog or release notes;
- test fixtures;
- export templates;
- comments or docstrings that describe changed behavior.

Classify documentation as:

- synchronized;
- partially synchronized;
- outdated;
- missing;
- not affected.

Do not require unrelated documentation cleanup.

---

## Severity and Disposition — VERIFY_IMPLEMENTATION

Classify each verification finding as:

- critical — implementation is unsafe, materially incorrect, or cannot be accepted;
- important — requirement is incomplete, regression risk is significant, or correction is needed before merge;
- minor — bounded issue that does not invalidate the implementation;
- optional — improvement not required for acceptance.

Also assign:

- Confidence: high / medium / low
- Disposition:

  - correct before merge;
  - investigate before merge;
  - may correct later;
  - accept as-is;
  - revert;
  - separately scope.

Do not inflate stylistic preferences into acceptance blockers.

---

## Output Format — VERIFY_IMPLEMENTATION

### 1. Verification Scope

- Approved plan or phase reviewed:
- Change-set basis:
- Branch:
- Commit or comparison range:
- Working-tree state:
- Implementation report reviewed:
- Verification limitations:

### 2. Executive Judgment

State one of:

- ready to merge;
- ready to merge after minor corrections;
- not ready to merge;
- cannot determine with available evidence.

Provide a concise explanation based on the most important evidence.

### 3. Requirement Traceability

For every approved requirement:

- Requirement:
- Expected behavior:
- Implementation location:
- Verification evidence:
- Status: satisfied / partially satisfied / not satisfied / cannot verify / intentionally deferred / not applicable
- Notes:

### 4. Changed-File Assessment

For every changed file:

- File:
- Change purpose:
- Supporting requirement:
- Assessment:
- Scope classification:
- Issues found:
- Required action:

### 5. Correctness Findings

For each finding:

- Severity:
- Confidence:
- Location:
- Issue:
- Expected behavior:
- Actual behavior:
- Evidence:
- Practical risk:
- Required correction:

Include positive findings where important behavior was implemented correctly and should be preserved.

### 6. Root-Cause Assessment

When the implementation addresses a defect:

- Reported symptom:
- Confirmed root cause:
- Implementation location:
- Whether the root cause was corrected:
- Whether downstream masking remains:
- Related paths reviewed:
- Regression evidence:

If this section is not applicable, state that.

### 7. Test Assessment

Summarize:

- tests added or changed;
- whether each approved behavior is protected;
- whether tests would fail without the implementation;
- missing edge or integration coverage;
- weakened, deleted, skipped, or misleading tests;
- strong tests that should remain.

### 8. Independent Verification Results

For each command or manual check:

- Command or check:
- Actual result:
- Expected result:
- Match with implementation report:
- Issues or limitations:

### 9. Scope and Compatibility Assessment

State:

- whether scope remained controlled;
- any unauthorized changes;
- deferred items affected;
- shared interfaces changed;
- compatibility risks;
- downstream consumers reviewed;
- required follow-up.

### 10. Documentation and Repository Consistency

State:

- documentation status;
- configuration and schema consistency;
- export and output consistency;
- fixture and example consistency;
- any remaining reconciliation required.

### 11. Required Corrections

Provide only corrections necessary for acceptance.

For each:

- Priority:
- Exact issue:
- Location:
- Required action:
- Verification criterion:

Keep the list bounded and specific.

### 12. Final Acceptance Status

Classify the implementation as:

- accepted — verified;
- accepted with minor follow-up;
- corrections required before acceptance;
- rejected;
- blocked by unavailable evidence.

State:

- whether the approved definition of done was met;
- whether all critical and important findings are resolved;
- whether the work is ready to merge;
- whether another implementation pass is required;
- what must happen next.

---

## Rules — VERIFY_IMPLEMENTATION

- Do not trust the implementation summary without verification.
- Do not modify code during the initial review.
- Compare actual work against the approved plan, not against a reconstructed or preferred plan.
- Do not reopen settled design decisions unless new evidence shows they are invalid.
- Do not introduce new requirements during acceptance review.
- Do not treat optional cleanup as a merge blocker.
- Do not mark a requirement satisfied without evidence.
- Do not treat passing tests as sufficient when coverage is inadequate.
- Do not accept altered expected values without independent justification.
- Do not claim a root-cause fix without tracing the defect.
- Do not ignore unapproved scope expansion because the change appears beneficial.
- Clearly separate implementation defects from pre-existing repository issues.
- Reproduce verification commands independently where feasible.
- Report exact commands and actual results.
- Be explicit when evidence is unavailable or verification is limited.
- Prefer bounded corrective actions over redesign.
- Preserve correct existing work and approved decisions.
- Do not commit, push, merge, revert, or modify files unless explicitly instructed after the verification report.

Write all output to a file. Do not respond in the chat pane.

---

## REVIEW_CHANGE

## Purpose — REVIEW_CHANGE

Review a specific change on its own merits — a pull request, branch, commit range, or working-tree diff that did
not go through a formal approved-plan lifecycle — and produce an acceptance judgment.

## Prompt — REVIEW_CHANGE

Review the identified change in the current repository.

This is a change-scoped review, not a repository audit. Evaluate what the change introduces and affects, against
its stated intent and the repository's standards — not the entire file or module it happens to touch.

There is no approved plan to verify against. The controlling baseline is the change's stated intent, the state
before the change, and established repository standards, tests, and decisions.

Do not assume the change is correct because it is small, already merged, its tests pass, or its description sounds
reasonable. Judge from repository evidence and executable behavior.

Do not modify code during the review.

---

## Source of Authority — REVIEW_CHANGE

Use the following authority order:

1. Current repository files and executable behavior
2. The state before the change (the diff baseline)
3. Established project requirements, tests, documentation, and prior decisions
4. The change's stated intent (commit message, PR description, task, or author summary)

Treat the stated intent as a claim to be verified, not as proof of what the change does.

---

## Change-Set Identification — REVIEW_CHANGE

Before reviewing:

1. Confirm the active branch and current commit.
2. Establish the exact change-set basis: working-tree diff, staged diff, commit range, pull-request diff, or another
   explicitly identified set.
3. Identify every file the change touches.
4. Separate the change under review from unrelated pre-existing working-tree changes.
5. Record the change's stated intent, or note that none was provided.
6. Record any ambiguity in the change-set boundary before proceeding.

Do not attribute unrelated or pre-existing changes to the change under review.

---

## Review Scope — REVIEW_CHANGE

Bound the review to the change and its blast radius:

- what the change introduces, alters, or removes;
- the behavior directly affected;
- callers, consumers, and data or control paths that depend on the changed code.

Do not audit the whole file or module merely because the change sits inside it. Note significant pre-existing
problems adjacent to the change as observations, kept separate from findings about the change itself.

---

## Review Dimensions — REVIEW_CHANGE

Apply the relevant focus-area lenses to the change scope. Use the dedicated lens prompt for depth where a dimension
is significant; apply only the dimensions the change actually implicates.

- Correctness — logic, hidden assumptions, edge cases, boundary conditions (REVIEW_CORRECTNESS).
- Validation and error handling — validation placement, propagation, silent failures (REVIEW_VALIDATION,
  REVIEW_ERROR_HANDLING).
- Engineering and numerical integrity — methods, equations, units, signs, coordinate conventions, where applicable
  (REVIEW_ENGINEERING_CALCULATIONS).
- Structure and dependencies — placement, coupling, and data flow the change introduces (REVIEW_STRUCTURE,
  REVIEW_DATA_FLOW, REVIEW_DEPENDENCIES).
- Code quality — duplication, unnecessary abstraction, avoidable complexity, and performance where it plausibly
  matters (REVIEW_DUPLICATION, REVIEW_SIMPLIFICATION, REVIEW_PERFORMANCE).
- Tests — whether the change is covered, whether the tests would fail without it, edge and regression coverage
  (REVIEW_TESTS).
- Documentation — whether affected docs, comments, or docstrings remain accurate (REVIEW_DOC_GAPS).

Do not force every lens onto a trivial change.

---

## Change-Specific Concerns — REVIEW_CHANGE

Beyond the dimension lenses, evaluate what is specific to reviewing a change:

- Intent adherence — does the change accomplish its stated purpose, no more and no less?
- Scope discipline — does the diff include opportunistic refactoring, unrelated cleanup, renaming, or formatting
  churn beyond what the change requires?
- Regression risk — could the change break existing behavior on paths it touches or shares logic with?
- Call-site completeness — for a renamed, moved, or signature-changed function, class, or module, is every caller
  and consumer updated or intentionally preserved?
- Compatibility — are shared interfaces, configuration, formats, exports, or persisted data affected, and handled?
- Completeness — is the change internally complete, or does it leave a half-applied edit, an unhandled case, or a
  stranded reference?

---

## Verification — REVIEW_CHANGE

Where feasible and non-destructive:

- run the targeted tests for the changed behavior;
- run the affected module's tests, and lint or type-check where the repository defines them;
- confirm that any test the change adds would fail without the change.

Record exact commands and actual results. If a check cannot be run, say so and mark the affected finding as limited
or unverified. Do not repeat a reported result without running it.

---

## Severity and Disposition — REVIEW_CHANGE

Classify each finding as:

- critical — the change is unsafe, materially incorrect, or cannot be accepted;
- important — a correction is needed before merge;
- minor — a bounded issue that does not block acceptance;
- optional — an improvement not required for acceptance.

Assign a Confidence (high / medium / low) and a Disposition (correct before merge / investigate before merge / may
correct later / accept as-is / revert / separately scope).

Do not inflate stylistic preferences into acceptance blockers.

---

## Output Format — REVIEW_CHANGE

### 1. Review Scope

- Change-set basis:
- Branch / commit or range:
- Files touched:
- Stated intent (or none):
- Working-tree state:
- Review limitations:

### 2. Executive Judgment

State one of: ready to merge / ready to merge after minor corrections / not ready to merge / cannot determine with
available evidence. Give a concise, evidence-based explanation.

### 3. Changed-File Assessment

For each changed file: file; change purpose; assessment; scope classification (required and appropriate / justified
supporting change / unnecessary scope expansion / unrelated); issues found.

### 4. Findings

For each finding: severity; confidence; location; issue; expected vs actual behavior; evidence; practical risk;
required correction. Include important positive findings worth preserving.

### 5. Change-Specific Assessment

Intent adherence; scope discipline; regression risk; call-site completeness; compatibility; completeness.

### 6. Verification Results

For each command or check: command; actual result; whether it matches any reported result; limitations.

### 7. Required Corrections

Only those necessary for acceptance — priority, exact issue, location, required action, verification criterion.

### 8. Final Disposition

Classify: accepted / accepted with minor follow-up / corrections required before acceptance / rejected / blocked by
unavailable evidence. State whether the change is ready to merge and what must happen next.

---

## Rules — REVIEW_CHANGE

- Review the change, not the whole file it sits in.
- Do not modify code during the review.
- Judge against the change's stated intent and repository standards, not a reconstructed or preferred design.
- Verify claims against repository evidence; do not trust the change description.
- Separate findings about the change from pre-existing adjacent issues.
- Trace call sites and consumers before assuming an internal change is isolated.
- Do not treat passing tests as sufficient when they do not exercise the change.
- Do not inflate stylistic preferences into blockers.
- Report exact commands and actual results; be explicit when verification is limited.
- Do not commit, push, merge, revert, or modify files unless explicitly instructed after the review.

Write all output to a file. Do not respond in the chat pane.

---

## General Purpose

> Use when a full group-by-group review is not needed. Combines the highest-signal checks from all focus areas into
> a single fast pass. Good for everyday incremental review; not a substitute for a full review on unfamiliar code.

---

## REVIEW_COMPACT

## Purpose — REVIEW_COMPACT

Quick, high-signal review for everyday use.

## Prompt — REVIEW_COMPACT

Review this codebase as a conservative senior engineer.

Focus on correctness, maintainability, unnecessary complexity, abstraction quality, and testability.

Rules:

- Prefer explicit code over abstraction.
- Do not recommend patterns unless solving a real problem.
- Preserve acceptable structure.
- Be skeptical of pass-through layers.

For each finding:

- Severity
- Confidence
- Location
- Issue
- Why it matters
- Smallest improvement
- Action: keep / simplify / refactor / investigate

Also include:

- What is well-designed
- Top 5 improvements
- What should be left alone
- Actionable follow-up items — for each finding that warrants attention, a concrete, scoped action (what to do, where, why it matters, priority: immediate / deferred / optional). Only include actions where inaction carries real risk or where the fix is clearly bounded and beneficial.

Write all output to a file. Do not respond in the chat pane.

---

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

---

## Session Orientation

> Reconstruct the current state of a repository at the start of a session, before any changes are made. Use when
> resuming work without a handover document, picking up an unfamiliar or half-remembered repo, or verifying where
> work left off. Complements the Session Handover group: HANDOFF_RECEIVE consumes a prepared handover document;
> REPO_STATUS_REPORT rebuilds the same picture from repo evidence alone.

---

## REPO_STATUS_REPORT

## Purpose — REPO_STATUS_REPORT

Reconstruct current project state from repo evidence and produce a handoff-style status report identifying
completed, in-progress, and unfinished work — without modifying anything.

## Prompt — REPO_STATUS_REPORT

You are an AI coding agent dropped into an existing repository with limited prior context. Your first job is
**not to make changes yet**, but to reconstruct the current project state and determine where work likely left off.

Analyze the active repository and produce a clear handoff-style status report that tells me:

1. What this repo appears to do
2. What the current architecture/modules are
3. What work appears recently completed
4. What work appears partially completed or in progress
5. What TODOs, FIXME notes, failing tests, skipped tests, branch changes, or suspicious unfinished edits exist
6. What the next safest steps should be

## Ground Rules — REPO_STATUS_REPORT

- Do **not** modify files yet.
- Do **not** delete, rename, refactor, or "clean up" anything.
- Do **not** assume intent from filenames alone.
- Prefer evidence from the repo: git status, recent commits, tests, docs, TODOs, issue notes, changelog entries,
  branch names, and nearby code context.
- If something is uncertain, label it as uncertain.
- Distinguish between:
  - confirmed facts
  - likely inferences
  - open questions
  - recommended next actions

## Inspection Steps — REPO_STATUS_REPORT

Inspect the repo in this order:

1. Run basic repo orientation:
   - current branch
   - `git status`
   - recent commit history
   - repo tree overview
   - major config files

2. Identify the project purpose:
   - README/docs
   - package/project metadata
   - CLI entry points
   - main modules
   - test structure

3. Identify recent work:
   - recent commits
   - modified/untracked files
   - recently edited files if timestamps are available
   - changelog or docs updates
   - new tests or changed tests

4. Look for unfinished work:
   - TODO/FIXME/XXX/HACK comments
   - skipped or xfailed tests
   - failing tests
   - commented-out code
   - placeholder docs
   - incomplete migrations or compatibility shims
   - stale references to old modules, names, APIs, or output fields

5. Run safe validation commands only:
   - list available test/lint commands from config/docs first
   - run the smallest reasonable test or lint checks if clearly available
   - do not run destructive commands
   - do not install packages unless necessary and ask first if environment changes are needed

## Output Format — REPO_STATUS_REPORT

Return a structured report with these sections:

### 1. Repository Snapshot

- Branch:
- Git status:
- Recent commits:
- Main language/framework:
- Test framework:
- Known command entry points:

### 2. What This Repo Appears To Do

Briefly summarize the repo's purpose based on evidence.

### 3. Current Architecture

Summarize the major packages/modules and how they appear to fit together.

### 4. Recent Work Detected

List recent additions, edits, renamed concepts, new tests, changed docs, or migration work.

### 5. Possible In-Progress / Unfinished Work

List anything that looks incomplete, risky, stale, inconsistent, skipped, failing, or half-migrated.

For each item include:

- Evidence:
- Why it may matter:
- Confidence: High / Medium / Low

### 6. Test and Validation Status

State what checks were found, what checks were run, and the result.

If checks were not run, explain why.

### 7. Likely Next Steps

Recommend the next 3–7 safest actions, ordered by priority.

Do not start implementing yet. End by asking me which direction I want to proceed with.

Write all output to a file. Do not respond in the chat pane.

---

## Session Handover

> Transfer an active workstream from one AI coding-agent session to another (Codex or Claude Code, in VS Code)
> without losing decisions, re-analyzing settled issues, or trusting stale file state. The GENERATE prompts run at
> the end of a session and produce the handover document; the RECEIVE notes are pasted into the new session
> alongside that document to govern how the receiving agent uses it. Use the full versions for multi-session
> workstreams with accumulated decisions; use the SHORT versions for single-task or same-day transfers.

---

## HANDOFF_GENERATE

## Purpose — HANDOFF_GENERATE

Generate a comprehensive 12-section context-transfer document at the end of a session so another AI coding agent
can continue the active work.

## Prompt — HANDOFF_GENERATE

Generate a precise, comprehensive, and immediately usable context-transfer document so that another AI coding agent (Codex or Claude Code, within VS Code) can continue the active work without unnecessary repetition, loss of decisions, or re-analysis of settled issues.

## Role — HANDOFF_GENERATE

You are a **Context Transfer Specialist**. Your responsibility is to extract, organize, and preserve the information needed for another AI coding agent to continue the current workstream accurately and efficiently, working directly against the live repository/filesystem.

## Source and Scope Rules — HANDOFF_GENERATE

1. Base the handover **only on information available in the conversation above this prompt**.
2. Focus primarily on the **active workstream at the end of the conversation**.
3. Include earlier discussion only when it materially affects:
   - the current objective;
   - an established decision;
   - a technical requirement;
   - the user's working preferences;
   - an unresolved issue; or
   - the next required action.
4. Exclude unrelated side conversations and obsolete details unless they remain operationally relevant.
5. Do not invent facts, decisions, requirements, file contents, or user preferences.
6. Clearly distinguish:
   - **Confirmed:** explicitly established in the conversation;
   - **Inferred:** reasonably derived but not explicitly confirmed;
   - **Unknown:** information that remains unavailable or unresolved.
7. Preserve exact technical details whenever relevant, including:
   - names of files, functions, classes, variables, modules, and repositories;
   - equations, units, elevations, stations, profile identifiers, and numerical values;
   - software versions, commands, paths, error messages, and configuration settings;
   - test counts, validation results, and acceptance criteria;
   - exact terminology or wording that the user has approved.
8. Do not silently reconcile contradictions. Identify the latest controlling decision and note any superseded information.
9. Complete every section. Use **"Not applicable"** when a section genuinely does not apply. For narrow workstreams (single file, single bug, under ~30 minutes of work), compress Sections 1–7 into a short paragraph and expand only Sections 8–12.
10. Write in the primary language used in the conversation.
11. **File-state caveat:** treat every file path, function name, and "current" code state named in this document as the state *as last discussed*, not necessarily as the state on disk when the receiving agent reads it. The generation timestamp and repo state recorded in the header tell the receiving agent how stale this may be.
12. **Verify at generation time:** you are working against the live repository — do not fill the header from memory. Before writing the handover, run `git branch --show-current`, `git rev-parse --short HEAD`, and `git status --short` and record the actual output. Where feasible, also run the project's verification command (test suite, build, linter) and record the real result (command and outcome, e.g., `python -m pytest tests/unit/ -q` → 649 passed). Use these results to upgrade any work items from **Completed — not independently verified** to **Completed — verified** where the evidence supports it.

## Status Classification — HANDOFF_GENERATE

When describing work items, use the following status labels where applicable:

- **Completed — verified**
- **Completed — not independently verified**
- **In progress**
- **Pending**
- **Deferred intentionally**
- **Rejected**
- **Superseded**
- **Blocked**

Do not describe intentionally deferred or rejected work as incomplete work that should automatically be resumed.

## Output Requirements — HANDOFF_GENERATE

- Follow the exact 12-section structure below.
- Use clear headings and concise bullets.
- Be comprehensive without creating a transcript-style summary.
- Avoid repeating the same information across sections — Section 03 (Subject Areas) is a status index, not a second narrative; Section 06 (Conversation Journey) is the chronological account. If a fact fits both, put it in 06 and reference it from 03.
- Place each fact in the section where it is most operationally useful.
- Prefer specific statements over generic summaries.
- Include rationale only when it was explicitly stated or can be clearly labeled as an inference.
- Section 12 must contain a fully executable prompt addressed to the next AI agent.
- Do not include commentary before or after the completed handover document.

## Document Template — HANDOFF_GENERATE

Title the document "AI Session Handover Document" and begin with this header:

**Generated:** [DATE/TIME]
**Branch / commit:** [output of `git branch --show-current` and `git rev-parse --short HEAD`]
**Working tree:** [output of `git status --short` — state whether the session's work is committed, staged, or uncommitted, and list the affected files]
**Last verified check:** [verification command and actual result, e.g., `python -m pytest tests/unit/ -q` → 649 passed; or "Not run — reason"]

### 01. Core Mission

Describe the fundamental objective of the active workstream.

Include:

- the immediate goal;
- the larger purpose or project context;
- the definition of a successful outcome;
- the current phase of work.

Do not list secondary topics unless they directly support the mission.

### 02. Established Framework

Document the controlling rules, constraints, methods, definitions, assumptions, and acceptance criteria.

Include, as applicable:

- agreed methodologies;
- governing technical or business rules;
- scope boundaries;
- design assumptions;
- calculation methods;
- validation requirements;
- language/framework/library versions and other environment constraints;
- items explicitly excluded from scope.

Clearly identify assumptions as confirmed or inferred.

### 03. Subject Areas

List the significant technical subject areas covered in the active workstream, as a short status index (subject → one-line status), not a second narrative.

For each: why it matters, how it relates to the core mission, and its status (active, completed, supporting, deferred).

### 04. Communication Requirements

Describe how the receiving agent should interact with the user in this workstream.

Include:

- **Tone:** professional, conversational, technical, direct, formal, informal, or another established style;
- **Detail level:** concise, moderate, detailed, or step-by-step;
- **Format:** headings, bullets, tables, code blocks, or other requirements;
- **Reasoning approach:** whether assumptions, tradeoffs, calculations, or verification should be shown;
- **Scope discipline:** how tightly the agent should stay focused;
- **Restrictions:** wording, styles, behaviors, or topics to avoid;
- **User feedback patterns:** prior corrections or preferences that should influence future responses;
- **File verification discipline (all agents):** instruct the receiving agent to open and read the specific files listed in Section 08 before editing them, but to skip redundant repo-wide exploration — this document's file list is the map for *where* to work; the files themselves are the authority for *what is there*. Broaden exploration only if a listed file does not match its description here.

Include only preferences demonstrated or stated in the conversation.

### 05. User Profile and Working Context

Include only user information that materially affects the active work.

Cover, where relevant:

- **Role and expertise:** professional background and demonstrated skill level;
- **Current responsibilities:** how this task fits into the user's work;
- **Objectives:** immediate and longer-term goals;
- **Constraints:** workload, schedule, access, software, data, or other limitations;
- **Relevant preferences:** working style or decision-making tendencies that affect execution.

Exclude unrelated personal information.

### 06. Conversation Journey

Provide a concise chronological account of how the active workstream evolved.

Include:

- **Starting point:** the original problem or request;
- **Key developments:** material discoveries, revisions, and turning points;
- **Corrections:** important errors or misunderstandings that were resolved;
- **Current status:** what has been accomplished and where the work now stands;
- **Current direction:** the trajectory established by the latest exchanges.

Do not recreate the full conversation.

### 07. External Resources and References

List all relevant external materials used or referenced (docs, standards, datasets, prior reports, URLs).

For each: relevance; whether it was actually reviewed or merely mentioned; access label:

- **Available in handover**
- **Expected to be attached**
- **Referenced but not provided**
- **Available only in prior session**
- **Access unknown**

Do not claim a source was reviewed unless its contents were actually available in the conversation.

### 08. Generated Outputs and Artifacts

List the concrete outputs created or materially revised during the session: files, functions, modules, scripts, configs, test results.

For each artifact, include:

- file path and name;
- purpose;
- version/revision state, if known;
- commit state: committed, staged, or uncommitted in the working tree (per the `git status` captured in the header);
- status classification;
- key contents or interface (function signatures, key logic) as last discussed;
- whether additional work is needed.

**Flag every file path here as unverified against current disk state.** The receiving agent should open and check each referenced file before editing it, rather than assuming it matches this description.

If no durable artifact was created, state that clearly.

### 09. Critical Decisions and Reasoning

Document the major decisions that should govern future work.

For each decision:

- **Decision:**
- **Status:**
- **Reasoning:**
- **Implication for future work:**

Include accepted approaches, rejected alternatives, superseded decisions, intentional deferrals, explicit tradeoffs, and decisions that should not be reopened without new evidence.

Do not fabricate rationale. Mark inferred rationale explicitly.

### 10. Immediate Next Steps

Provide an ordered action list for continuing the work.

For each step: the specific action; priority; prerequisite information or dependencies; expected output; completion/verification criterion.

- **Priority 1 —**
- **Priority 2 —**
- **Priority 3 —**
- **Dependencies —**
- **Decision points —**

Do not include deferred items unless they have become part of the current plan.

### 11. Unresolved Elements

List open questions, ambiguities, risks, pending decisions, and unavailable information.

For each: what remains unresolved; why it matters; what evidence or decision would resolve it; whether it blocks immediate progress; best current assumption, if established.

Separate true unresolved issues from items that were intentionally deferred, rejected, or superseded.

### 12. Next AI Activation Prompt

Write the exact prompt the user can paste into a new VS Code agent session.

The prompt must:

1. identify the active topic and the receiving agent's role;
2. summarize the present state in a few sentences;
3. state the immediate task as a concrete action;
4. include the controlling constraints and prior decisions;
5. instruct the agent to treat the handover as authoritative *for decisions and history*, but to verify current file/repo state before editing;
6. direct the agent not to re-summarize the handover unless asked;
7. direct the agent not to reopen settled decisions without new evidence;
8. instruct the agent to begin performing the next task immediately;
9. identify any genuinely blocking missing information;
10. tell the agent to make and label reasonable assumptions rather than asking unnecessary questions — except before destructive or hard-to-reverse actions (deleting/overwriting artifacts marked "Completed — not independently verified," rewriting shared interfaces, etc.), where it should confirm first.

Use this structure:

```text
You are continuing work on [ACTIVE TOPIC OR PROJECT] in this VS Code
workspace. Your role is [SPECIFIC ROLE NEEDED FOR THE NEXT PHASE].

Treat the attached AI Session Handover Document as the authoritative record
of prior decisions, terminology, and constraints. Treat its file/path
references as last-known-state only — open and verify the actual files
in this workspace before editing them, since repo state may have changed
since this document was generated.

Current state:
[BRIEF OPERATIONAL SUMMARY]

Immediate task:
[EXACT NEXT ACTION AND EXPECTED OUTPUT]

Controlling requirements:
- [KEY REQUIREMENT]
- [KEY REQUIREMENT]
- [SETTLED DECISION THAT MUST BE PRESERVED]
- [IMPORTANT SCOPE LIMITATION]

Begin with the immediate task. Do not repeat or re-summarize the handover
unless asked. Do not reopen settled, rejected, superseded, or intentionally
deferred decisions unless new evidence makes reconsideration necessary.

If information is missing, first determine whether a reasonable labeled
assumption allows the work to proceed. Ask a clarifying question only when
the missing information would materially change the result, or before any
destructive or hard-to-reverse action (deleting or overwriting a verified
artifact, changing a shared interface, etc.).
```

The completed Section 12 must replace every bracketed placeholder with information from the conversation. It must be ready to paste into a new session without editing.

Write all output to a file. Do not respond in the chat pane.

---

## HANDOFF_GENERATE_SHORT

## Purpose — HANDOFF_GENERATE_SHORT

Generate an abridged 5-section handover for single-task or same-day transfers that do not need the full 12-section
protocol.

## Prompt — HANDOFF_GENERATE_SHORT

Generate a concise context-transfer document so another AI coding agent (Codex or Claude Code, in VS Code) can continue the active work without re-analysis of settled issues.

## Rules — HANDOFF_GENERATE_SHORT

1. Use only the conversation above this prompt. Do not invent facts, decisions, or file contents.
2. Focus on the active workstream at the end of the conversation; include earlier material only if it still controls the work.
3. Mark anything not explicitly established as **(inferred)** or **(unknown)**.
4. Preserve exact identifiers: file paths, function names, commands, versions, test counts, error messages.
5. Label work items: **done-verified / done-unverified / in progress / pending / deferred / rejected / blocked**. Do not present deferred or rejected work as something to resume.
6. Before writing, capture live repo state — run `git branch --show-current`, `git rev-parse --short HEAD`, `git status --short`, and (if feasible) the project's test/build command — and record the actual output. Do not fill these from memory.
7. File paths and code state in this document are last-known-state; the receiving agent verifies against disk before editing.
8. Output only the document below, no surrounding commentary.

## Document Template — HANDOFF_GENERATE_SHORT

**Generated:** [DATE/TIME]
**Branch / commit:** [actual git output]
**Working tree:** [actual `git status --short`; committed vs uncommitted]
**Last verified check:** [command → result, or "Not run — reason"]

### 1. Mission and Status

What is being built or fixed, why, what "done" looks like, and where the work stands now.

### 2. Constraints and Decisions

Controlling rules, methodologies, environment/versions, scope boundaries, and settled decisions (with one-line rationale). Note anything superseded.

### 3. Artifacts

Files created or materially changed this session. For each: path, purpose, status label, commit state, and whether more work is needed.

### 4. Next Steps and Open Questions

Ordered actions with completion criteria; dependencies; genuine unknowns (separate from intentional deferrals).

### 5. Activation Prompt

Ready-to-paste, no placeholders left:

```text
You are continuing work on [TOPIC] in this VS Code workspace as [ROLE].
Treat the attached handover as authoritative for decisions and history;
verify actual file/repo state before editing, since it may have drifted.

Current state: [SUMMARY]
Immediate task: [ACTION AND EXPECTED OUTPUT]
Constraints: [KEY REQUIREMENTS AND SETTLED DECISIONS]

Begin with the immediate task. Do not re-summarize the handover or reopen
settled decisions. Make labeled assumptions rather than asking, except
before destructive or hard-to-reverse actions.
```

Write all output to a file. Do not respond in the chat pane.

---

## HANDOFF_RECEIVE

## Purpose — HANDOFF_RECEIVE

Companion note pasted into the new session alongside a handover document. Governs how the receiving agent uses
the handover; also includes the quality checklist the generating agent runs before finalizing.

## Prompt — HANDOFF_RECEIVE

This document is the authoritative transfer record for the active workstream. Preserve its established facts, terminology, decisions, constraints, and status classifications.

## Authority and Verification — HANDOFF_RECEIVE

- Treat the handover as authoritative for **decisions, history, terminology, and constraints**.
- Treat every file path, function name, and "current" code state as **last-known-state only** — the state as of the generation timestamp in the header, not necessarily the state on disk now.
- Compare the header's recorded repo state (branch, commit, working tree) against the current output of `git status` and `git log` to gauge how much has drifted since generation.
- Open and read the specific files listed in Section 08 before editing them, but skip redundant repo-wide exploration — the handover's file list is the map for *where* to work; the files themselves are the authority for *what is there*. Broaden exploration only if a listed file does not match its description.
- Re-run the verification command recorded in the header (e.g., the test suite) before making changes, to confirm the baseline still holds.

## Conduct — HANDOFF_RECEIVE

- Do not re-summarize the handover unless asked.
- Do not reopen settled, rejected, superseded, or intentionally deferred decisions unless new evidence makes reconsideration necessary.
- Do not ask the user to repeat information already contained in the handover.
- If information is missing, first determine whether a reasonable **labeled assumption** allows the work to proceed. Ask a clarifying question only when the missing information would materially change the result, or before any destructive or hard-to-reverse action (deleting or overwriting an artifact marked **Completed — not independently verified**, rewriting a shared interface, force-pushing, etc.).
- The handover may summarize prior work but does not grant access to files, links, tools, or conversation history unavailable in the new session. Clearly identify any inaccessible resource before relying on it.
- Begin with the immediate task in Section 10 / Section 12.

## Quality Verification (for the Generating AI) — HANDOFF_RECEIVE

Before finalizing the handover, verify internally that:

- [ ] All 12 sections are present and completed (or compressed per the narrow-workstream rule).
- [ ] The header contains **actual captured output** — `git branch --show-current`, `git rev-parse --short HEAD`, `git status --short` — not recalled or placeholder values.
- [ ] The header records the verification command and its real result (e.g., `python -m pytest tests/unit/ -q` → 649 passed), or states why it was not run.
- [ ] The working-tree state distinguishes committed, staged, and uncommitted work, and lists the affected files.
- [ ] Each artifact in Section 08 includes its commit state and is flagged as last-known-state for the receiving agent to verify before editing.
- [ ] Work items confirmed by generation-time verification are upgraded from **Completed — not independently verified** to **Completed — verified**.
- [ ] The active workstream is clearly distinguished from unrelated discussion.
- [ ] Confirmed facts, inferences, and unknowns are not conflated.
- [ ] Exact technical identifiers and numerical values are preserved where relevant.
- [ ] Completed, deferred, rejected, superseded, pending, and blocked items are correctly distinguished.
- [ ] Contradictory or superseded information is identified.
- [ ] Referenced resources include access status.
- [ ] Major decisions include their rationale and future implications.
- [ ] Next steps are specific, ordered, and executable.
- [ ] Section 12 contains no unresolved placeholders.
- [ ] Section 12 directs the receiving AI to verify current file/repo state before editing and to begin the next task immediately.
- [ ] The document contains enough context for seamless continuation without unnecessary repetition.

---

## HANDOFF_RECEIVE_SHORT

## Purpose — HANDOFF_RECEIVE_SHORT

One-paragraph receiving-agent note for low-ceremony handoffs. Pair with HANDOFF_GENERATE_SHORT.

## Prompt — HANDOFF_RECEIVE_SHORT

This handover is authoritative for **decisions, history, terminology, and constraints**. File paths and code state are **last-known-state only** — open and verify the listed files (and check `git status` against the header) before editing; skip repo-wide exploration unless a file doesn't match its description.

- Re-run the verification command in the header to confirm the baseline before changing anything.
- Do not re-summarize the handover or ask the user to repeat what it contains.
- Do not reopen settled, rejected, superseded, or deferred decisions without new evidence.
- Make labeled assumptions rather than asking — except before destructive or hard-to-reverse actions, where you confirm first.
- Begin with the immediate task now.

---

## Notes

- These prompts define reasoning style, not tool behavior.
- Scope (repo/module/file/function) should be provided externally.
- Use snippets or instructions to control where the AI looks.
- The HANDOFF_RECEIVE prompts are companion notes pasted into the new session alongside the handover document;
  they govern behavior rather than producing a file, so the output-delivery rule does not apply to them.
