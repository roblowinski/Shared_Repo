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

* whether the reported defect actually exists;
* the smallest reproducible case;
* the expected behavior;
* the actual behavior;
* where the two first diverge;
* the confirmed root cause;
* the full affected scope;
* the tests needed to prevent recurrence;
* the smallest reasonable correction strategy.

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

* what exact behavior is being reported;
* whether it is reproducible;
* under what inputs and conditions it occurs;
* whether it is deterministic;
* what the correct behavior should be;
* which assumptions control the expected result;
* the earliest incorrect state in the workflow;
* the code path responsible for creating that state;
* how the incorrect state propagates to the visible symptom;
* whether the defect affects other workflows or inputs;
* whether current tests protect, miss, or incorrectly approve the behavior;
* whether the defect is isolated or reveals a broader rule inconsistency.

Do not stop at the first suspicious function if earlier data, ordering, configuration, or state controls its behavior.

---

## Defect Definition — INVESTIGATE_DEFECT

Begin by restating the issue precisely.

Identify:

* reported symptom;
* affected workflow;
* triggering inputs or conditions;
* expected result, if known;
* actual result, if known;
* frequency: always / intermittent / input-dependent / unknown;
* evidence already available;
* assumptions embedded in the report.

Separate:

* confirmed observation;
* user or prior-agent interpretation;
* unverified hypothesis;
* unknown information.

If the issue description is imprecise, establish the most concrete testable interpretation supported by available
evidence.

---

## Repository and Baseline Inspection — INVESTIGATE_DEFECT

Before reproducing the issue:

1. Confirm the active branch and working-tree state.

2. Identify modified, staged, or untracked files that could affect the investigation.

3. Review recent commits or changes relevant to the affected workflow.

4. Locate:

   * entry points;
   * controlling functions and classes;
   * data models;
   * transformations;
   * validation;
   * orchestration;
   * output generation;
   * relevant tests and fixtures;
   * related documentation or formulas.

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

   * ordering;
   * boundary position;
   * empty or missing values;
   * interpolation or extrapolation;
   * configuration;
   * platform or environment;
   * persisted state;
   * prior workflow steps;
   * floating-point tolerance;
   * concurrency or timing;
   * file format or schema variant.

Record:

* exact reproduction steps;
* commands run;
* input data;
* actual result;
* consistency of reproduction;
* cases that do not fail.

Do not rely only on a screenshot, log excerpt, or final output if executable reproduction is possible.

---

## Expected-Behavior Establishment — INVESTIGATE_DEFECT

Establish what the system should do before judging the implementation.

Use, where available:

* explicit requirements;
* approved design decisions;
* governing equations or domain methods;
* public contracts;
* data-format specifications;
* independent hand calculations;
* known-answer cases;
* earlier verified behavior;
* consistent behavior in equivalent workflows;
* authoritative documentation.

For the expected behavior, identify:

* exact output or state;
* controlling assumptions;
* units and conventions;
* ordering rules;
* boundary treatment;
* defaults;
* error behavior;
* tolerance, where exact equality is not appropriate.

If expected behavior cannot be confirmed, do not label current behavior defective merely because it is surprising.

Classify expected behavior as:

* confirmed;
* strongly supported;
* inferred;
* unresolved.

---

## Causal Trace — INVESTIGATE_DEFECT

Trace the failing case through the workflow from input to visible output.

At each meaningful stage, record:

* input state;
* transformation or decision;
* expected intermediate state;
* actual intermediate state;
* whether divergence is present;
* relevant code location;
* evidence.

Continue tracing upstream until the earliest incorrect state is identified.

Then trace downstream to show how that state produces the visible symptom.

The investigation must distinguish:

* **root cause** — the earliest controlling defect that creates the incorrect state;
* **propagation path** — the steps that carry or amplify the incorrect state;
* **visible symptom** — where the user or test observes the failure;
* **secondary weakness** — related code that makes diagnosis harder or increases risk but does not cause the defect.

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

* confirmed;
* likely;
* possible;
* disproven;
* cannot test with available evidence.

Do not preserve an early hypothesis after repository evidence contradicts it.

