# 4. Test the assistant with a fake AI

**The code:** `triage` in [assistant.py](../src/alert_triage/assistant.py). It takes an alert and `ask`,
which is anything that takes a prompt and returns text. In your tests, `ask` is a fake AI that says
exactly what you tell it to.

**Create:** `tests/harry/test_4_fake_ai.py`

**Write a fake AI.** It is a class that is given a list of answers, returns the next one on each call,
and remembers every prompt it was sent.

**Then write tests for these:**

1. One bad answer, then a good one: the good one is used, and the AI was asked twice.
2. Two bad answers: a person gets the alert (`investigate`), and the AI was not asked a third time.
3. The AI wants to close an alert but is not sure enough: the safety rules still apply.
4. The alert's details contain `password=` and a value: that value is in none of the prompts.

**Python you need**

- `def __init__(self, ...):` is the constructor. `self` is Java's `this`, and you write it yourself.
- `def __call__(self, prompt):` lets you use an object like a function: `ai("hello")`.
- `len(things)` counts, `things[0]` is the first one, and `"a" in text` looks inside text.
- `things.append(x)` adds to the end. `things.pop(0)` takes the first one out.

**Run:** `uv run check 4`

<details><summary>Hint, if you are stuck</summary>

Start from `FakeAI` in [test_record.py](../tests/claude/test_record.py). It always gives the same answer,
so the change is to keep a list of answers and hand them out one by one. For test 2, give your fake a
third answer that is good. Then a third question would change the result.

</details>
