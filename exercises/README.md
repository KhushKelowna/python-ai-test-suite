# Six exercises

Harry writes these by hand. Claude set them, and reviews them, but never writes them.

| # | Exercise | You learn | Finished worked example to look at |
|---|---|---|---|
| 1 | [Read a good answer](1-good-answers.md) | functions, `assert` | [test_secrets.py](../tests/claude/test_secrets.py) |
| 2 | [Refuse a bad answer](2-bad-answers.md) | `pytest.raises` | [test_alerts.py](../tests/claude/test_alerts.py) |
| 3 | [Test the safety rules at their edges](3-safety-rules.md) | `@pytest.mark.parametrize` | [test_secrets.py](../tests/claude/test_secrets.py) |
| 4 | [Test the assistant with a fake AI](4-fake-ai.md) | classes, fixtures, fakes | [test_record.py](../tests/claude/test_record.py) |
| 5 | [Test real AI answers](5-golden-set.md) | lists, filtering, golden sets | [test_golden.py](../tests/claude/test_golden.py) |
| 6 | [Write the score yourself](6-scoring.md) | writing real code, not only tests | [test_scoring.py](../tests/claude/test_scoring.py) |

## How each one works

1. Read the exercise and the small file it tests.
2. Create the file it names, and type your tests.
3. Run `uv run check 1` (or 2, 3 and so on). It runs your tests on the correct code, then breaks the
   code on purpose, one mistake at a time, and tells you which mistakes your tests did not notice.
4. When it says `Done!`, tidy the file and commit it yourself:

   ```bash
   uv run ruff check --fix && uv run ruff format
   git add tests/harry
   git commit -m "test: exercise 1, read a good answer"
   ```

Ask Claude for a hint, an explanation or a review at any time. Asking for the answer defeats the point:
`uv run who-wrote` fails if Claude commits to one of these files.

## Python for someone who knows Java or C#

| Java with TestNG | Python with pytest |
|---|---|
| `{ }` around a block | a colon, then four spaces of indentation |
| `String name = "Ana";` | `name = "Ana"` |
| `new Alert("A-1", ...)` | `Alert("A-1", ...)` |
| `@Test public void hidesPassword()` | `def test_hides_password():` |
| `assertEquals(actual, expected)` | `assert actual == expected` |
| `assertThrows(BadAlert.class, () -> ...)` | `with pytest.raises(BadAlert):` |
| `@DataProvider` | `@pytest.mark.parametrize` |
| `@BeforeMethod` | `@pytest.fixture` |
| Mockito mock | a small class of your own, or `unittest.mock` |
| `true`, `false`, `null` | `True`, `False`, `None` |
| `&&`, `\|\|`, `!` | `and`, `or`, `not` |
