"""Written by Claude. A worked example for exercise 2: testing that bad input is refused."""

import json
from pathlib import Path

import pytest

from alert_triage.alerts import BadAlert, load_alerts, parse_alert


def good_alert() -> dict[str, object]:
    return {"id": "A-1", "title": "USB drive", "severity": "low", "details": "Drive connected."}


def test_reads_a_good_alert() -> None:
    alert = parse_alert(good_alert())

    assert alert.id == "A-1"
    assert alert.severity == "low"


def test_refuses_an_unknown_severity() -> None:
    raw = good_alert()
    raw["severity"] = "huge"

    with pytest.raises(BadAlert, match="unknown severity: huge"):
        parse_alert(raw)


@pytest.mark.parametrize("field", ["id", "title", "severity", "details"])
def test_refuses_an_alert_with_a_missing_field(field: str) -> None:
    raw = good_alert()
    del raw[field]

    with pytest.raises(BadAlert, match=f"'{field}' is missing"):
        parse_alert(raw)


def test_loads_every_alert_in_a_file(tmp_path: Path) -> None:
    file = tmp_path / "alerts.json"
    file.write_text(json.dumps([good_alert(), good_alert()]))

    assert len(load_alerts(file)) == 2
