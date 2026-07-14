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
