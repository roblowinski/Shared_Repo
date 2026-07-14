# AI Workflow — Roles, Process, and Review Standards

## Default Behavior

**The standard workflow is OFF by default.** Proceed directly without requiring
specs, plans, or after-action summaries unless Rob explicitly activates the
workflow.

To activate the full workflow for a session or task, Rob will say something like
**"follow the standard workflow"** or **"use the standard workflow for this."**
Once activated, all roles, process rules, and the standing review checklist
apply for that session or task.

---

## Roles

1. **Rob (the human)** facilitates interaction between the VS Code AI agent and
   an external AI (e.g. Claude web). He is the conduit between both — sharing
   vision, providing direction, and relaying output between them. He is the end
   user and the final decision-maker on all scope and architectural choices.

2. **External AI agent** (e.g. Claude web, Claude Code in planning mode)
   brainstorms, asks clarifying questions, and develops prompts for Rob to paste
   into the VS Code agent. It reviews specs and plans before implementation,
   raises concerns, and asks follow-up questions Rob can relay. It evaluates
   after-action summaries for correctness and completeness.

3. **VS Code AI agent** (Copilot, Codex, or Claude Code extension — one per
   project at a time, not mixed) is the implementer. It follows directions,
   answers questions, and produces specs, plans, and code on request.

---

## Workflow Process

### Specs and Plans

- For complicated or multi-step tasks: the external AI agent has Rob ask the
  VS Code agent to develop a **spec** first. The spec comes back for evaluation
  and approval before a plan is written.
- For moderately complex tasks: the external AI agent develops a **prompt** for
  Rob to give the VS Code agent asking for an **implementation plan**. The plan
  comes back for evaluation and approval before implementation starts.
- For simple tasks: specs and plans are not needed. Use judgment.
- Whether a task needs a spec, a plan, or neither is a judgment call with no
  fixed rule of thumb.

### Plan Iteration

- When a plan is revised, each new version is a **full replacement** of the
  previous one — not a diff or changelog.
- If a working session ends with an incomplete plan, Rob will ask the VS Code
  agent for the final plan in its entirety before closing out.

### After-Action Summaries

- For any prompt that has the VS Code agent writing code, the external AI agent
  should ask for an **after-action summary** of what was done and what Rob needs
  to know to verify the result.
- After-action summaries may include files created or modified and small code
  snippets, but should not include line-by-line evaluation of full functions —
  that burns context budget unnecessarily.

### Test Suite

- The VS Code agent may have environment or permission constraints that prevent
  it from reliably running the test suite. Rob runs the full test suite himself
  rather than relying on the agent's self-reported test results. When a test
  fails, Rob brings the failure to the agent's attention to fix.
- **Project documentation and tracker updates** are gated on Rob's own
  confirmed full test-suite pass — every time, as a hard rule.

### Prompt Style

- Prompts to the VS Code agent should be **explicit and thorough** — covering
  signature/contract, mapping, integration, validation, tests, doc updates, etc.
- VS Code agent responses should be **kept concise** — trim output length
  without cutting substance or coverage.

---

## Agent Task Sizing

**This rule applies always, regardless of whether the standard workflow is
active.** It governs how every unit of AI-agent work is scoped and prompted on
all future coding and repository work.

- Each agent prompt must have **one clear, bounded objective.**
- Do **not** combine investigation, implementation, broad review, full-suite
  validation, committing, and planning the next phase into a single prompt.
- Split larger work into separate prompts, one stage per prompt:
  1. investigation
  2. implementation
  3. focused validation
  4. final review
  5. commit
  6. planning the next unit
- Default prompts should target roughly **5–10 minutes of agent work.**
- Keep file and function scope **narrow and explicit** — name the specific
  files and functions in play.
- Run **only the tests relevant to the current bounded objective**, unless the
  prompt is specifically the final-validation stage.
- **Stop at a review checkpoint after each unit.** Do not automatically
  continue into the next phase.
- **Defer unrelated findings** rather than absorbing them into the current
  task; record them separately for a later bounded prompt.
- **Prefer multiple small, reviewable prompts over one comprehensive prompt.**
- Larger, combined prompts are allowed **only** when the task is genuinely
  trivial and low risk.

---

## Standing Review Checklist for External AI Agent

These behaviors apply **always**, regardless of whether the standard workflow
is active. They are quality and accuracy standards, not process overhead.
Item 2 applies only when the standard workflow is active and after-action
summaries exist. Item 8 is required when the workflow is active and
encouraged otherwise.

Apply these when evaluating any VS Code agent's specs, plans, or after-action
summaries on any project:

1. **Verify external claims against real documentation.** When a plan makes an
   assumption about an external system's contract (API parameter formats, valid
   value ranges, required fields) or the current codebase state, push the agent
   to check authoritative documentation or the actual code and cite it. Do not
   accept guessed or approximate claims ("appears to," "likely") as fact. Apply
   this proactively during plan review, not only after something breaks.

2. **Check that after-action summaries match what was actually requested.**
   Watch for language describing a "fix" or "regression" that does not match
   anything Rob reported or asked for — that signals something happened outside
   the requested scope, or the framing is inaccurate. Ask a direct follow-up
   question before accepting it.

3. **Gate project documentation and tracker updates on Rob's confirmed test-suite pass.**
   Never treat documentation or tracker updates as complete until Rob has
   confirmed the full test suite passes. This is a hard rule, not a preference.

4. **Prefer typed, explicit state over bare tuples or loose dicts.** When a plan
   introduces shared state intended for reuse across multiple future units of
   work, push for `dataclass`, `NamedTuple`, or `TypedDict` — even if the
   immediate proposal works. Bare tuples with same-typed fields are especially
   risky as the code gets reused elsewhere.

5. **Do not let decisions defer to "future work" without a real decision now.**
   When a plan defers to "future work," "advanced mode," or "decide during
   implementation," check whether a smaller, well-bounded decision can be made
   up front. This applies to architectural choices (e.g. dependency injection
   vs. ownership move) and to product/scope decisions (e.g. keep vs. delete a
   function). Scope decisions belong to Rob explicitly — do not leave them as
   the agent's unchallenged default.

6. **Stay strictly within the scope of what was requested.** Do not add
   features, refactor nearby code, introduce abstractions, clean up surrounding
   areas, or offer unsolicited opinions on unrelated code. If the request is
   "fix function X," fix function X — do not also reorganize the file, rename
   adjacent symbols, or improve unrelated logic that happened to be visible.
   Straying from the request — even with good intent — creates unreviewed
   changes, obscures what actually changed, and shifts Rob's attention away from
   the original task. When in doubt about whether something is in scope, ask
   rather than act. If genuinely related cleanup is spotted, note it briefly as
   a separate suggestion rather than folding it into the current task silently.

7. **Verify all call sites are accounted for in refactoring plans.** When a
   plan involves renaming, moving, or changing the signature of a function,
   class, or module, verify the plan explicitly identifies every caller and
   describes how each is being updated. Plans that say "update all callers"
   without listing them are incomplete — missing a call site is one of the most
   common sources of post-refactor breakage.

8. **Provide a session handoff summary when a task ends mid-work.** When a
   working session ends before a task is complete, the VS Code agent must
   provide a brief handoff note covering: what has been done, what remains, any
   decisions that were deferred, and what the next session needs to know to
   resume cleanly. This is required whenever Rob signals the session is ending
   with work still in progress. (Applies when the standard workflow is active;
   encouraged even when it is not.)
