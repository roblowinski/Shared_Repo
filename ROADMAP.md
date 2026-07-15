# Roadmap & Future Enhancements

*Created 2026-07-14. Updated 2026-07-14. A living document — this is intentionally forward-looking, not a commitment. Nothing here is required for the repo to function today.*

This repo currently holds cross-repo AI engineering assets: mandatory rules, prompt-library sources and generated outputs, and the tooling that builds and validates them. The global Claude Code configuration (`~/.claude/CLAUDE.md`) `@`-imports applicable files from this repo.

See `README.md` for the source → generated build contract.

This document tracks:

1. Small, optional, or deferred follow-up tasks.
2. The larger direction this repo could grow into.
3. The proposed cross-agent continuity system for coordinating work among Claude Code, Codex, and GitHub Copilot.

---

## Part 1 — Deferred / Optional TODOs

These are low-cost or self-contained improvements. Unless otherwise stated, each is a separate bounded task.

- [ ] **Pilot repository-centered AI continuity.** Add the initial continuity policy and templates described in Part 2, Section A. Adopt the workflow in this repo and one active project before building automation around it.  
  *Trigger:* current need to resume projects after time away and hand work between Claude Code, Codex, and GitHub Copilot.

- [ ] **Add a remote backup.** The repo is currently local-only. Create an authorized private remote repository and push the local history so the shared standards and tooling survive a machine loss. Because this repo can influence every participating project, verify that the selected remote is permitted for all repository contents before pushing.  
  *Trigger:* whenever off-machine backup matters.

- [ ] **Confirm the generated prompt library is in sync.** Run `python scripts/build_prompt_library.py`, followed by `git diff`, to verify that `prompts/ai_prompt_library.md` and `prompts/prompt_cheatsheet.md` match their canonical sources.  
  *Trigger:* after any edit under `ai_prompt_library/`, and as an occasional drift check.

- [ ] **Declare the project formally with a minimal `pyproject.toml`.** Initially include project metadata and the supported Python version without adding dependencies. This makes the repo recognizable as a Python project and provides a configuration anchor for future tooling.  
  *Trigger:* optional polish now, or include it with the first change that adds broader tooling.

- [ ] **Add a virtual environment and dependency manifest.** These are not needed while all tooling uses only the Python standard library. The clean rule is that the first change introducing a third-party dependency must also add the virtual-environment and dependency setup in the same change. Document the setup in the README.  
  *Trigger:* introduction of the first linter, formatter, test framework, packaging dependency, or other third-party library.

- [ ] **Add a `CHANGELOG.md`.** Once multiple repositories consume these assets, maintain a running record of material changes, especially changes to mandatory rules, prompt sources, templates, and generated outputs.  
  *Trigger:* when changes begin affecting other projects in ways worth announcing and auditing.

---

## Part 2 — What This Repo Could Become

The current architecture — **canonical sources + validated generation + tests, feeding global AI configuration** — is the appropriate backbone for a broader shared engineering toolkit.

The enhancements below are arranged roughly in their natural order of adoption. The order is directional rather than mandatory.

### A. Cross-agent project continuity and session coordination

Establish a repository-centered continuity system that works across Claude Code, Codex, and GitHub Copilot.

Provider-owned chat history remains useful supporting context, but it must not be the only record of project progress. Each participating repository becomes the authoritative source for:

- What was completed.
- What is currently in progress.
- What was verified.
- What remains uncertain.
- What should happen next.
- Which AI agent and session last worked on the project.
- Which Git branch, commit, and working-tree changes correspond to that work.

#### Canonical continuity policy

Add `rules/ai_work_continuity.md` as the canonical policy defining:

- Beginning-of-session repository verification.
- End-of-session documentation requirements.
- Cross-agent handoff requirements.
- A standard session naming convention.
- Required fields for project state and session history.
- How to record branches, commits, uncommitted changes, tests, failures, unresolved questions, decisions, and next actions.
- The distinction between verified repository facts and an AI agent’s conclusions or recommendations.
- The requirement to reconcile a handoff against the actual repository before modifying code.
- The rule that only one agent may actively edit a given working tree at a time, unless concurrent work has been intentionally isolated with branches or Git worktrees.

