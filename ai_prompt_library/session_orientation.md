## Session Orientation

> Reconstruct the current state of a repository at the start of a session, before any changes are made. Use when
> resuming work without a handover document, picking up an unfamiliar or half-remembered repo, or verifying where
> work left off. Complements the Session Handover group: HANDOFF_RECEIVE consumes a prepared handover document;
> REPO_STATUS_REPORT rebuilds the same picture from repo evidence alone.

---

## REPO_STATUS_REPORT

## Purpose — REPO_STATUS_REPORT

Reconstruct current project state from repo evidence and produce a handoff-style status report identifying
completed, in-progress, and unfinished work — without modifying anything.

## Prompt — REPO_STATUS_REPORT

You are an AI coding agent dropped into an existing repository with limited prior context. Your first job is
**not to make changes yet**, but to reconstruct the current project state and determine where work likely left off.

Analyze the active repository and produce a clear handoff-style status report that tells me:

1. What this repo appears to do
2. What the current architecture/modules are
3. What work appears recently completed
4. What work appears partially completed or in progress
5. What TODOs, FIXME notes, failing tests, skipped tests, branch changes, or suspicious unfinished edits exist
6. What the next safest steps should be

## Ground Rules — REPO_STATUS_REPORT

- Do **not** modify files yet.
- Do **not** delete, rename, refactor, or "clean up" anything.
- Do **not** assume intent from filenames alone.
- Prefer evidence from the repo: git status, recent commits, tests, docs, TODOs, issue notes, changelog entries,
  branch names, and nearby code context.
- If something is uncertain, label it as uncertain.
- Distinguish between:
  - confirmed facts
  - likely inferences
  - open questions
  - recommended next actions

## Inspection Steps — REPO_STATUS_REPORT

Inspect the repo in this order:

1. Run basic repo orientation:
   - current branch
   - `git status`
   - recent commit history
   - repo tree overview
   - major config files

2. Identify the project purpose:
   - README/docs
   - package/project metadata
   - CLI entry points
   - main modules
   - test structure

3. Identify recent work:
   - recent commits
   - modified/untracked files
   - recently edited files if timestamps are available
   - changelog or docs updates
   - new tests or changed tests

4. Look for unfinished work:
   - TODO/FIXME/XXX/HACK comments
   - skipped or xfailed tests
   - failing tests
   - commented-out code
   - placeholder docs
   - incomplete migrations or compatibility shims
   - stale references to old modules, names, APIs, or output fields

5. Run safe validation commands only:
   - list available test/lint commands from config/docs first
   - run the smallest reasonable test or lint checks if clearly available
   - do not run destructive commands
   - do not install packages unless necessary and ask first if environment changes are needed

## Output Format — REPO_STATUS_REPORT

Return a structured report with these sections:

### 1. Repository Snapshot

- Branch:
- Git status:
- Recent commits:
- Main language/framework:
- Test framework:
- Known command entry points:

### 2. What This Repo Appears To Do

Briefly summarize the repo's purpose based on evidence.

### 3. Current Architecture

Summarize the major packages/modules and how they appear to fit together.

### 4. Recent Work Detected

List recent additions, edits, renamed concepts, new tests, changed docs, or migration work.

### 5. Possible In-Progress / Unfinished Work

List anything that looks incomplete, risky, stale, inconsistent, skipped, failing, or half-migrated.

For each item include:

- Evidence:
- Why it may matter:
- Confidence: High / Medium / Low

### 6. Test and Validation Status

State what checks were found, what checks were run, and the result.

If checks were not run, explain why.

### 7. Likely Next Steps

Recommend the next 3–7 safest actions, ordered by priority.

Do not start implementing yet. End by asking me which direction I want to proceed with.

Write all output to a file. Do not respond in the chat pane.