Do not choose the simplest explanation merely because it is easier to fix.

---

## Affected-Scope Analysis — INVESTIGATE_DEFECT

After identifying the root cause, determine where else it may apply.

Inspect:

* other callers of the same function or helper;
* equivalent workflows;
* alternate entry points;
* both or all directional cases;
* exact and interpolated cases;
* boundary and interior cases;
* single-item and multi-item cases;
* import and export paths;
* configuration variants;
* persisted or serialized forms;
* reports and metadata;
* tests using the same rule;
* duplicated implementations of the same rule.

Classify affected areas as:

* confirmed affected;
* likely affected;
* reviewed and unaffected;
* not yet verified.

Do not broaden the proposed correction merely because nearby code appears imperfect.

---

## Test-Gap Analysis — INVESTIGATE_DEFECT

Review how the defect escaped detection.

Determine whether:

* no test covered the scenario;
* a test covered the workflow but used weak assertions;
* a test encoded the defective behavior as expected;
* mocking bypassed the faulty logic;
* only the final total was checked;
* only one direction, boundary, or variant was tested;
* fixture data could not expose the defect;
* test ordering or shared state concealed the issue;
* skipped or xfailed tests were relevant;
* documentation and code disagreed without a test enforcing either.

Define the regression tests needed before or alongside implementation.

For each proposed test:

* scenario;
* why it exposes the root cause;
* expected result;
* whether the test should fail against the current defective behavior;
* level: unit / integration / end-to-end / known-answer;
* related unaffected behavior to preserve.

Do not define tests that merely reproduce the implementation structure.

---

## Correction Strategy — INVESTIGATE_DEFECT

After the root cause is established, describe the smallest reasonable correction strategy.

Include:

* controlling location to change;
* behavior to correct;
* affected consumers;
* tests required;
* compatibility considerations;
* documentation or output impacts;
* risks;
* verification needed.

Do not write implementation code.

Do not propose correcting every secondary weakness discovered during investigation.

Separate:

* required root-cause correction;
* required supporting changes;
* recommended follow-up;
* unrelated cleanup;
* intentionally deferred items.

If more than one correction strategy is viable, compare them against:

* correctness;
* scope;
* compatibility;
* complexity;
* testability;
* consistency with existing architecture.

Do not select an architectural redesign when a bounded correction is sufficient.

---

## Output Format — INVESTIGATE_DEFECT

### 1. Defect Summary

* Reported symptom:
* Affected workflow:
* Triggering conditions:
* Expected behavior:
* Actual behavior:
* Reproduction status:
* Investigation status:

### 2. Repository and Baseline State

* Branch:
* Working-tree state:
* Relevant pre-existing changes:
* Baseline commands:
* Baseline results:
* Investigation limitations:

### 3. Reproduction Case

* Reproduction steps:
* Command or workflow:
* Input:
* Actual result:
* Reproducibility:
* Minimal failing case:
* Similar cases that do not fail:

### 4. Expected-Behavior Basis

For each source of expected behavior:

* Source:
* Evidence:
* Expected rule or result:
* Status: confirmed / strongly supported / inferred / unresolved
* Notes:

### 5. Workflow Trace

For each meaningful stage:

* Stage:
* Location:
* Input state:
* Expected state:
* Actual state:
* Divergence present:
* Evidence:

Identify the earliest divergence clearly.

### 6. Root-Cause Finding

* Root cause:
* Location:
* Confidence:
* Evidence:
* Why this is the controlling cause:
* Why the visible symptom is not itself the root cause:
* Propagation path:
* Secondary weaknesses:

If the root cause cannot be confirmed, state that and identify the remaining competing hypotheses.

### 7. Hypotheses Evaluated

For each hypothesis:

* Hypothesis:
* Supporting evidence:
* Contradicting evidence:
* Check performed:
* Result:
* Status: confirmed / likely / possible / disproven / cannot test

### 8. Affected Scope

For each related workflow or component:

* Location or workflow:
* Relationship to root cause:
* Status: confirmed affected / likely affected / reviewed and unaffected / not verified
* Evidence:
* Required consideration:

### 9. Test-Gap Assessment

