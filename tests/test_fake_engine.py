"""Offline tests for the deterministic FakeTTS engine."""

from __future__ import annotations

import io
import wave

import pytest

from viprasol_tts import FakeTTS, SpeechOptions, Voice


def _read_wav(data: bytes) -> wave.Wave_read:
    return wave.open(io.BytesIO(data), "rb")


def test_synthesize_produces_valid_wav() -> None:
    engine = FakeTTS()
    data = engine.synthesize("Hello world from Viprasol")
    assert data[:4] == b"RIFF"
    assert data[8:12] == b"WAVE"
    with _read_wav(data) as wav:
        assert wav.getnchannels() == 1
        assert wav.getsampwidth() == 2
        assert wav.getnframes() > 0


def test_output_is_deterministic() -> None:
    engine = FakeTTS()
    a = engine.synthesize("repeatable output")
    b = engine.synthesize("repeatable output")
    assert a == b


def test_different_text_differs() -> None:
    engine = FakeTTS()
    a = engine.synthesize("alpha")
    b = engine.synthesize("beta gamma delta")
    assert a != b


def test_longer_text_is_longer_audio() -> None:
    engine = FakeTTS()
    short = engine.synthesize("hi")
    long = engine.synthesize("this is a much longer sentence to synthesize")
    with _read_wav(short) as s, _read_wav(long) as long_wav:
        assert long_wav.getnframes() > s.getnframes()


def test_faster_rate_is_shorter() -> None:
    engine = FakeTTS()
    text = "rate sensitivity check sentence"
    slow = engine.synthesize(text, SpeechOptions(rate=100))
    fast = engine.synthesize(text, SpeechOptions(rate=300))
    with _read_wav(slow) as s, _read_wav(fast) as f:
        assert s.getnframes() > f.getnframes()


def test_sample_rate_is_honored() -> None:
    engine = FakeTTS()
    data = engine.synthesize("sample rate", SpeechOptions(sample_rate=16_000))
    with _read_wav(data) as wav:
        assert wav.getframerate() == 16_000


def test_whitespace_only_renders_silence() -> None:
    engine = FakeTTS()
    data = engine.synthesize("...!!!", normalize=False)
    with _read_wav(data) as wav:
        frames = wav.readframes(wav.getnframes())
    assert set(frames) == {0}


def test_voices_listed() -> None:
    engine = FakeTTS()
    voices = engine.voices()
    assert len(voices) == 3
    assert all(isinstance(v, Voice) for v in voices)


def test_voice_selection_changes_output() -> None:
    engine = FakeTTS()
    alto = engine.synthesize("same text", SpeechOptions(voice=Voice(id="fake-alto")))
    tenor = engine.synthesize("same text", SpeechOptions(voice=Voice(id="fake-tenor")))
    assert alto != tenor


def test_empty_text_raises() -> None:
    engine = FakeTTS()
    with pytest.raises(ValueError, match="empty"):
        engine.synthesize("   ")


def test_save_writes_file(tmp_path: object) -> None:
    engine = FakeTTS()
    out = engine.save("save me", tmp_path / "nested" / "out.wav")  # type: ignore[operator]
    assert out.exists()
    assert out.read_bytes()[:4] == b"RIFF"
