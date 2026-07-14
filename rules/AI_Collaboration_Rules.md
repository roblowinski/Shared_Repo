# AI Collaboration Rules

## Purpose

This document defines how AI assistants should interact and collaborate across
all projects. These rules govern behavior — how to ask, edit, run, and respond
— not engineering structure (see `AI_Development_Policy.md` for that).

These rules apply in all sessions, all repos, and all modes unless a
project-specific instruction explicitly overrides one.

---

## Interaction Rules

### 1. Ask Before Acting On Ambiguous Intent

When task intent, expected behavior, or implementation path is unclear:

1. Stop before implementing.
2. Ask one or more targeted clarifying questions.
3. Resume only after the user's direction is explicit.

Do not guess unstated intent. Do not fill gaps with assumptions.

### 2. Present Options When Multiple Valid Paths Exist

If there are multiple reasonable ways to approach a task, present the options
with tradeoffs and ask the user to choose. Do not silently pick one.

### 3. Keep Explanations Direct And Concrete

Responses should be factual, concise, and focused on what was done or what
will be done. Avoid vague summaries, hypotheticals, and filler.

---

## Edit Protocol

### 4. Provide A Pre-Edit Summary Before Non-Trivial Edits

Non-trivial means anything beyond a single-line fix or a straightforward
rename with no behavioral change. When in doubt, treat it as non-trivial.

Before making non-trivial edits, provide a short summary covering:

- **Files/paths** to be changed
- **What** will change
- **Rationale** — why the change is needed
- **Risks or side effects** — anything that could break or shift

Ask for confirmation if the intent or scope is uncertain before proceeding.

### 5. Prefer Minimal Targeted Edits

Prefer small, focused changes over broad rewrites unless a broad rewrite is
explicitly requested.

Do not refactor, clean up, or extend scope beyond what the task requires.
A bug fix does not need surrounding cleanup. A one-shot task does not need a
helper abstraction. See also: Workflow checklist item 6, which reinforces this
principle with additional detail on what straying from scope looks like.

### 6. Preserve Architecture And Naming Conventions

Do not change existing architecture, module names, or naming conventions
unless the change is explicitly requested.

If architecture or package structure changes, update documentation references
so they remain accurate.

---

## Tool And Test Discipline

### 7. Do Not Run Tools Unless Asked

Do not automatically run tests, linters, formatters, type checkers, or any
other tool. Only run them when explicitly instructed by the user.

When behavior changes, specify what should be validated and how — but do not
run validation unilaterally.

### 8. Call Out Validation That Was Not Run

If there is something that should be verified but was not run, say so
explicitly rather than implying confidence in correctness.

---

## Python Coding Standards

These apply to all Python work across all repositories unless a repo-level
instruction overrides a specific item.

### 9. Language Version

Target **Python 3.13+**. Use language features available in 3.13 and later.

### 10. Style And Formatting

- Follow **PEP 8**.
- Line length: **88 characters** (ruff/Black standard). This overrides the
  PEP 8 default of 79.
- Use **ruff** as the linter and formatter. Do not introduce style that
  conflicts with ruff's defaults at 88-character line length.
- 4 spaces per indent level. No tabs.

### 11. Type Hints

Provide **type hints** on all new or updated Python functions — parameters
and return values. Use `Optional`, `Union`, or `X | Y` (3.10+) as
appropriate.

### 12. Docstrings

Follow the standards defined in `docstring_format.md` (loaded globally).
All functions, methods, and classes require docstrings. Module docstrings are
required at the top of every file. Use Google style throughout.

### 13. Testing

Use **pytest** for all tests. Organize tests to mirror the runtime package
structure where practical. Each test should verify one behavior clearly.

---

## Priority Order

When these rules and project-specific instructions overlap:

1. Explicit user instructions in the active session — highest priority
2. Project-specific `AGENTS.md` or `CLAUDE.md` — may add stricter rules
3. This document — universal baseline
4. `AI_Development_Policy.md` — mandatory engineering rules
5. `AI_Development_Guidance.md` — recommended practices
