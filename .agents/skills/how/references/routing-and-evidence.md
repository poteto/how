# Routing and Evidence

## Route Selection

| Request | Route | Required behavior |
|---|---|---|
| "How does X work?" | Explain | Trace the flow and map the relevant code |
| "Critique this design" | Critique | Explain first, then report lead judgment |
| "Audit this code" | Audit | Verify concrete defects and report severity |
| "How does X work, and is it safe?" | Mixed | Explain, critique, and audit in separate sections |
| "Fix this issue" | Implementation | Explain or audit briefly, then use the coding workflow |

## Citation Levels

- **Confirmed**: Read actual code or verified behavior through an existing check.
- **Inferred**: A reasonable consequence that depends on an unverified branch or runtime condition.
- **Uncertain**: The available evidence is incomplete or internally inconsistent.

Use an exact workspace-relative location whenever possible:

```text
src/auth/middleware.ts:42 — validateSession()
```

## Scope Report

```text
### Scope and Limits
- Scope: ...
- Inspected: ...
- Entry points: ...
- Checks run: ...
- Not inspected: ...
- Subagent availability: ...
- Evidence status: static / test-confirmed / mixed
```

## Verification Example

```text
The audit finding was not confirmed when a caller validated the input before
the flagged function. It should be omitted or downgraded to an uncertain
observation unless another unguarded caller is found.
```
