# Engineering AI Skills Library — Questionnaire 01 decisions

Date: 2026-12-08
Status: Owner answers accepted; overall Phase 0 foundation not yet accepted.
Source: Owner's explicit submission of Skill Development Methodology Questionnaire 01 in the Skill Development conversation.
Related: [workstream roadmap](../plans/2026-12-06-engineering-ai-skills-library-roadmap.md), [task tracker](../todo/engineering-ai-skills-library-TODO.md).

## Accepted answers

| ID | Question | Selected answer |
| --- | --- | --- |
| SDM-01 | Questionnaire delivery | B. Groups of 5–10 related questions |
| SDM-02 | Technical recommendations | A. Recommend an answer for every question |
| SDM-03 | Response efficiency | B. Accept all recommendations and identify exceptions, or answer individually |
| SDM-04 | Previously established decisions | B. Automatically reuse them and identify applicable decisions |
| SDM-05 | Visual examples | B. When appearance or behavior is materially affected |
| SDM-06 | Questionnaire completeness | B. Resolve all material decisions; leave immaterial details to developer discretion |
| SDM-07 | Decision classifications | B. Mandatory standard, preferred default or developer discretion |
| SDM-08 | Skill approval | C. After written review and successful pilots across substantially different tasks |
| SDM-09 | Future skill revisions | B. Ask only about new or materially affected decisions |
| SDM-10 | First substantive skill | B. Terminal UI design |

Additional requirements: None.

SDM-02 differs from the assistant's recommendation in Questionnaire 01. The owner's explicit selection controls: every question must include a recommended answer, with relevant technical rationale/tradeoffs. Do not manufacture certainty where choices are subjective; distinguish preference-based recommendations from technical requirements.

SDM-01 through SDM-09 govern development of every skill, including future revisions as applicable. SDM-10 determines the initial implementation order; it is not approval to implement any particular UI design or library. These are accepted methodology decisions, not approval of the complete Phase 0 architecture or candidate reconciliation.

## Operational interpretation

1. Investigate relevant existing implementations, canonical rules, prompts, templates, skills and accepted preferences.
2. Define the scope and activation/exclusion boundaries of the skill; identify material topics and map them to existing decisions or unresolved questions.
3. Present numbered multiple-choice questions in groups of 5–10 related items, with a recommended answer for every item and relevant tradeoffs. Permit individual answers, bulk acceptance of recommendations with exceptions, and custom/project-dependent answers when appropriate. Provide visual examples when appearance or behavior is materially affected.
4. Automatically reuse and identify applicable accepted decisions. Resolve material conflicts rather than silently override policy or technical requirements. Resolve all material decisions before drafting; leave immaterial details to developer discretion.
5. Record decisions, rationale, scope, exceptions and status; distinguish mandatory standards, preferred defaults and developer discretion.
6. Draft the skill and only necessary supporting references/examples. Obtain written owner review.
7. Pilot on substantially different representative tasks, with authorized validation. A proposed minimum is two distinct tasks; the precise pilot protocol remains P0-07 work. Do not equate a successful pilot with owner acceptance.
8. Obtain final acceptance and publish the canonical skill; update only affected decisions and references for later revisions.

This is a methodology decision record pending incorporation into the planned centralized preference register (P0-04). Preserve these IDs and original answers when migrating; do not create competing permanent records. No substantive skill or global agent configuration has been changed.

## Remaining foundation decisions

P0-04 register location/schema and revision rules; P0-05 packaging and provider-specific access; P0-06 final candidate dispositions and sequencing after TUI; P0-07 pilot/acceptance criteria; P0-08 overall owner acceptance. The owner has not approved the proposed 56-candidate dispositions merely by answering this questionnaire.

End of questionnaire decision record.
