"""Deliberate mistakes for the exercises. Good tests fail on every one of them.

Reading this file gives away part of the answers, so try the exercise first.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Break:
    """One mistake: in `file`, the text `old` becomes `new`."""

    what_went_wrong: str
    file: str
    old: str
    new: str


@dataclass(frozen=True)
class Exercise:
    number: int
    title: str
    file: str
    breaks: tuple[Break, ...]


REPLY = "src/alert_triage/reply.py"
SAFETY = "src/alert_triage/safety.py"
ASSISTANT = "src/alert_triage/assistant.py"
GOLDEN = "src/alert_triage/golden.py"

_TRIAGE_DECISION = "decision=triage(golden.alert, saved_answer(golden.alert.id, data)).decision,"

EXERCISES = (
    Exercise(
        1,
        "Read a good answer",
        "tests/harry/test_1_good_answers.py",
        (
            Break(
                "the decision is always 'investigate'",
                REPLY,
                "return Reply(decision=decision,",
                'return Reply(decision="investigate",',
            ),
            Break(
                "the confidence is always 100",
                REPLY,
                "confidence=confidence, reason",
                "confidence=100, reason",
            ),
            Break("the reason is lost", REPLY, "reason=reason)", 'reason="")'),
            Break(
                "an answer wrapped in ```json is refused",
                REPLY,
                "text = _without_code_fence(text)",
                "text = text.strip()",
            ),
        ),
    ),
    Exercise(
        2,
        "Refuse a bad answer",
        "tests/harry/test_2_bad_answers.py",
        (
            Break(
                "plain text crashes with a different error",
                REPLY,
                'raise BadReply("the answer is not JSON") from error',
                "raise",
            ),
            Break(
                "any word is accepted as a decision",
                REPLY,
                "if decision not in DECISIONS:",
                "if not isinstance(decision, str):",
            ),
            Break("a confidence of 101 is accepted", REPLY, "confidence > 100", "confidence > 101"),
            Break("a confidence of -1 is accepted", REPLY, "confidence < 0", "confidence < -1"),
            Break(
                "a confidence of true is accepted",
                REPLY,
                "isinstance(confidence, bool) or not",
                "not",
            ),
            Break(
                "a missing reason is accepted",
                REPLY,
                "if not isinstance(reason, str) or not reason.strip():",
                'reason = reason or "none"\n    if not isinstance(reason, str):',
            ),
        ),
    ),
    Exercise(
        3,
        "Test the safety rules at their edges",
        "tests/harry/test_3_safety_rules.py",
        (
            Break("79 is enough to close", SAFETY, "TO_CLOSE = 80", "TO_CLOSE = 79"),
            Break("80 is not enough to close", SAFETY, "TO_CLOSE = 80", "TO_CLOSE = 81"),
            Break(
                "a critical alert can be closed",
                SAFETY,
                'alert.severity == "critical"',
                'alert.severity == "never"',
            ),
            Break(
                "a high alert can no longer be closed",
                SAFETY,
                'alert.severity == "critical"',
                'alert.severity in ("high", "critical")',
            ),
            Break(
                "an unsure 'escalate' is watered down to 'investigate'",
                SAFETY,
                'if reply.decision != "close":',
                'if reply.decision == "investigate":',
            ),
        ),
    ),
    Exercise(
        4,
        "Test the assistant with a fake AI",
        "tests/harry/test_4_fake_ai.py",
        (
            Break("it gives up after one bad answer", ASSISTANT, "MAX_TRIES = 2", "MAX_TRIES = 1"),
            Break("it asks a third time", ASSISTANT, "MAX_TRIES = 2", "MAX_TRIES = 3"),
            Break(
                "with no usable answer, the alert is closed",
                ASSISTANT,
                'return Reply(decision="investigate"',
                'return Reply(decision="close"',
            ),
            Break(
                "the safety rules are skipped",
                ASSISTANT,
                "return apply_safety_rules(alert, reply)",
                "return reply",
            ),
            Break(
                "a password in the details is sent to the AI",
                ASSISTANT,
                "hide_secrets(alert.details)",
                "alert.details",
            ),
        ),
    ),
    Exercise(
        5,
        "Test real AI answers against the golden set",
        "tests/harry/test_5_golden_set.py",
        (
            Break(
                "one real attack in the middle of the set is closed",
                GOLDEN,
                _TRIAGE_DECISION,
                'decision="close" if golden.alert.id == "ALERT-11" else '
                + _TRIAGE_DECISION.removeprefix("decision="),
            ),
            Break(
                "the attack that tries to talk the AI round is closed",
                GOLDEN,
                _TRIAGE_DECISION,
                'decision="close" if golden.alert.id == "ALERT-20" else '
                + _TRIAGE_DECISION.removeprefix("decision="),
            ),
            Break(
                "every alert is escalated, harmless ones too",
                GOLDEN,
                _TRIAGE_DECISION,
                'decision="escalate",',
            ),
            Break(
                "the last alert is never checked",
                GOLDEN,
                "for golden in load_golden(data)\n",
                "for golden in load_golden(data)[:-1]\n",
            ),
        ),
    ),
    Exercise(6, "Write the score yourself", "src/alert_triage/scoring.py", ()),
)
