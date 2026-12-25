"""Offline tests for SSML-lite text normalization."""

from __future__ import annotations

import pytest

from viprasol_tts import normalize_text
from viprasol_tts.normalize import number_to_words


def test_strips_ssml_tags() -> None:
    assert normalize_text("<speak>hello <break/> world</speak>") == "hello world"


def test_collapses_whitespace() -> None:
    assert normalize_text("a   b\n\tc") == "a b c"


def test_expands_abbreviations() -> None:
    assert normalize_text("Dr. Smith", expand_numbers=False) == "doctor Smith"


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (0, "zero"),
        (7, "seven"),
        (13, "thirteen"),
        (42, "forty two"),
        (100, "one hundred"),
        (1_234, "one thousand two hundred thirty four"),
    ],
)
def test_number_to_words(n: int, expected: str) -> None:
    assert number_to_words(n) == expected


def test_expand_numbers_in_text() -> None:
    assert normalize_text("I have 3 cats") == "I have three cats"


def test_expands_number_at_end_of_sentence() -> None:
    assert normalize_text("I have 3. You have 12.") == "I have three. You have twelve."


@pytest.mark.parametrize("text", ["Pi is 3.14.", "Use v1.2.3.", "Ping 192.168.1.1."])
def test_leaves_dotted_numbers_alone(text: str) -> None:
    assert normalize_text(text) == text


def test_disable_number_expansion() -> None:
    assert normalize_text("buy 5 apples", expand_numbers=False) == "buy 5 apples"
