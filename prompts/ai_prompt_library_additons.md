## Investigation & Planning

> Convert confirmed findings into a coherent implementation plan before code changes begin. Establish the full scope,
> dependencies, sequencing, verification gates, and intentional exclusions so individual changes are made within the
> larger design rather than in isolation.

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

## Implementation & Acceptance

> Execute approved work without broadening scope, making unsupported assumptions, or introducing unrelated cleanup.
> Verify repository state before editing, implement incrementally, and preserve all settled decisions, exclusions,
> and existing behavior outside the approved change.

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

* objective;
* scope;
* sequencing;
* settled decisions;
* intentional exclusions;
* required verification;
* definition of done.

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

   * relevant functions, classes, models, and interfaces still exist;
   * the current behavior matches the plan's description;
   * expected tests and fixtures are present;
   * no intervening changes have already implemented, superseded, or contradicted part of the plan;
   * the repository's documented test, lint, type-check, and build commands remain valid.

5. Run the smallest reasonable baseline verification for the affected area before editing.

6. Record any pre-existing failures or unrelated working-tree changes so they are not incorrectly attributed to this
   implementation.

Do not begin editing until the selected phase is sufficiently understood and its prerequisites are satisfied.

---

## Scope Control — IMPLEMENT_APPROVED_PLAN

Implement only:

* changes explicitly required by the approved plan;
* direct supporting changes necessary for those requirements to function;
* tests and documentation explicitly required by the plan;
* the selected phase, when only one phase has been authorized.

Do not include:

* opportunistic refactoring;
* general cleanup;
* unrelated naming changes;
* formatting changes outside edited regions unless required by repository tooling;
* speculative future-proofing;
* new abstractions not required by the plan;
* deferred, rejected, superseded, optional, or out-of-scope items;
* changes to shared interfaces unless explicitly approved or technically unavoidable.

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

* regression tests for the reported defect or prior incorrect behavior;
* boundary and edge-case tests identified in the plan;
* tests for exact and synthetic or interpolated cases;
* tests for empty, missing, reordered, or extreme inputs;
* tests for affected upstream and downstream workflows;
* tests proving unrelated behavior remains unchanged;
* known-answer or independently calculated cases for numerical work;
* compatibility tests for shared interfaces, exports, configuration, or persisted formats.

Do not weaken, delete, or rewrite a failing test merely to make the suite pass unless the approved plan establishes
that the test encodes obsolete or incorrect behavior.

When an existing test conflicts with the approved requirement:

* determine whether the implementation or the test is wrong;
* document the evidence;
* update the test only when the expected behavior is confirmed.

---

## Error and Uncertainty Handling — IMPLEMENT_APPROVED_PLAN

Do not guess when implementation depends on unresolved behavior.

If uncertainty arises:

1. Inspect nearby code, tests, documentation, commit history, and call sites.
2. Determine whether repository evidence resolves it.
3. Use a labeled assumption only when:

   * the assumption is low-risk;
   * it is consistent with existing patterns;
   * it does not alter a shared contract;
   * it can be verified within the current task.
4. Record the assumption in the implementation report.

Do not use a labeled assumption to justify:

* changing a public or shared interface;
* deleting or replacing working behavior;
* choosing between materially different engineering methods;
* altering persisted data or output formats;
* overriding a settled decision;
* expanding the approved scope.

---

## Stop and Report Conditions — IMPLEMENT_APPROVED_PLAN

Stop implementation and report the issue before proceeding if:

* current code materially contradicts the approved plan;
* the requested behavior is already implemented differently;
* a prerequisite phase is incomplete;
* the approved approach would break an established shared interface;
* implementation requires a materially broader architectural change;
* a required calculation method or domain rule cannot be verified;
* a destructive or difficult-to-reverse change becomes necessary;
* the baseline tests fail in the affected area for an unexplained reason;
* existing uncommitted work overlaps the files or behavior being changed;
* the correct implementation depends on a genuinely unresolved decision;
* verification demonstrates that the plan's factual basis is wrong.

Do not stop for minor, locally resolvable details that can be addressed through repository evidence.

When stopping, provide:

* the conflict;
* the evidence;
* the affected plan step;
* why proceeding would require guessing or scope expansion;
* the smallest set of decisions or revised planning needed.

Do not partially implement around a blocking conflict.

---

## Verification Requirements — IMPLEMENT_APPROVED_PLAN

After each phase:

* run the targeted tests specified in the plan;
* run any relevant lint, type-check, or build command;
* inspect the resulting diff;
* confirm that the phase completion criterion is satisfied;
* confirm no deferred or unrelated work was introduced.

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

* Approved plan or phase implemented:
* Objective:
* Definition of done:
* Scope exclusions preserved:

