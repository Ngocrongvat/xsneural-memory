"""MCP handler mixin for the `nmem_normalize` query diagnostic tool.

Pure, read-only: it shows how a query string is tokenized and what search
variants it expands to (NFC-normalized, compound space/underscore, and
diacritics-stripped forms). This makes it easy to debug why a Vietnamese or
otherwise-accented recall did or did not match, without touching storage.
"""

from __future__ import annotations

import unicodedata
from typing import Any


class NormalizeHandler:
    """Mixin providing the `_normalize` diagnostic handler implementation."""

    async def _normalize(self, args: dict[str, Any]) -> dict[str, Any]:
        """Explain tokenization + search-variant expansion for a query string."""
        text = args.get("text")
        if not text or not isinstance(text, str):
            return {"error": "text is required and must be a non-empty string"}

        from xsneural_memory.engine.token_normalizer import normalize_for_search
        from xsneural_memory.engine.tokenizers import WhitespaceTokenizer

        tokens = WhitespaceTokenizer().tokenize(text)
        variants = normalize_for_search(text)
        nfc = unicodedata.normalize("NFC", text)

        return {
            "input": text,
            "nfc": nfc,
            "nfc_changed": nfc != text,
            "tokens": tokens,
            "token_count": len(tokens),
            "search_variants": variants,
        }
