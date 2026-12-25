# 2. Refuse a bad answer

**The code:** `read_reply` again. When it cannot use the AI's answer, it raises `BadReply`.

**Create:** `tests/harry/test_2_bad_answers.py`

**Write tests showing that each of these is refused:**

1. An answer that is not JSON at all, such as `I think this is fine.`
2. A decision that is not one of the three allowed words.
3. A confidence just above the highest allowed value.
4. A confidence just below the lowest allowed value.
5. A confidence of `true`. In Python, `True` counts as the number 1, so this one slips through easily.
6. An answer with no reason.

**Python you need**

- Import two names at once: `from alert_triage.reply import BadReply, read_reply`. You also need
  `import pytest`.
- `with pytest.raises(SomeError):` passes only if the indented lines under it raise that error.

**Run:** `uv run check 2`

<details><summary>Hint, if you are stuck</summary>

Change only one thing in each bad answer and keep the rest correct. Otherwise the answer may be refused
for a different reason than the one you meant to test. `test_refuses_an_unknown_severity` in
[test_alerts.py](../tests/claude/test_alerts.py) has the same shape.

</details>