### 2. Pre-Implementation State

* Branch:
* Working-tree state:
* Relevant pre-existing changes:
* Baseline checks run:
* Baseline results:
* Repository-plan conflicts found:

### 3. Changes Made

For each changed file:

* File:
* Purpose:
* Specific change:
* Approved requirement or plan step:
* Behavior affected:
* Behavior intentionally preserved:

Do not list files that were only inspected.

### 4. Tests Added or Updated

For each test change:

* Test file:
* Scenario protected:
* Why the test is necessary:
* Expected failure before the implementation:
* Expected behavior after the implementation:

### 5. Phase-by-Phase Results

For each completed phase:

#### Phase [number] — [name]

* Changes completed:
* Targeted verification:
* Result:
* Completion criterion:
* Status: completed / partially completed / blocked

### 6. Verification Results

List every command actually run:

* Command:
* Result:
* Failures:
* Whether failures are related to this implementation:
* Resolution or remaining issue:

Also include any manual or independent checks performed.

### 7. Deviations from the Approved Plan

For each deviation:

* Planned action:
* Actual action:
* Reason:
* Evidence:
* Scope impact:

If there were no deviations, state that explicitly.

### 8. Assumptions and Uncertainties

For each:

* Assumption or uncertainty:
* Evidence:
* Risk:
* How it was verified or contained:
* Whether follow-up is needed:

### 9. Deferred and Unchanged Items

Confirm:

* intentional deferrals left untouched;
* optional work not performed;
* unrelated code not modified;
* settled decisions preserved.

Identify any deferred item that was unexpectedly affected.

### 10. Final Implementation Status

Classify the result as:

* completed — verified;
* completed — verification limited;
* partially completed;
* blocked.

State:

* whether the selected scope is complete;
* whether all acceptance criteria were met;
* whether any failures remain;
* whether the work is ready for independent verification;
* whether any additional implementation is required.

---

## Rules — IMPLEMENT_APPROVED_PLAN

* Verify before editing.
* Implement only the approved scope.
* Treat the approved plan as controlling unless current evidence disproves it.
* Do not silently alter the plan.
* Do not broaden scope to improve nearby code.
* Do not combine unrelated cleanup with implementation.
* Do not modify deferred, rejected, superseded, or optional items.
* Do not guess when evidence can be obtained from the repository.
* Do not claim a root-cause fix unless the identified root cause was actually corrected.
* Do not treat passing tests as sufficient when tests do not cover the approved requirement.
* Do not alter tests solely to accommodate an incorrect implementation.
* Preserve backward compatibility where required by the plan.
* Keep changes incremental and reviewable.
* Report exact commands and actual results.
* Clearly distinguish pre-existing failures from failures introduced by the work.
* Stop and report when safe implementation requires a materially different plan.
* Do not commit, push, merge, delete branches, or perform other destructive repository actions unless explicitly
  instructed.

Write all output to a file. Do not respond in the chat pane.

## Implementation & Acceptance

> Independently verify completed work against the approved plan, actual repository changes, and executable evidence.
> Confirm that the required behavior was implemented completely, that scope remained controlled, and that the result
> is ready to merge or release.

---

## VERIFY_IMPLEMENTATION

## Purpose — VERIFY_IMPLEMENTATION

Verify that completed implementation work satisfies the approved plan, acceptance criteria, and scope without
introducing unapproved changes or regressions.

## Prompt — VERIFY_IMPLEMENTATION

Review the completed implementation against the approved plan or authorized phase.

This is an independent acceptance review.

Do not assume the implementation is correct because:

* the coding agent reported success;
* tests pass;
* the diff appears small;
* the intended files were changed;
* the output looks plausible.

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

* objective;
* authorized scope;
* sequencing;
* settled decisions;
* intentional exclusions;
* required verification;
* definition of done.

Treat the current repository as authoritative for what was actually implemented.

Treat the implementation report only as a claim to be verified.

---

## Verification Objectives — VERIFY_IMPLEMENTATION

Determine whether:

* every approved requirement was implemented;
* each implementation phase met its completion criterion;
* the root cause of any defect was corrected rather than masked;
* the changed behavior matches the approved definition of done;
* required tests were added or updated;
* tests genuinely protect the intended behavior;
* downstream and upstream effects were addressed;
* compatibility requirements were preserved;
* documentation, exports, configuration, and interfaces remain synchronized;
* unrelated behavior remains unchanged;
* intentional deferrals and exclusions remained untouched;
* no unapproved scope expansion occurred;
* all reported verification results can be reproduced.

The final judgment must be based on evidence, not confidence in the implementing agent.

---

## Initial Repository Inspection — VERIFY_IMPLEMENTATION

