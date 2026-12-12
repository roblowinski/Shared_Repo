# Engineering AI Skills Library — Task-Specific TODO

Created: 2026-12-06
Status: Phase 0 assessment underway; Questionnaire 01 decisions accepted; substantive skill development not started.
Canonical repo: C:\__PROJECTS\Scripts\Python\shared
Formal engineering workflow: OFF unless explicitly activated.

## Authority and source documents

- [Workstream roadmap](../plans/2026-12-06-engineering-ai-skills-library-roadmap.md): current direction, owner requirements, revised priorities and phased implementation.
- [Investigation and original candidate inventory](../plans/2026-12-06-engineering-ai-skills-library-investigation-and-roadmap.md): detailed evidence and 56 original candidates.
- [Repository TODO](TODO.md): authoritative shared-repository work tracker; this file is the detailed task-specific companion, not a replacement.
- [Shared roadmap](../../../ROADMAP.md), [README](../../../README.md), [documentation standard](../../../documentation/DOC_STRUCTURE.md), applicable [rules](../../../rules/) and [canonical prompt library](../../../ai_prompt_library/).

The latest explicit owner directions are: questionnaire-driven development for every skill; high priority for common terminal UI design standards; gradual implementation of project-agnostic skills; reuse existing resources. Visual preferences, library choices and final skill packaging are not yet accepted.

## Completed — investigation and planning

- [x] H-01 — Review available historical project and AI collaboration context.
- [x] H-02 — Inspect laptop Python portfolio, shared infrastructure and representative engineering project documents/data.
- [x] H-03 — Identify existing prompt overlap, cross-repository reuse opportunities and spreadsheet/deliverable needs.
- [x] H-04 — Save detailed investigation and original 56-candidate phased plan.
- [x] H-05 — Capture subsequent owner directions on early TUI standards and library-wide multiple-choice questionnaires in dedicated workstream roadmap and TODO.

Historical review is not exhaustive; source-level UI investigation, comprehensive workbook QA and provider capability verification remain outstanding. Do not repeat completed portfolio discovery without a specific need.

## Active — Phase 0: foundation and consolidation

Progress 2026-12-08: P0-01 repository assessment and P0-02 proposed reconciliation completed in chat; retain open checkboxes until evidence and candidate mapping are persisted. P0-03 owner methodology decisions are recorded in [Questionnaire 01 decisions](../specs/2026-12-08-skill-development-questionnaire-01-decisions.md). P0-04 is complete: accepted register created at [preferences/README.md](../../../preferences/README.md) with all 20 decisions from Questionnaires 01 and 02. P0-05 is next. P0-05 through P0-08 remain open; Terminal UI is the owner-selected first substantive skill.

- [ ] P0-01 — **Resume and reconcile repository state.** Read the three workstream documents and applicable shared rules/index; inspect Git working state, existing skills, templates and agent adapters as authorized. Check for changes since the investigation. Protect uncommitted work. Identify repository authority and constraints; do not reopen settled decisions.
- [ ] P0-02 — **Reconcile existing resources.** Map original candidates to canonical prompts, existing skills, policy, templates and tooling. Identify adapt/extend/new/merge/defer dispositions. Inspect detailed prompt content only as needed. Preserve generated prompt contracts and reconcile with existing continuity/scaffolder work.
- [x] P0-03 — **Define questionnaire-driven skill development procedure.** Establish repeatable topic coverage, question grouping, numbered answers, recommendations/tradeoffs, custom and project-dependent choices, accept-recommendations-with-exceptions, decision classifications and conflict handling. Reuse previously accepted answers instead of asking again; record coverage and unresolved topics. Owner input is mandatory for skill design, not for routine invocation of accepted skills.
- [x] P0-04 — **Define preference/decision register.** Propose location, schema, stable IDs, source/date, scope, rationale, status, exceptions, affected skills and revision rules. Seed only verified owner decisions; mark recommendations/proposals separately. Avoid duplicating standing policies and project-specific authority.
- [ ] P0-05 — **Define skill standard and packaging.** Inspect actual existing skill conventions and verify provider support for Codex, Claude Code and ChatGPT. Establish canonical content, discovery/index, triggers, required inputs, workflows, references, outputs, verification and stopping criteria. Recommend lightweight adapters where appropriate; do not assume a specific installation mechanism or modify global configuration yet.
- [ ] P0-06 — **Reconcile roadmap and implementation backlog.** Preserve all original candidate dispositions, elevate TUI to early development, resolve overlaps and propose an initial skill set and sequence. Consider 1A AI workflow and 1B TUI as early workstreams; confirm exact sequence with owner.
- [ ] P0-07 — **Establish pilot and acceptance method.** Select representative tasks from different repositories and non-code engineering work. Define proportionate quality/efficiency measures and validation authorization. Avoid unnecessary bureaucracy.
- [ ] P0-08 — **Owner acceptance gate.** Present Phase 0 findings, proposed standards, register structure, backlog and initial implementation scope. Obtain acceptance before creating substantive skills or changing shared infrastructure. Update task status and document decisions.

