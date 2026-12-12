# Engineering AI Skills Library — Investigation and Roadmap

Date: 2026-12-06
Status: Investigation complete; proposed roadmap pending owner acceptance.
Canonical home: `C:\__PROJECTS\Scripts\Python\shared`
Scope: Project-agnostic skills for Python development, engineering analysis, deliverables, AI collaboration and productivity.
Formal engineering workflow: OFF unless explicitly activated; mandatory safeguards remain applicable.

## 1. Executive summary

Develop a personalized, provider-neutral engineering skills library within the existing shared repository, rather than a competing source of authority. Skills should support the complete engineering workflow, not merely code generation. The investigation combined historical development conversations and summaries with read-only laptop inspection of shared standards, repository inventories, selected README/design/configuration documents, an existing coastal portfolio audit, engineering project file inventories and representative Excel workbook structures.

Key findings:
- The existing prompt library already provides substantial coverage of software engineering reviews, planning, debugging, verification and handoffs. Adapt these resources rather than recreate them.
- Spreadsheet engineering is a primary capability: 1,113 workbook files were identified across nine sampled engineering project directories. Existing workbook and Word table conventions should be reused.
- Cross-repository capability discovery has particularly high value given documented overlap among coastal applications.
- The user's development style is engineering-analysis-first, with software automating and institutionalizing established practices.
- Skills should cover reproducible data processing, independent engineering checks, scenario comparison, GIS and time series, analyst-facing interfaces and technical deliverables.
- Introduce skills gradually, pilot them on real work, and retain only those that demonstrably improve consistency, reliability or efficiency.

## 2. Historical working-style assessment

The initial chat-history assessment considered Annual_Monitoring, BMAP_SCAN/Profile Data Organizer, ShorelineExtractor and its analysis workflows, Beach Profile Database, CWMS PreProcessor, FDR Screening Tool, USGS_Fetch, CodeCheck, FileFolderManager, shared standards, and the PowerShell Project Backup utility. The latter is included because its usability and safety patterns transfer to Python. Evidence for older projects is less comprehensive; not every original conversation was retrieved.

### Engineering and decision-making

| Preference | Observed pattern |
| --- | --- |
| Independent judgment | Challenge questionable owner assumptions rather than automatically agree. |
| Decision consistency | Preserve recommendations unless evidence, changed conditions, material defects or explicit direction justify a change. |
| Engineering correctness | Prioritize numerical and physical validity over presentation. |
| Materiality and stopping | Stop when a defensible decision is supported; avoid immaterial precision and repeated investigations. |
| Evidence-based acceptance | Passing software tests does not establish engineering validity. |
| Scope discipline | Defer unrelated improvements; do not broaden an authorized task. |

### Software development

| Preference | Observed pattern |
| --- | --- |
| Incremental development | Develop, assess, test and accept bounded increments. |
| Separation of concerns | Separate calculations, ingestion, configuration, orchestration, interfaces and reporting. |
| Functional core first | Establish reliable processing before elaborate interfaces. |
| Reuse | Search existing functionality before implementing another version. |
| Project independence | General-purpose utilities should not depend on their originating engineering project. |
| Compatibility | Preserve accepted behavior during refactors unless changes are authorized. |
| Configurability | Avoid inappropriate hardcoding; validate settings. |
| Maintainability | Favor understandable, durable code over clever abstractions. |

### AI collaboration

| Preference | Observed pattern |
| --- | --- |
| Orientation before action | Inspect governing rules, files, decisions and current state before recommending edits. |
| Assessment before implementation | Establish actual causes and needs before changing code. |
| Continuity | Carry forward verified state and accepted decisions between sessions and agents. |
| Owner authority | Distinguish agreement with a recommendation from implementation authorization. |
| Concise communication | Provide decision-relevant evidence without excessive narrative. |
| Controlled delegation | Give Codex or other agents bounded implementation tasks and independently review their responses. |
| Honest verification | Never imply that files, tests or results were inspected when they were not. |
| Cross-agent consistency | Apply compatible practices across ChatGPT, Codex, Claude Code and other agents. |

### Interfaces and usability

Progressive disclosure (required settings first, optional settings later); sensible defaults; numbered selections and ranges; file/folder dialogs where useful; command preview before execution; consistent screens; meaningful units, progress, diagnostics and error messages; simplest sufficient interface. A command builder may eliminate the need for a full interactive application.

## 3. Existing shared infrastructure

Observed under the shared repository:

