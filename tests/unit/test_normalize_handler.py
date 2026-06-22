"""Tests for the nmem_normalize diagnostic MCP handler."""

from __future__ import annotations

import unicodedata

from xsneural_memory.mcp.normalize_handler import NormalizeHandler


class _Server(NormalizeHandler):
    """Minimal concrete host for the storage-free mixin."""


async def test_normalize_returns_tokens_and_variants() -> None:
    out = await _Server()._normalize({"text": "lợi nhuận"})
    assert out["tokens"] == ["lợi", "nhuận"]
    assert "loi nhuan" in out["search_variants"]  # diacritics-stripped variant
    assert out["nfc_changed"] is False  # input already in NFC


async def test_normalize_canonicalizes_nfd_input() -> None:
    nfd = unicodedata.normalize("NFD", "Hà Nội")
    out = await _Server()._normalize({"text": nfd})
    assert out["nfc_changed"] is True
    assert out["tokens"] == ["hà", "nội"]


async def test_normalize_missing_text_returns_error() -> None:
    out = await _Server()._normalize({})
    assert "error" in out


async def test_normalize_non_string_returns_error() -> None:
    out = await _Server()._normalize({"text": 123})
    assert "error" in out
