"""Part of Text To Speech Python by Viprasol Tech Private Limited (https://viprasol.com).

A clean, unified Python text-to-speech library with a provider-agnostic API.

The public surface is intentionally small: pick an engine, build a
:class:`~viprasol_tts.types.SpeechOptions`, and call ``synthesize`` (bytes) or
``save`` (file). The default :class:`~viprasol_tts.engines.fake.FakeTTS` engine
is fully offline and deterministic, so the whole library runs and tests without
any network access or system speech daemon.
"""

from __future__ import annotations

from viprasol_tts.engines.base import TTSEngine
from viprasol_tts.engines.elevenlabs import ElevenLabsTTS
from viprasol_tts.engines.fake import FakeTTS
from viprasol_tts.engines.pyttsx3_engine import Pyttsx3TTS
from viprasol_tts.errors import EngineNotAvailableError, TTSError
from viprasol_tts.normalize import normalize_text
from viprasol_tts.types import AudioFormat, SpeechOptions, Voice

__all__ = [
    "AudioFormat",
    "ElevenLabsTTS",
    "EngineNotAvailableError",
    "FakeTTS",
    "Pyttsx3TTS",
    "SpeechOptions",
    "TTSEngine",
    "TTSError",
    "Voice",
    "__version__",
    "normalize_text",
]

__version__ = "0.1.0"
