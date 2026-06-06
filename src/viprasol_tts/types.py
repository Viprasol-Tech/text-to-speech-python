"""Part of Text To Speech Python by Viprasol Tech Private Limited (https://viprasol.com).

Shared value objects: voices, audio formats, and synthesis options.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from viprasol_tts.errors import InvalidOptionError


class AudioFormat(StrEnum):
    """Output container/encoding for synthesized audio."""

    WAV = "wav"
    MP3 = "mp3"

    @classmethod
    def from_path(cls, path: str) -> AudioFormat:
        """Infer a format from a file extension, defaulting to WAV."""
        lowered = path.lower()
        if lowered.endswith(".mp3"):
            return cls.MP3
        return cls.WAV


@dataclass(frozen=True, slots=True)
class Voice:
    """A named voice exposed by an engine.

    ``id`` is the engine-specific identifier; ``name`` and ``language`` are
    human-friendly metadata used for selection and display.
    """

    id: str
    name: str = ""
    language: str = "en"

    def __post_init__(self) -> None:
        if not self.id:
            raise InvalidOptionError("Voice.id must be a non-empty string")


@dataclass(frozen=True, slots=True)
class SpeechOptions:
    """Engine-agnostic synthesis parameters.

    Attributes:
        voice: Optional voice selection. ``None`` means the engine default.
        rate: Speaking rate in words-per-minute (clamped to a sane range).
        volume: Gain multiplier in ``[0.0, 1.0]``.
        pitch: Relative pitch offset in semitones (``-12.0`` .. ``12.0``).
        sample_rate: Output sample rate in Hz.
        audio_format: Desired output format.
    """

    voice: Voice | None = None
    rate: int = 175
    volume: float = 1.0
    pitch: float = 0.0
    sample_rate: int = 22_050
    audio_format: AudioFormat = AudioFormat.WAV
    extra: dict[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not 50 <= self.rate <= 500:
            raise InvalidOptionError(f"rate must be 50..500 wpm, got {self.rate}")
        if not 0.0 <= self.volume <= 1.0:
            raise InvalidOptionError(f"volume must be 0.0..1.0, got {self.volume}")
        if not -12.0 <= self.pitch <= 12.0:
            raise InvalidOptionError(f"pitch must be -12.0..12.0, got {self.pitch}")
        if not 8_000 <= self.sample_rate <= 48_000:
            raise InvalidOptionError(f"sample_rate must be 8000..48000 Hz, got {self.sample_rate}")
