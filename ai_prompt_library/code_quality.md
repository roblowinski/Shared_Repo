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