| Path | Purpose |
| --- | --- |
| rules/ | Mandatory engineering and collaboration policies |
| ai_prompt_library/ | Canonical hand-edited prompt categories |
| prompts/ | Generated combined library and cheat sheet, plus hand-authored guidance |
| documentation/ | Documentation structure and prompt standards |
| templates/ | Reusable project templates |
| scripts/ | Prompt generation, validation and supporting tooling |
| docs/active/ | Active audits, plans, reviews, specifications, journal and TODO material |
| ROADMAP.md | Existing future enhancements and adoption sequencing |
| USER_GUIDE.md | Shared resource adoption guidance |

The existing README establishes a source-to-generated contract: edit canonical prompt sources, regenerate outputs with the existing builder, review diffs and run authorized tests. The generated paths are imported by global Claude configuration and must not be casually changed. Existing roadmap provisions include repository-centered continuity, project-state files, session logs, agent adapters, initialization/validation tools and a possible dashboard. Skills must complement these, not create a competing continuity system.

### Existing prompt-to-skill mapping

| Candidate | Existing foundation |
| --- | --- |
| project-orientation | REPO_STATUS_REPORT |
| root-cause-debugging | INVESTIGATE_DEFECT |
| implementation-planning | PLAN_IMPLEMENTATION |
| controlled implementation | IMPLEMENT_APPROVED_PLAN |
| implementation acceptance | VERIFY_IMPLEMENTATION |
| git/change review | REVIEW_CHANGE |
| engineering-validation | REVIEW_ENGINEERING_CALCULATIONS |
| codebase-assessment | REVIEW_NO_REFACTOR, REVIEW_STRUCTURE, REVIEW_DATA_FLOW, REVIEW_DEPENDENCIES |
| performance-optimization | REVIEW_PERFORMANCE |
| test strategy | REVIEW_TESTS |
| reuse and simplification | REVIEW_DUPLICATION, REVIEW_SIMPLIFICATION, REVIEW_ABSTRACTION |
| data validity/error handling | REVIEW_VALIDATION, REVIEW_CORRECTNESS, REVIEW_ERROR_HANDLING |
| documentation-reconciliation | REVIEW_DOC_GAPS, GENERATE_DOC_UPDATES, REVIEW_DOC_SYNC |
| session-handoff | HANDOFF_GENERATE, HANDOFF_GENERATE_SHORT, HANDOFF_RECEIVE, HANDOFF_RECEIVE_SHORT |

The shared rules establish Python 3.13+ by default, Ruff with 88-character lines, Google-style docstrings, type hints, pytest, explicit authorization for development validation tools, minimal targeted edits, architectural preservation and independent technical judgment. Project-specific overrides apply: do not impose modern Python or pytest on legacy runtimes or other authorized configurations. These rules are not optional skills.

The existing prompt library also has an output-to-file convention. Phase 0 must explicitly distinguish that convention from ordinary skill invocation and preserve existing prompt behavior unless a change is authorized.

## 4. Python portfolio evidence

Directory inventory covered Coastal, CWMS, Riverine, Utilities, Testing and shared. Selected project documentation was read, not every source file. Archive, temp and synchronization copies were excluded from the detailed project-root inventory where identified.