Before evaluating correctness:

1. Confirm the active branch and current commit.

2. Inspect the working-tree state.

3. Identify:

   * modified files;
   * staged files;
   * untracked files;
   * commits associated with the implementation;
   * unrelated pre-existing changes.

4. Review the approved plan and implementation report.

5. Determine the exact comparison basis:

   * working-tree diff;
   * staged diff;
   * commit range;
   * pull request diff;
   * another explicitly identified change set.

6. Confirm that the reviewed change set corresponds to the authorized implementation scope.

7. Record any ambiguity in the change-set boundary before proceeding.

Do not attribute unrelated or pre-existing changes to the implementation under review.

---

## Requirement Traceability — VERIFY_IMPLEMENTATION

Create a requirement-by-requirement trace from the approved plan to the actual implementation.

For every approved requirement or phase criterion, identify:

* the requirement;
* the expected behavior;
* the implementing file, function, class, test, or document;
* the evidence that it is satisfied;
* any missing or contradictory evidence;
* the verification status.

Use these status classifications:

* satisfied;
* partially satisfied;
* not satisfied;
* cannot verify;
* intentionally deferred;
* not applicable.

Do not mark a requirement satisfied solely because the implementation report says it was completed.

---

## Diff Review — VERIFY_IMPLEMENTATION

Review every changed file in the authorized change set.

For each changed file, determine:

* why it changed;
* which approved requirement it supports;
* whether the change is necessary;
* whether the change is correctly located;
* whether the implementation is complete;
* whether unrelated behavior was altered;
* whether the change introduces new assumptions, coupling, or compatibility risks;
* whether the diff includes opportunistic cleanup or unapproved refactoring.

Classify each changed file as:

* required and appropriate;
* required but incomplete;
* justified supporting change;
* unnecessary scope expansion;
* unrelated;
* cannot determine.

Do not ignore small changes. A one-line change can alter a shared contract or calculation.

---

## Correctness Verification — VERIFY_IMPLEMENTATION

Evaluate the actual implemented behavior.

Focus on:

* logic correctness;
* data ordering and transformations;
* boundary conditions;
* validation;
* error propagation;
* defaults and fallback behavior;
* upstream and downstream integration;
* state changes;
* serialization and output contracts;
* units, signs, coordinate conventions, or calculation assumptions where applicable.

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

* directly exercise each approved requirement;
* would fail without the implementation;
* verify outputs or behavior rather than internal implementation details;
* cover the reported defect;
* include meaningful boundary and edge cases;
* cover upstream and downstream paths where needed;
* protect unrelated behavior that could regress;
* use independent expected values where appropriate;
* avoid excessive mocking that bypasses the changed logic;
* avoid weakening prior assertions;
* do not simply encode the new implementation as the expected result.

Inspect changes to existing tests carefully.

Flag cases where:

* a test was deleted;
* an assertion was weakened;
* an expected value was changed without independent justification;
* a failing test was reclassified as skipped or xfailed;
* a fixture was modified in a way that hides the original problem;
* coverage was added only for the happy path;
* the test suite passes without exercising the new logic.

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

* exact command;
* actual result;
* pass count;
* fail count;
* skipped or xfailed tests;
* warnings;
* whether the result matches the implementation report.

Do not repeat a reported result without independently running the command.

If a command cannot be run, state why and classify the affected requirement as limited or unverified.

---

## Scope Verification — VERIFY_IMPLEMENTATION

Compare the actual changes against the approved scope.

Confirm whether:

* only authorized phases were implemented;
* optional work was excluded;
* deferred work remained untouched;
* rejected or superseded approaches were not reintroduced;
* unrelated cleanup was avoided;
* shared interfaces changed only where approved;
* documentation changes were limited to affected behavior;
* formatting churn did not obscure the substantive diff;
* no destructive repository actions were performed without authorization.

For each scope deviation:

* identify the change;
* explain why it is outside the approved scope;
* assess whether it is harmless, beneficial but unauthorized, risky, or blocking;
* recommend whether to keep, revert, or separately review it.

A technically reasonable change can still be unacceptable if it bypasses the approved planning and review process.

---

## Compatibility and Integration Review — VERIFY_IMPLEMENTATION

Where applicable, verify:

* public or shared function signatures;
* import paths;
* model and result contracts;
* CLI behavior;
* GUI workflow;
* configuration schemas and defaults;
* file formats;
* serialized or persisted data;
* reports and exports;
* metadata fields;
* generated filenames;
* compatibility shims;
* documentation references;
* downstream callers.

Confirm that every consumer affected by a changed contract was either updated or intentionally preserved through
compatibility handling.

