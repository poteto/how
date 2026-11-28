---
name: how
description: Explain, critique, and audit codebases.
license: MIT
compatibility: Requires workspace file and symbol-reading tools.
metadata:
  author: Lauren Tan
  version: "0.1.0"
---

# How

Explore the codebase to answer "how does X work?" questions. Produce clear architectural explanations at the level of a senior engineer onboarding onto a subsystem — enough to build a working mental model, not so much that it reads like annotated source code.

## Host Compatibility

This skill works with Cursor, VS Code / GitHub Copilot, OpenCode, and Hermes.

- Prefer the host's read-only code exploration tools and subagents.
- In Cursor, you may use Task subagents.
- In VS Code / GitHub Copilot, use available subagents or direct tools such as workspace search, file search, and file reading.
- In OpenCode, use the read-only exploration tools and subagent support available to the session.
- In Hermes, use `search_files`, `read_file`, `skill_view`, and delegate tools when available.
- Do not require model-specific names or Cursor-only subagent APIs. Use the strongest read-only model or subagent the host makes available.
- If the host cannot spawn subagents, complete the work directly in the same session. A sequential pass is acceptable.

Three modes:

1. **Explain** (default) — explore the codebase and produce a clear explanation
2. **Critique** — explain first, then identify architectural problems and trade-offs
3. **Audit** — inspect code for actionable, evidence-backed implementation findings

Choose **Critique** for design and architecture questions. Choose **Audit** for code-level correctness, reliability, maintainability, or defensive security reviews. If a request explicitly asks for both, do both and keep the findings distinct.

## Request Routing

Classify the request before exploration:

- **Explain**: The user wants understanding, onboarding, or a runtime trace.
- **Critique**: The user wants architectural judgment or design trade-offs.
- **Audit**: The user wants actionable correctness, reliability, maintainability, or security findings.
- **Implementation**: The user asks to change code. This skill can explain or audit first, but implementation belongs to a normal coding workflow.

If the request includes both critique and audit, produce separate explanation, critique, and audit sections. Do not turn a critique into a line-level defect list or an audit into architectural opinions.

## Scope and Limits

Before substantial work, state or record:

- The requested scope and the interpretation used
- Whether the task is explain, critique, audit, or mixed
- Which directories, entry points, tests, and external interfaces were inspected
- Which areas were not inspected
- Whether evidence is static, test-confirmed, or merely inferred
- Whether subagents were available

Keep the scope section brief. Do not present limits as findings.

## Evidence Standard

- Cite workspace-relative paths and exact symbols or line numbers when available.
- Separate **confirmed behavior**, **inferred behavior**, and **uncertain behavior**.
- Distinguish static inspection from runtime verification.
- Prefer callers, tests, configuration, and execution paths over names or comments.
- Do not claim an issue exists until the relevant guard, caller, or test is checked.
- When no actionable evidence exists, say that no finding was confirmed.

## Subagent Limits

Use subagents only when they add real coverage:

- Complex explanations: 2-4 explorer agents plus one synthesizer.
- Complex audits: 2-4 read-only explorer agents plus a final judgment pass.
- Architecture critiques: use independent critics when available, otherwise perform one documented pass.
- One angle per agent; do not duplicate broad repository searches.
- Stop after each angle can trace entry point to effect or explicitly mark an open question.
- De-duplicate overlapping files before synthesis.

If subagents cannot be launched, use the same workflow sequentially. If a host lacks symbol search or read-only enforcement, document the limitation and avoid claiming capabilities the host did not provide.

## Explain Mode

### Step 1 — Understand the Question and Assess Complexity

Parse what the user is asking about. They might say:

- "How does message virtualization work?" — a subsystem
- "How do we handle billing for on-demand usage?" — a feature flow
- "How is the auth service structured?" — an architectural overview
- "Walk me through what happens when a user sends a message" — a runtime trace

Identify the scope. If it's ambiguous, make your best guess and state your interpretation before exploring. Don't ask — explore and let the user redirect if you're off.

**Assess complexity to decide the approach:**

- **Simple** (a single module, a small utility, a narrow question like "how does function X work"): Skip explorer agents entirely. The explainer agent explores and explains in a single pass. Go directly to Step 2b.
- **Complex** (a subsystem spanning multiple files/services, a cross-cutting feature, a full architectural overview): Spawn parallel explorer agents first, then hand off to the explainer. Go to Step 2a.

When in doubt, lean toward the simple path — you can always spawn explorers if the explainer hits a wall.

### Step 2a — Explore (complex questions only)

Decompose the question into 2-4 parallel exploration angles. Each angle should cover a distinct slice of the subsystem so the explorers aren't duplicating work. For example, if the question is "how does message virtualization work?", you might split into:

- Explorer 1: the data model and state management
- Explorer 2: the rendering pipeline and DOM interaction
- Explorer 3: the scroll/measurement infrastructure

The right decomposition depends on the question — use your judgment. For narrow questions, 2 explorers is fine. For broad subsystems, use up to 4.

When subagents are available, launch the explorers concurrently and give each one read-only access. Otherwise, inspect the relevant angles sequentially using the host's search and file-reading tools.

Each explorer gets the same base prompt from `references/explorer-prompt.md`, plus a specific exploration angle telling it which slice to focus on. Each explorer should:
- Start broad by searching relevant directories, files, and symbols
- Follow the thread: once you find an entry point, trace the call chain — callers, callees, data flow, type definitions
- Read the actual code, don't guess from file names
- Stop when you can describe the full path from input to output (or from trigger to effect) without hand-waving any step
- Note things that are surprising, non-obvious, or that a newcomer would get wrong

