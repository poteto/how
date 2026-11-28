# Code Audit Rubric

Use the lenses relevant to the request and repository. This rubric supports defensive, read-only analysis; it is not a penetration-testing procedure.

## Correctness

- Do inputs and state transitions produce the behavior the code intends?
- Are boundary values, empty values, malformed data, and unexpected states handled?
- Do callers and callees agree on contracts, types, and return values?
- Do tests cover important branches and failure cases?

## Security and Trust Boundaries

- Is untrusted input validated before it affects sensitive operations?
- Are authorization and ownership checks applied at the relevant boundaries?
- Are secrets, personal data, and security-sensitive values handled safely?
- Are external inputs, file paths, deserialization, and command or query construction handled defensively?
- Describe potential impact and mitigation only. Do not provide exploit chains, payloads, or live-target attack procedures.

## Reliability

- Are errors surfaced and handled without hiding failures or returning misleading success values?
- Are resources, concurrency, retries, and timeouts managed appropriately?
- Can partial failure leave inconsistent state?
- Are external dependencies and unavailable services handled safely?

## Maintainability

- Are there duplicated rules, unclear ownership boundaries, or tightly coupled components that cause concrete change or testing risks?
- Are configuration and defaults consistent with actual runtime behavior?
- Are comments, docs, and tests materially inconsistent with implementation?

## Evidence and Severity

Do not treat every rubric question as a defect. Report only specific, actionable problems supported by the code or relevant checks. Explain conditions and uncertainty.

- **Critical:** Credible, severe impact affecting sensitive data or core system integrity with few meaningful prerequisites.
- **High:** Serious impact in an important path, or a security/reliability issue that is practical under realistic conditions.
- **Medium:** Meaningful impact with narrower conditions or scope.
- **Low:** Limited impact, but still a concrete defect worth tracking.

Use confidence separately from severity. A severe but weakly evidenced suspicion should be reported as uncertain or omitted until verified.
