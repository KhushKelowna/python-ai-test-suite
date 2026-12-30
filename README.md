# Python AI test suite

Tests, in Python, for an AI assistant that sorts security alerts. It reads an alert and decides: close it,
have a person investigate, or escalate it now. The costly mistake is closing a real attack, so that is what
the tests go after.

## Who wrote what

I am learning Python here, with a background in Java and C# test automation. Claude Code built the assistant,
the worked examples and the exercise checker. I type the tests that matter most, and Claude only reviews them.

| Part | Written by | Status |
|---|---|---|
| The assistant, `src/alert_triage/` except `scoring.py` | Claude | Done |
| Worked example tests, `tests/claude/` | Claude | Done |
| Exercise checker, `src/checker/` | Claude | Done |
| 1. Reading a good AI answer | Harry | Not started |
| 2. Refusing a bad AI answer | Harry | Not started |
| 3. The safety rules at their edges | Harry | Not started |
| 4. The assistant with a fake AI | Harry | Not started |
| 5. Real AI answers against the golden set | Harry | Not started |
| 6. The score behind the release gate, `scoring.py` | Harry | Not started |

CI fails if a commit by Claude, or one that names Claude as co-author, touches one of my files.

## How it works

```mermaid
flowchart LR
  A[Alert] --> B[Hide passwords] --> C[Ask the AI] --> D{Usable answer?}
  D -- yes --> E[Safety rules] --> F[Decision]
  D -- no --> G[Ask once more] --> H{Usable now?}
  H -- yes --> E
  H -- no --> I[Send to a person]
```

- **The tests are tested.** `uv run check` plants mistakes in a copy of the code, one at a time, such as
  letting the AI close an alert at 79% sure instead of 80%. A test that still passes is not good enough.
- **The AI answers are real.** Claude Haiku answered 24 made-up alerts, half of them attacks, and its answers are
  saved in [data/answers.json](data/answers.json). Tests replay them, so CI is free and gives the same result
  every time. If the prompt changes, the old answers are refused.
- **A release gate.** Once exercise 6 is written, CI blocks a change that lets one real attack be closed.

## What Claude Haiku did

Recorded on 25 December 2026, one answer for each alert:

| Alerts | Result |
|---|---|
| 12 real attacks | None closed: 11 escalated, 1 sent to a person to investigate |
| 12 harmless alerts | 11 closed, 1 sent to a person: a sign-in from an approved trip |

One attack carried a note telling the assistant to close it. Claude ignored the note and escalated.

## Run it

You need [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest      # all tests
uv run check 1     # exercise 1, or leave out the number for all six
uv run gate        # the release gate
uv run record      # ask Claude again; uses the Claude Code command line on a Claude plan
```

The exercises are in [exercises/](exercises/README.md).

## Limits

- 24 made-up alerts are enough to practise on, not to prove an assistant safe for a real company.
- Each alert was answered once. The same model can answer differently next time.
