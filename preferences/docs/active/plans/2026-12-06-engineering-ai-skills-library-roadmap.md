# Engineering AI Skills Library — Workstream Roadmap

Date: 2026-12-06
Status: Planning; implementation not started.
Scope: Project-agnostic AI skills for Python development and general engineering work.
Canonical repository: C:\__PROJECTS\Scripts\Python\shared

## 1. Purpose and authority

Build a personalized, reusable, provider-neutral skills library that improves consistency, quality and efficiency across the owner's engineering projects. The library must reflect how the owner actually works, not generic Python advice alone. It should support engineering analysis, spreadsheets, GIS, software, AI-assisted development, interfaces and deliverables.

This is a workstream-specific roadmap, not a replacement for the repository-wide ROADMAP.md. The companion [task-specific TODO](../todo/engineering-ai-skills-library-TODO.md) tracks execution. The [original investigation](2026-12-06-engineering-ai-skills-library-investigation-and-roadmap.md) is the evidence baseline and retains the complete original 56-candidate inventory. This roadmap records the subsequent direction established in conversation and supersedes the original investigation's preliminary priorities only where stated here.

Follow the applicable shared rules, existing project authority, documentation standard, and owner directions. Formal engineering workflow remains OFF unless explicitly activated. Preserve existing prompt identifiers, canonical source/generated-output contracts, user work and project-specific exceptions. No mass conversion of existing repositories is authorized.

## 2. Investigation findings and context

The owner requested a review of prior development chats and a detailed read-only investigation of the laptop portfolio at C:\__PROJECTS\Scripts\Python and engineering projects under C:\__PROJECTS.

The investigation found:
- Existing canonical prompts already cover orientation, engineering review, defect investigation, planning, controlled implementation, change review, verification, testing, documentation and handoffs. Adapt rather than duplicate.
- CoastalProjectsAudit/PROJECT_PORTFOLIO_AUDIT.md documents overlapping capabilities, ownership and historical salvage/archive decisions. Recheck current owners before reuse; do not reopen dispositions without need.
- Software serves an engineering-analysis-first workflow: ingestion and validation → calculations → independent engineering QA → spreadsheets, GIS, plots and reports → decisions.
- 1,113 Excel files and 2,077 CSV files were inventoried in nine sampled engineering project directories. These include revisions/copies, not unique models. Monitoring workbooks have common sheet structures, and C:\__PROJECTS\TableTemplates contains reusable Word engineering tables.
- Projects include Annual_Monitoring, beachfill, BMAP_SCAN, BeachProfileDB_Full, ProjectMonitoringAnalysis, Profile_Analysis, coastal_plots, ShorelineExtractor, CWMS PreProcessor, FDR Screening Tool, USGS_Fetch, CodeCheck and FileFolderManager. PowerShell Project Backup provides transferable UI and safety examples.
- Runtime and dependency constraints vary (including CWMS Jython 2.7, Python 3.11+ standalone utilities, and newer Python packages). A generic skill must honor the actual project environment and testing authorization.
- Investigation was portfolio-level, not exhaustive source audit. Existing workbook formula/chart/macro/style QA and provider-specific skill mechanisms were not comprehensively verified. Full details and limitations are in the original investigation.

The owner values independent technical judgment, consistent recommendations, incremental work, minimal sufficient scope, reusable components, provenance, engineering validation separate from software test success, concise decision-oriented communication and continuity across AI sessions. Preserve accepted decisions unless evidence or explicit direction warrants change.

## 3. Explicit owner requirements established after the investigation

### D-01 — Questionnaire-driven skill development (library-wide, mandatory)

Before developing each skill, investigate existing implementations and established preferences, then ask the owner a series of multiple-choice questions covering all material topics that will define the skill. Use the accepted answers to develop the skill. This applies across the board, not only to UI skills.

The questionnaire is a preference and engineering decision elicitation process, not a knowledge quiz. Do not invent owner preferences or silently adopt the assistant's recommendations. Do not repeatedly ask questions that are already settled; explicitly reuse and confirm applicable decisions where needed. Cover settled topics in the decision mapping even if they need no new question. Identify unresolved conflicts and technical constraints.

Recommended implementation, pending detailed Phase 0 acceptance:
- Present manageable groups of approximately 5–10 questions, using numbered choices; adapt batch size to complexity.
- Offer a technically justified recommendation with tradeoffs; allow accept-all-recommended plus exceptions, custom answers, no preference and project-dependent choices.
- Use visual comparisons for UI, spreadsheet, chart and report appearance when helpful.
- Classify accepted decisions as mandatory standard, preferred default or developer discretion. Distinguish existing policy from new preferences and owner decisions from recommendations.
- Keep a persistent Engineering Preferences and Decisions Register with stable decision IDs, source/date, scope, status, rationale, exceptions and related skills. Its exact location/schema are Phase 0 design decisions.
- Resolve conflicting answers and verify that every material skill topic is covered before drafting. Present the resulting skill for owner acceptance, then pilot, validate and publish.
- Scale procedure to the task; do not turn routine use of an accepted skill into a fresh questionnaire. For later revisions ask only about new or materially affected decisions.