A proposed session naming convention is:

```text
<Repository> | <Specific task> | <YYYY-MM-DD>
```

#### Canonical project templates

Add canonical templates under `templates/project_ai/` for:

```text
templates/
└── project_ai/
    ├── PROJECT_STATE.md
    ├── SESSION_LOG.md
    ├── AGENTS.fragment.md
    ├── CLAUDE.fragment.md
    └── copilot-instructions.fragment.md
```

The templates define the structure, but each project owns its instantiated project-specific files:

```text
project-repository/
└── .ai/
    ├── PROJECT_STATE.md
    └── SESSION_LOG.md
```

`PROJECT_STATE.md` records the concise, currently verified state of the project. It is updated as the state changes rather than becoming an unlimited narrative history.

`SESSION_LOG.md` records a compact chronological index of AI work sessions, including:

- Date.
- Agent or provider.
- Session name or identifier.
- Branch and commit anchor.
- Task or objective.
- Outcome.
- Verification performed.
- Remaining work or next action.

The session log coordinates provider-owned conversations by reference. It does not attempt to copy, export, merge, or reproduce complete chat transcripts.

#### Agent-specific instruction adapters

Provide small canonical instruction fragments for:

- `AGENTS.md` for Codex.
- `CLAUDE.md` for Claude Code.
- `.github/copilot-instructions.md` for GitHub Copilot.

These adapters instruct each agent to follow the same continuity policy and read the same project-local state. They should remain concise and must not become three separate copies of the complete shared policy.

Claude Code can consume applicable shared policy through the existing global `@`-import mechanism. Codex and GitHub Copilot may require repo-level adapters or another supported consumption mechanism.

#### Staged adoption

Implement the continuity system incrementally:

1. Define the manual workflow and canonical templates.
2. Adopt it in this `shared` repo.
3. Adopt it in one active project with frequent AI work.
4. Exercise several same-agent and cross-agent handoffs.
5. Refine the required fields based on actual use.
6. Add initialization and validation tooling.
7. Add a cross-repository dashboard after the state format stabilizes.
8. Consider hooks, commands, or skills that automate repetitive steps only after the manual workflow proves reliable.

#### Potential supporting tools

Potential standard-library scripts include:

- `scripts/initialize_project_ai.py`  
  Safely initialize project-local continuity files and instruction adapters. Preserve existing content and refuse destructive overwrites by default.

- `scripts/validate_project_state.py`  
  Compare recorded state with the actual Git branch, commit, working tree, and required document structure. Report discrepancies without inventing or automatically rewriting substantive project state.

- `scripts/ai_project_dashboard.py`  
  Discover adopted repositories and summarize:
  - Repository name.
  - Current objective.
  - Last agent used.
  - Last session.
  - Last update.
  - Current branch.
  - Next action.
  - Working-tree status.
  - Potentially stale or inconsistent state.

The dashboard should derive its information from project-local state files instead of maintaining a second manual project registry whenever practical.

*Payoff:* work can move between AI extensions when usage limits are reached, and a project can be resumed after weeks away without depending on a provider-specific list of old conversations.

### B. Shared Claude Code harness configuration

Centralize Claude Code behavior that is currently per-machine or per-project.

Potential additions include:

- Reusable hooks, such as:
  - Session-start context loading.
  - Project-state verification reminders.
  - Handoff assistance.
  - Pre-tool safety guards.
  - Post-tool verification or logging.
- Shared `settings.json` fragments or a documented base settings profile.
- A documented convention describing how projects opt into shared behavior.
- Validation that required imported files exist at their expected paths.
- Clear separation between global defaults and project-specific overrides.

Any continuity automation introduced here should implement the policy defined in Section A rather than creating a second Claude-specific continuity standard.

*Payoff:* consistent Claude Code behavior across every participating repository, maintained from one canonical location.

### C. Reusable skills and slash commands

Add a `skills/` directory containing portable, project-agnostic skills and commands.

Potential examples include:

