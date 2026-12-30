"""uv run who-wrote: fails if Claude committed to a file that only Harry may write."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parents[2]
HARRYS_FILES = ("tests/harry/*.py", "src/alert_triage/scoring.py")


def commits_by_claude(root: Path = ROOT) -> list[str]:
    """List commits to Harry's files that name Claude as author or co-author."""
    log = subprocess.run(
        ["git", "log", "--format=%h%x1f%an <%ae>%x1f%B%x1e", "--", *HARRYS_FILES],
        cwd=root, capture_output=True, text=True, check=True,
    ).stdout  # fmt: skip
    found = []
    for entry in log.split("\x1e"):
        if not entry.strip():
            continue
        commit, author, message = entry.strip().split("\x1f")
        co_authors = [
            line for line in message.splitlines() if line.lower().startswith("co-authored-by:")
        ]
        if any("claude" in who.lower() for who in [author, *co_authors]):
            found.append(f"{commit} {message.splitlines()[0]}")
    return found


def main() -> None:
    found = commits_by_claude()
    if found:
        sys.exit("Claude committed to a file that Harry writes by hand:\n" + "\n".join(found))
    print("Every commit to Harry's files is Harry's own.")
