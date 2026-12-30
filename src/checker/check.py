"""uv run check 3: does the test for exercise 3 pass, and does it notice broken code?"""

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from checker.breaks import EXERCISES, Break, Exercise

ROOT = Path(__file__).parents[2]

# pytest's exit codes.
PASSED = 0
FAILED = 1
NO_TESTS = 5


def apply_break(copy: Path, broken: Break) -> None:
    path = copy / broken.file
    code = path.read_text(encoding="utf-8")
    if code.count(broken.old) != 1:
        raise ValueError(f"'{broken.old}' must be in {broken.file} exactly once")
    path.write_text(code.replace(broken.old, broken.new), encoding="utf-8")


def run_tests(target: str, broken: Break | None = None, root: Path = ROOT) -> tuple[int, str]:
    """Run one test file against a copy of the code, broken on purpose if asked."""
    with tempfile.TemporaryDirectory() as folder:
        copy = Path(folder)
        for name in ("src", "tests", "data"):
            shutil.copytree(root / name, copy / name, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copy(root / "pyproject.toml", copy)
        if broken:
            apply_break(copy, broken)
        done = subprocess.run(
            [sys.executable, "-m", "pytest", target, "-q", "--no-header", "-p", "no:cacheprovider"],
            cwd=copy,
            # The copy comes first, so the tests import the copy and not the real code.
            env={**os.environ, "PYTHONPATH": str(copy / "src"), "PYTHONDONTWRITEBYTECODE": "1"},
            capture_output=True,
            text=True,
        )
        return done.returncode, done.stdout + done.stderr


def check(exercise: Exercise, root: Path = ROOT) -> bool:
    print(f"\nExercise {exercise.number}: {exercise.title}")
    if not (root / exercise.file).exists():
        print(f"  Not written yet. Create {exercise.file}")
        return False

    target = exercise.file if exercise.breaks else "tests/claude/test_scoring.py"
    code, output = run_tests(target, root=root)
    if code == NO_TESTS:
        print("  No tests found. The name of each test function must start with test_")
        return False
    if code != PASSED:
        print(output)
        print("  The test does not pass on the correct code yet. Read the last lines above.")
        return False
    print("  ok      passes on the correct code")

    missed = 0
    for broken in exercise.breaks:
        code, output = run_tests(target, broken, root)
        if code == FAILED:
            print(f"  ok      notices when {broken.what_went_wrong}")
        else:
            missed += 1
            print(f"  MISSED  still passes when {broken.what_went_wrong}")
    print("  Done!" if not missed else f"  {missed} to go. Add a test for each MISSED line.")
    return not missed


def main() -> None:
    wanted = sys.argv[1:]
    numbers = [str(exercise.number) for exercise in EXERCISES]
    if any(number not in numbers for number in wanted):
        sys.exit(f"Usage: uv run check [{'|'.join(numbers)}]")
    chosen = [e for e in EXERCISES if not wanted or str(e.number) in wanted]
    results = [check(exercise) for exercise in chosen]
    sys.exit(0 if all(results) else 1)


def main_written_only() -> None:
    """For CI: exercises that are not written yet are fine, half-finished ones are not."""
    written = [e for e in EXERCISES if (ROOT / e.file).exists()]
    print(f"{len(written)} of {len(EXERCISES)} exercises written.")
    results = [check(exercise) for exercise in written]
    sys.exit(0 if all(results) else 1)
