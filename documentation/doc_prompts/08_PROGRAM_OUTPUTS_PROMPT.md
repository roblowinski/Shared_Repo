# Audit and Improve `PROGRAM_OUTPUTS.md`

Apply `03_SHARED_DOCUMENTATION_PROTOCOL.md`.

## Target Document

`PROGRAM_OUTPUTS.md`

## Purpose and Scope

Define the program’s outputs and how users should interpret them.

Cover as applicable:
- Output folder structure.
- File names and naming conventions.
- Formats.
- Conditions under which each output is created.
- Tables, worksheets, CSV fields, JSON structures, reports, plots, and logs.
- Units, precision, rounding, null values, and warning fields.
- Relationships between outputs.
- Temporary versus final outputs.
- Overwrite and run-identification behavior.
- Interpretation guidance and important limitations.

Verify definitions against the actual output-writing and reporting code.

Keep input schemas in `INPUT_DATA.md`, workflow sequence in `PROGRAM_WORKFLOWS.md`, and mathematical derivations in `MATHEMATICAL_METHODS.md`.

## Required Result

Provide the standard audit output defined in the shared protocol, tailored specifically to `PROGRAM_OUTPUTS.md`. Do not revise unrelated documents except for necessary cross-reference updates.