Phase 0 exit criterion: accepted foundation and prioritized scope, with no unresolved material conflicts with existing shared authority. No blanket authorization for all subsequent phases.

## Early workstream — Phase 1A: AI development efficiency

- [ ] A-01 — Investigate/reconcile project-orientation and context-efficiency.
- [ ] A-02 — Investigate/reconcile cross-repo-capability-discovery.
- [ ] A-03 — Investigate/reconcile task-scoping and implementation-prompt-builder.
- [ ] A-04 — Investigate/reconcile agent-response-review and session-handoff.
- [ ] A-05 — For each skill/group, complete the owner questionnaire and decision mapping, draft and review, pilot on real tasks, verify cross-project suitability, obtain acceptance and publish.
- [ ] A-06 — Evaluate redundant context reads, correction cycles, scope adherence and handoff continuity; refine only where evidence warrants.

Existing prompt foundations include REPO_STATUS_REPORT, INVESTIGATE_DEFECT, PLAN_IMPLEMENTATION, IMPLEMENT_APPROVED_PLAN, VERIFY_IMPLEMENTATION, REVIEW_CHANGE and HANDOFF_GENERATE/RECEIVE variants. Inspect their actual text before creating overlapping content.

## Early workstream — Phase 1B: Terminal UI design (high priority)

- [ ] TUI-01 — **Inventory actual interfaces.** Sample Annual_Monitoring, ProjectMonitoringAnalysis, beachfill, Profile_Analysis, BMAP_SCAN, ShorelineExtractor, USGS_Fetch, CodeCheck, FileFolderManager, FDR Screening Tool and transferable Project Backup conventions. Inspect relevant code and UI dependencies, not entire repos.
- [ ] TUI-02 — **Identify design and reuse patterns.** Record menu structure, question flow, file dialogs, validation, terminal tables, colors, progress, logging, persistence and navigation; identify inconsistencies and reusable code. Separate existing observed behavior from preference assumptions.
- [ ] TUI-03 — **Owner multiple-choice questionnaire.** Cover all material topics in the roadmap's TUI coverage table. Ask manageable numbered groups, offer technical recommendations, use side-by-side visual mockups for appearance, and capture mandatory/default/discretion decisions. Explicitly include interactive menus with branching questions, input/output selection, analysis parameters, yes/no confirmations, and formatted terminal results.
- [ ] TUI-04 — **Approve visual and interaction standard.** Reconcile answers, resolve conflicts, present representative menu, questionnaire, table, progress/status and execution-summary mockups. Capture accepted decisions before implementation. Teal/cyan/charcoal styling is a candidate concept, not an approved cross-project palette.
- [ ] TUI-05 — **Develop skill and references.** Define umbrella terminal-ui-design and decide whether interactive-workflow-design, terminal-table-design, cli-design, progress-and-logging and interface-design-system are separate skills or references. Keep standards library-independent; provide examples only where useful.
- [ ] TUI-06 — **Pilot and cross-project verify.** Select bounded applications/tasks, test typical and invalid input, navigation/cancellation, table formatting, terminal resizing, non-TTY behavior, dependency compatibility and accessibility as applicable. Preserve application calculations and accepted workflows.
- [ ] TUI-07 — **Consider reusable toolkit.** Only after accepted standards and demonstrated reuse, assess shared theme/menu/prompt/dialog/table/progress/message/summary components. Do not automatically create a package or convert existing apps.
- [ ] TUI-08 — **Complementary browser UI.** Investigate occasional browser GUIs; questionnaire for layout, navigation, controls, visual consistency and responsiveness. Develop when justified; do not force terminal conventions onto browser applications.