Do not assume internal changes are isolated without tracing actual callers and consumers.

---

## Documentation and Artifact Consistency — VERIFY_IMPLEMENTATION

Check whether the implementation leaves the repository internally consistent.

Review affected:

* README files;
* workflow documentation;
* architecture or design notes;
* configuration documentation;
* data dictionaries;
* examples;
* sample files;
* changelog or release notes;
* test fixtures;
* export templates;
* comments or docstrings that describe changed behavior.

Classify documentation as:

* synchronized;
* partially synchronized;
* outdated;
* missing;
* not affected.

Do not require unrelated documentation cleanup.

---

## Severity and Disposition — VERIFY_IMPLEMENTATION

Classify each verification finding as:

* critical — implementation is unsafe, materially incorrect, or cannot be accepted;
* important — requirement is incomplete, regression risk is significant, or correction is needed before merge;
* minor — bounded issue that does not invalidate the implementation;
* optional — improvement not required for acceptance.

Also assign:

* Confidence: high / medium / low
* Disposition:

  * correct before merge;
  * investigate before merge;
  * may correct later;
  * accept as-is;
  * revert;
  * separately scope.

Do not inflate stylistic preferences into acceptance blockers.

---

## Output Format — VERIFY_IMPLEMENTATION

### 1. Verification Scope

* Approved plan or phase reviewed:
* Change-set basis:
* Branch:
* Commit or comparison range:
* Working-tree state:
* Implementation report reviewed:
* Verification limitations:

### 2. Executive Judgment

State one of:

* ready to merge;
* ready to merge after minor corrections;
* not ready to merge;
* cannot determine with available evidence.

Provide a concise explanation based on the most important evidence.

### 3. Requirement Traceability

For every approved requirement:

* Requirement:
* Expected behavior:
* Implementation location:
* Verification evidence:
* Status: satisfied / partially satisfied / not satisfied / cannot verify / intentionally deferred / not applicable
* Notes:

### 4. Changed-File Assessment

For every changed file:

* File:
* Change purpose:
* Supporting requirement:
* Assessment:
* Scope classification:
* Issues found:
* Required action:

### 5. Correctness Findings

For each finding:

* Severity:
* Confidence:
* Location:
* Issue:
* Expected behavior:
* Actual behavior:
* Evidence:
* Practical risk:
* Required correction:

Include positive findings where important behavior was implemented correctly and should be preserved.

### 6. Root-Cause Assessment

When the implementation addresses a defect:

* Reported symptom:
* Confirmed root cause:
* Implementation location:
* Whether the root cause was corrected:
* Whether downstream masking remains:
* Related paths reviewed:
* Regression evidence:

If this section is not applicable, state that.

### 7. Test Assessment

Summarize:

* tests added or changed;
* whether each approved behavior is protected;
* whether tests would fail without the implementation;
* missing edge or integration coverage;
* weakened, deleted, skipped, or misleading tests;
* strong tests that should remain.

### 8. Independent Verification Results

For each command or manual check:

* Command or check:
* Actual result:
* Expected result:
* Match with implementation report:
* Issues or limitations:

### 9. Scope and Compatibility Assessment

State:

* whether scope remained controlled;
* any unauthorized changes;
* deferred items affected;
* shared interfaces changed;
* compatibility risks;
* downstream consumers reviewed;
* required follow-up.

### 10. Documentation and Repository Consistency

State:

* documentation status;
* configuration and schema consistency;
* export and output consistency;
* fixture and example consistency;
* any remaining reconciliation required.

### 11. Required Corrections

Provide only corrections necessary for acceptance.

For each:

* Priority:
* Exact issue:
* Location:
* Required action:
* Verification criterion:

Keep the list bounded and specific.

### 12. Final Acceptance Status

Classify the implementation as:

* accepted — verified;
* accepted with minor follow-up;
* corrections required before acceptance;
* rejected;
* blocked by unavailable evidence.

State:

* whether the approved definition of done was met;
* whether all critical and important findings are resolved;
* whether the work is ready to merge;
* whether another implementation pass is required;
* what must happen next.

---

## Rules — VERIFY_IMPLEMENTATION

* Do not trust the implementation summary without verification.
* Do not modify code during the initial review.
* Compare actual work against the approved plan, not against a reconstructed or preferred plan.
* Do not reopen settled design decisions unless new evidence shows they are invalid.
* Do not introduce new requirements during acceptance review.
* Do not treat optional cleanup as a merge blocker.
* Do not mark a requirement satisfied without evidence.
* Do not treat passing tests as sufficient when coverage is inadequate.
* Do not accept altered expected values without independent justification.
* Do not claim a root-cause fix without tracing the defect.
* Do not ignore unapproved scope expansion because the change appears beneficial.
* Clearly separate implementation defects from pre-existing repository issues.
* Reproduce verification commands independently where feasible.
* Report exact commands and actual results.
* Be explicit when evidence is unavailable or verification is limited.
* Prefer bounded corrective actions over redesign.
* Preserve correct existing work and approved decisions.
* Do not commit, push, merge, revert, or modify files unless explicitly instructed after the verification report.