- Project scaffolding.
- Architecture investigation.
- Code-review workflows.
- Documentation generation.
- Test and verification workflows.
- Start-of-session repository orientation.
- End-of-session handoff preparation.
- Project-state validation.
- Cross-agent handoff generation.
- Prompt-library maintenance.

The prompt library already demonstrates the “author once, consume everywhere” model. Skills and commands extend that model from reusable text to reusable behavior.

Skills should remain narrowly scoped, verifiable, and independent of any one project unless explicitly designed as an opt-in project template.

### D. Shared engineering configuration fragments

Add a `configs/` directory containing canonical cross-repository engineering configuration or documented base fragments.

Potential assets include:

- `.editorconfig`.
- Linter configuration.
- Formatter configuration.
- Type-checker configuration.
- Test configuration.
- Docstring and documentation standards.
- Coverage defaults.
- CI workflow snippets.
- Common Git attributes or ignore patterns.
- Reusable VS Code workspace recommendations.

Projects should either reference, generate, or intentionally adopt these assets through the chosen consumption model. Avoid uncontrolled copies that silently drift from the canonical source.

### E. A defined consumption model

As the repo grows beyond Claude Code `@`-imports, decide how projects consume shared policy, templates, commands, skills, and tooling.

Potential models include:

#### Direct reference

Projects or global configurations reference canonical files in this repo.

- Simplest single-source-of-truth model.
- Changes can take effect immediately across all consumers.
- Requires stable paths.
- Creates a potentially large all-repo blast radius.

#### Generated adapters

Canonical sources in this repo generate small provider-specific or project-specific adapter files.

- Supports agents with different instruction formats.
- Makes generated outputs reproducible and testable.
- Requires a build or synchronization step.
- Generated files must contain a clear DO-NOT-EDIT notice.

#### Submodule or pinned reference

Projects pin a specific version of the shared assets.

- Improves reproducibility.
- Prevents unexpected global behavior changes.
- Adds Git and update-management complexity.

#### Installable package

Package reusable Python tooling when projects begin invoking it directly.

- Supports versioned installation.
- Makes scripts reusable without path assumptions.
- Requires packaging and release discipline.

#### Copy-on-adopt

Projects intentionally copy a template or configuration when adopting the system.

- Simple and explicit.
- Appropriate for project-specific state files instantiated from templates.
- Less appropriate for mandatory shared policy because copied policy can drift.

The consumption model may differ by asset type:

- Mandatory shared policy should favor reference, generation, or a pinned version.
- Project-local state should be instantiated locally because it describes that project’s branch, commits, tests, and next actions.
- Tooling may eventually become an installable package.
- Small configuration fragments may be generated, pinned, or intentionally copied depending on reproducibility needs.

Choose a more formal model when the second serious consumer demonstrates a concrete need. Do not introduce packaging or submodule complexity solely in anticipation of possible future use.

### F. Versioning and release discipline

Once multiple repositories depend on this repo, introduce lightweight versioning and release practices.

Potential steps include:

- Semantic or date-based tags.
- A `CHANGELOG.md`.
- Release notes describing material behavioral changes.
- Identification of breaking changes to mandatory rules or templates.
- A documented update process for consuming repositories.
- The ability to determine which shared version a project adopted or referenced.
- Review of all-repo impact before publishing a new version.

Changes to shared rules should become deliberate, traceable events rather than silent global shifts.

### G. Tests and CI for the standards themselves

Extend the existing test approach to protect the shared assets and their consumers.

Potential checks include:

- Generated prompt outputs are synchronized with canonical sources.
- Generated files contain the required DO-NOT-EDIT notice.
- Prompt identifiers are unique.
- Required prompt and rule headings are present.
- Markdown links and referenced paths are valid.
- Continuity templates contain all required sections.
- Agent-specific adapters point to the correct canonical policy and local state.
- Example project-state files validate successfully.
- Initialization tooling is idempotent and non-destructive.
- Dashboard parsing handles incomplete or stale project state safely.
- Shared configuration fragments remain syntactically valid.

