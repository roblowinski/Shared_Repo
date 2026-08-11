# Audit and Improve `PROGRAM_ARCHITECTURE.md`

Apply `03_SHARED_DOCUMENTATION_PROTOCOL.md`.

## Target Document

`PROGRAM_ARCHITECTURE.md`

## Purpose and Scope

Describe the internal design and the relationships between major components.

Cover:
- Architectural overview.
- Major packages or modules and their responsibilities.
- Dependency direction.
- Data and control flow.
- User interface, domain, validation, input/output, and reporting layers.
- Configuration and state management.
- Error-handling strategy.
- External dependencies.
- Extension points.
- Architectural constraints, important design decisions, and known debt.

Do not produce an exhaustive file-by-file inventory or preserve obsolete design proposals.

The final document should help a developer understand where a change belongs and which boundaries must be preserved.

## Required Result

Provide the standard audit output defined in the shared protocol, tailored specifically to `PROGRAM_ARCHITECTURE.md`. Do not revise unrelated documents except for necessary cross-reference updates.
