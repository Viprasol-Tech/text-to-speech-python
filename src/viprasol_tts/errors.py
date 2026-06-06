"""Part of Text To Speech Python by Viprasol Tech Private Limited (https://viprasol.com).

Exception hierarchy for the text-to-speech library.
"""

from __future__ import annotations


class TTSError(Exception):
    """Base class for all errors raised by ``viprasol_tts``."""


class EngineNotAvailableError(TTSError):
    """Raised when an optional engine's dependency or credentials are missing.

    The offline :class:`~viprasol_tts.engines.fake.FakeTTS` engine never raises
    this; it is only used by the lazily-imported third-party adapters.
    """


class InvalidOptionError(TTSError):
    """Raised when a :class:`~viprasol_tts.types.SpeechOptions` value is invalid."""
