# 1. Read a good answer

**The code:** `read_reply` in [reply.py](../src/alert_triage/reply.py). It takes the text the AI sent
back and turns it into a `Reply` with a `decision`, a `confidence` and a `reason`.

**Create:** `tests/harry/test_1_good_answers.py`

**Write two tests:**

1. A plain JSON answer is read correctly. Check all three fields.
2. An answer wrapped in a code fence is read too. AI models often send this:

   ````text
   ```json
   {"decision": "close", "confidence": 90, "reason": "A planned scan."}
   ```
   ````

**Python you need**

- Start with `from alert_triage.reply import read_reply`.
- Text can use single quotes, which helps when it has double quotes inside: `'{"size": 3}'`.
- `\n` is a new line. Text over several lines goes between `"""` and `"""`.
- Read a field with a dot: `reply.reason`.

**Run:** `uv run check 1`

<details><summary>Hint, if you are stuck</summary>

A test has three steps: make the text, call `read_reply` and keep what it returns, then `assert` on
each field. `test_hides_a_password` in [test_secrets.py](../tests/claude/test_secrets.py) has the same
shape. If a mistake is MISSED, ask which field you did not check, or whether your value happens to be
the same as the broken one.

</details>