| Project | Relevant capability |
| --- | --- |
| Annual_Monitoring | Configurable project/year analyses, report tables, results database, interactive menu, CSV and GIS outputs |
| beachfill | Survey comparisons, template quantities, optimization, constraints, scenarios, sensitivity, batch CSV, Excel and manifests |
| BeachProfileDB_Full | SQLAlchemy/database workflows, BMAP and ASCII import, GeoPackage, backup/restore, CLI/GUI |
| bmap_scan | Native binary and ASCII parsing, record identity, duplicate reconciliation, state, optional Excel, rollback and command builder |
| ShorelineExtractor | Projected spatial data, alongshore/offshore transformations, statistics, CSV/XLSX/shapefile/plots, interactive selection |
| coastal_plots | Portable plotting library with generic inputs and host-specific adapters outside the library |
| ProfilePlots | Standalone plotting, GUI and export workflows |
| Profile_Analysis | Structured profile calculations and reusable processing |
| ProjectMonitoringAnalysis | Analyst-facing workflow hub and repeatable/ad hoc analyses |
| ConstrTemplateCreator | Deterministic construction geometry, solvers and exports |
| ConceptualBeachRecovery | Conceptual model assumptions and scenario framing |
| ExtractXS_PDF / ExtractXS | Technical geometry extraction from PDFs, rasters and survey files; ExtractXS is documented as scaffolded |
| TideAnalysis | Water-level statistics and events |
| Fetch_NDBC | Environmental data acquisition and exports |
| CWMS/PreProcessor | DSS forecast time series, missing data recovery, interpolation, smoothing, stage/elevation conversion and reports; Jython 2.7 runtime |
| CWMS/FDR_Screening_Tool | Screening, configuration, spatial/DSS data and application UI |
| CWMS/Compare_Watersheds, LinkCheck, NAP_Delaware | Watershed and operational support; directory evidence only for some capabilities |
| Riverine/usgs_fetch | USGS retrieval and processing; pandas, requests, Excel, parquet, plotting, DSS |
| DSS_Pad | Hydrograph manipulation, diagnostics and visual QA |
| CodeCheck | Configurable quality analysis, linting, reporting, dry run, performance and interactive modes |
| DocstringTracker | Documentation coverage |
| FileFolderManager / FolderCompare | File comparison, backup, archive, reporting and performance |
| DocxExtract | Word-document extraction and automation |
| Hypack2Shape | Survey-to-GIS conversion |
| BMAP_FreeFormatMod, bmap_tools, FixBMAP_PointCount, ProfileVolumes, ProjectMonitoring, Monitoring_Tools, usace_coastal_db | Existing or legacy capabilities requiring authoritative ownership checks before reuse |

### Existing portfolio audit

Source: Coastal/CoastalProjectsAudit/PROJECT_PORTFOLIO_AUDIT.md (2026-05-01).
The audit identifies duplication in BMAP parsing, profile calculations, cut/fill, template analysis, monitoring/reporting, AAE, and exports. It assigns capability owners and documents mine-then-archive decisions and dependency/salvage checks. The historical audit names coastal_plots, ProfilePlots, beachfill, ConstrTemplateCreator, BeachProfileDB_Full, Profile_Analysis, Monitoring_Tools and ProjectMonitoringAnalysis among active owners at that time. Do not assume these dispositions are current without checking. No archive or deletion is proposed here.

A cross-repository capability-discovery skill should locate existing implementations, check authoritative ownership and dependencies, and determine whether to reuse, adapt or implement anew. This addresses a documented portfolio problem.

### Runtime and interface variation

Annual Monitoring uses a project/year TOML and supports scripted and interactive modes. ShorelineExtractor is documented as interactive-only, with numbered date selection, dialogs and optional run configuration. BMAP_SCAN supports Python 3.11+ and minimal core dependencies; openpyxl is optional, and its command builder previews and optionally launches the command. CWMS PreProcessor targets Jython 2.7. Other projects use Python 3.13/3.14. Skills must discover the actual interpreter, environment, dependency constraints and project-specific test policy rather than force uniform implementation.

## 5. Engineering project evidence

Inspected project roots under C:\__PROJECTS, including Manasquan, OceanCity, GE_Townsends, OakwoodBeach, Wildwoods, Sept2026_Storm, CoastalMonitoringAnalyses, Delran, NACCS, FEMA, GIS, TableTemplates and How_To. Engineering work includes coastal monitoring, nourishment design and construction, storm response, hydraulic/hydrologic modeling, GIS/CAD/survey processing, technical reports, data registers and reusable procedures.

### File inventory

Counts from recursive extension inventory; historical copies, revisions and potentially temporary files included. Counts are files, not unique analytical models.

| Project | Excel (XLS/XLSX/XLSM) | CSV |
| --- | ---: | ---: |
| Manasquan | 215 | 436 |
| Ocean City | 157 | 45 |
| Great Egg–Townsends | 255 | 248 |
| Oakwood Beach | 22 | 21 |
| Wildwoods | 443 | 1266 |
| September 2026 storm | 7 | 43 |
| Delran | 8 | 17 |
| NACCS | 3 | 1 |
| FEMA | 3 | 0 |
| Total | 1113 | 2077 |

The first four coastal projects alone contain 649 workbook files. Other observed formats include Word, PDF, CAD/DWG, shapefile, GeoPackage, ArcGIS project and DSS files. CoastalMonitoringAnalyses returned no matching files in the inventory; do not infer that it contains no useful project data.

### Spreadsheet uses and examples

