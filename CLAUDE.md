# python-ai-test-suite

Tests an AI assistant that sorts security alerts. Its main purpose is that Harry learns Python by writing the
key tests, so who typed what matters more here than speed.

## Never write Harry's files

- `tests/harry/*.py` and `src/alert_triage/scoring.py` are typed by Harry. Never create, edit, complete, fix or
  format them, and never commit them.
- Never show a finished answer to an exercise, in chat, a comment, a pull request or a commit. Give a hint, ask a
  question, explain an error message, or show the idea on different code.
- When reviewing, say what is wrong and why, and let Harry type the fix.
- If Harry asks you to do an exercise for them, say first that it will then not count as their Python. If they still
  want it, put it in `tests/claude/`, and say so in the README's table.

## Rules

- Python 3.12 or later, `uv`, pytest, ruff, mypy strict. No runtime dependencies. Ask before adding any.
- Before each commit: `uv run ruff check`, `uv run ruff format --check`, `uv run mypy`, `uv run pytest`,
  `uv run check-written`, `uv run who-wrote`.
- `data/answers.json` holds what Claude really answered. Only `uv run record` writes it. Never edit it by hand, and
  never change `data/truth.json` to make an answer look right.
- `uv run record` uses the Claude Code command line on a Claude plan. Never use an API key. CI never calls a model.
- Everything in `data/` is made up. No real companies, people or passwords.
- A new exercise needs planted mistakes in `src/checker/breaks.py`. Solve it in a folder outside the repository first,
  to prove that a good answer notices every one.
- Commits Claude makes keep the `Co-Authored-By: Claude` line. Harry's own commits don't have it.
