# How — a skill for understanding and auditing codebases

How adds a `/how` skill for explaining code, critiquing architecture, and auditing a codebase for concrete issues.

The repository supports Cursor and VS Code / GitHub Copilot. The skill is included in both hosts' discovery locations as regular files, so Windows checkouts do not depend on symlink support.

## Installation

### VS Code / GitHub Copilot

The project skill is available at `.github/skills/how`. Copilot discovers project skills in `.github/skills/`.

To install it for your user instead, copy the complete `.github/skills/how` directory to `~/.copilot/skills/how`.

Do not rely on `.agents/skills` for Copilot discovery; that location is used by other Agent Skills harnesses.

To verify installation, start a new VS Code chat, check that `/how` appears in the skill menu, and invoke it with a small explanation or audit request.

### Cursor

Open this repository as a Cursor plugin or add `skills/how` to Cursor's skills directory. The `.cursor-plugin/plugin.json` manifest enables Cursor plugin discovery.

The `skills/how`, `.github/skills/how`, and `.agents/skills/how` directories intentionally contain the same files for host discovery. Keep them in sync when changing the skill.

## What it does

Three modes, selected from your request:

- **Explain** (default) — explore the codebase and produce a structured explanation with sections for Overview, Key Concepts, How It Works, Where Things Live, and Gotchas.
- **Critique** — explain first, then independently assess the architecture and identify design-level trade-offs or problems.
- **Audit** — inspect code for evidence-backed correctness, reliability, maintainability, and defensive security findings. Audit is read-only and reports prioritized findings with locations, impact, and remediation.

For complex questions that span multiple files or services, the skill can decompose exploration into 2–4 parallel angles when subagents are available. It then reconciles their findings. Simple questions run directly in one agent; hosts without subagents use a sequential workflow.

## Example prompts

- "How does message virtualization work?"
- "Walk me through what happens when a user sends a message"
- "How is the auth service structured? Also critique the design."
- "How does the auth middleware check permissions?"
- "Audit this repository for correctness, reliability, and security issues."

## Structure

```text
how/
├── .cursor-plugin/
│   └── plugin.json
├── .agents/
│   └── skills/
│       └── how/
│           ├── SKILL.md
│           └── references/
├── .github/
│   └── skills/
│       └── how/
│           ├── SKILL.md
│           └── references/
└── skills/
    └── how/
        ├── SKILL.md
        └── references/
            ├── explainer-prompt.md
            ├── explorer-prompt.md
            ├── critic-prompt.md
            ├── critique-rubric.md
            ├── audit-prompt.md
            └── audit-rubric.md
```

`skills/how` is the Cursor copy. `.github/skills/how` is the VS Code / Copilot copy. `.agents/skills/how` is for other hosts that support that discovery location. These are physical copies rather than symlinks so they work in Windows checkouts; keep their contents synchronized.

## License

MIT