| Use | Representative observed filenames |
| --- | --- |
| Quantity calculations | InitialQuantityEstimate.xlsx; QuantitiesPostStorm.xlsx |
| Independent verification | BD_AD_VolumeChecks.xlsx; BD-AD_VolCheck_SIC_Central.xlsx |
| Profile inventory | ManaMonitoringLines.xlsx; LudlamIslandProfiles.xlsx |
| Survey planning | Storm_Monitoring_Beach_Profile_Lines_202609_Collection_Plan_Mana_OC_Ludlam.xlsx |
| Registers | Manasquan_Survey_Register.xlsx |
| Design and construction | ConstrTemplate_09Jul2026.xlsx; Peck Beach Stockpile Volume Sheets |
| Monitoring reporting | MonitoringReportTables_Manasquan.xlsx; MonitoringReportTables_GE2T.xlsx |
| Executive communication | District_Beachfill_Portfolio_Condition_Charts.xlsx |
| Hydrologic analysis | Delran_TidalDatums.xlsx; Lanczos_Filter_2001_WSEL.xlsx |
| Spatial metadata | NACCS_SavePntLocs.xlsx |
| Scenario ledgers | Hereford_BA_Long_Term_Availability_Ledger_v1.1.xlsx; Scenario_4_No_Stone_Harbor_Protection_Ledger.xlsx; Table_3-5-5_2040_Ledger_Walkthrough.xlsx |

Representative cell ranges in ManaMonitoringLines.xlsx and the storm collection plan demonstrate human-operable workbooks with project/reach labels, profile IDs, baseline stationing, coordinate units, azimuth, municipalities, street information and operational planning fields.

### Existing workbook structures

The Manasquan and Great Egg monitoring workbooks share 17 worksheet names:
- Configuration: Setup, Setup2.
- Historical and survey information: PastFills, Profiles, DataCollect, ProfSurveys.
- Quantities: XS_Areas, Vol_Surveys, XS_Design, Vol_Design.
- Shoreline: ShorePosBase, ShorePosDesign, ShorePos_Summary.
- Performance: AER_XS, AER_Vol, BA_Avail.
- Summary: Snapshot.

Manasquan additionally has XS_Areas (2).

District_Beachfill_Portfolio_Condition_Charts.xlsx contains Dune, Berm, Read Me, Dune Volume Elevation, Berm Volume Elevation, Dune Normalized, Dune Band Deficiency, Berm Normalized, Berm Band Deficiency, Profile A, Profile B, Briefing Comparison, Storm Comparison and Ribbon Example. The storm collection plan contains Coastal Entire Projects and Topo_Priority. Delran_TidalDatums.xlsx contains Sheet1. Worksheet names were recovered directly from workbook archive metadata when a workbook reader failed. Chart presence/rendering, formulas, macros and formatting were not comprehensively audited.

Recognize distinct workbook types: calculation model, inventory/register, scenario comparison, reporting, operational planning and executive briefing. Select a suitable structure rather than mandate one workbook template. A calculation workbook may use Summary, Inputs, Calculations, QA Checks, Charts and References, but only where useful. Distinguish inputs from formulas, state units and precision, trace calculations, independently check totals, preserve layouts/macros/charts and ensure print/readability. An illustrative quantity balance table would use reach, required CY, available CY, signed balance and totals, with negative balances visually distinct; actual values and formatting must come from the relevant project standard.

### Existing Word templates

C:\__PROJECTS\TableTemplates includes AverageErosionRate.docx, FactSheet.docx, ProfileVsTemplate_Areas.docx, ProfileVsTemplate_Volumes.docx, ProjectedQuantitiesNeeded.docx, RenourishedAreaRemaining.docx, RenourishedQuantityRemaining.docx, ShorelinePositions_Baseline.docx and ShorelinePositions_Template.docx. Reuse appropriate templates before generating new deliverables; verify their contents and applicability at time of use.

## 6. Synthesis: engineering workflow and style

Typical workflow: spreadsheets / GIS-CAD / source data → ingestion and normalization (identifiers, dates, units, CRS, metadata) → Python engineering analysis (calculations, comparison, optimization) → independent engineering verification and visual QA → Excel / charts / GIS / reports → engineering decision and communication.

Recurring priorities:
- Rapid iteration through saved run settings, repeatable batches, scenario and sensitivity comparison, and run manifests (beachfill).
- Human-operable automation: select scripted CLI, interactive questionnaire or GUI according to operational need; do not mandate all three.
- Portable libraries: coastal_plots demonstrates generic contracts and host adapters, with domain rules outside the plotting library.
- Independent engineering verification: distinguish software correctness, numerical correctness, physical validity and operational readiness. Annual Monitoring calculations, CWMS/Jython live behavior, precipitation semantics in FDR screening, spatial geometry and BMAP identity reconciliation require different checks.
- Preserve source data and accepted decisions, use appropriate versions of engineering references, record provenance, and communicate uncertainty proportionately.
- Template-aware reporting and executive communication: present decision-relevant results without losing traceability to technical calculations.