Library choices remain open: standard Python, Rich, Questionary, Textual or combinations, with browser GUI where appropriate. Rich + Questionary was an assistant recommendation for typical applications, not an owner mandate.

## Phase 2 — Spreadsheet engineering

- [ ] XLS-01 — Inventory representative calculation, register, scenario, reporting, survey-planning and briefing workbooks and Word table templates; avoid broad repeat scans.
- [ ] XLS-02 — Establish questionnaire coverage: worksheet structure, formula/input conventions, units/precision, styles, tables/charts, validation, print layout, safe modification and Excel/Python integration.
- [ ] XLS-03 — Prioritize workbook design, workbook audit, safe updates, reconciliation and template-aware deliverables; reconcile other spreadsheet candidates.
- [ ] XLS-04 — Capture accepted preferences; draft, review, pilot on disposable copies and verify across distinct workbook types.
- [ ] XLS-05 — Publish accepted skills; consider deterministic workbook inspection tooling only when manual workflows demonstrate need.

## Deferred phases (retain in roadmap)

- [ ] P3 — Software development and verification.
- [ ] P4 — Engineering analysis and data workflows.
- [ ] P5 — Remaining operational usability and technical deliverables.
- [ ] P6 — Conditional remaining capabilities and automation.

All deferred skill development must follow the same owner questionnaire and acceptance process. Use original investigation inventory for candidate details; do not create redundant skills merely to satisfy a count.

## Repeated skill-level acceptance checklist

For every individual skill or coherent related group:
- [ ] Relevant existing sources and accepted decisions inspected.
- [ ] Scope and material questionnaire topics established.
- [ ] Owner answers recorded and conflicts resolved; settled answers reused.
- [ ] Draft reflects accepted decisions, technical constraints and applicable policies.
- [ ] Owner reviews and accepts proposed content.
- [ ] Representative pilot and cross-project checks completed as authorized; limitations disclosed.
- [ ] Canonical publication and index/decision register updates verified.
- [ ] Further enhancements deferred unless evidence establishes material benefit.

## Future-session handoff

Suggested startup message:

> Resume the Engineering AI Skills Library workstream at C:\__PROJECTS\Scripts\Python\shared. Read docs/active/plans/2026-12-06-engineering-ai-skills-library-roadmap.md, docs/active/todo/engineering-ai-skills-library-TODO.md and the original investigation-and-roadmap document. Inspect applicable shared rules, current repository state and existing skills/prompt index. Formal engineering workflow is OFF. Start with P0-01 and proceed with Phase 0 assessment, preserving existing work. Questionnaire-driven owner preference elicitation is mandatory for all skill development; terminal UI standards are a high-priority early workstream. Do not implement substantive skills, alter global configuration or run unauthorized validation before the relevant scope and decisions are accepted. Report what is verified and what remains open.

Current stopping point: planning documentation only. No skills, decision register, provider adapters or toolkit have been implemented. No project tests/builds, installs, migrations or Git commits were authorized by the documentation task.

End of task-specific TODO.
