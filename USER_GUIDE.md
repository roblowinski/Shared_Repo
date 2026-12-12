# shared — User Guide

A practical walkthrough of what this repo gives you and how to use it, with the
two most common workflows spelled out step by step: **setting up a new repo**
and **cleaning up an existing one**.

This guide is about *using* the shared assets on a project. For how the repo is
built and maintained internally (the source → generated contract, build script,
tests), see `README.md`. For where it's headed, see `ROADMAP.md`.

---

## What this repo gives you

Four capability groups. The first works automatically; the rest you invoke.

| Capability               | What it is                                                                                                                                  | How you use it                                                                                                                        |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- |
| **Engineering rules**    | Mandatory collaboration, policy, guidance, and workflow rules in `rules/`.                                                                  | **Automatic** — `~/.claude/CLAUDE.md` `@`-imports them, so every session already follows them. Nothing to invoke.                     |
| **AI prompt library**    | ~25 reusable, battle-tested prompts for review, investigation, planning, implementation, verification, documentation, and session handover. | **Type the prompt name** in chat (e.g. `REVIEW_CORRECTNESS`), optionally with a scope. Also `@`-imported, so lookup works everywhere. |
| **Documentation system** | A repo-wide `docs/` folder standard, a setup skill, and a set of prompts that plan, write, and clean up documentation.                      | **Ask for the skill** ("set up the doc folders"); **point an agent at** the doc prompts in `documentation/doc_prompts/`.              |
| **Docstring standard**   | `prompts/docstring_format.md` — the Google-style docstring format.                                                                          | `@`-imported; agents follow it when writing docstrings.                                                                               |

### How to invoke each thing

- **A prompt** — type its name, with scope: `REVIEW_CORRECTNESS scoped to src/parser.py`. Every prompt writes its output to a file rather than answering in chat.
- **The setup skill** — just ask: *"set up the doc folder structure here"* or *"scaffold the docs folders."*
- **A documentation prompt** (`01`–`18`) — point the agent at the file: *"Follow `shared/documentation/doc_prompts/01_DOC_STANDARDS.md` for this repo."*
- **The build script** (only when you edit the prompt library) — `python scripts/build_prompt_library.py`.

> **Note on the standard workflow.** The specs → plan → implement → after-action
> workflow in `rules/AI_Workflow.md` is **off by default**. Activate it for a
> task by saying *"follow the standard workflow."* Agent task-sizing and the
> review checklist apply regardless.

---

## Windows Codex sandbox and Python temporary directories

For Windows installations, select a supported sandbox backend that meets the
organization's effective security requirements. This guidance records the
owner-approved MXC configuration verified on 2026-12-02; it does not authorize
changing another machine's security policy or overriding managed requirements.

### Verified configuration and compatibility

The verified user configuration in `~/.codex/config.toml` retains
`sandbox_mode = "workspace-write"`, disabled outbound command networking and the
existing approval settings, with only this backend setting changed:

```toml
[windows]
sandbox = "mxc"
```

The verified client is the VS Code-bundled `codex-cli 0.173.0-alpha.4.1`, on
Windows 11 Enterprise 25H2 build `26200.9974`, using Python `3.15.2`. The documented
one-command compatibility check requires Codex CLI `0.162.0` or later and Windows
MXC capabilities introduced in builds `26100.9278` (24H2) and `26200.9278` (25H2).
A sufficient build number alone does not prove compatibility.

Check `Get-Command codex -All` and the selected executable's `--version`; the CLI
on PATH can differ from the IDE's binary. Using a compatible executable, run from
the intended workspace without changing saved configuration:

```powershell
codex -c windows.sandbox=mxc sandbox --include-managed-config --permission-profile :workspace -- cmd.exe /d /c echo MXC_OK
$LASTEXITCODE
```

