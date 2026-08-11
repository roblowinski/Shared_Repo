# Prompt Cheat Sheet

<!--
GENERATED FILE — DO NOT EDIT DIRECTLY.

Canonical prompt sources are stored in the ai_prompt_library/ directory.
Run the prompt-library build script after editing a source file.
-->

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