### D-02 — Terminal user interface design (high priority)

The owner explicitly wants a skill/prompt for terminal user interface development principles, establishing a common design and style applicable across projects. Typical programs use interactive menu-based interfaces with question sequences selected by menu choice: input/output files, analysis parameters, numerical values, yes/no confirmations and similar selections. Formatted terminal tables during execution are frequent and important. The owner uses standard Python sometimes, and sometimes Rich, Questionary or Textual. Occasional browser-based GUIs also need standards.

Move terminal interface design into the early development tranche rather than waiting for the original Phase 5. The exact palette, layout and library choices are NOT yet approved. A common design standard should work across libraries; do not force migration of existing applications. Browser-based UI is complementary, with its own relevant decisions and later priority unless the owner directs otherwise.

### D-03 — Preserve and phase the backlog

Do not create all candidate skills immediately. Phase in skills individually or in small related groups, pilot on real work and consolidate overlaps. Preserve the complete historical inventory while allowing a smaller final library.

## 4. Architecture direction (proposed)

Separate always-applicable rules, project-specific authority, reusable task prompts, selectively loaded skills, templates, deterministic scripts and technical references. Maintain one canonical source wherever practical; verify supported provider-specific adapters or generated artifacts before implementation. Do not duplicate policies inside skill files or globally preload the entire library.

Potential layout: shared/skills/<skill-name>/SKILL.md plus references/, examples/ and scripts/ only where justified; a concise skill index and discovery guide. The actual layout must first be reconciled with existing skills and adapters (including any setup-doc-structure capability referenced by DOC_STRUCTURE.md), existing global configuration and canonical prompt generation. No provider integration or install mechanism has yet been approved.

Skills should state name, purpose, triggers, exclusions, required inputs, governing authority, procedural steps, safeguards, output contracts, verification and stopping criteria. Project paths and engineering constants belong in project configuration or references, not the generic skill.

## 5. Revised phased roadmap

The original 56 candidates and phase assignments remain the baseline inventory. The following sequence is a prioritization overlay reflecting later owner direction, not a new fixed skill count. UI candidates may be consolidated or split after detailed design. Track explicit dispositions and dependencies during Phase 0.

| Phase | Focus | Direction |
| --- | --- | --- |
| 0 | Foundation and consolidation | Reconcile existing skills/prompts/policies, define skill and questionnaire standards, establish preference register, verify cross-agent access and pilot strategy. |
| 1A | AI development efficiency | project-orientation, context-efficiency, cross-repo-capability-discovery, task-scoping, implementation-prompt-builder, agent-response-review, session-handoff. |
| 1B | Terminal UI design (elevated) | Dedicated source/interface investigation, questionnaire, common visual/interaction standards, table/progress conventions, pilot and targeted reuse. Treat as a coequal early workstream; exact sequencing relative to 1A is an owner decision. |
| 2 | Spreadsheet engineering | Workbook design, audit, safe updates, Excel/Python integration, reconciliation, table/chart design and template-aware deliverables. |
| 3 | Software development and verification | Adapt existing reviews/plans; controlled refactors, reusable library extraction, debugging, performance, regression, integrity, Git and docs. |
| 4 | Engineering analysis and data | Numerical validation, independent calculation checks, scenarios/sensitivity, provenance, GIS, survey, time series and external data. |
| 5 | Operational usability and deliverables | Remaining interface/CLI/logging work not addressed in 1B, safe file operations, reports, engineering visualization and deliverable QA; complementary browser UI as justified. |
| 6 | Conditional remaining capabilities | Configuration, environment/deployment, decision assessment, calculation migration, data extraction, spatial-temporal analysis, batch processing, briefings, release and portfolio management, knowledge capture and remaining workflow needs. |

Review order as real projects provide opportunities. Retain completed work; do not repeat the full investigation. Phase 0 is the next planned task; no substantive skill development has been authorized or begun.

## 6. Dedicated terminal UI workstream

### Scope and design intent

Define one recognizable design language with library-independent visual and behavioral conventions. Separate presentation and interaction from domain calculations. Prefer the simplest adequate interface. CLI flags and scriptability may coexist with interactive menus; full-screen TUI or browser GUI is appropriate only when it adds material value.

Initial candidate family (subject to consolidation):
- terminal-ui-design: umbrella design and implementation skill.
- interactive-workflow-design: menu navigation, questionnaire logic and validation.
- terminal-table-design: formatted engineering and operational tables.
- cli-design: noninteractive flags, help, exit behavior and automation.
- progress-and-logging: operator feedback and diagnostic logs.
- web-ui-design: complementary browser-based interfaces.

The earlier interface-design-system candidate may be absorbed into the umbrella or retained as a reference. Do not silently count overlapping names as separate required skills.

### Investigation targets