* Why existing tests did not detect the defect:
* Tests that incorrectly approve the behavior:
* Missing scenarios:
* Weak or misleading assertions:
* Proposed regression tests:

For each proposed test:

* Scenario:
* Expected result:
* Why it protects the root cause:
* Test level:
* Current expected outcome: fail / pass / unknown

### 10. Correction Strategy

* Required root-cause correction:
* Required supporting changes:
* Expected files or modules:
* Behavior to preserve:
* Compatibility considerations:
* Verification required:
* Alternative strategies considered:
* Recommended strategy and reason:

### 11. Scope Boundaries

Classify findings as:

* required for the defect correction;
* required supporting work;
* recommended follow-up;
* intentionally deferred;
* unrelated and out of scope.

Explain why each deferred or excluded item should not be included in the immediate correction.

### 12. Final Investigation Judgment

State:

* whether the defect is confirmed;
* whether the root cause is confirmed;
* the confidence level;
* whether implementation planning can begin;
* any genuinely blocking unknowns;
* the next recommended prompt or action.

---

## Rules — INVESTIGATE_DEFECT

* Do not modify production code.
* Do not implement a fix.
* Do not assume the reported symptom identifies the cause.
* Do not assume the user or prior agent's diagnosis is correct.
* Reproduce before diagnosing where feasible.
* Establish expected behavior before declaring current behavior wrong.
* Trace the earliest divergence, not only the final incorrect output.
* Separate root cause, propagation path, symptom, and secondary weaknesses.
* Test competing hypotheses rather than selecting one prematurely.
* Do not weaken or alter tests during investigation.
* Do not treat passing tests as evidence that the reported defect does not exist.
* Do not call missing validation the root cause unless it is the controlling failure.
* Do not broaden scope into unrelated cleanup or redesign.
* Do not recommend changes unsupported by repository evidence.
* Be explicit about uncertainty.
* Record exact commands and actual results.
* Distinguish pre-existing repository failures from the defect under investigation.
* If expected behavior remains unresolved, report the ambiguity instead of inventing a requirement.
* If current evidence disproves the reported defect, say so clearly and explain what behavior was actually observed.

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

   * upstream inputs and callers;
   * downstream consumers and outputs;
   * shared models, helpers, or interfaces;
   * validation and error-handling paths;
   * tests that currently protect the behavior;
   * documentation, exports, configuration, or persisted data affected by the change.

5. Identify any conflict between:

   * the requested work;
   * prior findings or decisions;
   * the current code;
   * existing tests;
   * documented behavior.

6. Distinguish clearly between:

   * confirmed facts;
   * reasonable inferences;
   * unresolved questions;
   * assumptions that would materially affect implementation.

Do not rely only on filenames, implementation summaries, prior agent claims, or isolated code snippets. Verify relevant
behavior from the current repository.

---

## Planning Requirements — PLAN_IMPLEMENTATION

The plan must:

* define the exact objective;
* define what successful completion means;
* connect every proposed change to a confirmed requirement or finding;
* identify all affected components;
* show dependencies between changes;
* establish the safest implementation sequence;
* separate required work from optional or unrelated cleanup;
* preserve existing behavior outside the approved scope;
* identify intentional deferrals and exclusions;
* include verification after each meaningful phase;
* identify decisions that cannot yet be made from available evidence;
* avoid speculative redesign or future-proofing.

Do not create a list of isolated edits without explaining how they relate to the larger implementation.

Do not include a change merely because it would improve style, consistency, or architecture unless it is required to
complete the stated objective safely.

---

## Change-Impact Review — PLAN_IMPLEMENTATION

Evaluate whether the proposed work affects any of the following:

* public or shared function signatures;
* classes, data models, or result contracts;
* import paths or module boundaries;
* command-line arguments or user workflows;
* configuration files or defaults;
* validation rules;
* exception types or user-facing errors;
* calculations, units, ordering rules, or domain assumptions;
* file formats, serialized data, or persisted project files;
* reports, exports, metadata, or generated filenames;
* tests, fixtures, sample data, or expected outputs;
* documentation or migration guidance;
* backward compatibility or compatibility shims.

For each affected area, state the specific impact.

