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
