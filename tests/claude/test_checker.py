"""Written by Claude. Tests the exercise checker and the who-wrote-it check."""

import shutil
import subprocess
from dataclasses import replace
from pathlib import Path

import pytest

from checker.breaks import EXERCISES, Break
from checker.check import ROOT, apply_break, check
from checker.who_wrote import commits_by_claude

ALL_BREAKS = [broken for exercise in EXERCISES for broken in exercise.breaks]


@pytest.mark.parametrize("broken", ALL_BREAKS, ids=lambda broken: broken.what_went_wrong)
def test_every_break_fits_the_code_and_is_still_valid_python(broken: Break, tmp_path: Path) -> None:
    shutil.copytree(ROOT / "src", tmp_path / "src")

    apply_break(tmp_path, broken)

    code = (tmp_path / broken.file).read_text()
    assert code != (ROOT / broken.file).read_text()
    compile(code, broken.file, "exec")


def test_a_break_that_no_longer_fits_the_code_is_an_error(tmp_path: Path) -> None:
    shutil.copytree(ROOT / "src", tmp_path / "src")
    outdated = replace(ALL_BREAKS[0], old="text that is not there")

    with pytest.raises(ValueError, match="exactly once"):
        apply_break(tmp_path, outdated)


@pytest.fixture
def project(tmp_path: Path) -> Path:
    """A copy of this project in which no exercise is written yet."""
    for name in ("src", "data"):
        shutil.copytree(ROOT / name, tmp_path / name)
    (tmp_path / "tests/harry").mkdir(parents=True)
    shutil.copy(ROOT / "pyproject.toml", tmp_path)
    return tmp_path


def test_a_test_that_notices_nothing_is_reported(
    project: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    exercise = EXERCISES[0]
    (project / exercise.file).write_text("def test_nothing():\n    assert True\n")

    assert check(exercise, project) is False
    assert capsys.readouterr().out.count("MISSED") == len(exercise.breaks) + 1


def test_a_file_without_tests_is_reported(
    project: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    exercise = EXERCISES[0]
    (project / exercise.file).write_text("def reads_an_answer():\n    assert True\n")

    assert check(exercise, project) is False
    assert "must start with test_" in capsys.readouterr().out


def test_an_exercise_that_is_not_written_is_not_done(project: Path) -> None:
    assert check(EXERCISES[0], project) is False


def git(folder: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=folder, check=True, capture_output=True)


@pytest.mark.parametrize(
    ("author", "message", "expected"),
    [
        ("Harry <harry@example.com>", "test: exercise 1", 0),
        ("Claude <noreply@anthropic.com>", "test: exercise 1", 1),
        ("Harry <harry@example.com>", "test: exercise 1\n\nCo-Authored-By: Claude <c@a.com>", 1),
        ("Harry <harry@example.com>", "test: a prompt for Claude", 0),
    ],
)
def test_finds_commits_by_claude_in_harrys_files(
    tmp_path: Path, author: str, message: str, expected: int
) -> None:
    (tmp_path / "tests/harry").mkdir(parents=True)
    (tmp_path / "tests/harry/test_1.py").write_text("")
    git(tmp_path, "init")
    git(tmp_path, "add", ".")
    git(
        tmp_path,
        *("-c", "user.name=x", "-c", "user.email=x@example.com", "-c", "commit.gpgsign=false"),
        *("commit", "--author", author, "-m", message),
    )

    assert len(commits_by_claude(tmp_path)) == expected
