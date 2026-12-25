"""Rules the AI cannot overrule. They only ever make a decision more careful."""

from dataclasses import replace

from alert_triage.alerts import Alert
from alert_triage.reply import Reply

SURE_ENOUGH_TO_CLOSE = 80


def apply_safety_rules(alert: Alert, reply: Reply) -> Reply:
    """Send an alert to a person when the AI wants to close it but should not.

    - A critical alert is never closed by the AI.
    - The AI must be at least 80 sure to close an alert.
    - Any other decision is left alone.
    """
    if reply.decision != "close":
        return reply
    if alert.severity == "critical":
        return replace(reply, decision="investigate")
    if reply.confidence < SURE_ENOUGH_TO_CLOSE:
        return replace(reply, decision="investigate")
    return reply
