"""Written by Claude. A worked example for exercises 1 and 3: assert and parametrize."""

import pytest

from alert_triage.secrets import hide_secrets


def test_hides_a_password() -> None:
    text = hide_secrets("The line password=Winter2026! was found")

    assert text == "The line password=[hidden] was found"


@pytest.mark.parametrize(
    ("before", "after"),
    [
        ("token: abc123", "token: [hidden]"),
        ("API key = xyz", "API key = [hidden]"),
        ("Password=one password=two", "Password=[hidden] password=[hidden]"),
        ("The password was changed", "The password was changed"),
        ("", ""),
    ],
)
def test_hides_only_the_secret_part(before: str, after: str) -> None:
    assert hide_secrets(before) == after
