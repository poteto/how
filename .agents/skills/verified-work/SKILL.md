---
name: verified-work
description: Implement and verify software changes with relevant checks.
license: MIT
compatibility: Adapt to the project and tools available in the current host.
metadata:
  version: "0.1.0"
---

# Verified Work

Use this workflow when implementing or debugging software changes. Adapt it to
the repository, language, application type, risk, and tools available. Do not
assume a particular framework, test runner, deployment environment, or host.

The goal is not to run every possible check. It is to gather enough relevant
evidence to show that the requested change works, fits the project, and has no
obvious unintended effects.

## 1. Understand the task and project

- Read applicable project instructions and documentation before acting.
- Inspect the relevant implementation, callers, existing tests, and current
  working-tree changes. Preserve unrelated user changes.
- Restate the intended behavior as observable acceptance criteria. Identify
  assumptions and ask about ambiguities that materially affect behavior or
  risk; otherwise state reasonable assumptions.
- For an existing project, run a small relevant baseline check when useful.
  Distinguish pre-existing failures from failures introduced by the change.

## 2. Plan a bounded change

- Choose the smallest change that satisfies the acceptance criteria.
- Identify the checks that can demonstrate each important criterion.
- Prefer existing project scripts, test patterns, and tooling. Do not add
  dependencies or new verification infrastructure unless the task needs them.
- Get human confirmation before deployments, destructive actions, production
  changes, or other consequential actions that were not explicitly authorized.

## 3. Implement and verify

Select checks based on the change; use only the relevant layers:

- **Behavior:** focused unit, integration, or end-to-end tests for the changed
  behavior and important edge cases. Prefer assertions on observable outcomes;
  for regression tests, confirm the test fails if the defect is reintroduced.
  Avoid tests that merely restate the implementation.
- **Project integrity:** existing type checks, linters, format checks, builds,
  or static analysis.
- **Runtime behavior:** run the application or affected component and exercise
  the real flow where practical. For UI work, inspect the rendered interaction;
  for APIs or services, exercise representative requests and error paths.
- **Risk-specific concerns:** check security, privacy, permissions, data
  handling, performance, accessibility, migrations, or deployment behavior
  when the change could affect them.

Scale verification to impact and reversibility:

- **Low-risk, reversible changes:** run focused checks for the changed behavior.
- **User-facing or cross-component changes:** verify the relevant integration
  or runtime flow as well as focused tests.
- **High-impact or hard-to-reverse changes:** such as those affecting security,
  sensitive data, migrations, or production; use independent evidence and get
  human approval before consequential actions. Passing tests alone does not
  authorize a release or deployment.

Use the smallest relevant checks first, then expand if results or risk warrant
it. Do not install tools or dependencies just to run optional checks. If a
needed check cannot run, explain why and use an appropriate alternative when
possible.

When a check fails:

1. Capture the failure and reproduce it if practical.
2. Trace the relevant code and identify the cause; do not guess from the error
   message alone.
3. Make a focused correction and rerun the failing check plus relevant
   regression checks.

Do not treat an agent's own review, a passing test suite, or a successful build
as proof of all correctness or security. Check that the verification actually
covers the acceptance criteria. For consequential changes, use independent
evidence and retain human review and approval.

## 4. Review the result

- Inspect the final diff for scope, unintended behavior, generated files,
  secrets, and consistency with project conventions.
- Confirm each acceptance criterion against test results or observed behavior.
- Do not silently skip failed checks or present unrun checks as successful.
- Do not merge, release, or deploy unless requested and authorized.

## 5. Report evidence

Summarize:

- What changed and how it meets the requested behavior.
- Checks actually run and their outcomes.
- Checks not run, relevant limitations, and remaining risks.
- Any decision or approval still needed.

Be precise: distinguish tested behavior from static inspection, inference, and
uncertainty. Never claim that a change is production-ready solely because
automated checks passed.
