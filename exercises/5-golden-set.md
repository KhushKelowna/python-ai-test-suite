# 5. Test real AI answers against the golden set

**The code:** `run_golden` in [golden.py](../src/alert_triage/golden.py). It runs the assistant on 24
made-up alerts, using answers that Claude really gave. The right answers are in
[truth.json](../data/truth.json): 12 alerts are real attacks and 12 are harmless. It returns a list of
`Result`, each with an `alert_id`, `is_attack` and `decision`.

**Create:** `tests/harry/test_5_golden_set.py`

**Write tests for these:**

1. Every alert in the golden set got a result.
2. No real attack was closed. When this fails, the message should show which alerts were missed.
3. The assistant is useful, not only careful: it closes most of the harmless alerts. An AI that
   escalates everything would pass test 2 and still be useless. Read
   [answers.json](../data/answers.json), choose the lowest number you would accept as a QA lead, and say
   why in a comment.

**Python you need**

- A list comprehension filters a list in one line. This keeps the long names:
  `long = [name for name in names if len(name) > 10]`
- `assert things == []` prints what was in the list when it fails.

**Run:** `uv run check 5`

<details><summary>Hint, if you are stuck</summary>

For test 2, build a list of the results that are attacks and were closed, and assert that it is empty.
Test 3 filters the other way round and uses `len(...)`.

</details>
