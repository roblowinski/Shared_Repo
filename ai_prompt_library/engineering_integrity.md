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