Each explorer returns structured findings: the components it found, the flow it traced, the files it read, and anything non-obvious. Overlap between explorers is fine — the explainer will reconcile.

Then proceed to Step 3.

### Step 2b — Direct Explain (simple questions)

When subagents are available, spawn a single read-only subagent that explores and explains in one pass. Otherwise, explore and write the explanation directly.

This agent does its own exploration and writes the explanation directly. Read `references/explainer-prompt.md` for the communication style and output format — the agent follows the same structure, it just doesn't have explorer findings as input.

Proceed to Step 4.

### Step 3 — Synthesize (complex questions only)

Once all explorers have returned, spawn a single read-only subagent to synthesize their findings into one coherent explanation. If subagents are unavailable, perform the synthesis directly from your own findings.

The explainer gets all explorers' findings and writes the human-facing explanation (see output format below). Read `references/explainer-prompt.md` for the full prompt template. The explainer reconciles overlapping findings, resolves contradictions, and weaves the separate slices into a unified picture.

### Step 4 — Present

Take the explainer's output and present it to the user. You may lightly edit for clarity or add context from the conversation, but don't substantially rewrite — the explainer agent's communication is the product.

### Output Format

The explanation should follow this structure, but adapt it to what makes sense for the question. Not every section is needed for every question.

**Overview** — 1-2 paragraphs. What is this thing, what does it do, why does it exist. Someone should be able to read this and decide whether they need to keep reading.

**Key Concepts** — The important types, services, or abstractions. Brief definition of each, not exhaustive — just the ones needed to understand the rest.

**How It Works** — The core of the explanation. Walk through the flow: what triggers it, what happens step by step, where does data go, what are the decision points. Use prose, not pseudocode. Reference specific files and functions so the reader can go look, but don't dump code blocks unless a specific snippet is genuinely necessary to understand the point.

**Where Things Live** — A brief map of the relevant files/directories. Not every file — just the ones someone would need to find to start working in this area.

**Gotchas** — Things that are non-obvious, surprising, or that would trip someone up. Historical context that explains why something looks weird. Known sharp edges.

## Critique Mode

Triggered when the user asks to evaluate architecture or design trade-offs. Use Audit Mode for code-level issue reviews.

### Step 1 — Explain First

Run the full explain flow above (Steps 1-4). You need to understand the architecture before you can critique it.

### Step 2 — Spawn Critics

After the explanation is complete, spawn multiple independent architectural critics if the host supports it. Give each critic read-only access and use different available models or agents where possible. If subagents are unavailable, perform a single independent critique pass using the same rubric.

Read `references/critic-prompt.md` for the prompt template. Each critic gets:
1. The explanation from Step 1 (so they don't waste time re-exploring)
2. The relevant file paths (so they can read the actual code)
3. The architectural critique rubric from `references/critique-rubric.md`

### Step 3 — Lead Judgment

You're a pragmatic lead, not an aggregator.

Categorize findings:
- **Act on** — Architectural problems worth fixing now
- **Consider** — Real concerns, but the cost/benefit is unclear
- **Noted** — Valid observations, low priority
- **Dismissed** — Wrong, missing context, or style preference

Present the explanation first (from Step 1), then the critique verdict below it. The explanation should stand on its own — someone who just wants to understand the system shouldn't have to wade through critique.

## Audit Mode

Use this mode when asked to audit, review, or analyze code for implementation issues. Unlike Critique Mode, Audit focuses on concrete behavior and evidence in the code, not architectural trade-offs alone. Do not make changes.

### Step 1 — Set Scope

Identify whether the request targets specific files, a subsystem, or the whole repository. If the scope is broad, map the repository first and state the areas inspected and any limits. Prioritize application code, entry points, trust boundaries, data handling, error paths, and relevant tests or configuration.

### Step 2 — Inspect and Trace

Read the relevant implementations rather than inferring behavior from names or comments. Trace important inputs through the code, including validation, authorization, state changes, external calls, error handling, and outputs. Use the checklist in `references/audit-rubric.md`.

For a complex audit, decompose the repository into distinct components and use 2–4 read-only explorers when available. Give each a specific scope and the audit prompt in `references/audit-prompt.md`. For a small audit or a host without subagents, inspect the code directly.

### Step 3 — Verify Findings

For every candidate finding, confirm the relevant code path and look for guards, tests, or callers that may change the conclusion. Report only actionable issues with concrete evidence. Distinguish confirmed behavior from uncertainty, and do not present stylistic preferences or hypothetical risks as defects.

Run only existing checks that are clearly relevant and non-destructive. Do not install dependencies, deploy, mutate data, or run intrusive security tests. Do not provide exploit instructions, weaponized payloads, or procedures for attacking a live target; describe security impact defensively and recommend mitigation.

### Step 4 — Report

Use `references/audit-prompt.md` as the output guide. Order findings by severity, include exact file and symbol references, explain practical impact, and give a specific remediation direction. State the audit scope, checks run, and important limitations. If no actionable findings are supported by evidence, say so.

Do not silently edit or fix issues during an audit. Offer remediation separately or wait for the user to request changes.

## References

- Use [routing-and-evidence.md](references/routing-and-evidence.md) for request routing, confidence, citations, and scope reports.
- Use [examples.md](references/examples.md) for accepted explanation and audit examples.
- Use [explorer-prompt.md](references/explorer-prompt.md) for complex evidence collection.
- Use [explainer-prompt.md](references/explainer-prompt.md) for final explanation synthesis.
- Use [critic-prompt.md](references/critic-prompt.md) and [critique-rubric.md](references/critique-rubric.md) for architecture critique.
- Use [audit-prompt.md](references/audit-prompt.md) and [audit-rubric.md](references/audit-rubric.md) for implementation audits.
