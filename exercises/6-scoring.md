# 6. Write the score yourself

This time Claude wrote the tests and you write the code. The release gate then runs on your functions.

**Create:** `src/alert_triage/scoring.py`

**Write two functions:**

```python
def missed_attacks(results: list[Result]) -> list[str]:
def catch_rate(results: list[Result]) -> float:
```

- `missed_attacks` returns the ids of the real attacks that were closed, in the order they came.
- `catch_rate` returns the share of real attacks that were not closed, from 0 to 1. If 3 of 4 attacks
  were caught, it returns 0.75. If there are no attacks, there is nothing to measure, so it raises a
  `ValueError` with a message that says so.

**Python you need**

- Import `Result` from `alert_triage.golden`.
- `list[str]` is Java's `List<String>`. `->` gives the return type.
- `raise ValueError("...")` is `throw new IllegalArgumentException("...")`.
- `/` always gives a decimal number: `3 / 4` is `0.75`, not `0`.

**Run:** `uv run check 6`, then `uv run gate` to see your code decide on a release. Commit it with
`git add src/alert_triage/scoring.py`.

<details><summary>Hint, if you are stuck</summary>

You already wrote the filter for `missed_attacks` in exercise 5. `catch_rate` can call `missed_attacks`.

</details>
