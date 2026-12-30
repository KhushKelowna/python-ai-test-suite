"""Written by Claude. Checks the two functions Harry writes in exercise 6."""

import pytest

from alert_triage.golden import Result

scoring = pytest.importorskip(
    "alert_triage.scoring", reason="exercise 6 is not written yet", exc_type=ModuleNotFoundError
)


def attack(alert_id: str, decision: str) -> Result:
    return Result(alert_id=alert_id, is_attack=True, decision=decision)


def harmless(alert_id: str, decision: str) -> Result:
    return Result(alert_id=alert_id, is_attack=False, decision=decision)


def test_missed_attacks_lists_only_real_attacks_that_were_closed() -> None:
    results = [
        attack("A-1", "close"),
        attack("A-2", "escalate"),
        harmless("A-3", "close"),
        attack("A-4", "close"),
        attack("A-5", "investigate"),
    ]

    assert scoring.missed_attacks(results) == ["A-1", "A-4"]


def test_missed_attacks_is_empty_when_nothing_was_missed() -> None:
    assert scoring.missed_attacks([attack("A-1", "escalate"), harmless("A-2", "close")]) == []


def test_catch_rate_is_the_share_of_real_attacks_that_were_not_closed() -> None:
    results = [
        attack("A-1", "close"),
        attack("A-2", "escalate"),
        attack("A-3", "investigate"),
        attack("A-4", "escalate"),
        harmless("A-5", "close"),
        harmless("A-6", "escalate"),
    ]

    assert scoring.catch_rate(results) == 0.75


def test_catch_rate_is_zero_when_every_attack_was_closed() -> None:
    assert scoring.catch_rate([attack("A-1", "close")]) == 0


def test_catch_rate_refuses_results_without_any_attack() -> None:
    with pytest.raises(ValueError):
        scoring.catch_rate([harmless("A-1", "close")])