If an area is not affected, do not invent work for it.

---

## Phase Design — PLAN_IMPLEMENTATION

Divide the work into the smallest practical phases that preserve a coherent implementation.

Each phase must:

* have one clear purpose;
* identify the files or modules expected to change;
* state the exact behavior or structure to be added, corrected, or preserved;
* identify prerequisites and dependencies;
* define targeted tests or checks;
* define a completion criterion;
* leave the repository in a valid and reviewable state.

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

* targeted tests for each phase;
* regression tests for the reported issue or approved behavior;
* integration or end-to-end checks where unit tests are insufficient;
* known-answer, fixture-based, or hand-calculated checks where applicable;
* lint, type-check, build, or formatting commands supported by the repository;
* the final full-suite verification command;
* any manual checks that remain necessary;
* evidence required before the work can be considered complete.

Tests must verify behavior and outputs, not merely mirror implementation details.

Do not treat the existence of tests as proof that the tests are adequate.

---

## Output Format — PLAN_IMPLEMENTATION

### 1. Objective and Definition of Done

* Objective:
* Reason for the change:
* Successful outcome:
* Explicitly excluded outcomes:

### 2. Confirmed Basis

List the verified findings, requirements, repository evidence, and prior decisions that justify the plan.

For each item:

* Finding or requirement:
* Evidence:
* Status: confirmed / inferred / unresolved
* Planning implication:

### 3. Current Behavior and Relevant Architecture

Summarize:

* how the affected workflow currently operates;
* the relevant modules and responsibilities;
* where the controlling logic currently resides;
* important upstream and downstream relationships;
* existing safeguards or behavior that must be preserved.

### 4. Change-Impact Assessment

For each affected component:

* Component or interface:
* Current role:
* Proposed impact:
* Compatibility concern:
* Required action:

Also identify areas reviewed and confirmed to be unaffected where that conclusion is important to controlling scope.

### 5. Implementation Phases

For each phase:

#### Phase [number] — [name]

* Purpose:
* Required changes:
* Expected files/modules:
* Dependencies:
* Behavior to preserve:
* Tests or verification:
* Completion criterion:
* Risks or cautions:

### 6. Cross-Phase Dependencies

Explain:

* which phases depend on earlier work;
* which changes must remain synchronized;
* why the proposed order matters;
* what could go wrong if phases are performed independently or out of sequence.

### 7. Verification Plan

Provide:

* phase-specific verification;
* regression coverage;
* integration or end-to-end verification;
* final repository-wide checks;
* any manual or independent calculation checks;
* exact commands where available.

### 8. Scope Boundaries

Classify related work as:

* required now;
* deferred intentionally;
* optional;
* unrelated and out of scope.

State why each deferred or excluded item is not part of the current implementation.

### 9. Risks, Unknowns, and Decision Points

For each item:

* Risk, unknown, or decision:
* Why it matters:
* Current evidence:
* Whether it blocks implementation:
* How it should be resolved:
* Phase affected:

Do not hide unresolved issues inside implementation steps.

### 10. Execution Instructions

Provide a concise set of instructions that can govern the later implementation.

Include:

* the approved implementation order;
* scope restrictions;
* settled decisions that must be preserved;
* conditions that require stopping and reporting rather than guessing;
* required verification before completion.

---

## Rules — PLAN_IMPLEMENTATION

* Do not modify code.
* Do not create implementation patches.
* Do not assume the proposed solution is correct merely because it was requested.
* Verify current repository behavior before planning changes.
* Base every implementation step on confirmed evidence or an explicitly labeled assumption.
* Do not make architectural changes without a demonstrated need.
* Do not combine unrelated cleanup with required work.
* Do not silently expand scope.
* Do not reopen settled decisions without new evidence.
* Do not treat intentionally deferred work as incomplete work.
* If repository evidence conflicts with the requested approach, document the conflict and revise the plan accordingly.
* If a decision depends on information that will only become available during implementation, identify the decision
  point and define what evidence will control it.
* Prefer incremental, reversible changes with verification between phases.
* Preserve acceptable existing structure and behavior.

Write all output to a file. Do not respond in the chat pane.
