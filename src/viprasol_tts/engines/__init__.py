"""Part of Text To Speech Python by Viprasol Tech Private Limited (https://viprasol.com).

Engine implementations: the provider ABC plus the offline and adapter engines.
"""

from __future__ import annotations

from viprasol_tts.engines.base import TTSEngine
from viprasol_tts.engines.elevenlabs import ElevenLabsTTS
from viprasol_tts.engines.fake import FakeTTS
from viprasol_tts.engines.pyttsx3_engine import Pyttsx3TTS

__all__ = ["ElevenLabsTTS", "FakeTTS", "Pyttsx3TTS", "TTSEngine"]
