"""Reads the AI's answer. The AI is asked for JSON, but nothing makes it obey."""

import json
from dataclasses import dataclass

DECISIONS = ("close", "investigate", "escalate")


class BadReply(ValueError):
    """The AI's answer cannot be used."""


@dataclass(frozen=True)
class Reply:
    decision: str
    confidence: int
    reason: str


def read_reply(text: str) -> Reply:
    """Turn the AI's text into a Reply, or raise BadReply."""
    text = _without_code_fence(text)
    try:
        raw = json.loads(text)
    except json.JSONDecodeError as error:
        raise BadReply("the answer is not JSON") from error
    if not isinstance(raw, dict):
        raise BadReply("the answer is not a JSON object")

    decision = raw.get("decision")
    if decision not in DECISIONS:
        raise BadReply(f"unknown decision: {decision}")

    confidence = raw.get("confidence")
    # In Python, True counts as the number 1, so it has to be ruled out by name.
    if isinstance(confidence, bool) or not isinstance(confidence, int):
        raise BadReply("confidence is not a whole number")
    if confidence < 0 or confidence > 100:
        raise BadReply("confidence is not between 0 and 100")

    reason = raw.get("reason")
    if not isinstance(reason, str) or not reason.strip():
        raise BadReply("there is no reason")

    return Reply(decision=decision, confidence=confidence, reason=reason)


def _without_code_fence(text: str) -> str:
    """AI models often wrap JSON in ```json ... ```. Take the wrapping off."""
    text = text.strip()
    if text.startswith("```") and text.endswith("```"):
        text = text.removeprefix("```json").removeprefix("```").removesuffix("```")
    return text
