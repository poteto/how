# How — a skill for understanding and auditing codebases

How adds a `/how` skill for explaining code, critiquing architecture, and auditing a codebase for concrete issues.

The repository supports Cursor, VS Code / GitHub Copilot, OpenCode, and Hermes Agent Desktop. The skill is included in each host's discovery location as regular files, so Windows checkouts do not depend on symlink support.

## Installation

### VS Code / GitHub Copilot

The project skill is available at `.github/skills/how` and `.agents/skills/how`. Copilot discovers project skills in both locations; `.github/skills` is the Copilot-specific copy, while `.agents/skills` is shared with other skill-compatible hosts. See the [Copilot agent skills documentation](https://docs.github.com/en/copilot/concepts/customizations/agent-skills).

To install it for your user instead, copy the complete `.github/skills/how` directory to `~/.copilot/skills/how`.

To verify installation, start a new VS Code chat, check that `/how` appears in the skill menu, and invoke it with a small explanation or audit request.

### OpenCode

The project skill is available at `.opencode/skills/how` and `.agents/skills/how`. OpenCode searches both project locations; see the [OpenCode skills documentation](https://opencode.ai/docs/skills/).

For personal installation:

```text
~/.agents/skills/how/SKILL.md
```

On Windows, place the copied directory under `%USERPROFILE%\.agents\skills\how`. Reload skills from an existing OpenCode session or start a new session.

OpenCode does not expose skills as slash commands. It advertises relevant skills automatically; to request this one explicitly, mention `@how` in your prompt.

### Hermes Agent Desktop

Hermes uses `~/.hermes/skills/how/SKILL.md` as its personal skill directory. To share the portable skill directory with Hermes, add it as an external directory in Hermes configuration. See the [Hermes skills documentation](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills):

```yaml
skills:
  external_dirs:
    - ~/.agents/skills
```

Or install the portable copy:

```powershell
py -3 scripts/install_skill.py --hermes
```

For a named Hermes profile, set `HERMES_HOME` to that profile directory before running the installer.

Verify with `/skills`, `/how`, or by asking Hermes to explain or audit code.

### Cursor

Open this repository as a Cursor plugin or add `skills/how` to Cursor's skills directory. The `.cursor-plugin/plugin.json` manifest enables Cursor plugin discovery.

The skill copies are intentionally synchronized for host discovery:

- `skills/how` — Cursor
- `.github/skills/how` — VS Code / GitHub Copilot
- `.opencode/skills/how` — OpenCode
- `.agents/skills/how` — shared portable/OpenCode/Hermes location

Edit `.agents/skills/how`, then run `py -3 scripts/sync_skills.py`. The script also copies the skill to `.opencode/skills/how`, `.github/skills/how`, and `skills/how`, updating matching files without deleting unrelated files already in those directories.

To validate frontmatter and copy synchronization:

```powershell
py -3 scripts/validate_skills.py
```

Extra files in a destination are preserved, but validation reports a copy with extra files as out of sync. Move intended additions into the canonical skill before syncing; remove unwanted extras manually.

To install personal copies for multiple hosts:

```powershell
py -3 scripts/install_skill.py --all
```

The installer preserves unrelated files. If a target already contains different files with the same paths, it stops without overwriting them; review the conflict, then use `--force` only if you intend to replace those matching files. `--force` still does not delete unrelated files. Use `py -3 scripts/install_skill.py --help` for individual targets.

The automated checks validate metadata, references, synchronized package files, and safe install/sync behavior. They do not launch the host applications; verify discovery in each app after installation.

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
│               ├── routing-and-evidence.md
│               ├── examples.md
│               ├── explainer-prompt.md
│               ├── explorer-prompt.md
│               ├── critic-prompt.md
│               ├── critique-rubric.md
│               ├── audit-prompt.md
│               └── audit-rubric.md
├── .github/
│   └── skills/
│       └── how/
│           ├── SKILL.md
│           └── references/
├── .opencode/
│   └── skills/
│       └── how/
│           ├── SKILL.md
│           └── references/
├── scripts/
│   ├── sync_skills.py
│   ├── validate_skills.py
│   ├── test_validate_skills.py
│   ├── test_install_skill.py
│   └── install_skill.py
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
