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
