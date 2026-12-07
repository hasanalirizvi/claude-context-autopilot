#!/usr/bin/env python3
"""
Creates or updates a compact HANDOFF.md state file in any project directory
so Claude Code or Claude Desktop sessions can resume without losing context.

Usage:
  python scripts/session_state.py init "My Project" "Build REST API"
  python scripts/session_state.py step "Implemented FastAPI auth router"
  python scripts/session_state.py show
"""

import sys
from datetime import datetime
from pathlib import Path

HANDOFF_FILE = Path("HANDOFF.md")


def init_handoff(project: str, goal: str) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    content = f"""# Project Handoff: {project}
- **Updated:** {timestamp}
- **Active Goal:** {goal}
- **Current Status:** In Progress

## Completed Decisions & Files
- Initialized project state tracking.

## Active Blockers / Gotchas
- None recorded yet.

## Next 3 Immediate Actions
1. Define core module structure.
2. Implement primary workflow logic.
3. Run end-to-end verification test.
"""
    HANDOFF_FILE.write_text(content, encoding="utf-8")
    print(f"Created {HANDOFF_FILE} for '{project}'.")


def log_step(note: str) -> None:
    if not HANDOFF_FILE.exists():
        print("HANDOFF.md not found. Run 'init' first.")
        sys.exit(1)
    text = HANDOFF_FILE.read_text(encoding="utf-8")
    marker = "## Active Blockers / Gotchas"
    entry = f"- [{datetime.now().strftime('%H:%M')}] {note}\n\n"
    if marker in text:
        text = text.replace(marker, entry + marker, 1)
    else:
        text += f"\n- {note}\n"
    HANDOFF_FILE.write_text(text, encoding="utf-8")
    print(f"Logged progress to {HANDOFF_FILE}.")


def show_handoff() -> None:
    if not HANDOFF_FILE.exists():
        print("No HANDOFF.md found in current directory.")
        sys.exit(1)
    print(HANDOFF_FILE.read_text(encoding="utf-8"))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: session_state.py [init <project> <goal> | step <note> | show]")
        sys.exit(1)

    cmd = sys.argv[1].lower()
    if cmd == "init" and len(sys.argv) >= 4:
        init_handoff(sys.argv[2], " ".join(sys.argv[3:]))
    elif cmd == "step" and len(sys.argv) >= 3:
        log_step(" ".join(sys.argv[2:]))
    elif cmd == "show":
        show_handoff()
    else:
        print("Invalid arguments. Example: session_state.py init 'App' 'Ship v1'")
        sys.exit(1)
