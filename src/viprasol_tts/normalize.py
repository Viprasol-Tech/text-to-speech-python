"""Part of Text To Speech Python by Viprasol Tech Private Limited (https://viprasol.com).

SSML-lite text normalization.

This is a tiny, dependency-free normalizer that prepares raw user text for
synthesis. It strips a safe subset of SSML-like tags, collapses whitespace,
expands a few common abbreviations, and turns standalone digit groups into
spoken words so offline engines produce more natural-sounding output.
"""

from __future__ import annotations

import re

_TAG_RE = re.compile(r"</?[a-zA-Z][^>]*>")
_WS_RE = re.compile(r"\s+")
_INT_RE = re.compile(r"(?<![\w.])\d{1,9}(?!\w|\.\d)")

_ABBREVIATIONS: dict[str, str] = {
    "dr.": "doctor",
    "mr.": "mister",
    "mrs.": "missus",
    "ms.": "miss",
    "st.": "street",
    "vs.": "versus",
    "e.g.": "for example",
    "i.e.": "that is",
    "etc.": "et cetera",
}

_ONES = [
    "zero",
    "one",
    "two",
    "three",
    "four",
    "five",
    "six",
    "seven",
    "eight",
    "nine",
]
_TEENS = [
    "ten",
    "eleven",
    "twelve",
    "thirteen",
    "fourteen",
    "fifteen",
    "sixteen",
    "seventeen",
    "eighteen",
    "nineteen",
]
_TENS = [
    "",
    "",
    "twenty",
    "thirty",
    "forty",
    "fifty",
    "sixty",
    "seventy",
    "eighty",
    "ninety",
]
_SCALES = [(1_000_000, "million"), (1_000, "thousand"), (100, "hundred")]


def _below_hundred(n: int) -> str:
    if n < 10:
        return _ONES[n]
    if n < 20:
        return _TEENS[n - 10]
    tens, ones = divmod(n, 10)
    return _TENS[tens] + (f" {_ONES[ones]}" if ones else "")


def number_to_words(n: int) -> str:
    """Convert a non-negative integer (< 1e9) to English words."""
    if n < 0:
        return "minus " + number_to_words(-n)
    if n < 100:
        return _below_hundred(n)
    parts: list[str] = []
    remainder = n
    for value, name in _SCALES:
        if remainder >= value:
            count, remainder = divmod(remainder, value)
            parts.append(f"{number_to_words(count)} {name}")
    if remainder:
        parts.append(_below_hundred(remainder))
    return " ".join(parts)


def _expand_numbers(text: str) -> str:
    return _INT_RE.sub(lambda m: number_to_words(int(m.group())), text)


def _expand_abbreviations(text: str) -> str:
    def repl(match: re.Match[str]) -> str:
        token = match.group(0)
        expansion = _ABBREVIATIONS.get(token.lower())
        return expansion if expansion is not None else token

    pattern = re.compile(
        r"\b(?:" + "|".join(re.escape(k.rstrip(".")) for k in _ABBREVIATIONS) + r")\.",
        re.IGNORECASE,
    )
    return pattern.sub(repl, text)


def normalize_text(text: str, *, expand_numbers: bool = True) -> str:
    """Normalize ``text`` for synthesis.

    Steps: strip SSML-like tags, expand common abbreviations, optionally turn
    integer groups into words, and collapse whitespace. The result is always a
    clean single-spaced string.

    Args:
        text: Raw input text, possibly containing light SSML markup.
        expand_numbers: When ``True``, integers are spoken as words.

    Returns:
        A normalized, single-spaced string.
    """
    stripped = _TAG_RE.sub(" ", text)
    expanded = _expand_abbreviations(stripped)
    if expand_numbers:
        expanded = _expand_numbers(expanded)
    return _WS_RE.sub(" ", expanded).strip()