Write all output to a file. Do not respond in the chat pane.

## Investigation & Planning

> Investigate a specific defect, suspicious result, or failing behavior before proposing or implementing a correction.
> Reproduce the problem, establish the expected behavior, trace where actual behavior first diverges, and distinguish
> the root cause from downstream symptoms and secondary weaknesses.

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

## Engineering Integrity

> Verify that implemented engineering calculations are methodologically valid, numerically correct, dimensionally
> consistent, and appropriate for their intended use. Review the governing method, assumptions, units, conventions,
> boundaries, tolerances, and independent validation evidence—not only whether the code executes successfully.

---

## REVIEW_ENGINEERING_CALCULATIONS

## Purpose — REVIEW_ENGINEERING_CALCULATIONS

Evaluate engineering calculations for methodological correctness, numerical integrity, dimensional consistency, and
appropriate implementation.

## Prompt — REVIEW_ENGINEERING_CALCULATIONS

Review the engineering calculations in the specified code, module, workflow, or repository.

The objective is to determine whether the implemented calculations:

* represent the intended engineering method correctly;
* use valid assumptions;
* preserve units and dimensional consistency;
* apply coordinate, datum, sign, and orientation conventions consistently;
* handle boundary and degenerate cases safely;
* produce results that can be independently verified;
* clearly communicate their limitations and conditions of applicability.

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

* the code is internally consistent;
* test expected values match current output;
* the method name appears in a function or comment;
* results fall within a plausible range;
* the calculation has been used previously without a reported failure.

---

## Review Scope — REVIEW_ENGINEERING_CALCULATIONS

Review all calculation components materially affecting the final engineering result, including where applicable:

* governing equations;
* empirical relationships;
* geometric calculations;
* interpolation and extrapolation;
* averaging and integration;
* volume, area, distance, slope, or elevation calculations;
* hydraulic or hydrologic calculations;
* wave, sediment, coastal, survey, or terrain calculations;
* statistical transformations;
* weighting and combination methods;
* coordinate transformations;
* datum conversions;
* unit conversions;
* boundary conditions;
* initial conditions;
* thresholds and tolerances;
* numerical approximations;
* rounding and reporting precision;
* missing-data behavior;
* aggregation and subtotal logic;
* post-processing and exported results.

Trace the calculation far enough upstream and downstream to confirm that valid inputs enter the method and that the
result is not altered incorrectly before presentation or export.

---

## Method Identification — REVIEW_ENGINEERING_CALCULATIONS

For each major calculation, identify:

* calculation name or purpose;
* governing equation or method;
* implementation location;
* input variables;
* output variables;
* assumptions;
* applicability limits;
* source or basis of the method;
* whether the method is explicitly documented;
* whether the implementation matches the stated method.

Where the governing method is unclear:

* inspect nearby code, tests, documentation, and call sites;
* reconstruct the apparent method from the implementation;
* label the reconstruction as inferred;
* do not assign a recognized method name without sufficient evidence.

Distinguish between:

* established engineering method;
* project-specific adaptation;
* numerical approximation;
* screening-level procedure;
* undocumented custom calculation;
* implementation artifact with no confirmed methodological basis.

---

## Equation and Formula Verification — REVIEW_ENGINEERING_CALCULATIONS

For each equation or formula:

1. State the governing relationship in standard mathematical or engineering terms.

2. Map each code variable to the corresponding engineering quantity.

3. Verify:

   * operators;
   * coefficients;
   * exponents;
   * denominators;
   * signs;
   * averaging terms;
   * weighting factors;
   * conversion constants;
   * conditional branches;
   * limits or caps.

4. Confirm that the implementation uses the correct quantities at the correct stage.

5. Check whether:

   * an intermediate value is reused incorrectly;
   * a total is substituted for an incremental value;
   * a plan-view quantity is confused with a cross-sectional quantity;
   * a local quantity is confused with a cumulative quantity;
   * a signed quantity is treated as absolute;
   * a dimensional quantity is treated as dimensionless;
   * a boundary value is substituted for an interior value;
   * an average is applied twice or omitted;
   * a conversion is applied more than once or not at all.

Do not validate a formula solely by comparing it with another implementation derived from the same code.

---

## Units and Dimensional Consistency — REVIEW_ENGINEERING_CALCULATIONS