Prioritize Annual_Monitoring, ProjectMonitoringAnalysis, beachfill, Profile_Analysis, BMAP_SCAN, ShorelineExtractor, USGS_Fetch, CodeCheck, FileFolderManager, FDR Screening Tool and transferable Project Backup Utility conventions. Inspect actual relevant UI code, styles, dependencies, menu/question examples, terminal tables, logs, settings and screenshots if available. Locate reusable components and inconsistencies; distinguish verified behavior from documentation or prior recollection.

### Questionnaire coverage

| Topic | Decisions to elicit or reuse |
| --- | --- |
| Visual identity | Banners, title/subtitle, palette, backgrounds, accents, typography, capitalization, separators, spacing, density, width. |
| Main/submenus | Numeric or other selections, grouping, descriptions, session context, hierarchy, breadcrumbs, back/help/quit. |
| Question sequences | Required then optional groups, branch behavior, prompt notation, default display, invalid input retry, skip/restart. |
| Selection | Single/multi choices, ranges, comma lists, all, checkboxes and keyboard controls. |
| Paths | File/folder dialogs, manual fallback, remembered paths, patterns, validation, output destinations and overwrite rules. |
| Numerical inputs | Units, precision, bounds, validation, default and blank semantics. |
| Confirmation and safety | Y/n or y/N, execution preview, destructive operations, cancellation and Ctrl+C/EOF. |
| Terminal tables | Header/background/borders, row shading, alignment, column sizing, units, separators, precision, negative/missing/zero values, totals, sorting. |
| Large datasets | Truncation, pagination, scrolling, filtering, summaries and export. |
| Progress and logs | Stage labels, real progress percentage versus indeterminate state, elapsed/rate/counts, warnings/errors, log levels and final summary. |
| Screen behavior | Clear versus preserve scrollback, redraw, resize, non-TTY and color fallback, accessibility. |
| Persistence | Saved configurations, last-used paths/settings, reuse and reset. |
| Architecture | Standard Python, Rich, Questionary, Textual, dependencies, adapters, testability and headless/scripted behavior. |
| Browser UI | Navigation, controls, tables/plots, layout, responsiveness, consistent visual identity and when browser UI is justified. |

Previous chat mockups used muted teal title banners, cyan headings, charcoal table headers and subtle alternating dark rows, based partly on Project Backup. These are candidate concepts only. Right-aligned numerical fields, explicit units, thousands separators, distinguished negative values, missing versus zero, clear totals and non-color-only status cues were proposed; engineering accuracy and project conventions govern precision. The owner must approve preferences via the questionnaire.

Previous chat also proposed standard Python for simple/minimal-dependency tools; Rich for tables/progress; Questionary for prompts; Rich + Questionary as a possible typical combination; Textual for full-screen needs; browser GUI for complex interactive visualization. These are technical starting points, not mandatory library choices. Verify compatibility before recommending implementation.

### Stages

TUI-1 inventory and targeted source assessment; TUI-2 identify recurring patterns, existing components and inconsistencies; TUI-3 structured preference questionnaire and decision capture; TUI-4 visual/interaction mockups and owner acceptance; TUI-5 develop canonical skill plus selectively loaded references/examples; TUI-6 pilot and cross-project verification; TUI-7 extract a shared Python interface toolkit only if demonstrated reuse justifies it; TUI-8 develop complementary browser UI standards at appropriate priority.

Potential future toolkit: theme, banners, menus, prompts, file_dialogs, validation, tables, progress, messages, summaries. Avoid speculative abstraction or new dependencies until accepted standard and source assessment support them.

## 7. Spreadsheet and engineering deliverable workstream

Preserve early priority. Develop preference questionnaires for workbook types (calculation, register, scenario, reporting, operational planning, executive briefing), sheet organization, formulas and traceability, inputs/outputs, precision/units, styling, tables, charts, validation, safe modification, templates, Excel/Python integration and print/useability. Separate generic presentation choices from numerical and engineering correctness. Reuse existing workbook and Word templates before creating new designs; confirm actual formulas, macros, links and preservation requirements with appropriate tools.

## 8. Acceptance and maintenance

Each skill: evidence → questionnaire and accepted decisions → draft → owner review → representative pilot and cross-project check → accepted publication. Verify no redundant canonical sources, no scope expansion, correct applicable project authority, and tangible improvements in quality/efficiency. Report actual verification and unrun checks. Keep decision register and index current. Merge or retire unnecessary skills; add automation only after manual workflow demonstrates value.

Potential future tools remain deferred: cross-repository capability index, workbook inspector, template catalog, skill index/validator, project initialization and project dashboard. Reconcile with existing shared roadmap before creating anything.

## 9. Future-session start

Read this roadmap, the companion TODO, the original investigation and applicable shared rules/index. Reconcile live repository state with these documents; do not rely on chat memory as sole authority. Begin with the first uncompleted Phase 0 task. Do not immediately generate skill files, questionnaires for every candidate, migrate UI code or run unauthorized tools. Obtain acceptance for the foundation and the first skill/workstream scope before substantive implementation.

End of roadmap.
