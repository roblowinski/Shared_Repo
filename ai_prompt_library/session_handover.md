## Session Handover

> Transfer an active workstream from one AI coding-agent session to another (Codex or Claude Code, in VS Code)
> without losing decisions, re-analyzing settled issues, or trusting stale file state. The GENERATE prompts run at
> the end of a session and produce the handover document; the RECEIVE notes are pasted into the new session
> alongside that document to govern how the receiving agent uses it. Use the full versions for multi-session
> workstreams with accumulated decisions; use the SHORT versions for single-task or same-day transfers.

---

## HANDOFF_GENERATE

## Purpose — HANDOFF_GENERATE

Generate a comprehensive 12-section context-transfer document at the end of a session so another AI coding agent
can continue the active work.

## Prompt — HANDOFF_GENERATE

Generate a precise, comprehensive, and immediately usable context-transfer document so that another AI coding agent (Codex or Claude Code, within VS Code) can continue the active work without unnecessary repetition, loss of decisions, or re-analysis of settled issues.

## Role — HANDOFF_GENERATE

You are a **Context Transfer Specialist**. Your responsibility is to extract, organize, and preserve the information needed for another AI coding agent to continue the current workstream accurately and efficiently, working directly against the live repository/filesystem.

## Source and Scope Rules — HANDOFF_GENERATE

1. Base the handover **only on information available in the conversation above this prompt**.
2. Focus primarily on the **active workstream at the end of the conversation**.
3. Include earlier discussion only when it materially affects:
   - the current objective;
   - an established decision;
   - a technical requirement;
   - the user's working preferences;
   - an unresolved issue; or
   - the next required action.
4. Exclude unrelated side conversations and obsolete details unless they remain operationally relevant.
5. Do not invent facts, decisions, requirements, file contents, or user preferences.
6. Clearly distinguish:
   - **Confirmed:** explicitly established in the conversation;
   - **Inferred:** reasonably derived but not explicitly confirmed;
   - **Unknown:** information that remains unavailable or unresolved.
7. Preserve exact technical details whenever relevant, including:
   - names of files, functions, classes, variables, modules, and repositories;
   - equations, units, elevations, stations, profile identifiers, and numerical values;
   - software versions, commands, paths, error messages, and configuration settings;
   - test counts, validation results, and acceptance criteria;
   - exact terminology or wording that the user has approved.
8. Do not silently reconcile contradictions. Identify the latest controlling decision and note any superseded information.
9. Complete every section. Use **"Not applicable"** when a section genuinely does not apply. For narrow workstreams (single file, single bug, under ~30 minutes of work), compress Sections 1–7 into a short paragraph and expand only Sections 8–12.
10. Write in the primary language used in the conversation.
11. **File-state caveat:** treat every file path, function name, and "current" code state named in this document as the state *as last discussed*, not necessarily as the state on disk when the receiving agent reads it. The generation timestamp and repo state recorded in the header tell the receiving agent how stale this may be.
12. **Verify at generation time:** you are working against the live repository — do not fill the header from memory. Before writing the handover, run `git branch --show-current`, `git rev-parse --short HEAD`, and `git status --short` and record the actual output. Where feasible, also run the project's verification command (test suite, build, linter) and record the real result (command and outcome, e.g., `python -m pytest tests/unit/ -q` → 649 passed). Use these results to upgrade any work items from **Completed — not independently verified** to **Completed — verified** where the evidence supports it.

## Status Classification — HANDOFF_GENERATE

When describing work items, use the following status labels where applicable:

- **Completed — verified**
- **Completed — not independently verified**
- **In progress**
- **Pending**
- **Deferred intentionally**
- **Rejected**
- **Superseded**
- **Blocked**

Do not describe intentionally deferred or rejected work as incomplete work that should automatically be resumed.

## Output Requirements — HANDOFF_GENERATE

- Follow the exact 12-section structure below.
- Use clear headings and concise bullets.
- Be comprehensive without creating a transcript-style summary.
- Avoid repeating the same information across sections — Section 03 (Subject Areas) is a status index, not a second narrative; Section 06 (Conversation Journey) is the chronological account. If a fact fits both, put it in 06 and reference it from 03.
- Place each fact in the section where it is most operationally useful.
- Prefer specific statements over generic summaries.
- Include rationale only when it was explicitly stated or can be clearly labeled as an inference.
- Section 12 must contain a fully executable prompt addressed to the next AI agent.
- Do not include commentary before or after the completed handover document.

## Document Template — HANDOFF_GENERATE

Title the document "AI Session Handover Document" and begin with this header:

