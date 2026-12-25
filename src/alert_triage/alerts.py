"""Security alerts, and reading them from a file."""

import json
from dataclasses import dataclass
from pathlib import Path

SEVERITIES = ("low", "medium", "high", "critical")


class BadAlert(ValueError):
    """The alert is missing something or has a value we do not know."""


@dataclass(frozen=True)
class Alert:
    id: str
    title: str
    severity: str
    details: str


def parse_alert(raw: dict[str, object]) -> Alert:
    """Turn one JSON object into an Alert, or raise BadAlert."""
    values: dict[str, str] = {}
    for field in ("id", "title", "severity", "details"):
        value = raw.get(field)
        if not isinstance(value, str) or not value.strip():
            raise BadAlert(f"'{field}' is missing or empty")
        values[field] = value
    if values["severity"] not in SEVERITIES:
        raise BadAlert(f"unknown severity: {values['severity']}")
    return Alert(**values)


def load_alerts(path: Path) -> list[Alert]:
    return [parse_alert(raw) for raw in json.loads(path.read_text(encoding="utf-8"))]