Require `MXC_OK` and exit `0`. An explicit MXC choice fails when unsupported or
forbidden. Honor `windows.allow_mxc = false` in managed requirements. Managed
networking additionally requires effective `allow_local_binding = true`; do not
relax a policy to make MXC start. MXC allows host-loopback access, so assess any
organization-specific local/private-network restrictions before adoption. The
verified machine reported no managed requirements and retained outbound network
denial. See the [official Windows sandbox guide](https://learn.chatgpt.com/docs/windows/windows-sandbox).

### Permission failure mechanism

On the previously configured `unelevated` backend, Python could create a
temporary directory but then fail to list it, write a file inside it or remove it.
Typical exceptions were `PermissionError: [Errno 13] Permission denied` on file
creation and `PermissionError: [WinError 5] Access is denied` during listing and
cleanup. The failure reproduced outside the application and test harness.

Python's `tempfile.mkdtemp()` calls `os.mkdir(..., 0o700)`. Windows handles that
mode specially, creating a protected ACL that does not inherit the sandbox's
parent-directory access entries. The inspected ACL granted OWNER RIGHTS, SYSTEM
and Administrators. The unelevated backend's restricted token then failed the
additional restricted-SID access check. Ordinary inherited-permission directories
worked; mode-0700 and tempfile directories failed in both the repository and the
normal Windows temp location. The same operations passed in ordinary PowerShell
and under MXC.

Changing TEMP/TMP does not repair the private child's ACL/token incompatibility.
Do not weaken tests, suppress permission failures, modify ACLs, disable endpoint
security or broaden sandbox permissions to obtain a pass. The verified remedy
was changing the compatible Codex execution backend, not application code or the
Python environment. See [Python's Windows mkdir contract](https://docs.python.org/3/library/os.html#os.mkdir)
and [Windows restricted-token access checks](https://learn.microsoft.com/en-us/windows/win32/secauthz/restricted-tokens).

### Applying and verifying an approved change

Back up the exact existing configuration bytes before editing. Preserve every
other setting and the existing file ACL. Organizational requirements take
precedence; if the new configuration is rejected, stop for the owner/security
administrator rather than changing policy or falling back silently.

Restart the Codex backend after changing this setting. On the verified IDE
installation, the existing attached session continued using the old restricted
token after the file changed, while a newly launched app-server/session read
MXC. In VS Code, save work and use **Developer: Reload Window** to restart the
extension/backend, then open a fresh Codex session. A full Windows restart was
not needed. New CLI processes read the saved setting at startup. Merely starting
a chat against an already-running backend was not established as sufficient.

Verify the effective config and managed requirements in a fresh session; check
workspace-write and `networkAccess: false`, not just the text in config.toml.
Repeat the unchanged disposable filesystem probes with the saved setting and
without a `windows.sandbox` command-line override. Cover mkdir with inherited
permissions, mkdir mode 0700 and tempfile.mkdtemp in both the workspace and the
resolved temporary directory, including create/list/write/read/replace/cleanup.
MXC supplies a private temporary root automatically; do not hard-code its package
path into project tests or environment settings.

The saved-configuration verification passed all six scratch cases. Separate
boundary probes allowed workspace writes, denied an outside-workspace sentinel
overwrite and writes inside `.git`, and denied direct external TCP with
WSAEACCES `10013` while the host control succeeded. These are focused checks, not
an exhaustive sandbox security audit. Existing IDE sessions still need the
backend restart described above before their tools use the saved backend.

The older PATH CLI is tracked separately in the
[shared maintenance tracker](docs/active/todo/TODO.md). Do not upgrade it or alter
PATH as an incidental sandbox fix. If MXC is unavailable, evaluate the elevated
legacy backend with organizational approval; its provisioning needs a separately
authorized administrator setup and is not part of this procedure.

## Workflow A — Setting up a new repo

Goal: a new repository that follows the standard from day one.

### Step 0 — Pick the documentation tier

Documentation is proportionate to the repository
(`documentation/DOC_STRUCTURE.md` § Documentation tiers). Decide the tier before
anything else, because it determines whether the rest of this workflow applies
at all:

| Tier      | Fits                     | What you do                                                                                                       |
| --------- | ------------------------ | ----------------------------------------------------------------------------------------------------------------- |
| **none**  | a single script          | Nothing here. Write a thorough module docstring covering invocation and dependencies. **Workflow A is finished.** |
| **light** | a small packaged tool    | Write `README.md` and `TODO.md`. Skip to Step 4.                                                                  |
| **full**  | a library or application | Continue to Step 1.                                                                                               |

Pick the lowest tier that honestly fits and promote later; promotion is additive
and never invalidates work already written. A single script does not get a
`docs/` tree, and an empty tree in a small repo is non-conforming rather than
thorough.

If you scaffolded the project with `templates/NEW_PROJECT.md`, the preset already
chose the tier — `script` is none, `tool` is light, `standard` and `full` are
full — and the scaffolder prints it in its handoff.

### Step 1 — Scaffold the documentation structure (tier full)

Ask for the setup skill:

> *"Set up the doc folder structure for this repo."*

The `setup-doc-structure` skill (reads `documentation/DOC_STRUCTURE.md`) creates:

- `docs/active/` and `docs/archive/` with the seven categories (`audits`, `docset`, `journal`, `plans`, `reviews`, `specs`, `todo`), each with a `.gitkeep`.
- `README.md` and `TODO.md` (unconditional at tiers light and full).
- `docs/active/docset/DOCSET_STATUS.md` — the applicability manifest (next step).

`external_ref/` is **not** created unless you have foreign reference documents to store.

### Step 2 — Decide which docset documents this repo needs

The skill runs an **applicability evaluation**: for each standard docset
document (`PROGRAM_OVERVIEW`, `QUICKSTART`, `PROGRAM_FEATURES`, `PROGRAM_OUTPUTS`,
`INPUT_DATA`, `PROGRAM_WORKFLOWS`, `BATCH_MODE`, `PROGRAM_ARCHITECTURE`,
`TECHNICAL_REFERENCE`, `MATHEMATICAL_METHODS`, `DEVELOPMENT_GUIDE`,
`PROGRAM_TESTING`, `KNOWN_ISSUES`, `CHANGELOG`, `ROADMAP`) it records **Present**,
**Not applicable**, or **Out of scope** in `DOCSET_STATUS.md` — with a one-line
reason. No hollow stub files; the manifest is the record of intentional absence.

On a brand-new repo with little code yet, some verdicts are provisional — the
evaluation is re-runnable as the project grows.

### Step 3 — Write the warranted docset documents

For each document marked **Present**, use the matching content prompt to write
it from real repository evidence:

> *"Follow `shared/documentation/doc_prompts/01_DOC_STANDARDS.md` to plan the docset for this repo."*
> then, per document:
> *"Follow `shared/documentation/doc_prompts/09_PROGRAM_ARCHITECTURE_PROMPT.md` for this repo."*

The `04`–`18` prompts are one per standard document; `01` plans the set, and
`03_SHARED_DOCUMENTATION_PROTOCOL.md` is the audit protocol applied with each.

### Step 4 — Do the work with the prompt library

As you build, the prompts carry each stage:

| Situation                                  | Prompt(s)                           |
| ------------------------------------------ | ----------------------------------- |
| Turn confirmed findings into a plan        | `PLAN_IMPLEMENTATION`               |
| Execute an approved plan, scope-controlled | `IMPLEMENT_APPROVED_PLAN`           |
| Independently verify the completed work    | `VERIFY_IMPLEMENTATION`             |
| Chase a specific bug to root cause         | `INVESTIGATE_DEFECT`                |
| Sanity-check a file/module on a topic      | any `REVIEW_*` lens (see reference) |

Record decisions, research, and notes as you go in
`docs/active/journal/` (`YYYY-MM-DD-<type>-<slug>.md`, type
`decision` / `narrative` / `research`).

### Step 5 — Review changes and audit health

- **Review a change** (a branch, PR, or new module) → `REVIEW_CHANGE`. Output filed under `docs/active/reviews/`.
- **Audit the repo** against a dimension → point a `REVIEW_*` lens at the whole repo, or run the **Full Audit Flow** (see the cheat sheet). Output filed under `docs/active/audits/`.

### Step 6 — Hand off cleanly

Ending a session or switching between Claude Code / Codex / Copilot:

> `HANDOFF_GENERATE` (multi-session) or `HANDOFF_GENERATE_SHORT` (same-day),
> and `HANDOFF_RECEIVE` when picking the work back up.

---

## Workflow B — Cleaning up an existing repo

Goal: bring a repo that predates the standard into conformance — safely, without
losing content. This is **staged**: mechanical structure first, judgment-heavy
content second, cleanup last.

### Step 1 — Orient yourself

If you've been away or don't know the repo's state:

> `REPO_STATUS_REPORT`

It reconstructs project state, current branch, and where work left off.

### Step 2 — Scaffold and file the loose docs (structure pass)

> *"Set up the doc folder structure here and file the existing docs."*

For an existing repo the skill also:

- Inventories loose documents, **reading each** to classify it (never by filename alone).
- Presents a **move plan** (`source → destination`) for your approval, flagging uncertain ones.
- Runs the docset applicability evaluation → `DOCSET_STATUS.md`.
- Produces a **content-migration map** (which existing files feed which warranted docset document).

It moves files with `git mv` (history preserved) **only after you approve**, and
**never rewrites content** in this pass — structure only.

### Step 3 — Build the docset from existing content (content pass)

A separate, deliberate step using the map from Step 2:

> *"Follow `shared/documentation/doc_prompts/01_DOC_STANDARDS.md`, then the `04`–`18` prompts, to build
> the warranted docset documents from the existing content."*

Existing docs become **sources**, kept until their destination is verified
complete. Only documents marked **Present** are built — the manifest prevents a
clean single-README repo from being shattered into 16 fragments.

### Step 4 — Consolidate, archive, and delete

> *"Follow `shared/documentation/doc_prompts/02_DOC_CLEANUP_ARCHIVE.md` for this repo."*

This consolidates absorbed content, moves superseded documents into
`docs/archive/<category>/` (the structured mirror), and deletes genuine junk —
after salvaging anything useful. It presents its plan before acting.

### Step 5 — Assess and reconcile

- **Health audit** — run the relevant `REVIEW_*` lenses across the repo (or the Full Audit Flow) → `docs/active/audits/`.
- **Docs vs code** — `REVIEW_DOC_SYNC` reconciles documentation with the current codebase; `REVIEW_DOC_GAPS` finds missing coverage; `GENERATE_DOC_UPDATES` fills confirmed gaps.

---

## The prompt library at a glance

Type any name in chat (add a scope). Full text lives in
`prompts/ai_prompt_library.md`; quick index in `prompts/prompt_cheatsheet.md`.

**Architecture & Structure** — `REVIEW_NO_REFACTOR`, `REVIEW_STRUCTURE`, `REVIEW_DATA_FLOW`, `REVIEW_DEPENDENCIES`
**Correctness & Safety** — `REVIEW_CONSERVATIVE`, `REVIEW_CORRECTNESS`, `REVIEW_VALIDATION`, `REVIEW_ERROR_HANDLING`
**Engineering Integrity** — `REVIEW_ENGINEERING_CALCULATIONS`
**Code Quality** — `REVIEW_DUPLICATION`, `REVIEW_ABSTRACTION`, `REVIEW_SIMPLIFICATION`, `REVIEW_PERFORMANCE`
**Testing** — `REVIEW_TESTS`
**Investigation & Planning** — `INVESTIGATE_DEFECT`, `PLAN_IMPLEMENTATION`
**Implementation & Acceptance** — `IMPLEMENT_APPROVED_PLAN`, `VERIFY_IMPLEMENTATION`, `REVIEW_CHANGE`
**General Purpose** — `REVIEW_COMPACT`
**Documentation** — `REVIEW_DOC_GAPS`, `GENERATE_DOC_UPDATES`, `REVIEW_DOC_SYNC`
**Session Orientation** — `REPO_STATUS_REPORT`
**Session Handover** — `HANDOFF_GENERATE`, `HANDOFF_GENERATE_SHORT`, `HANDOFF_RECEIVE`, `HANDOFF_RECEIVE_SHORT`

The controlling lifecycle for work that changes code:

```text
Review or investigate → PLAN_IMPLEMENTATION → IMPLEMENT_APPROVED_PLAN
→ VERIFY_IMPLEMENTATION → documentation updates
```

**Reviews vs audits:** a `REVIEW_*` prompt is a *lens*; the scope you point it at
decides the outcome. A lens on a **change** is a review (→ `reviews/`); a lens
across the **repo** is an audit (→ `audits/`). See `DOC_STRUCTURE.md`.

---

## The documentation system at a glance

| Asset            | Location                                                          | Role                                                                                                                   |
| ---------------- | ----------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| Folder standard  | `documentation/DOC_STRUCTURE.md`                                  | Categories, active/archive mirror, naming, applicability manifest, reviews-vs-audits, staged migration. The authority. |
| Setup skill      | `~/.claude/skills/setup-doc-structure/`                           | Scaffolds folders, files loose docs, runs applicability, writes the manifest and migration map.                        |
| Docset planner   | `documentation/doc_prompts/01_DOC_STANDARDS.md`                   | Evaluates applicability and plans the active document set.                                                             |
| Cleanup          | `documentation/doc_prompts/02_DOC_CLEANUP_ARCHIVE.md`             | Consolidate, archive to the mirror, delete junk.                                                                       |
| Audit protocol   | `documentation/doc_prompts/03_SHARED_DOCUMENTATION_PROTOCOL.md`   | Applied with each document prompt.                                                                                     |
| Document prompts | `documentation/doc_prompts/04_…`–`documentation/doc_prompts/18_…` | One per standard docset document.                                                                                      |

---

## Maintaining the shared repo itself

Only relevant when you change the prompt library:

1. Edit the **canonical source** under `ai_prompt_library/` (never the generated `prompts/*.md`).
2. Rebuild: `python scripts/build_prompt_library.py`
3. Test: `python scripts/test_build_prompt_library.py`
4. Review: `git diff -- ai_prompt_library prompts`
5. Commit the source and regenerated outputs together.

Rules, `DOC_STRUCTURE.md`, and the documentation prompts are edited directly — no
build step.

---

## Quick reference

```text
NEW REPO
  1. "set up the doc folders here"        → structure + README/TODO + DOCSET_STATUS
  2. review DOCSET_STATUS.md              → which docset docs are warranted
  3. 01_DOC_STANDARDS + 04–18             → write the warranted docs
  4. PLAN → IMPLEMENT → VERIFY            → build, with journal entries
  5. REVIEW_CHANGE / Full Audit Flow      → reviews/ and audits/
  6. HANDOFF_GENERATE                     → clean session handoff

EXISTING REPO
  1. REPO_STATUS_REPORT                   → orient
  2. "set up the doc folders + file docs" → structure pass (move plan + manifest + map)
  3. 01_DOC_STANDARDS + 04–18             → content pass, from existing content
  4. 02_DOC_CLEANUP_ARCHIVE               → consolidate, archive, delete
  5. Full Audit Flow / REVIEW_DOC_SYNC    → assess and reconcile
```
