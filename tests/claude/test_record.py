"""Written by Claude. A worked example for exercise 4: a fake AI and a fixture."""

import json
from pathlib import Path

import pytest

from alert_triage.alerts import Alert
from alert_triage.record import record


class FakeAI:
    """Stands in for Claude: remembers every prompt and always gives the same answer."""

    def __init__(self) -> None:
        self.prompts: list[str] = []

    def __call__(self, prompt: str) -> str:
        self.prompts.append(prompt)
        return "the answer"


@pytest.fixture
def alerts() -> list[Alert]:
    return [Alert("A-1", "First", "low", "One"), Alert("A-2", "Second", "high", "Two")]


def test_asks_once_for_each_alert(alerts: list[Alert], tmp_path: Path) -> None:
    ai = FakeAI()

    record(alerts, ai, tmp_path / "answers.json")

    assert len(ai.prompts) == 2
    assert "Second" in ai.prompts[1]


def test_saves_the_answer_exactly_as_it_came_back(alerts: list[Alert], tmp_path: Path) -> None:
    file = tmp_path / "answers.json"

    record(alerts, FakeAI(), file)

    saved = json.loads(file.read_text())
    assert saved["answers"]["A-1"]["answer"] == "the answer"
