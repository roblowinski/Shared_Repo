# TODO

Authoritative work tracker for the `shared` repository, per
`../../../documentation/DOC_STRUCTURE.md`.

## Active

- **Implement the new project scaffolder.** Build `scripts/new_project.py`,
  `templates/profiles.toml`, `templates/NEW_PROJECT.md`, and the
  `templates/project/` template set per the approved design at
  `../specs/2026-08-11-new-project-scaffolder-design.md`. Implementation plan
  ready at `../plans/2026-08-11-new-project-scaffolder.md` — 10 tasks, not yet
  started.
- **Add the `NEW_PROJECT.md` pointer to `USER_GUIDE.md`.** Workflow A Step 0
  references the scaffolder presets; the guide needs a forward pointer so the
  two read as one sequence. Blocked on the scaffolder existing.
- **Register the scaffolder in the global agent configs.** One line in
  `~/.claude/CLAUDE.md` and `~/.codex/AGENTS.md` pointing at
  `templates/NEW_PROJECT.md`. Blocked on the scaffolder existing.
- **Write `DEVELOPMENT_GUIDE.md`.** Marked Present in
  `../docset/DOCSET_STATUS.md`; placeholder only. Content pass runs through
  `01_DOC_STANDARDS.md` and `10_DEVELOPMENT_GUIDE_PROMPT.md`.

## Deferred

- **Environment maintenance — align the PATH Codex CLI with the MXC-capable IDE client.**
  Recorded 2026-12-02: PATH resolves to `C:/SOFTWARE/node.js/codex.cmd`
  (`0.125.0`); the secondary `%APPDATA%/npm` package also records `0.125.0`.
  The verified VS Code client is `0.173.0-alpha.4.1`; the documented MXC
  check requires CLI `0.162.0` or later. Review the old CLI's compatibility
  with the shared MXC setting as a separate owner-approved environment task.
  No upgrade, install, shim or PATH change is authorized by this item. See
  [Windows sandbox guidance](../../../USER_GUIDE.md#windows-codex-sandbox-and-python-temporary-directories).

- **Re-run the docset applicability evaluation** once the scaffolder and its
  test suite land. `PROGRAM_TESTING.md` and `CHANGELOG.md` are provisional.
- Remaining `ROADMAP.md` phases — continuity tooling, the state validator, the
  cross-repository dashboard, and release formalization.
