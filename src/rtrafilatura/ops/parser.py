"""Parsing tools: what a text says about its shape."""

from rtrafilatura import _native


def parser_url_absolute(url: str | None) -> str | None:
    """The URL when the engine's WHATWG parser reads it as absolute http(s) with a host, None otherwise."""
    return url if url and _native.absolute_url(url) is not None else None