When a remote is added, introduce CI gradually. Begin with the existing standard-library tests and generated-output drift checks. Add broader validation only as the corresponding assets materialize.

---

## Part 3 — Suggested Adoption Sequence

The sections above describe possible capabilities. The following sequence keeps the work grounded in demonstrated needs.

### Phase 1 — Stabilize and protect the current repo

- Confirm generated prompt outputs are synchronized.
- Add an authorized private remote backup.
- Add a minimal `pyproject.toml` when it provides a concrete configuration benefit.
- Preserve the existing source → generated contract.

### Phase 2 — Pilot cross-agent continuity manually

- Add `rules/ai_work_continuity.md`.
- Add the initial project-state and session-log templates.
- Adopt the files in this repo.
- Adopt the files in one active Python project.
- Use the workflow with Claude Code, Codex, and GitHub Copilot as applicable.
- Record friction, ambiguity, missing fields, and unnecessary fields.
- Refine the standard before automating it.

### Phase 3 — Add bounded continuity tooling

- Add the safe project initializer.
- Add the state validator.
- Add tests for both.
- Document adoption and removal procedures.
- Preserve existing project instructions and refuse destructive overwrites.

### Phase 4 — Add cross-repository visibility

- Build the dashboard after the state format stabilizes.
- Prefer repository discovery over another manually maintained registry.
- Clearly identify stale, inconsistent, dirty, or unverifiable project state.
- Keep the dashboard read-only until a demonstrated need justifies controlled update behavior.

### Phase 5 — Automate proven workflows

- Add Claude Code hooks for appropriate continuity steps.
- Add reusable skills or commands for session start, verification, and handoff.
- Add adapters for Codex and GitHub Copilot where needed.
- Keep the canonical workflow provider-neutral.
- Require automation to expose what it changed and preserve manual recovery.

### Phase 6 — Formalize distribution and releases

- Choose consumption models by asset type.
- Introduce versioning and a changelog.
- Add CI validation.
- Package reusable tooling only when multiple projects need to invoke it directly.

---

## Guiding Principles

These principles should remain stable as the repo grows.

1. **Single source of truth.**  
   Every shared asset has exactly one canonical home. Consumers reference, generate from, pin, or deliberately instantiate that source; they do not maintain uncontrolled competing copies.

2. **Source → generated is sacred.**  
   Never hand-edit a generated, imported file. Edit its canonical source and rebuild. Every new generated artifact must have a reproducible build step, validation, and a clear DO-NOT-EDIT notice.

3. **All-repo blast radius.**  
   A change here can affect every participating project. Treat edits to mandatory rules, prompt sources, templates, hooks, skills, and configuration with corresponding care. Keep changes small, reviewed, tested where practical, and eventually versioned and logged.

4. **Add tooling only when it earns its place.**  
   Remain standard-library and configuration-light until a concrete need justifies additional machinery or dependencies. When a dependency becomes necessary, declare, document, and test it in the same change.

5. **Shared policy, local state.**  
   Workflow definitions, standards, and templates live here. Each project records its current state beside the code, branch, commits, tests, and working tree that the state describes.

6. **Repository evidence outranks chat history.**  
   Chat transcripts and AI summaries are navigation aids, not proof. Git state, inspected code, test results, and reproducible commands determine the verified project state.

7. **Facts before decisions.**  
   Agents must investigate and verify the existing implementation before proposing or applying changes. Unknowns should remain explicit rather than being filled with assumptions.

8. **Manual workflow before automation.**  
   Prove that a workflow is understandable and useful before encoding it in scripts, hooks, skills, or generated configuration.

9. **Provider-neutral core.**  
   Shared engineering and continuity policy should not depend on one AI provider. Provider-specific adapters may implement the policy, but must not redefine it independently.

10. **Safe and observable tooling.**  
    Shared tooling should default to non-destructive behavior, preserve existing content, report exactly what it changed, and provide a clear recovery path.

11. **Reproducibility over convenience when impact grows.**  
    Immediate global imports are convenient while the system is small. As the number and importance of consumers increase, prefer traceable versions, validated generation, and deliberate adoption over silent global changes.