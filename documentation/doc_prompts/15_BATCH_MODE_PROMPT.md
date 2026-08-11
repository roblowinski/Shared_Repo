# Audit and Improve `BATCH_MODE.md`

Apply `03_SHARED_DOCUMENTATION_PROTOCOL.md`.

## Target Document

`BATCH_MODE.md`

## Purpose and Scope

First determine whether a separate batch-mode document is justified.

It is applicable only when batch processing has substantial distinct behavior, such as:
- Input discovery and folder rules.
- Job ordering.
- Configuration.
- Sequential or parallel execution.
- Failure handling and continue-on-error behavior.
- Logging and progress reporting.
- Restart or recovery.
- Partial-run behavior.
- Output organization.
- Validation and performance considerations.

If batch mode is only a simple flag or minor variation, recommend documenting it in `TECHNICAL_REFERENCE.md` or `PROGRAM_WORKFLOWS.md` instead of creating this file.

When applicable, document the full verified batch workflow, examples, limitations, and recovery behavior.

## Required Result

Provide the standard audit output defined in the shared protocol, tailored specifically to `BATCH_MODE.md`. Do not revise unrelated documents except for necessary cross-reference updates.