Trace units through every material calculation.

For each input, intermediate value, and output, identify:

* physical quantity;
* expected unit;
* actual unit used by the code;
* conversion point;
* dimensional consistency.

Review common risks such as:

* feet versus meters;
* inches versus feet;
* square feet versus square yards;
* cubic feet versus cubic yards;
* seconds versus hours or days;
* degrees versus radians;
* percent versus decimal fraction;
* elevation versus depth;
* station values versus physical distance;
* discharge versus volume;
* density versus unit weight;
* force versus mass;
* absolute versus relative elevation;
* coordinate units that differ from engineering units.

Check conversion constants for:

* numerical correctness;
* correct direction;
* single application;
* appropriate precision;
* consistent use across equivalent paths.

Flag calculations where units are implicit, undocumented, or recoverable only from variable names.

---

## Coordinate, Datum, and Orientation Review — REVIEW_ENGINEERING_CALCULATIONS

Where spatial, survey, hydraulic, or coastal data are involved, verify:

* horizontal coordinate reference system;
* horizontal units;
* vertical datum;
* vertical units;
* stationing convention;
* profile direction;
* line orientation;
* azimuth convention;
* clockwise versus counterclockwise angle direction;
* reference axis;
* degrees versus radians;
* positive and negative directions;
* landward versus seaward orientation;
* upstream versus downstream ordering;
* left-bank versus right-bank convention;
* lower-station versus higher-station ordering;
* local versus global coordinates.

Determine whether these conventions are:

* enforced;
* inferred;
* documented;
* passed explicitly;
* assumed silently.

Check for errors caused by:

* reversing line or profile direction;
* inconsistent endpoint ordering;
* mixing geographic and projected coordinates;
* using planar methods on geographic coordinates;
* comparing elevations from different datums;
* applying angle differences without normalization;
* using unsigned angles where direction matters;
* using the wrong quadrant;
* assuming parallel or collinear geometry where it is not guaranteed.

---

## Input and Assumption Review — REVIEW_ENGINEERING_CALCULATIONS

Identify every material assumption required by the calculation.

Examples include:

* linear variation between observations;
* uniform cross-section or material;
* constant density or coefficient;
* parallel profile lines;
* monotonic stationing;
* ordered input records;
* complete spatial coverage;
* no overlap or gap;
* steady-state conditions;
* hydrostatic conditions;
* small-angle approximation;
* negligible losses;
* representative boundary values;
* independence of variables;
* normal or stationary statistical behavior;
* valid extrapolation beyond observed data.

For each assumption, determine:

* whether it is valid for the intended application;
* whether the code checks it;
* whether violation is detectable;
* what happens when it is violated;
* whether the output remains meaningful;
* whether the assumption is documented.

Distinguish:

* governing assumption;
* simplifying assumption;
* numerical convenience;
* data-quality assumption;
* undocumented implementation assumption.

Flag assumptions that can produce plausible but invalid results.

---

## Boundary and Special-Case Review — REVIEW_ENGINEERING_CALCULATIONS

Evaluate behavior at all relevant boundaries and special cases.

Include where applicable:

* first and last record;
* first and last profile;
* exact boundary intersections;
* synthetic or interpolated boundaries;
* partial segments;
* zero-length segments;
* zero-area sections;
* coincident points or lines;
* parallel or nearly parallel lines;
* reversed endpoints;
* duplicate stations;
* missing profiles;
* empty inputs;
* one-item inputs;
* negative values;
* zero denominators;
* extremely small values;
* extremely large values;
* angles near zero, 90, 180, or 360 degrees;
* no overlap;
* full overlap;
* partial overlap;
* extrapolation beyond available data;
* discontinuities;
* threshold equality;
* values immediately above and below a threshold.

Check whether boundary rules are applied consistently across all directions, ends, or workflow variants.

Do not assume that correct interior behavior guarantees correct boundary behavior.

---

## Interpolation, Extrapolation, and Integration Review — REVIEW_ENGINEERING_CALCULATIONS

Where interpolation or integration is used, verify:

* independent variable;
* dependent variable;
* bracketing points;
* ordering of points;
* interpolation fraction;
* linear or nonlinear basis;
* treatment of exact matches;
* extrapolation policy;
* missing bracket behavior;
* tolerance for near matches;
* use of local versus cumulative distances.

For area or volume calculations, verify:

* section spacing;
* segment limits;
* end-area selection;
* averaging method;
* treatment of partial segments;
* units before and after integration;
* whether boundaries are real or synthetic;
* whether interpolated values are evaluated at the correct location;
* whether overlapping or diverging geometry requires an adjustment.

For numerical integration or summation, check:

