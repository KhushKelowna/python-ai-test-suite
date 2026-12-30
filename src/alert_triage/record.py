"""Asks the real Claude about every golden alert and saves its answers.

Uses the Claude Code command line on a Claude plan. It never uses an API key.
"""

import json
import os
import subprocess
import tempfile
from collections.abc import Iterable
from datetime import UTC, datetime
from pathlib import Path

from alert_triage.alerts import Alert
from alert_triage.assistant import INSTRUCTIONS, Ask, build_prompt
from alert_triage.golden import DATA, load_golden

MODEL = "claude-haiku-5-5"


def ask_claude(prompt: str) -> str:
    env = {key: value for key, value in os.environ.items() if key != "ANTHROPIC_API_KEY"}
    with tempfile.TemporaryDirectory() as empty_folder:
        done = subprocess.run(
            [
                "claude", "-p",
                "--model", MODEL,
                "--output-format", "json",
                "--system-prompt", INSTRUCTIONS,
                "--tools", "",
                "--setting-sources", "",
                "--strict-mcp-config",
                "--disable-slash-commands",
                "--no-session-persistence",
            ],
            input=prompt, capture_output=True, text=True, timeout=180, check=True,
            cwd=empty_folder, env=env,
        )  # fmt: skip
    result = json.loads(done.stdout)
    if result.get("is_error"):
        raise RuntimeError(f"Claude Code reported an error: {result.get('result')}")
    return str(result["result"])


def record(alerts: Iterable[Alert], ask: Ask, path: Path) -> None:
    """Ask once per alert and save each prompt with the answer, exactly as it came back."""
    answers = {}
    for alert in alerts:
        prompt = build_prompt(alert)
        answers[alert.id] = {"prompt": prompt, "answer": ask(prompt)}
    saved = {
        "model": MODEL,
        "recorded_on": datetime.now(UTC).date().isoformat(),
        "instructions": INSTRUCTIONS,
        "answers": answers,
    }
    path.write_text(json.dumps(saved, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> None:
    alerts = [golden.alert for golden in load_golden()]
    record(alerts, ask_claude, DATA / "answers.json")
    print(f"Saved {len(alerts)} answers from {MODEL}.")
