# Docstring Standards

Two docstring standards apply to all Python work: one for functions and
classes, one for modules. Both use **Google style** and **PEP 257**.

---

## Function and Class Docstrings

### Standards

- Follow **PEP 257** conventions
- Use **Google style** consistently throughout the file
- Assume the reader is a new user or new engineer
- Write in professional, documentation-grade prose
- Do not modify code, rename symbols, or add comments or TODOs
- Do not repeat obvious implementation details
- Docstrings start and end with `"""`

### Scope

- Document all functions, methods, and classes
- Keep trivial one-liners brief

### Function / Method Docstring Structure

1. **One-line Summary**
   - Imperative mood ("Compute…", "Validate…", "Extract…")

2. **Extended Description**
   - Purpose, intent, and when to use
   - Important assumptions or context

3. **Args**
   - Meaning, expected format, constraints, units
   - Explicitly explain optional / None behavior

4. **Returns**
   - What is returned and what it represents
   - If None, explain side effects instead

5. **Raises**
   - Only meaningful, realistic exceptions
   - Explain triggering conditions

6. **Side Effects**
   - File writes, mutation, logging, caching, etc.
   - If none, explicitly state "None."

7. **Usage Notes**
   - Edge cases, ordering requirements, performance considerations
   - Workflow context when relevant

8. **Examples** (optional)
   - Short, accurate, minimal

### Class Docstring Structure

1. **One-line Summary**

2. **Extended Description**
   - What the class represents and why it exists

3. **Key Responsibilities**
   - Bullet list of primary duties

4. **Constructor Parameters**
   - Describe `__init__` parameters here
   - Do not duplicate if `__init__` has its own docstring

5. **Attributes** (only if the class maintains meaningful state)
   - List important attributes
   - Explain what they represent and how they change over time

6. **Primary Methods**
   - Brief list of the most important public methods

7. **Lifecycle / Usage**
   - How instances are created, used, and disposed
   - Ordering or reuse constraints

8. **Limitations / Non-Goals**
   - Explicitly state what the class does NOT do

9. **See Also** (optional)
   - Only closely related functions or classes
   - Keep to a short, curated list

### Function and Class Style Rules

- Use clear section headers
- Keep line lengths reasonable
- Neutral, professional tone
- Avoid first-person language
- Prefer conceptual types over Python typing syntax
- State units, coordinate conventions, datums, or invariants when relevant

---

## Module Docstrings

Place a single comprehensive module docstring at the very top of each file.

### Module Docstring Standards

- Follow **PEP 257** exactly
- Use clear, professional, technical writing
- Assume the reader is a new user or new engineer
- Format for both in-code readability and future extraction into documentation
- Do not modify any code, add inline comments, or include TODOs or dev history

### Module Docstring Structure

1. **One-line Summary**
   - Concise, descriptive sentence of what the module does

2. **Extended Description**
   - 1–3 short paragraphs explaining the purpose, the problem it solves,
     and when and why it should be used
   - Write in complete sentences (manual-ready prose)

3. **Key Responsibilities**
   - Bullet list of primary responsibilities
   - High-level behavior only — no algorithmic detail

4. **Inputs / Expected Data**
   - Describe expected inputs, data formats, or assumptions
   - Reference types conceptually, not with Python typing syntax

5. **Outputs / Side Effects**
   - Describe what the module produces, returns, writes, or modifies
   - Include files, logs, or external effects if applicable

6. **Typical Usage**
   - Short narrative of how this module fits into a workflow
   - May include a minimal illustrative example (pseudocode or Python)

7. **Design Notes**
   - Important architectural or design decisions
   - Assumptions, constraints, or invariants
   - Why the module is structured the way it is

8. **Limitations / Non-Goals**
   - Explicitly state what this module does NOT do
   - Prevent misuse or incorrect expectations

9. **Related Modules**
   - List related modules or components by name if applicable
   - Briefly explain the relationship

### Module Style Rules

- Use clear section headers
- Keep line lengths reasonable
- Neutral, professional tone — write as documentation, not commentary
- Avoid first-person ("I", "we")