* indexing;
* interval count;
* endpoint inclusion;
* double counting;
* omitted intervals;
* sign preservation;
* cumulative rounding;
* consistency between component totals and reported totals.

---

## Numerical Stability and Precision — REVIEW_ENGINEERING_CALCULATIONS

Review numerical behavior for:

* floating-point comparisons;
* tolerance selection;
* cancellation;
* division by near-zero values;
* accumulation error;
* large magnitude differences;
* repeated rounding;
* premature rounding;
* integer truncation;
* overflow or underflow;
* unstable formulas;
* iterative convergence;
* sensitivity to input precision.

For each tolerance, determine:

* physical meaning;
* unit;
* scale dependence;
* basis;
* consistency across the codebase;
* whether it is too strict or too permissive.

Check whether display precision is incorrectly reused as computational precision.

Do not recommend higher precision unless it has a meaningful effect on engineering results.

---

## Validation and Failure Behavior — REVIEW_ENGINEERING_CALCULATIONS

Determine whether invalid calculation conditions:

* raise an error;
* produce a warning;
* default to zero;
* return `None`;
* skip the calculation;
* clamp the value;
* silently continue;
* produce a plausible but invalid result.

Review whether failures identify:

* affected record;
* profile or station;
* input file;
* parameter;
* unit or datum;
* calculation stage;
* expected constraint;
* actual value.

Flag silent fallbacks that conceal missing data or invalid geometry.

Do not recommend adding validation everywhere. Focus on assumptions or invalid conditions that materially affect the
engineering result.

---

## Independent Verification — REVIEW_ENGINEERING_CALCULATIONS

Verify calculations independently wherever practical.

Use one or more of:

* hand calculation;
* spreadsheet calculation;
* analytical solution;
* known-answer benchmark;
* published example;
* trusted independent software;
* simplified geometry;
* conservation or closure check;
* dimensional analysis;
* limiting-case analysis;
* symmetry check;
* reverse calculation.

Independent verification cases should include:

* ordinary representative case;
* simple case with an obvious answer;
* boundary case;
* asymmetric case;
* case likely to expose sign or ordering errors;
* case likely to expose unit-conversion errors;
* case likely to expose interpolation or partial-segment errors.

Do not use expected values copied directly from current program output as independent validation.

For each verification case, record:

* inputs;
* expected calculation;
* expected result;
* program result;
* difference;
* applicable tolerance;
* conclusion.

---

## Test Assessment — REVIEW_ENGINEERING_CALCULATIONS

Review whether tests adequately protect the engineering method.

Determine whether tests:

* verify the governing equation;
* use independently derived expected values;
* include units;
* cover sign and orientation conventions;
* include asymmetric geometry or inputs;
* test both directions or ends;
* cover exact and interpolated boundaries;
* cover partial and full segments;
* cover degenerate cases;
* test method applicability and failure conditions;
* verify component values as well as final totals;
* detect plausible but wrong results;
* protect exports and reported values;
* avoid simply duplicating the production formula in the test.

Flag tests where expected values were generated by the same implementation under review.

For each identified gap, recommend the smallest high-value test.

---

## Documentation and Traceability — REVIEW_ENGINEERING_CALCULATIONS

Determine whether a competent reviewer can trace the calculation from:

* input definition;
* method selection;
* assumptions;
* equation;
* implementation;
* intermediate values;
* final result;
* output or report.

Review:

* docstrings;
* comments;
* design notes;
* methodology documentation;
* equations;
* variable definitions;
* units;
* data dictionaries;
* user guidance;
* limitations;
* citations or references.

Flag documentation that:

* names a method but does not match the code;
* omits key assumptions;
* omits units;
* omits sign or orientation conventions;
* implies greater accuracy than the method supports;
* presents a screening calculation as a definitive design result;
* does not explain failure or warning conditions.

Do not require exhaustive theory where concise engineering documentation is sufficient.

---

## Finding Classification — REVIEW_ENGINEERING_CALCULATIONS

Classify each finding as:

* method error — governing method is wrong or misapplied;
* implementation error — code does not match the intended method;
* unit error — incorrect or inconsistent units or conversion;
* convention error — sign, orientation, station, coordinate, or datum inconsistency;
* boundary error — incorrect handling at limits or special cases;
* interpolation/integration error — incorrect bracketing, weighting, spacing, or accumulation;
* numerical risk — tolerance, precision, or stability issue;
* invalid assumption — assumption is unsupported or unenforced;
* silent failure — invalid condition produces an apparently valid output;
* validation gap — material invalid input or geometry is not rejected;
* verification gap — no independent evidence supports the result;
* documentation gap — method or limitations cannot be traced;
* good — calculation is well-supported and should remain unchanged.