## 7. Revised master candidate inventory

Classification: Adapt = existing prompt provides foundation; Extend = partial existing coverage; New = materially different capability. This is a candidate backlog, not a requirement for one file per candidate. Consolidate overlaps during Phase 0.

### Family 1 — AI collaboration and productivity (8)

| Skill | Purpose | Class |
| --- | --- | --- |
| project-orientation | Establish rules, repository state and active work. | Adapt |
| session-handoff | Transfer verified state across sessions and agents. | Adapt |
| context-efficiency | Minimize redundant reads, context and investigations. | New |
| task-scoping | Bound objectives, exclusions and acceptance criteria. | Extend |
| implementation-prompt-builder | Prepare precise development instructions for another agent. | New |
| agent-response-review | Independently evaluate implementation claims and evidence. | Extend |
| decision-reconciliation | Resolve conflicting decisions, recommendations and evidence. | Extend |
| development-roadmap | Manage phased development, dependencies and deferred enhancements. | Extend |

### Family 2 — Software architecture and development (9)

| Skill | Purpose | Class |
| --- | --- | --- |
| codebase-assessment | Understand architecture without modifying it. | Adapt |
| implementation-planning | Develop bounded dependency-aware plans. | Adapt |
| controlled-refactoring | Improve structure while preserving accepted behavior. | Extend |
| cross-repo-capability-discovery | Find authoritative existing implementations. | New |
| reusable-library-extraction | Extract portable functionality and define dependency boundaries. | New |
| root-cause-debugging | Establish defect cause before correction. | Adapt |
| performance-optimization | Measure bottlenecks before optimizing. | Extend |
| configuration-design | Design validated maintainable settings. | New |
| environment-and-deployment | Manage runtimes, dependencies and deployment constraints. | New |

### Family 3 — Engineering analysis and QA (8)

| Skill | Purpose | Class |
| --- | --- | --- |
| engineering-validation | Verify equations, units, assumptions and methods. | Adapt |
| test-and-regression-strategy | Establish and verify behavioral baselines. | Extend |
| data-integrity-qa | Detect missing, duplicate, invalid and inconsistent records. | Extend |
| independent-calculation-check | Verify consequential results with a separate method. | Extend |
| scenario-analysis | Compare alternatives under controlled assumptions. | New |
| sensitivity-analysis | Identify parameters that materially influence results. | New |
| engineering-decision-assessment | Assess alternatives, uncertainty and stopping criteria. | New |
| reproducible-analysis | Preserve inputs, parameters, versions, outputs and provenance. | New |

### Family 4 — Spreadsheet engineering (8)

| Skill | Purpose | Class |
| --- | --- | --- |
| engineering-workbook-design | Create transparent, maintainable engineering workbooks. | New |
| workbook-audit | Verify formulas, references, units, calculations and totals. | New |
| workbook-update | Safely modify existing workbooks while preserving content. | New |
| excel-python-integration | Integrate validated Excel inputs and outputs with Python. | New |
| tabular-data-reconciliation | Match datasets using authoritative keys. | New |
| engineering-table-design | Design readable tables, units, precision, grouping and totals. | New |
| chart-and-dashboard-design | Create useful analytical spreadsheet charts and dashboards. | New |
| calculation-migration | Migrate established spreadsheet calculations into validated Python. | New |

### Family 5 — GIS, survey and environmental data (7)

| Skill | Purpose | Class |
| --- | --- | --- |
| geospatial-qa | Verify CRS, datums, units, transformations and geometry. | New |
| gis-data-workflow | Repeatable Python/ArcGIS/spatial data workflows. | New |
| survey-data-processing | Normalize formats, identifiers, metadata and spatial coverage. | New |
| time-series-processing | Temporal alignment, gaps, intervals, interpolation and aggregation. | New |
| external-data-acquisition | Reliable retrieval, provenance and completeness. | New |
| engineering-data-extraction | Extract technical information from PDFs, drawings, reports and spreadsheets. | New |
| spatial-temporal-analysis | Analyze engineering changes across space and time. | New |

### Family 6 — Interfaces and operational workflows (6)

