# Portability: running the kit outside OpenCode

The canonical sources live in `.opencode/` (OpenCode project layout) and
are the only files you should edit. Everything else — `.claude/`,
`.github/`, `AGENTS.md`, `CLAUDE.md` — is **generated** from them by
`tools/generate_harness_adapters.py`. CI and the smoke test run the
generator with `--check`, so adapters cannot silently drift.

## Support matrix (v0.1.0)

| Capability | OpenCode (native) | Claude Code (adapter) | GitHub Copilot / VS Code (adapter) | Generic harness |
|---|---|---|---|---|
| Entry point | `/lca-screen` command → hidden `lca-orchestrator` primary agent | `/lca-screen` command; main agent launches the orchestrator subagent | `/lca-screen` prompt → select the `lca-orchestrator` custom agent | Read `AGENTS.md`, then follow the canonical skill manually |
| Agent definitions | `.opencode/agents/lca-*.md` (mode/hidden/permissions) | `.claude/agents/lca-*.md` (name/description; tools inherited) | `.github/agents/lca-*.agent.md` (name/description) | Agent prompts in `.opencode/agents/` as plain Markdown |
| Skill discovery | `.opencode/skills/carbon-lca-screening/` auto-discovered | `.claude/skills/carbon-lca-screening/` shim → canonical skill in-repo | `.github/skills/carbon-lca-screening/` shim → canonical skill in-repo | Canonical `SKILL.md` path named in `AGENTS.md` |
| Subagent spawning | Native subagent tool, permission-gated to `lca-*` | Task tool with the `lca-*` subagent names | File-based handoffs between agent sessions (capability depends on your Copilot mode/version) | Manual: run each agent prompt in sequence, passing files |
| Gates (brief confirmation, format gate) | Enforced by orchestrator prompt + permission syntax | Instruction-level (same prompts; no permission-syntax translation) | Instruction-level | Instruction-level |
| Deterministic core (Excel/figures/scripts) | Identical everywhere — plain Python paths relative to the run folder | Same | Same | Same |

**Validation honesty:** OpenCode support is exercised end to end (the
checked-in toy-car run). Claude Code and Copilot adapters are validated
structurally — generated-file drift checks (`--check` in the smoke test
and CI), frontmatter conformance, and path resolution — because an
interactive run inside those harnesses cannot be executed in CI. If you
run the kit in Claude Code or Copilot, the file-based handoffs make the
process inspectable at every phase even if orchestration differs.

## Using it in each harness

### Any harness — clone and open the repo

```bash
git clone https://github.com/lugasraka/carbon-lca-screening.git
cd carbon-lca-screening
```

Project-level adapters are auto-discovered from the working directory,
so no copying is needed for in-repo use. Or download the source zip/tar
from the GitHub release (the `v0.1.0` tag) — adapters are committed
files, so they're included.

### OpenCode

```text
/lca-screen <your-lci-pdf-or-spreadsheet> [optional project name]
```

### Claude Code

```text
/lca-screen <your-lci-pdf-or-spreadsheet> [optional project name]
```

(`.claude/commands/lca-screen.md` in the repo root, loaded automatically
when you open the repo in Claude Code.)

### GitHub Copilot (VS Code)

In Copilot Chat, select the **lca-orchestrator** agent, or run the
`/lca-screen` prompt from `.github/prompts/` and give it your input
paths. `.github/muse-instructions.md` orients any Copilot session in
this repo to the canonical skill and the non-negotiable rules.

### Global skill install (outside this repo)

```bash
python3 tools/install_skill.py --target all --dry-run   # preview
python3 tools/install_skill.py --target claude          # ~/.claude/skills/
python3 tools/install_skill.py --target opencode        # ~/.config/opencode/skills/
python3 tools/install_skill.py --target copilot --workspace .   # ./.github/skills/
```

Project-level agent/command adapters are intentionally *not* installed
globally by this script — the specialist agents are designed to run
inside a run folder in a checkout of this kit. For global use, clone the
repo once and open it in your harness of choice.

## Maintaining the adapters

1. Edit only canonical files under `.opencode/`.
2. Run `python3 tools/generate_harness_adapters.py`.
3. Commit canonical + generated together; CI fails if they drift.

## Forking

Forks work as-is: everything the workflow needs at runtime is relative
paths inside the repo (generators resolve their own folder). The two
things to re-check after a fork are (a) figure/script templates assume
the run-folder layout documented in the skill, and (b) output formats
such as PDF need Chrome/Chromium on the machine, wherever the agent runs.
