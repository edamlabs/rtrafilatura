"""Live network calls; deselected by default (`make integration`)."""

import pytest

from rtrafilatura.core import extract
from rtrafilatura.downloads import fetch_url

pytestmark = pytest.mark.integration


async def test_fetch_url_live() -> None:
    page = fetch_url("https://example.org/")
    assert page is not None
    assert "Example Domain" in page


async def test_extract_end_to_end() -> None:
    page = fetch_url("https://en.wikipedia.org/wiki/Web_scraping")
    assert page is not None
    text = extract(page, output_format="txt", url="https://en.wikipedia.org/wiki/Web_scraping")
    assert text is not None
    assert len(text) > 500