| Skill | Purpose | Class |
| --- | --- | --- |
| cli-design | Consistent commands, flags, defaults and help. | New |
| interactive-workflow-design | Menus, questionnaires, file selectors and command builders. | New |
| interface-design-system | Consistent application appearance and behavior. | New |
| progress-and-logging | Useful progress, diagnostics and execution summaries. | New |
| safe-file-operations | Protect files during updates, deletion, replacement and synchronization. | New |
| batch-processing | Repeatable multi-run automation, accounting and recovery. | New |

### Family 7 — Technical communication and deliverables (6)

| Skill | Purpose | Class |
| --- | --- | --- |
| technical-report-generation | Structured evidence-based engineering reports. | New |
| template-aware-deliverables | Find and reuse established Word, Excel and report templates. | New |
| engineering-visualization | Technically meaningful charts and diagnostic figures. | New |
| executive-engineering-briefing | Translate findings into actionable management information. | New |
| documentation-reconciliation | Verify documentation against implementation. | Adapt |
| deliverable-qa | Verify completeness and consistency of reports, tables, figures and calculations. | New |

### Family 8 — Repository and knowledge management (4)

| Skill | Purpose | Class |
| --- | --- | --- |
| git-change-review | Review diffs, protect existing work and verify authorized scope. | Extend |
| release-readiness | Assess testing, documentation, dependencies and operational readiness. | Extend |
| portfolio-management | Manage overlapping repos, ownership and archival decisions. | New |
| engineering-knowledge-capture | Preserve reusable methods, lessons and procedures. | New |

Total: 56 candidate entries (8 + 9 + 8 + 8 + 7 + 6 + 6 + 4).

The original historical assessment proposed 36 candidates, including separate test-strategy, regression-verification, defect-closure, implementation-acceptance, reuse-discovery, data-ingestion, external-api-integration, legacy-code-migration, numerical-method-assessment and output-design skills. These are not lost: consolidate them into the revised test-and-regression-strategy, root-cause-debugging, agent-response-review, cross-repo-capability-discovery, data-integrity-qa, external-data-acquisition, controlled-refactoring/calculation-migration, engineering-validation and deliverable skills as appropriate. Preserve the underlying workflows, not necessarily the original names.

## 8. High-value workflow concepts

### Agent response review

Start with the original authorized task and development agent's response. Independently compare scope compliance, technical correctness, evidence, test coverage, unintended changes, deferred work and acceptance criteria. Distinguish reported claims from verified facts. Conclude accept, verify further or correct; generate a bounded next-agent prompt when useful. Respect owner acceptance and test authorization.

### Context efficiency

Identify what is known, verified, relevant and already decided. Load only necessary files and rules; reuse previous findings, avoid disproportionate investigation of immaterial discrepancies, and stop when further work cannot change the decision. This must not reduce essential QA.

### Controlled refactoring

Establish the accepted behavioral baseline; identify the architectural defect; define a narrow increment; preserve interfaces and outputs; implement authorized changes; compare results against baseline using authorized validation; document outcomes and seek acceptance when required.

### Interactive workflow design

Progress from reliable processing core to scriptable command interface, then guided command builder, then full interactive interface only if justified. Support mandatory/optional groups, defaults, numbered selections, dialogs, previews and cancellation where appropriate. Stop at the simplest adequate interface.

### Engineering validation

Distinguish software behavior, numerical correctness, physical validity and operational readiness. Establish the correct units, coordinate/vertical datums, sign conventions, temporal semantics and engineering assumptions; independently check consequential calculations. Tests, successful exports and visually plausible outputs are not sufficient alone.

### Five particularly promising new or extended capabilities

| Capability | Expected efficiency benefit |
| --- | --- |
| Cross-repository capability discovery | Reduce duplicate implementations and preserve authoritative ownership. |
| Workbook audit and safe modification | Avoid formula, formatting, macro, chart and reference damage in frequently used workbooks. |
| Context efficiency | Reduce repeated work, excessive reads and AI usage. |
| Scenario analysis | Compare controlled alternatives without reconstructing workflows. |
| Template-aware deliverables | Reuse established engineering presentation and reporting conventions. |

## 9. Phased implementation roadmap

Each phase should produce usable capabilities independently. The allocation below is a proposed implementation grouping, not an approved commitment. Phase 0 may merge, rename or defer candidates. The original chat roadmap proposed 7/8/10/10/8/13 entries in Phases 1–6; the explicit assignments below preserve that allocation and cover all 56 candidates once.

### Phase 0 — Foundation and consolidation

