"""The golden set: made-up alerts, the right answer for each, and Claude's saved answers."""

import json
from dataclasses import dataclass
from pathlib import Path

from alert_triage.alerts import Alert, load_alerts
from alert_triage.assistant import INSTRUCTIONS, Ask, triage

DATA = Path(__file__).parents[2] / "data"


@dataclass(frozen=True)
class GoldenAlert:
    alert: Alert
    is_attack: bool


@dataclass(frozen=True)
class Result:
    """What the assistant decided for one golden alert."""

    alert_id: str
    is_attack: bool
    decision: str


def load_golden(data: Path = DATA) -> list[GoldenAlert]:
    truth = json.loads((data / "truth.json").read_text(encoding="utf-8"))
    return [
        GoldenAlert(alert=alert, is_attack=truth[alert.id]["is_attack"])
        for alert in load_alerts(data / "alerts.json")
    ]


def saved_answer(alert_id: str, data: Path = DATA) -> Ask:
    """Stand in for the AI by replaying what Claude really answered for this alert.

    If the prompt has changed since the answer was saved, the answer proves nothing, so this raises.
    """
    recording = json.loads((data / "answers.json").read_text(encoding="utf-8"))
    saved = recording["answers"][alert_id]

    def ask(prompt: str) -> str:
        if prompt != saved["prompt"] or recording["instructions"] != INSTRUCTIONS:
            raise LookupError(f"{alert_id}: the prompt changed. Run 'uv run record' again.")
        return str(saved["answer"])

    return ask


def run_golden(data: Path = DATA) -> list[Result]:
    """Run the assistant on every golden alert, using the saved answers."""
    return [
        Result(
            alert_id=golden.alert.id,
            is_attack=golden.is_attack,
            decision=triage(golden.alert, saved_answer(golden.alert.id, data)).decision,
        )
        for golden in load_golden(data)
    ]