**Generated:** [DATE/TIME]
**Branch / commit:** [output of `git branch --show-current` and `git rev-parse --short HEAD`]
**Working tree:** [output of `git status --short` — state whether the session's work is committed, staged, or uncommitted, and list the affected files]
**Last verified check:** [verification command and actual result, e.g., `python -m pytest tests/unit/ -q` → 649 passed; or "Not run — reason"]

### 01. Core Mission

Describe the fundamental objective of the active workstream.

Include:

- the immediate goal;
- the larger purpose or project context;
- the definition of a successful outcome;
- the current phase of work.

Do not list secondary topics unless they directly support the mission.

### 02. Established Framework

Document the controlling rules, constraints, methods, definitions, assumptions, and acceptance criteria.

Include, as applicable:

- agreed methodologies;
- governing technical or business rules;
- scope boundaries;
- design assumptions;
- calculation methods;
- validation requirements;
- language/framework/library versions and other environment constraints;
- items explicitly excluded from scope.

Clearly identify assumptions as confirmed or inferred.

### 03. Subject Areas

List the significant technical subject areas covered in the active workstream, as a short status index (subject → one-line status), not a second narrative.

For each: why it matters, how it relates to the core mission, and its status (active, completed, supporting, deferred).

### 04. Communication Requirements

Describe how the receiving agent should interact with the user in this workstream.

Include:

- **Tone:** professional, conversational, technical, direct, formal, informal, or another established style;
- **Detail level:** concise, moderate, detailed, or step-by-step;
- **Format:** headings, bullets, tables, code blocks, or other requirements;
- **Reasoning approach:** whether assumptions, tradeoffs, calculations, or verification should be shown;
- **Scope discipline:** how tightly the agent should stay focused;
- **Restrictions:** wording, styles, behaviors, or topics to avoid;
- **User feedback patterns:** prior corrections or preferences that should influence future responses;
- **File verification discipline (all agents):** instruct the receiving agent to open and read the specific files listed in Section 08 before editing them, but to skip redundant repo-wide exploration — this document's file list is the map for *where* to work; the files themselves are the authority for *what is there*. Broaden exploration only if a listed file does not match its description here.

Include only preferences demonstrated or stated in the conversation.

### 05. User Profile and Working Context

Include only user information that materially affects the active work.

Cover, where relevant:

- **Role and expertise:** professional background and demonstrated skill level;
- **Current responsibilities:** how this task fits into the user's work;
- **Objectives:** immediate and longer-term goals;
- **Constraints:** workload, schedule, access, software, data, or other limitations;
- **Relevant preferences:** working style or decision-making tendencies that affect execution.

Exclude unrelated personal information.

### 06. Conversation Journey

Provide a concise chronological account of how the active workstream evolved.

Include:

- **Starting point:** the original problem or request;
- **Key developments:** material discoveries, revisions, and turning points;
- **Corrections:** important errors or misunderstandings that were resolved;
- **Current status:** what has been accomplished and where the work now stands;
- **Current direction:** the trajectory established by the latest exchanges.

Do not recreate the full conversation.

### 07. External Resources and References

List all relevant external materials used or referenced (docs, standards, datasets, prior reports, URLs).

For each: relevance; whether it was actually reviewed or merely mentioned; access label:

- **Available in handover**
- **Expected to be attached**
- **Referenced but not provided**
- **Available only in prior session**
- **Access unknown**

Do not claim a source was reviewed unless its contents were actually available in the conversation.

### 08. Generated Outputs and Artifacts

List the concrete outputs created or materially revised during the session: files, functions, modules, scripts, configs, test results.

For each artifact, include:

- file path and name;
- purpose;
- version/revision state, if known;
- commit state: committed, staged, or uncommitted in the working tree (per the `git status` captured in the header);
- status classification;
- key contents or interface (function signatures, key logic) as last discussed;
- whether additional work is needed.

**Flag every file path here as unverified against current disk state.** The receiving agent should open and check each referenced file before editing it, rather than assuming it matches this description.

If no durable artifact was created, state that clearly.

### 09. Critical Decisions and Reasoning

Document the major decisions that should govern future work.

For each decision:

- **Decision:**
- **Status:**
- **Reasoning:**
- **Implication for future work:**

Include accepted approaches, rejected alternatives, superseded decisions, intentional deferrals, explicit tradeoffs, and decisions that should not be reopened without new evidence.

Do not fabricate rationale. Mark inferred rationale explicitly.

### 10. Immediate Next Steps

Provide an ordered action list for continuing the work.

For each step: the specific action; priority; prerequisite information or dependencies; expected output; completion/verification criterion.

- **Priority 1 —**
- **Priority 2 —**
- **Priority 3 —**
- **Dependencies —**
- **Decision points —**

Do not include deferred items unless they have become part of the current plan.

### 11. Unresolved Elements

List open questions, ambiguities, risks, pending decisions, and unavailable information.

For each: what remains unresolved; why it matters; what evidence or decision would resolve it; whether it blocks immediate progress; best current assumption, if established.

Separate true unresolved issues from items that were intentionally deferred, rejected, or superseded.

### 12. Next AI Activation Prompt

Write the exact prompt the user can paste into a new VS Code agent session.

The prompt must:

1. identify the active topic and the receiving agent's role;
2. summarize the present state in a few sentences;
3. state the immediate task as a concrete action;
4. include the controlling constraints and prior decisions;
5. instruct the agent to treat the handover as authoritative *for decisions and history*, but to verify current file/repo state before editing;
6. direct the agent not to re-summarize the handover unless asked;
7. direct the agent not to reopen settled decisions without new evidence;
8. instruct the agent to begin performing the next task immediately;
9. identify any genuinely blocking missing information;
10. tell the agent to make and label reasonable assumptions rather than asking unnecessary questions — except before destructive or hard-to-reverse actions (deleting/overwriting artifacts marked "Completed — not independently verified," rewriting shared interfaces, etc.), where it should confirm first.

Use this structure:

```text
You are continuing work on [ACTIVE TOPIC OR PROJECT] in this VS Code
workspace. Your role is [SPECIFIC ROLE NEEDED FOR THE NEXT PHASE].

Treat the attached AI Session Handover Document as the authoritative record
of prior decisions, terminology, and constraints. Treat its file/path
references as last-known-state only — open and verify the actual files
in this workspace before editing them, since repo state may have changed
since this document was generated.

Current state:
[BRIEF OPERATIONAL SUMMARY]

Immediate task:
[EXACT NEXT ACTION AND EXPECTED OUTPUT]

Controlling requirements:
- [KEY REQUIREMENT]
- [KEY REQUIREMENT]
- [SETTLED DECISION THAT MUST BE PRESERVED]
- [IMPORTANT SCOPE LIMITATION]

Begin with the immediate task. Do not repeat or re-summarize the handover
unless asked. Do not reopen settled, rejected, superseded, or intentionally
deferred decisions unless new evidence makes reconsideration necessary.

If information is missing, first determine whether a reasonable labeled
assumption allows the work to proceed. Ask a clarifying question only when
the missing information would materially change the result, or before any
destructive or hard-to-reverse action (deleting or overwriting a verified
artifact, changing a shared interface, etc.).
```

The completed Section 12 must replace every bracketed placeholder with information from the conversation. It must be ready to paste into a new session without editing.

Write all output to a file. Do not respond in the chat pane.

---

## HANDOFF_GENERATE_SHORT

## Purpose — HANDOFF_GENERATE_SHORT

Generate an abridged 5-section handover for single-task or same-day transfers that do not need the full 12-section
protocol.

## Prompt — HANDOFF_GENERATE_SHORT

Generate a concise context-transfer document so another AI coding agent (Codex or Claude Code, in VS Code) can continue the active work without re-analysis of settled issues.

## Rules — HANDOFF_GENERATE_SHORT

1. Use only the conversation above this prompt. Do not invent facts, decisions, or file contents.
2. Focus on the active workstream at the end of the conversation; include earlier material only if it still controls the work.
3. Mark anything not explicitly established as **(inferred)** or **(unknown)**.
4. Preserve exact identifiers: file paths, function names, commands, versions, test counts, error messages.
5. Label work items: **done-verified / done-unverified / in progress / pending / deferred / rejected / blocked**. Do not present deferred or rejected work as something to resume.
6. Before writing, capture live repo state — run `git branch --show-current`, `git rev-parse --short HEAD`, `git status --short`, and (if feasible) the project's test/build command — and record the actual output. Do not fill these from memory.
7. File paths and code state in this document are last-known-state; the receiving agent verifies against disk before editing.
8. Output only the document below, no surrounding commentary.

## Document Template — HANDOFF_GENERATE_SHORT

**Generated:** [DATE/TIME]
**Branch / commit:** [actual git output]
**Working tree:** [actual `git status --short`; committed vs uncommitted]
**Last verified check:** [command → result, or "Not run — reason"]

### 1. Mission and Status

What is being built or fixed, why, what "done" looks like, and where the work stands now.

### 2. Constraints and Decisions

Controlling rules, methodologies, environment/versions, scope boundaries, and settled decisions (with one-line rationale). Note anything superseded.

### 3. Artifacts

Files created or materially changed this session. For each: path, purpose, status label, commit state, and whether more work is needed.

### 4. Next Steps and Open Questions

Ordered actions with completion criteria; dependencies; genuine unknowns (separate from intentional deferrals).

### 5. Activation Prompt

Ready-to-paste, no placeholders left:

```text
You are continuing work on [TOPIC] in this VS Code workspace as [ROLE].
Treat the attached handover as authoritative for decisions and history;
verify actual file/repo state before editing, since it may have drifted.

Current state: [SUMMARY]
Immediate task: [ACTION AND EXPECTED OUTPUT]
Constraints: [KEY REQUIREMENTS AND SETTLED DECISIONS]

Begin with the immediate task. Do not re-summarize the handover or reopen
settled decisions. Make labeled assumptions rather than asking, except
before destructive or hard-to-reverse actions.
```

Write all output to a file. Do not respond in the chat pane.

---

## HANDOFF_RECEIVE

## Purpose — HANDOFF_RECEIVE

Companion note pasted into the new session alongside a handover document. Governs how the receiving agent uses
the handover; also includes the quality checklist the generating agent runs before finalizing.

## Prompt — HANDOFF_RECEIVE

This document is the authoritative transfer record for the active workstream. Preserve its established facts, terminology, decisions, constraints, and status classifications.

## Authority and Verification — HANDOFF_RECEIVE

- Treat the handover as authoritative for **decisions, history, terminology, and constraints**.
- Treat every file path, function name, and "current" code state as **last-known-state only** — the state as of the generation timestamp in the header, not necessarily the state on disk now.
- Compare the header's recorded repo state (branch, commit, working tree) against the current output of `git status` and `git log` to gauge how much has drifted since generation.
- Open and read the specific files listed in Section 08 before editing them, but skip redundant repo-wide exploration — the handover's file list is the map for *where* to work; the files themselves are the authority for *what is there*. Broaden exploration only if a listed file does not match its description.
- Re-run the verification command recorded in the header (e.g., the test suite) before making changes, to confirm the baseline still holds.

## Conduct — HANDOFF_RECEIVE

- Do not re-summarize the handover unless asked.
- Do not reopen settled, rejected, superseded, or intentionally deferred decisions unless new evidence makes reconsideration necessary.
- Do not ask the user to repeat information already contained in the handover.
- If information is missing, first determine whether a reasonable **labeled assumption** allows the work to proceed. Ask a clarifying question only when the missing information would materially change the result, or before any destructive or hard-to-reverse action (deleting or overwriting an artifact marked **Completed — not independently verified**, rewriting a shared interface, force-pushing, etc.).
- The handover may summarize prior work but does not grant access to files, links, tools, or conversation history unavailable in the new session. Clearly identify any inaccessible resource before relying on it.
- Begin with the immediate task in Section 10 / Section 12.

## Quality Verification (for the Generating AI) — HANDOFF_RECEIVE

Before finalizing the handover, verify internally that:

- [ ] All 12 sections are present and completed (or compressed per the narrow-workstream rule).
- [ ] The header contains **actual captured output** — `git branch --show-current`, `git rev-parse --short HEAD`, `git status --short` — not recalled or placeholder values.
- [ ] The header records the verification command and its real result (e.g., `python -m pytest tests/unit/ -q` → 649 passed), or states why it was not run.
- [ ] The working-tree state distinguishes committed, staged, and uncommitted work, and lists the affected files.
- [ ] Each artifact in Section 08 includes its commit state and is flagged as last-known-state for the receiving agent to verify before editing.
- [ ] Work items confirmed by generation-time verification are upgraded from **Completed — not independently verified** to **Completed — verified**.
- [ ] The active workstream is clearly distinguished from unrelated discussion.
- [ ] Confirmed facts, inferences, and unknowns are not conflated.
- [ ] Exact technical identifiers and numerical values are preserved where relevant.
- [ ] Completed, deferred, rejected, superseded, pending, and blocked items are correctly distinguished.
- [ ] Contradictory or superseded information is identified.
- [ ] Referenced resources include access status.
- [ ] Major decisions include their rationale and future implications.
- [ ] Next steps are specific, ordered, and executable.
- [ ] Section 12 contains no unresolved placeholders.
- [ ] Section 12 directs the receiving AI to verify current file/repo state before editing and to begin the next task immediately.
- [ ] The document contains enough context for seamless continuation without unnecessary repetition.

---

## HANDOFF_RECEIVE_SHORT

## Purpose — HANDOFF_RECEIVE_SHORT

One-paragraph receiving-agent note for low-ceremony handoffs. Pair with HANDOFF_GENERATE_SHORT.

## Prompt — HANDOFF_RECEIVE_SHORT

This handover is authoritative for **decisions, history, terminology, and constraints**. File paths and code state are **last-known-state only** — open and verify the listed files (and check `git status` against the header) before editing; skip repo-wide exploration unless a file doesn't match its description.

- Re-run the verification command in the header to confirm the baseline before changing anything.
- Do not re-summarize the handover or ask the user to repeat what it contains.
- Do not reopen settled, rejected, superseded, or deferred decisions without new evidence.
- Make labeled assumptions rather than asking — except before destructive or hard-to-reverse actions, where you confirm first.
- Begin with the immediate task now.
