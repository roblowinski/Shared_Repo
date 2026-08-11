# Audit and Improve `INPUT_DATA.md`

Apply `03_SHARED_DOCUMENTATION_PROTOCOL.md`.

## Target Document

`INPUT_DATA.md`

## Purpose and Scope

First determine whether a separate input-data document is justified.

It is applicable when preparing, validating, organizing, or interpreting input data is a substantial user responsibility.

Cover as applicable:
- Supported input types.
- Required and optional files.
- Folder structure and naming rules.
- Formats, schemas, fields, data types, and units.
- Coordinate systems, datums, sign conventions, dates, times, and encoding.
- Missing values, duplicates, sorting, and identifiers.
- Validation and cross-file consistency rules.
- Preprocessing and data-quality expectations.
- Example datasets.
- Common errors.
- Version compatibility.

Verify all requirements against input readers, validators, schemas, tests, and examples.

If inputs are simple, recommend documenting them in `TECHNICAL_REFERENCE.md` instead.

## Required Result

Provide the standard audit output defined in the shared protocol, tailored specifically to `INPUT_DATA.md`. Do not revise unrelated documents except for necessary cross-reference updates.
