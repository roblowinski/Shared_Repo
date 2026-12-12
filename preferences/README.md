# Engineering Preferences and Decisions Register

Status: Active register design accepted 2026-12-08 (Questionnaire 02).
Canonical location: shared/preferences/.

This register contains explicitly accepted cross-project owner preferences and design decisions. It complements, but does not replace, mandatory shared rules, project-specific authority, or the skill library. It does not authorize implementation, tool execution, or project changes.

## Subject index

| Subject | File | Decision IDs |
| --- | --- | --- |
| Skill development methodology | [skill-development.md](skill-development.md) | SDM-01–SDM-10 |
| Register governance | [register-governance.md](register-governance.md) | REG-001–REG-010 |

Create further subject files only when their first decisions are accepted. Terminal UI is the first substantive skill workstream; its preferences remain to be elicited.

## Record and maintenance conventions

The accepted design is defined in [register-governance.md](register-governance.md). Use permanent subject-specific IDs, never recycle them, and preserve existing IDs even when their historical numbering differs from new IDs. A subject file records accepted decision, classification, scope and source/date; add rationale and exceptions where material. Active decisions are the default status unless explicitly superseded or retired. Identify related skills when established. Use concise revision entries to preserve previous decisions, effective dates, and owner authorization. Do not infer acceptance from observed behavior or assistant recommendations.

Classification meanings:
- Mandatory standard: required within its stated scope; an exception requires owner approval and must comply with controlling authority.
- Preferred default: apply normally, with justified departures consistent with applicable project authority.
- Developer discretion: the agent chooses a technically appropriate approach within controlling requirements.

Load only relevant subject files. Skills reference applicable IDs and express necessary operational instructions; resolve any inconsistency with the canonical decision before applying it. Record a changed preference once, assess affected skills, and propose targeted updates. Existing project implementations are not automatically changed. Maintain this Markdown register directly; automation is deferred.

Questionnaire 01's [original decision record](../docs/active/specs/2026-12-08-skill-development-questionnaire-01-decisions.md) is retained as historical evidence, not a competing active register. Questionnaire 02 answers are preserved in the governance file itself.

## Revision history

2026-12-08 — Initial register created from explicitly accepted Questionnaire 01 and 02 decisions. No inferred UI, spreadsheet, or other design preferences seeded.
