"""Type stubs for the native rtrafilatura binding."""

from collections.abc import Sequence

class MetadataResult:
    title: str
    author: str
    url: str
    hostname: str
    description: str
    sitename: str
    date: str | None
    categories: list[str]
    tags: list[str]
    id: str
    fingerprint: str
    license: str
    language: str
    image: str
    page_type: str

class ExtractionResult:
    content_text: str
    comments_text: str
    content_html: str
    comments_html: str
    metadata: MetadataResult

def extract_html(
    html: str,
    *,
    url: str | None = None,
    target_language: str | None = None,
    fallback: bool = True,
    focus: str = "balanced",
    comments: bool = True,
    tables: bool = True,
    images: bool = False,
    links: bool = False,
    excluded_authors: Sequence[str] = ...,
    deduplicate: bool = False,
    essential_metadata: bool = False,
    max_tree_size: int | None = None,
    prune_selector: str | None = None,
    date_mode: str = "default",
    min_extracted_size: int = 250,
    min_output_size: int = 1,
    min_output_comment_size: int = 1,
    min_duplicate_check_size: int = 100,
    max_duplicate_count: int = 2,
    cache_size: int = 4096,
) -> ExtractionResult: ...
def extract_metadata_html(
    html: str,
    *,
    url: str | None = None,
    excluded_authors: Sequence[str] = ...,
    date_mode: str = "default",
) -> MetadataResult: ...
def html2txt(html: str) -> str: ...
def absolute_url(url: str) -> str | None: ...

ENGINE_VERSION: str
