"""Part of Text To Speech Python by Viprasol Tech Private Limited (https://viprasol.com).

Lazy-import adapter for the offline `pyttsx3` system speech engine.

``pyttsx3`` is an *optional* dependency. It is imported only when this engine is
actually used, so the core library (and its tests) stay importable and fully
offline without it installed. If it is missing, a clear
:class:`~viprasol_tts.errors.EngineNotAvailableError` is raised.
"""

from __future__ import annotations

import tempfile
from collections.abc import Sequence
from pathlib import Path
from typing import TYPE_CHECKING, Any

from viprasol_tts.engines.base import TTSEngine
from viprasol_tts.errors import EngineNotAvailableError
from viprasol_tts.types import SpeechOptions, Voice

if TYPE_CHECKING:  # pragma: no cover - typing only
    pass


def _import_pyttsx3() -> Any:
    try:
        import pyttsx3
    except ImportError as exc:  # pragma: no cover - depends on env
        raise EngineNotAvailableError(
            "pyttsx3 is not installed. Install it with "
            "`pip install 'viprasol-tts[pyttsx3]'` to use Pyttsx3TTS."
        ) from exc
    return pyttsx3


class Pyttsx3TTS(TTSEngine):
    """Adapter over the cross-platform, offline ``pyttsx3`` engine."""

    name = "pyttsx3"

    def __init__(self, *, driver_name: str | None = None) -> None:
        self._driver_name = driver_name

    def _engine(self) -> Any:
        pyttsx3 = _import_pyttsx3()
        return pyttsx3.init(driverName=self._driver_name)

    def voices(self) -> Sequence[Voice]:
        """Return the system voices reported by ``pyttsx3``."""
        engine = self._engine()
        result: list[Voice] = []
        for raw in engine.getProperty("voices"):
            languages = getattr(raw, "languages", None) or ["en"]
            language = languages[0]
            if isinstance(language, bytes):  # pragma: no cover - platform-specific
                language = language.decode("utf-8", "ignore")
            result.append(
                Voice(id=str(raw.id), name=str(getattr(raw, "name", "")), language=str(language))
            )
        return result

    def _configure(self, engine: Any, options: SpeechOptions) -> None:
        engine.setProperty("rate", options.rate)
        engine.setProperty("volume", options.volume)
        if options.voice is not None:
            engine.setProperty("voice", options.voice.id)

    def _render(self, text: str, options: SpeechOptions) -> bytes:
        engine = self._engine()
        self._configure(engine, options)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "speech.wav"
            engine.save_to_file(text, str(out))
            engine.runAndWait()
            return out.read_bytes()
