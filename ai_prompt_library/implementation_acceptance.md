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

* what the change introduces, alters, or removes;
* the behavior directly affected;
* callers, consumers, and data or control paths that depend on the changed code.

Do not audit the whole file or module merely because the change sits inside it. Note significant pre-existing
problems adjacent to the change as observations, kept separate from findings about the change itself.

---

## Review Dimensions — REVIEW_CHANGE

Apply the relevant focus-area lenses to the change scope. Use the dedicated lens prompt for depth where a dimension
is significant; apply only the dimensions the change actually implicates.

* Correctness — logic, hidden assumptions, edge cases, boundary conditions (REVIEW_CORRECTNESS).
* Validation and error handling — validation placement, propagation, silent failures (REVIEW_VALIDATION,
  REVIEW_ERROR_HANDLING).
* Engineering and numerical integrity — methods, equations, units, signs, coordinate conventions, where applicable
  (REVIEW_ENGINEERING_CALCULATIONS).
* Structure and dependencies — placement, coupling, and data flow the change introduces (REVIEW_STRUCTURE,
  REVIEW_DATA_FLOW, REVIEW_DEPENDENCIES).
* Code quality — duplication, unnecessary abstraction, avoidable complexity, and performance where it plausibly
  matters (REVIEW_DUPLICATION, REVIEW_SIMPLIFICATION, REVIEW_PERFORMANCE).
* Tests — whether the change is covered, whether the tests would fail without it, edge and regression coverage
  (REVIEW_TESTS).
* Documentation — whether affected docs, comments, or docstrings remain accurate (REVIEW_DOC_GAPS).

Do not force every lens onto a trivial change.

---

## Change-Specific Concerns — REVIEW_CHANGE

Beyond the dimension lenses, evaluate what is specific to reviewing a change:

* Intent adherence — does the change accomplish its stated purpose, no more and no less?
* Scope discipline — does the diff include opportunistic refactoring, unrelated cleanup, renaming, or formatting
  churn beyond what the change requires?
* Regression risk — could the change break existing behavior on paths it touches or shares logic with?
* Call-site completeness — for a renamed, moved, or signature-changed function, class, or module, is every caller
  and consumer updated or intentionally preserved?
* Compatibility — are shared interfaces, configuration, formats, exports, or persisted data affected, and handled?
* Completeness — is the change internally complete, or does it leave a half-applied edit, an unhandled case, or a
  stranded reference?

---

## Verification — REVIEW_CHANGE

Where feasible and non-destructive:

* run the targeted tests for the changed behavior;
* run the affected module's tests, and lint or type-check where the repository defines them;
* confirm that any test the change adds would fail without the change.

Record exact commands and actual results. If a check cannot be run, say so and mark the affected finding as limited
or unverified. Do not repeat a reported result without running it.

---

## Severity and Disposition — REVIEW_CHANGE

Classify each finding as:

* critical — the change is unsafe, materially incorrect, or cannot be accepted;
* important — a correction is needed before merge;
* minor — a bounded issue that does not block acceptance;
* optional — an improvement not required for acceptance.

Assign a Confidence (high / medium / low) and a Disposition (correct before merge / investigate before merge / may
correct later / accept as-is / revert / separately scope).

Do not inflate stylistic preferences into acceptance blockers.

---

## Output Format — REVIEW_CHANGE

### 1. Review Scope

* Change-set basis:
* Branch / commit or range:
* Files touched:
* Stated intent (or none):
* Working-tree state:
* Review limitations:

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

* Review the change, not the whole file it sits in.
* Do not modify code during the review.
* Judge against the change's stated intent and repository standards, not a reconstructed or preferred design.
* Verify claims against repository evidence; do not trust the change description.
* Separate findings about the change from pre-existing adjacent issues.
* Trace call sites and consumers before assuming an internal change is isolated.
* Do not treat passing tests as sufficient when they do not exercise the change.
* Do not inflate stylistic preferences into blockers.
* Report exact commands and actual results; be explicit when verification is limited.
* Do not commit, push, merge, revert, or modify files unless explicitly instructed after the review.

Write all output to a file. Do not respond in the chat pane.
