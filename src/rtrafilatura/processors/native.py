"""Bridge to the trafilatura-rs engine: an lxml tree in, trafilatura-shaped trees and texts out.

The engine serializes its result as HTML (`<h1>`, `<blockquote>`, `<td>`); trafilatura's renderers
read its XML vocabulary (`<head rend="h1">`, `<quote>`, `<cell>`). The vendored `convert_tags`
closes that gap. Rescue, size and duplicate checks stay in Python, as trafilatura runs them, so
the engine only selects content.
"""

from collections import deque
from copy import copy
from typing import Final

from lxml.etree import _Element, strip_tags, tostring
from lxml.html import HtmlElement, fragment_fromstring

from rtrafilatura import _native
from rtrafilatura.baseline import baseline
from rtrafilatura.htmlprocessing import convert_tags
from rtrafilatura.models import DateModel, FocusModel, NativeModel
from rtrafilatura.ops.parser import parser_url_absolute
from rtrafilatura.settings import Extractor

TABLE_WRAPPERS: Final = ("thead", "tbody", "tfoot")
TABLE_TAGS: Final = ("tr", "td", "th")


class NativeProcessor:
    """One extraction through trafilatura-rs, returned in trafilatura's tree vocabulary."""

    __slots__ = ()

    ##### PRIVATE #####

    @staticmethod
    def _run_options(options: Extractor) -> NativeModel:
        """Native keyword arguments derived from the extractor configuration."""
        ### The engine's own rescue, size and duplicate gates are neutralised: Python runs trafilatura's.
        return {
            "url": parser_url_absolute(options.url),
            "target_language": options.lang,
            "fallback": not options.fast,
            "focus": FocusModel(options.focus),
            "comments": options.comments,
            "tables": options.tables,
            "images": options.images,
            "links": options.links,
            "excluded_authors": tuple(sorted(options.author_blacklist)),
            "date_mode": DateModel.EXTENSIVE if options.date_params.get("extensive_search") else DateModel.FAST,
            "essential_metadata": False,
            "deduplicate": False,
            "max_tree_size": None,
            "min_extracted_size": 0,
            "min_output_size": 0,
            "min_output_comment_size": 0,
        }

    @staticmethod
    def _run_table(elem: _Element) -> None:
        """A table element renamed to trafilatura's vocabulary: row, cell, or head cell."""
        match str(elem.tag):
            case "tr":
                elem.tag = "row"
            case "td":
                elem.attrib.clear()
                elem.tag = "cell"
            case _:
                ### Only tr, td and th are iterated: this is the header cell.
                elem.attrib.clear()
                elem.tag = "cell"
                elem.set("role", "head")

    @staticmethod
    def _run_tree(html: str, options: Extractor, url: str | None) -> _Element:
        """Engine HTML parsed and converted to trafilatura's XML vocabulary."""
        tree = convert_tags(fragment_fromstring(html, create_parent="body"), options, url)
        strip_tags(tree, *TABLE_WRAPPERS)
        deque(map(NativeProcessor._run_table, tree.iter(*TABLE_TAGS)), maxlen=0)
        return tree

    @staticmethod
    def _run_comments(tree: _Element) -> _Element:
        """Comment blocks without attributes, as trafilatura's comment extraction leaves them."""
        deque((elem.attrib.clear() for elem in tree), maxlen=0)
        return tree

    ############################################################

    ##### PUBLIC #####

    def run(self, tree: HtmlElement, options: Extractor, url: str | None) -> tuple[_Element, str, _Element, str, str]:
        """Body, body text, comments, comments text and detected language of one document."""
        result = _native.extract_html(tostring(tree, encoding="unicode", method="html"), **self._run_options(options))
        postbody, temp_text = self._run_tree(result.content_html, options, url), result.content_text
        ### Rescue on the original tree, as trafilatura_sequence does.
        rescue = len(temp_text) < options.min_extracted_size and options.focus != "precision"
        postbody, temp_text = baseline(copy(tree))[:2] if rescue else (postbody, temp_text)
        commentsbody = self._run_comments(self._run_tree(result.comments_html, options, url))
        return postbody, temp_text, commentsbody, result.comments_text, result.metadata.language