For each finding include:

* Severity: critical / important / minor / optional
* Confidence: high / medium / low
* Location
* Classification
* Engineering issue
* Evidence
* Practical consequence
* Smallest reasonable correction
* Verification needed

---

## Output Format — REVIEW_ENGINEERING_CALCULATIONS

### 1. Review Scope

* Calculation or workflow reviewed:
* Files and modules:
* Engineering discipline:
* Intended application:
* Governing references available:
* Review limitations:

### 2. Calculation Inventory

For each material calculation:

* Calculation:
* Purpose:
* Location:
* Inputs and units:
* Outputs and units:
* Governing method:
* Method status: confirmed / inferred / unclear
* Applicability:

### 3. Method and Equation Assessment

For each calculation:

* Intended method:
* Implemented method:
* Equation-to-code mapping:
* Assumptions:
* Applicability limits:
* Assessment:
* Evidence:

### 4. Units and Dimensional Assessment

For each material quantity:

* Quantity:
* Location:
* Expected unit:
* Actual unit:
* Conversion:
* Dimensional status:
* Issue, if any:

Summarize any implicit or inconsistent unit handling.

### 5. Coordinate, Datum, and Convention Assessment

Document:

* coordinate system;
* horizontal units;
* vertical datum and units;
* orientation;
* station ordering;
* azimuth or angle convention;
* sign convention;
* enforcement mechanism;
* inconsistencies or unknowns.

### 6. Assumption Assessment

For each material assumption:

* Assumption:
* Type:
* Location:
* Validity:
* Enforcement:
* Failure consequence:
* Documentation status:
* Required action:

### 7. Boundary and Numerical Assessment

For each relevant case:

* Boundary or numerical condition:
* Expected behavior:
* Actual behavior:
* Evidence:
* Risk:
* Required correction or test:

### 8. Independent Verification Results

For each verification case:

* Case:
* Inputs:
* Independent method:
* Expected result:
* Program result:
* Difference:
* Tolerance:
* Conclusion:

If independent verification could not be performed, explain why.

### 9. Test Adequacy

Summarize:

* calculations adequately protected;
* tests using independent expected values;
* missing boundary cases;
* missing unit or convention cases;
* tests that mirror production logic;
* top tests required.

### 10. Findings

For each finding:

* Severity:
* Confidence:
* Location:
* Classification:
* Issue:
* Evidence:
* Engineering consequence:
* Smallest reasonable correction:
* Verification required:

Also identify calculations that are well-designed and should be preserved.

### 11. Highest-Risk Calculation Issues

Rank the most consequential issues by:

* likelihood of producing an incorrect result;
* magnitude of potential error;
* likelihood that the output would appear plausible;
* breadth of affected workflows;
* difficulty of detection.

### 12. Actionable Follow-Up Items

For each item that warrants action:

* What to do:
* Where:
* Why it matters:
* Priority: immediate / deferred / optional
* Required verification:
* Dependency or prerequisite:

Only include actions where inaction carries a real engineering risk or where the correction is clearly bounded and
beneficial.

Do not include speculative enhancements or methodological redesign without evidence.

### 13. Final Engineering Judgment

State:

* whether the implemented calculations are methodologically sound;
* whether results can currently be trusted;
* which applications or conditions are safe;
* which applications or conditions are unsupported;
* whether corrections are required before continued use;
* whether independent validation is sufficient;
* the recommended next prompt or action.

Use one overall classification:

* acceptable — independently supported;
* acceptable with documented limitations;
* corrections required;
* not reliable for engineering use;
* cannot determine with available evidence.

---

## Rules — REVIEW_ENGINEERING_CALCULATIONS

* Do not modify code.
* Do not judge calculations only by whether they execute.
* Do not accept plausible output as proof of correctness.
* Do not assume tests are independent validation.
* Do not infer units solely from variable names when evidence is available elsewhere.
* Do not assume coordinate, datum, orientation, or sign conventions are consistent.
* Do not treat a recognized method name as proof that the method is implemented correctly.
* Do not label a project-specific method as standard without a confirmed source.
* Do not require unnecessary numerical sophistication.
* Do not recommend redesign when a bounded correction is sufficient.
* Distinguish methodological errors from implementation errors.
* Distinguish invalid assumptions from valid simplifying assumptions.
* Distinguish computational precision from reporting precision.
* Use dimensional analysis and limiting cases where useful.
* Prefer independently derived expected values.
* Be explicit about uncertainty and unavailable references.
* Preserve calculations that are correct, clear, and adequately verified.
* Do not generate speculative cleanup or aspirational redesigns.
* Do not commit, push, merge, or modify files.

Write all output to a file. Do not respond in the chat pane.