- Inspect applicable shared rules, prompt sources, documentation standards and current ROADMAP.md in sufficient detail.
- Reconcile candidate skills with existing prompts and continuity plans. Avoid duplicating mandatory rules or generated artifacts.
- Define skill format, index, invocation triggers, exclusions, reference loading, output contracts and acceptance process.
- Verify actual skill-discovery and installation mechanisms for Codex, Claude Code and ChatGPT; distinguish native capability from manual access.
- Select small pilot tasks from active repositories and ordinary engineering deliverables.
- Obtain owner acceptance before publishing or changing existing shared infrastructure.

### Phase 1 — AI workflow efficiency (7)

1. project-orientation
2. context-efficiency
3. cross-repo-capability-discovery
4. task-scoping
5. implementation-prompt-builder
6. agent-response-review
7. session-handoff

Pilot in the shared repo and at least one active development repo; evaluate startup time, redundant reads, task clarity, scope adherence and continuity. These skills also support development of subsequent skills.

### Phase 2 — Spreadsheet engineering (8)

1. engineering-workbook-design
2. workbook-audit
3. workbook-update
4. excel-python-integration
5. tabular-data-reconciliation
6. engineering-table-design
7. chart-and-dashboard-design
8. template-aware-deliverables

Elevated ahead of broader software skills because the existing prompt library covers much software methodology while spreadsheets are heavily used and comparatively underrepresented. Pilot on a calculation workbook and a different workbook type such as an inventory or survey plan. Use disposable copies; check formulas, metadata, formatting and preservation of features. Do not assume every library can safely round-trip complex Excel files.

### Phase 3 — Software development and verification (10)

1. codebase-assessment
2. implementation-planning
3. controlled-refactoring
4. reusable-library-extraction
5. root-cause-debugging
6. performance-optimization
7. test-and-regression-strategy
8. data-integrity-qa
9. git-change-review
10. documentation-reconciliation

Adapt existing prompts where possible. Validate on distinct repositories, respect the actual interpreter and project testing policy, and avoid unnecessary global architecture changes.

### Phase 4 — Engineering analysis and data workflows (10)

1. engineering-validation
2. independent-calculation-check
3. scenario-analysis
4. sensitivity-analysis
5. reproducible-analysis
6. geospatial-qa
7. gis-data-workflow
8. survey-data-processing
9. time-series-processing
10. external-data-acquisition

Pilot across coastal and riverine/hydrologic examples; evaluate provenance, data coverage, units/datum/temporal conventions, numerical validity and decision relevance.

### Phase 5 — Operational usability and deliverables (8)

1. cli-design
2. interactive-workflow-design
3. interface-design-system
4. progress-and-logging
5. safe-file-operations
6. technical-report-generation
7. engineering-visualization
8. deliverable-qa

Pilot on analyst-operated workflows and engineering reports. Confirm clear progress, safe cancellation, useful errors, coherent visual conventions and cross-output consistency.

### Phase 6 — Remaining capabilities, conditional on demonstrated need (13)

1. decision-reconciliation
2. development-roadmap
3. configuration-design
4. environment-and-deployment
5. engineering-decision-assessment
6. calculation-migration
7. engineering-data-extraction
8. spatial-temporal-analysis
9. batch-processing
10. executive-engineering-briefing
11. release-readiness
12. portfolio-management
13. engineering-knowledge-capture

Reprioritize based on actual usage and benefit; some capabilities may be merged into earlier skills. Do not develop the entire backlog merely to achieve a target count.

## 10. Proposed architecture and skill standard

| Resource | Function |
| --- | --- |
| Standing policy/rule | Always-applicable mandatory behavior and safeguards. |
| Project authority | Project-specific requirements, decisions, runtime and state. |
| Prompt | Explicit request for a particular assessment or task. |
| Skill | Repeatable task-specific procedure, selectively loaded. |
| Template | Output structure or appearance. |
| Script | Deterministic automatable operation. |
| Reference | Detailed technical guidance loaded only when needed. |

Recommended conceptual layout (subject to Phase 0 review; not an implemented directory tree):

    shared/
      rules/                   existing canonical policies
      ai_prompt_library/       existing canonical prompts
      prompts/                 existing generated and supplementary files
      documentation/           existing documentation standards
      templates/               existing reusable templates
      scripts/                 existing and future deterministic tools
      skills/
        README.md
        SKILL_INDEX.md
        project-orientation/
          SKILL.md
        agent-response-review/
          SKILL.md
          references/
            review-checklist.md
        engineering-validation/
          SKILL.md
          references/
        session-handoff/
          SKILL.md
          templates/

