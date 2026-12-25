"""Hides secrets before an alert is sent to the AI."""

import re

HIDDEN = "[hidden]"
_SECRET = re.compile(r"\b(password|token|api[_ ]key)(\s*[=:]\s*)(\S+)", re.IGNORECASE)


def hide_secrets(text: str) -> str:
    """Replace the value after 'password=', 'token:' or 'api key=' with [hidden]."""
    return _SECRET.sub(rf"\1\2{HIDDEN}", text)
