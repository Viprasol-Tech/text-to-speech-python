"""Part of Text To Speech Python by Viprasol Tech Private Limited (https://viprasol.com).

Lazy-import adapter for the ElevenLabs cloud text-to-speech API.

The ``elevenlabs`` SDK and an API key are *optional* and only required when this
engine is used. Importing or testing the core library never requires either, so
everything stays offline by default. Missing dependency or credentials raise a
clear :class:`~viprasol_tts.errors.EngineNotAvailableError`.
"""

from __future__ import annotations

import os
from collections.abc import Sequence
from typing import Any

from viprasol_tts.engines.base import TTSEngine
from viprasol_tts.errors import EngineNotAvailableError
from viprasol_tts.types import AudioFormat, SpeechOptions, Voice

_DEFAULT_MODEL = "eleven_multilingual_v2"
_DEFAULT_VOICE_ID = "21m00Tcm4TlvDq8ikWAM"  # ElevenLabs "Rachel" preset.


def _import_client() -> Any:
    try:
        from elevenlabs.client import ElevenLabs
    except ImportError as exc:  # pragma: no cover - depends on env
        raise EngineNotAvailableError(
            "The elevenlabs SDK is not installed. Install it with "
            "`pip install 'viprasol-tts[elevenlabs]'` to use ElevenLabsTTS."
        ) from exc
    return ElevenLabs


class ElevenLabsTTS(TTSEngine):
    """Adapter over the ElevenLabs cloud TTS API."""

    name = "elevenlabs"

    def __init__(
        self,
        *,
        api_key: str | None = None,
        model: str = _DEFAULT_MODEL,
        default_voice_id: str = _DEFAULT_VOICE_ID,
    ) -> None:
        self._api_key = api_key or os.environ.get("ELEVENLABS_API_KEY")
        self._model = model
        self._default_voice_id = default_voice_id

    def _client(self) -> Any:
        if not self._api_key:
            raise EngineNotAvailableError(
                "No ElevenLabs API key. Set ELEVENLABS_API_KEY or pass api_key=..."
            )
        client_cls = _import_client()
        return client_cls(api_key=self._api_key)

    def voices(self) -> Sequence[Voice]:
        """Return the voices available to the configured account."""
        client = self._client()
        response = client.voices.get_all()
        return [
            Voice(
                id=str(v.voice_id),
                name=str(getattr(v, "name", "")),
                language=str(getattr(v, "language", "en") or "en"),
            )
            for v in response.voices
        ]

    def _render(self, text: str, options: SpeechOptions) -> bytes:
        client = self._client()
        voice_id = options.voice.id if options.voice is not None else self._default_voice_id
        output_format = "mp3_44100_128" if options.audio_format is AudioFormat.MP3 else "pcm_22050"
        stream = client.text_to_speech.convert(
            voice_id=voice_id,
            model_id=self._model,
            text=text,
            output_format=output_format,
        )
        return b"".join(stream)
