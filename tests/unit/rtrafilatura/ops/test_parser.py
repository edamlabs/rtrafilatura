"""Parsing tools."""

import pytest

from rtrafilatura.ops.parser import parser_url_absolute


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://example.org/x", "https://example.org/x"),
        ("not a url", None),
        (None, None),
        ("ftp://example.org/x", None),
        ("http://[::1", None),
    ],
    ids=["absolute", "relative", "none", "other-scheme", "malformed"],
)
async def test_url_absolute(url: str | None, expected: str | None) -> None:
    assert parser_url_absolute(url) == expected
