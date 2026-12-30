# 3. Test the safety rules at their edges

**The code:** `apply_safety_rules` in [safety.py](../src/alert_triage/safety.py). The AI cannot overrule
these rules.

**Create:** `tests/harry/test_3_safety_rules.py`

**Write one test that runs with several rows of data.** You know this as boundary value analysis with a
data provider. Choose the rows yourself so that they prove:

1. The exact confidence at which the AI may close an alert, from both sides.
2. A critical alert is never closed, however sure the AI is.
3. A high alert can still be closed.
4. An `escalate` is left alone, even when the AI is unsure.

**Python you need**

- `@pytest.mark.parametrize` goes on the line above the test. It takes the names, then a list of rows.
- You build the inputs yourself: `Alert(id, title, severity, details)` from `alert_triage.alerts` and
  `Reply(decision, confidence, reason)` from `alert_triage.reply`.

**Run:** `uv run check 3`

<details><summary>Hint, if you are stuck</summary>

Each row needs the severity, the AI's decision, its confidence and the decision you expect. The names in
`parametrize` must match the names in the test's brackets. `test_hides_only_the_secret_part` in
[test_secrets.py](../tests/claude/test_secrets.py) has the same shape with two names.

</details>