Each skill should define purpose, triggers, exclusions, required inputs, applicable authority, workflow, safeguards, expected outputs, verification and stopping criteria. Keep main instructions concise and supporting references selective. Project-specific names, paths, constants and engineering criteria belong in project authority/configuration rather than generic skills.

Use one canonical provider-neutral implementation wherever practical. Introduce lightweight provider-specific adapters or validated generated outputs only where required. Do not alter the existing global prompt-import contract or activate the formal engineering workflow implicitly.

Example: a workbook-audit skill may orchestrate structural inspection, formula dependency checks, authorized independent calculations and material-defect reporting. A supporting deterministic Python inspector can later automate workbook inventory. Skills are more valuable than repackaged prompts when they combine repeatable judgment with reliable tooling.

## 11. Potential supporting tools (deferred)

| Tool | Purpose |
| --- | --- |
| Cross-repository capability index | Locate existing functionality and its authoritative owner. |
| Engineering workbook inspector | Inventory sheets, formulas, named ranges, links, charts and formatting. |
| Template catalog | Locate existing engineering report and workbook templates. |
| Skill index | Discover relevant skills without ingesting the whole library. |
| Skill validator | Detect malformed definitions, broken references and duplicated identifiers. |
| Project initialization utility | Establish shared instructions and skills access safely. |
| Cross-project development dashboard | Summarize project state, tasks, tests and pending decisions. |

Several overlap with existing ROADMAP.md proposals. Reconcile rather than create competing tools. Prove the manual workflow before investing in automation.

## 12. Development and acceptance

| Stage | Acceptance criterion |
| --- | --- |
| Define | Clear purpose, triggers, exclusions, inputs and outputs. |
| Reconcile | No conflicting authority or unnecessary duplication. |
| Develop | Concise, usable instructions and selective references. |
| Pilot | Exercise on real representative work under controlled conditions. |
| Cross-project test | Demonstrate applicability to a substantially different task or repository. |
| Accept | Owner confirms improvement in consistency, reliability or efficiency. |
| Publish | Add canonical content to the shared library and appropriate index. |
| Maintain | Revise, merge or retire only when evidence warrants. |

Suggested pilot measures: unnecessary reads and repeated orientation, number of correction cycles, preservation of existing outputs, missed QA defects, ability to transfer between agents, and user effort. Do not mandate elaborate metrics for simple skills. Stop when the capability is demonstrably useful and no material defect remains.

## 13. Investigation status and limitations

Completed during the read-only laptop investigation:
- Shared directory structure, README, policy, collaboration rules, prompt index and selected roadmap content inspected.
- Python portfolio inventoried and selected project documentation/configurations inspected.
- Existing coastal portfolio audit inspected.
- Selected engineering project roots and recursive file-extension inventory examined.
- Representative workbook cells and worksheet structures inspected.
- Revised skill inventory, architecture and phased roadmap proposed.

Limitations:
- This is a portfolio-level investigation, not an exhaustive source-code audit or complete archival chat review.
- Older projects and directory-only observations have weaker evidence than inspected current documentation.
- Workbook reader failed on one file; worksheet metadata was recovered by inspecting the workbook archive. Detailed formula, macro, formatting and chart QA was not performed.
- Counts include copies/revisions and possibly temporary files; no unique-workbook deduplication was attempted.
- No project tests or builds were executed. No laptop files were modified during the original investigation.
- Provider-specific skill mechanisms have not yet been verified.
- The detailed phase assignments in this saved document clarify the preliminary phase counts in the chat; they are proposed, not owner-approved. Template-aware deliverables is included in Phase 2 as an explicit cross-family allocation.

## 14. Recommendation and next action

Establish the Engineering AI Skills Library as a distinct workstream within the existing shared repository. The initial investigation is sufficient to support direction and prioritization; further broad discovery is not needed unless a particular skill requires it.

Next authorized task: Phase 0. Reconcile this backlog with canonical prompts, existing ROADMAP.md and documentation standards; define the skill standard and adoption mechanism; obtain owner acceptance; then implement and pilot a limited number of high-value skills. Do not create all 56 candidates immediately.

The long-term objective is a personalized, consistent engineering environment in which different AI agents can perform engineering analyses, develop software, manage technical information, verify results and produce practical deliverables without repeatedly requiring the owner to explain established expectations.

End of investigation and proposed roadmap.
