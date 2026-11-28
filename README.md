# How — reusable skills for software projects

How adds a `/how` skill for explaining code, critiquing architecture, and auditing a codebase for concrete issues. It also includes a portable `/verified-work` skill for implementing and verifying software changes across project types.

The portable skills follow the Agent Skills standard and are packaged for Cursor, VS Code / GitHub Copilot, OpenCode, Hermes Agent Desktop, Codex, Gemini CLI, Claude Code, and Kiro. Host-specific copies are regular files rather than symlinks, so Windows checkouts work without symlink support.

## Installation

Project discovery locations:

| Host | Project skill location |
| --- | --- |
| Codex, Gemini CLI, Cursor, OpenCode | `.agents/skills/` |
| VS Code / GitHub Copilot | `.github/skills/` or `.agents/skills/` |
| Claude Code | `.claude/skills/` |
| Kiro | `.kiro/skills/` |
| OpenCode (native) | `.opencode/skills/` |
| Cursor plugin | `skills/` |
| Hermes Agent Desktop | `.agents/skills/` when configured as an external directory, or `~/.hermes/skills/` |

These are copies of the canonical skill folders in `.agents/skills/`. Edit the canonical copy, then synchronize every host copy:

```powershell
py -3 scripts/sync_skills.py
```

### Install for your user

The sync, install, validation, and test scripts require Python 3.10 or later;
CI uses Python 3.12.

From a clone of this public repository, install `verified-work` globally for every supported host:

```powershell
py -3 scripts/install_skill.py --all --skill verified-work
```

Or choose a host:

| Option | User skill location |
| --- | --- |
| `--agents` | `~/.agents/skills/` (Codex, Gemini CLI, Cursor, OpenCode) |
| `--copilot` | `~/.copilot/skills/` |
| `--claude` | `~/.claude/skills/` |
| `--kiro` | `~/.kiro/skills/` |
| `--hermes` | `~/.hermes/skills/` |

`--opencode`, `--codex`, `--gemini`, and `--cursor` are aliases for the shared `~/.agents/skills/` location. For named Hermes profiles, set `HERMES_HOME` before installing.

The installer defaults to `how`; pass `--skill verified-work` for this workflow. It preserves unrelated files and refuses to overwrite conflicting skill files unless `--force` is provided.

### Host-specific notes

- **Copilot:** Start a new chat and invoke `/verified-work`. See [Copilot agent skills](https://docs.github.com/en/copilot/concepts/customizations/agent-skills).
- **Codex:** Skills under `.agents/skills/` are discovered by Codex. Use `/skills` or `$verified-work`. See [Codex skills](https://developers.openai.com/codex/skills/).
- **Gemini CLI:** List skills with `gemini skills list`; workspace and user skills can use `.agents/skills/`. See [Gemini CLI skills](https://geminicli.com/docs/cli/skills/).
- **Claude Code:** Use `/verified-work` from `.claude/skills/` or `~/.claude/skills/`. See [Claude Code skills](https://code.claude.com/docs/en/skills).
- **Kiro:** Import the skill from this repository's `.kiro/skills/verified-work` folder or install it under `~/.kiro/skills/`. See [Kiro Agent Skills](https://kiro.dev/docs/skills/).
- **OpenCode:** OpenCode discovers `.opencode/skills/` and `.agents/skills/`; explicitly mention `@verified-work` to load it. See [OpenCode skills](https://opencode.ai/docs/skills/).
- **Cursor:** Skills are available from `.agents/skills/` and the plugin's `skills/` folder. See [Cursor Agent Skills](https://cursor.com/docs/skills).
- **Hermes Agent Desktop:** Configure `.agents/skills/` as an external directory, or install directly to `~/.hermes/skills/`. See [Hermes skills](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills).

To validate frontmatter and host-copy synchronization:

```powershell
py -3 scripts/validate_skills.py
```

Extra files in a destination are preserved, but validation reports a copy with extra files as out of sync. Move intended additions into the canonical skill before syncing; remove unwanted extras manually.

If a target has different files with the same paths, installation stops without overwriting them; review the conflict before using `--force`. Use `py -3 scripts/install_skill.py --help` for all options.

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
│       ├── how/
│       │   ├── SKILL.md
│       │   └── references/
│       └── verified-work/
│           └── SKILL.md
├── .claude/
│   └── skills/
│       ├── how/
│       └── verified-work/
├── .github/
│   └── skills/
│       ├── how/
│       │   ├── SKILL.md
│       │   └── references/
│       └── verified-work/
│           └── SKILL.md
├── .kiro/
│   └── skills/
│       ├── how/
│       └── verified-work/
├── .opencode/
│   └── skills/
│       ├── how/
│       │   ├── SKILL.md
│       │   └── references/
│       └── verified-work/
│           └── SKILL.md
├── scripts/
│   ├── sync_skills.py
│   ├── validate_skills.py
│   ├── test_validate_skills.py
│   ├── test_install_skill.py
│   └── install_skill.py
└── skills/
    ├── how/
    │   ├── SKILL.md
    │   └── references/
    └── verified-work/
        └── SKILL.md
```

The host-specific directories contain physical copies rather than symlinks so they work in Windows checkouts; keep them synchronized with `.agents/skills`.

## License

MIT
