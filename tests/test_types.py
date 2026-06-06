"""Offline tests for value objects and option validation."""

from __future__ import annotations

import pytest

from viprasol_tts import AudioFormat, SpeechOptions, Voice
from viprasol_tts.errors import InvalidOptionError


def test_audio_format_from_path() -> None:
    assert AudioFormat.from_path("a.mp3") is AudioFormat.MP3
    assert AudioFormat.from_path("a.wav") is AudioFormat.WAV
    assert AudioFormat.from_path("noext") is AudioFormat.WAV


def test_voice_requires_id() -> None:
    with pytest.raises(InvalidOptionError):
        Voice(id="")


@pytest.mark.parametrize(
    "kwargs",
    [
        {"rate": 10},
        {"rate": 9000},
        {"volume": 2.0},
        {"volume": -0.1},
        {"pitch": 99.0},
        {"sample_rate": 100},
    ],
)
def test_invalid_options_rejected(kwargs: dict[str, object]) -> None:
    with pytest.raises(InvalidOptionError):
        SpeechOptions(**kwargs)  # type: ignore[arg-type]


def test_valid_options_accepted() -> None:
    opts = SpeechOptions(rate=200, volume=0.5, pitch=-3.0, sample_rate=16_000)
    assert opts.rate == 200
    assert opts.audio_format is AudioFormat.WAV
