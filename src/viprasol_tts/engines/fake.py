"""Part of Text To Speech Python by Viprasol Tech Private Limited (https://viprasol.com).

The offline, deterministic :class:`FakeTTS` engine.

``FakeTTS`` never touches the network or a system speech daemon. It synthesizes
a *valid* mono PCM WAV whose length and tone are derived deterministically from
the input text, options, and voice. The same inputs always yield byte-identical
output, which makes it ideal for fast, reproducible tests and offline demos.
"""

from __future__ import annotations

import hashlib
import io
import math
import struct
import wave
from collections.abc import Sequence

from viprasol_tts.engines.base import TTSEngine
from viprasol_tts.types import SpeechOptions, Voice

# A small built-in voice catalogue mapped to base frequencies (Hz).
_VOICE_TONES: dict[str, float] = {
    "fake-alto": 220.0,
    "fake-tenor": 165.0,
    "fake-soprano": 330.0,
}
_DEFAULT_TONE = 196.0
_MAX_AMPLITUDE = 32_767


class FakeTTS(TTSEngine):
    """A deterministic, offline engine that emits a valid WAV.

    The audio is a pure sine tone (or silence for whitespace-only input). Its
    duration scales with the number of characters and the configured speaking
    rate, so longer text produces a longer clip — just like a real engine.
    """

    name = "fake"

    #: Seconds of audio rendered per character at the reference rate of 175 wpm.
    seconds_per_char: float = 0.06

    def voices(self) -> Sequence[Voice]:
        """Return the built-in synthetic voices."""
        return [
            Voice(id="fake-alto", name="Alto", language="en"),
            Voice(id="fake-tenor", name="Tenor", language="en"),
            Voice(id="fake-soprano", name="Soprano", language="en"),
        ]

    def _frequency(self, options: SpeechOptions) -> float:
        base = _DEFAULT_TONE
        if options.voice is not None:
            base = _VOICE_TONES.get(options.voice.id, _DEFAULT_TONE)
        # Pitch shifts the tone by semitones: f * 2**(semitones/12).
        return float(base * (2.0 ** (options.pitch / 12.0)))

    def _duration_seconds(self, text: str, options: SpeechOptions) -> float:
        # Faster rate -> shorter clip. Reference rate is 175 wpm.
        rate_factor = 175.0 / float(options.rate)
        seconds = len(text) * self.seconds_per_char * rate_factor
        # Always produce at least a short, audible/valid clip.
        return max(0.1, seconds)

    def _render(self, text: str, options: SpeechOptions) -> bytes:
        frequency = self._frequency(options)
        duration = self._duration_seconds(text, options)
        sample_rate = options.sample_rate
        total_frames = int(duration * sample_rate)

        # A stable per-text seed nudges the phase so distinct texts that happen
        # to share length still differ byte-for-byte.
        digest = hashlib.sha256(text.encode("utf-8")).digest()
        phase = (digest[0] / 255.0) * 2.0 * math.pi
        amplitude = int(_MAX_AMPLITUDE * options.volume)

        # Silence when the input is effectively empty of speakable characters.
        is_silent = not any(c.isalnum() for c in text)

        frames = bytearray()
        step = 2.0 * math.pi * frequency / sample_rate
        for i in range(total_frames):
            sample = 0 if is_silent else int(amplitude * math.sin(phase + step * i))
            frames += struct.pack("<h", sample)

        buffer = io.BytesIO()
        with wave.open(buffer, "wb") as wav:
            wav.setnchannels(1)
            wav.setsampwidth(2)
            wav.setframerate(sample_rate)
            wav.writeframes(bytes(frames))
        return buffer.getvalue()
