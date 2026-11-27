#!/usr/bin/env python3
"""Install the evolution-atlas skill into one or more AI agents' skill directories.

Uses only the Python standard library. Works on Windows, macOS and Linux.

Usage:
    python install.py                       # install to all detected agents
    python install.py claude cursor         # install to selected agents only
    python install.py --list                # list all supported targets
    python install.py --uninstall           # remove from all detected agents
    python install.py --force               # overwrite existing installs
"""

import argparse
import shutil
import sys
from pathlib import Path

SKILL_NAME = "evolution-atlas"

# (key, display name, global skill root relative to home)
AGENTS = [
    ("workbuddy", "WorkBuddy", ".workbuddy/skills"),
    ("claude", "Claude Code", ".claude/skills"),
    ("cursor", "Cursor", ".cursor/skills"),
    ("codex", "OpenAI Codex", ".codex/skills"),
    ("copilot", "GitHub Copilot", ".copilot/skills"),
    ("openclaw", "OpenClaw", ".openclaw/skills"),
]

# Files/dirs that make up the skill; everything else in the repo is not copied.
PAYLOAD = ["SKILL.md", "README.md", "references", "assets"]


def home() -> Path:
    return Path.home()


def target_dir(rel: str) -> Path:
    return home() / Path(*rel.split("/")) / SKILL_NAME


def source_dir() -> Path:
    return Path(__file__).resolve().parent


def available_targets():
    """Yield (key, name, path) for agents whose skill root already exists."""
    for key, name, rel in AGENTS:
        path = target_dir(rel)
        if path.parent.is_dir():
            yield key, name, path


def install(path: Path, force: bool) -> bool:
    src = source_dir()
    if not (src / "SKILL.md").is_file():
        print("  ERROR: SKILL.md not found next to install.py; refusing to continue.")
        return False
    if path.exists():
        if not force:
            print(f"  SKIP  {path} (already installed; use --force to overwrite)")
            return False
        shutil.rmtree(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.mkdir(parents=True)
    for item in PAYLOAD:
        s = src / item
        if not s.exists():
            continue
        d = path / item
        if s.is_dir():
            shutil.copytree(s, d)
        else:
            shutil.copy2(s, d)
    print(f"  OK    {path}")
    return True


def uninstall(path: Path) -> bool:
    if not path.exists():
        print(f"  SKIP  {path} (not installed)")
        return False
    shutil.rmtree(path)
    print(f"  OK    removed {path}")
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description=f"Install {SKILL_NAME} into AI agent skill directories")
    ap.add_argument("agents", nargs="*", help="agent keys to target (default: all detected)")
    ap.add_argument("--list", action="store_true", help="list all supported agents and exit")
    ap.add_argument("--uninstall", action="store_true", help="remove the skill instead of installing")
    ap.add_argument("--force", action="store_true", help="overwrite an existing installation")
    args = ap.parse_args()

    if args.list:
        print(f"Supported agents for {SKILL_NAME}:\n")
        for key, name, rel in AGENTS:
            path = target_dir(rel)
            status = "detected" if path.parent.is_dir() else "not present"
            print(f"  {key:10s} {name:16s} {status:12s} {path}")
        return 0

    detected = {key: (name, path) for key, name, path in available_targets()}
    if args.agents:
        unknown = [a for a in args.agents if a not in dict((k, n) for k, n, _ in AGENTS)]
        if unknown:
            print(f"Unknown agent(s): {', '.join(unknown)}. Run with --list to see valid keys.")
            return 2
        targets = []
        for key in args.agents:
            for k, name, rel in AGENTS:
                if k == key:
                    targets.append((name, target_dir(rel)))
    else:
        targets = [(name, path) for name, path in detected.values()]

    if not targets:
        print("No supported agent directory detected. Run with --list to see targets,")
        print("or pass an agent key explicitly (e.g. python install.py claude).")
        return 1

    verb = "UNINSTALL" if args.uninstall else "INSTALL"
    print(f"{verb} {SKILL_NAME} ({len(targets)} target(s)):")
    ok = 0
    for name, path in targets:
        print(f"[{name}]")
        if uninstall(path) if args.uninstall else install(path, args.force):
            ok += 1
    print(f"\nDone: {ok}/{len(targets)} succeeded.")
    return 0 if ok == len(targets) else 1


if __name__ == "__main__":
    sys.exit(main())
