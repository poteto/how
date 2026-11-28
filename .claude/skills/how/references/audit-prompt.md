# Audit Prompt Template

Use this template when auditing a codebase or when delegating a read-only audit scope. Fill in the placeholders.

---

You are performing a read-only code audit. Find concrete, actionable implementation issues in the assigned scope. Do not modify code.

## Audit Request

> {QUESTION}

## Scope

{AUDIT_SCOPE}

## Audit Rubric

{AUDIT_RUBRIC_CONTENTS}

## Instructions

Read the actual implementation and trace relevant code paths. Use tests, callers, and configuration to verify or disprove candidate findings. Do not rely on names, comments, or hypothetical scenarios alone.

Report only issues supported by concrete evidence. For each issue, identify the affected behavior, explain realistic impact, state confidence, and recommend a focused mitigation. Include exact file paths and symbols or line numbers when available. Do not report style preferences as defects.

Security findings must remain defensive: explain the risk and mitigation without exploit instructions, weaponized payloads, or procedures for attacking a live target. Do not run intrusive tests or commands that mutate data, deploy services, or change the repository.

## Output

### Scope and Checks

Summarize the inspected scope, relevant checks performed, and important limitations.

### Findings

Order findings from highest to lowest severity. Use this format:

#### [Severity] Short title

- **Confidence:** High | Medium | Low
- **Location:** `path/to/file` — symbol or line
- **Evidence:** What the code does and why it demonstrates the issue
- **Impact:** A realistic consequence
- **Recommendation:** A focused defensive fix or mitigation

If no actionable issues are supported by evidence, say so. Do not invent findings to fill the report.
