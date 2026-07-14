# Roadmap & Future Enhancements

*Created 2026-07-14. A living document — this is intentionally forward-looking,
not a commitment. Nothing here is required for the repo to function today.*

This repo currently holds cross-repo AI engineering assets (`rules/`, prompt
library sources + generated outputs, and the build tooling) that the global
Claude Code config (`~/.claude/CLAUDE.md`) `@`-imports. See `README.md` for the
source → generated build contract. This document tracks (1) small optional
follow-ups and (2) the larger direction the repo could grow into.

---

## Part 1 — Deferred / Optional TODOs

Low-cost, self-contained items. Each is a separate bounded task; none is
urgent.

- [ ] **Add a remote backup.** The repo is local-only. Add a `gh` remote
  (private) and push so history survives a machine loss. *Trigger:* whenever
  off-machine backup matters.
- [ ] **Confirm generated library is in sync.** Run
  `python scripts/build_prompt_library.py` then `git diff` to verify
  `prompts/ai_prompt_library.md` and `prompts/prompt_cheatsheet.md` match their
  sources. *Trigger:* after any edit under `ai_prompt_library/`, and as an
  occasional drift check.
- [ ] **Declare the project formally (minimal `pyproject.toml`).** Metadata +
  Python version only, no dependencies. Makes the repo a recognizable Python
  project and gives tools a config anchor. *Trigger:* optional polish now, or
  fold into the first change that adds tooling.
- [ ] **Add a virtual environment + dependency manifest.** Not needed while the
  code is standard-library only. *Trigger — the clean rule:* the moment the
  first third-party dependency is introduced (linter, formatter, test lib,
  packaging), add `.venv` + `requirements.txt` (or `pyproject.toml` deps) in the
  *same* change, and document setup in the README.
- [ ] **Add a `CHANGELOG.md`.** Once the repo has multiple consumers, a running
  log of what changed (especially to `rules/` and prompt sources) makes the
  all-repo impact auditable. *Trigger:* when changes start affecting other
  projects in ways worth announcing.

---

## Part 2 — What This Repo Could Become

The current shape — **canonical sources + a validated build + tests, feeding the
global config** — is the right backbone for a broader shared toolkit. Logical
enhancements, roughly in order of natural adoption:

### A. Shared Claude Code harness config
Centralize behavior that today is per-machine or per-project:
- Reusable **hooks** (e.g. session-start context, pre/post-tool guards).
- Shared **`settings.json` fragments** or a documented base settings profile.
- A documented convention for how projects opt into these.
*Payoff:* consistent agent behavior across every repo, edited in one place.

### B. Reusable skills & slash commands
A `skills/` directory of portable, project-agnostic skills and commands
(scaffolds, review flows, doc generators). The prompt library already proves the
"author once, consume everywhere" model; skills extend it from text to behavior.

### C. Shared engineering config fragments
A `configs/` directory holding the canonical copies of cross-repo config:
`.editorconfig`, linter/formatter/type-checker settings, docstring and
documentation standards, CI snippets. Projects reference or copy from here so
standards don't drift repo to repo.

### D. A real consumption model
As the repo grows beyond `@`-imports, decide *how* projects pull from it:
- **Submodule / pinned reference** — projects pin a version for reproducibility.
- **Installable package** — if the tooling (e.g. `build_prompt_library`) becomes
  something projects invoke, package it so it can be `pip install`-ed.
- **Copy-on-adopt** — simplest; projects vendor what they need.
Choose when the second serious consumer appears, not before.

### E. Versioning & release discipline
Once multiple repos depend on this one, introduce lightweight **tags/releases**
and the `CHANGELOG.md` above, so a change to shared rules is a deliberate,
traceable event rather than a silent global shift.

### F. Tests & CI for the standards themselves
Extend the existing test approach to guard the shared assets: validate that
generated outputs are in sync, that rule/prompt docs stay well-formed, and
(eventually) run these checks in CI on push.

---

## Guiding principles (keep these as it grows)

1. **Single source of truth.** Every shared asset has exactly one canonical
   home here; consumers reference it, they don't fork it.
2. **Source → generated is sacred.** Never hand-edit a generated, imported file;
   edit its source and rebuild. New generated artifacts must follow the same
   pattern (a build step + a DO-NOT-EDIT notice).
3. **All-repo blast radius.** A change here can affect every project. Treat
   edits to `rules/` and prompt sources with corresponding care — small,
   reviewed, and (once versioned) logged.
4. **Add tooling only when it earns its place.** Stay standard-library / config
   light until a concrete need justifies a dependency; then declare it properly.
