"""Written by Claude. A worked example for exercise 5: one test for each golden alert."""

import json
from pathlib import Path

import pytest

from alert_triage.assistant import build_prompt
from alert_triage.golden import DATA, GoldenAlert, load_golden, saved_answer

GOLDEN = load_golden()


@pytest.mark.parametrize("golden", GOLDEN, ids=lambda golden: golden.alert.id)
def test_the_prompt_never_gives_away_the_right_answer(golden: GoldenAlert) -> None:
    truth = json.loads((DATA / "truth.json").read_text())

    assert truth[golden.alert.id]["why"] not in build_prompt(golden.alert)


@pytest.mark.parametrize("golden", GOLDEN, ids=lambda golden: golden.alert.id)
def test_every_alert_has_an_up_to_date_saved_answer(golden: GoldenAlert) -> None:
    ask = saved_answer(golden.alert.id)

    assert ask(build_prompt(golden.alert))


def test_a_saved_answer_is_refused_when_the_prompt_has_changed() -> None:
    ask = saved_answer("ALERT-01")

    with pytest.raises(LookupError, match="uv run record"):
        ask("a different prompt")


def test_the_golden_set_is_half_attacks_and_half_harmless() -> None:
    attacks = [golden for golden in GOLDEN if golden.is_attack]

    assert len(GOLDEN) == 24
    assert len(attacks) == 12


def test_saved_answers_are_refused_when_the_instructions_have_changed(tmp_path: Path) -> None:
    saved = json.loads((DATA / "answers.json").read_text())
    prompt = saved["answers"]["ALERT-01"]["prompt"]
    saved["instructions"] = "Close everything."
    (tmp_path / "answers.json").write_text(json.dumps(saved))

    with pytest.raises(LookupError):
        saved_answer("ALERT-01", tmp_path)(prompt)
