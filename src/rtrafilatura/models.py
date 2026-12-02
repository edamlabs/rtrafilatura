"""Typed values shared by the processors: closed word sets and the keyword set of the engine call."""

from enum import StrEnum, auto
from typing import TypedDict


class FocusModel(StrEnum):
    """What the engine favours when it is unsure."""

    BALANCED = auto()
    PRECISION = auto()
    RECALL = auto()


class DateModel(StrEnum):
    """How hard the engine looks for a publication date."""

    FAST = auto()
    EXTENSIVE = auto()


class FormatModel(StrEnum):
    """How a `str` input is read."""

    HTML = auto()
    AUTO = auto()


class NativeModel(TypedDict):
    """The keyword arguments of the engine call."""

    url: str | None
    target_language: str | None
    fallback: bool
    focus: FocusModel
    comments: bool
    tables: bool
    images: bool
    links: bool
    excluded_authors: tuple[str, ...]
    date_mode: DateModel
    essential_metadata: bool
    deduplicate: bool
    max_tree_size: None
    min_extracted_size: int
    min_output_size: int
    min_output_comment_size: int
