#!/usr/bin/env python3
"""Install the carbon-lca-screening skill into a harness skill directory.

The canonical skill lives in `.opencode/skills/carbon-lca-screening/`.
This copies it (whole directory, so all references/templates/scripts come
along) to a harness-specific location for global use outside this repo:

    python3 tools/install_skill.py --target opencode            # ~/.config/opencode/skills/
    python3 tools/install_skill.py --target claude              # ~/.claude/skills/
    python3 tools/install_skill.py --target copilot             # ./.github/skills/ (workspace, --workspace PATH)
    python3 tools/install_skill.py --target all --dry-run       # show the plan only

Refuses to overwrite an existing install unless --force is given.
Stdlib only.
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / ".opencode" / "skills" / "carbon-lca-screening"
SKILL_NAME = "carbon-lca-screening"


def destinations(target: str, workspace: Path) -> list[Path]:
    home = Path.home()
    mapping = {
        "opencode": [home / ".config" / "opencode" / "skills" / SKILL_NAME],
        "claude": [home / ".claude" / "skills" / SKILL_NAME],
        "copilot": [workspace / ".github" / "skills" / SKILL_NAME],
    }
    if target == "all":
        return mapping["opencode"] + mapping["claude"] + mapping["copilot"]
    return mapping[target]


def main(argv=None):
    ap = argparse.ArgumentParser(description="Install the carbon-lca-screening skill for OpenCode, Claude Code, or GitHub Copilot.")
    ap.add_argument("--target", choices=["opencode", "claude", "copilot", "all"], default="all", help="Harness to install for (default: all)")
    ap.add_argument("--workspace", type=Path, default=Path("."), help="Workspace root for the copilot target (default: current directory)")
    ap.add_argument("--force", action="store_true", help="Replace an existing install")
    ap.add_argument("--dry-run", action="store_true", help="Print the plan without writing anything")
    args = ap.parse_args(argv)

    if not (SOURCE / "SKILL.md").is_file():
        print(f"canonical skill not found at {SOURCE}", file=sys.stderr)
        return 1

    failures = 0
    for dest in destinations(args.target, args.workspace):
        exists = dest.exists()
        print(f"{'PLAN' if args.dry_run else 'INSTALL'}: {SOURCE} -> {dest}" + (" (exists)" if exists else ""))
        if args.dry_run:
            continue
        if exists and not args.force:
            print(f"  skipped: destination exists (re-run with --force to replace)", file=sys.stderr)
            failures += 1
            continue
        if exists:
            shutil.rmtree(dest)
        shutil.copytree(
            SOURCE,
            dest,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"),
        )
        print(f"  installed {SKILL_NAME} ({sum(1 for _ in dest.rglob('*') if _.is_file())} files)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
