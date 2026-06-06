"""Part of Text To Speech Python by Viprasol Tech Private Limited (https://viprasol.com).

The provider abstraction shared by every engine.

A concrete engine only has to implement :meth:`TTSEngine._render`, which turns
already-normalized text plus options into raw audio bytes. The base class owns
text normalization, option defaults, and the convenient ``save`` helper so all
engines behave identically from the caller's point of view.
"""

from __future__ import annotations

import abc
from collections.abc import Sequence
from pathlib import Path

from viprasol_tts.normalize import normalize_text
from viprasol_tts.types import SpeechOptions, Voice


class TTSEngine(abc.ABC):
    """Abstract base class for all text-to-speech engines."""

    #: Human-readable engine name, e.g. ``"fake"`` or ``"elevenlabs"``.
    name: str = "base"

    @abc.abstractmethod
    def _render(self, text: str, options: SpeechOptions) -> bytes:
        """Render normalized ``text`` to audio bytes. Implemented by subclasses."""
        raise NotImplementedError

    @abc.abstractmethod
    def voices(self) -> Sequence[Voice]:
        """Return the voices this engine can offer (possibly empty)."""
        raise NotImplementedError

    def synthesize(
        self,
        text: str,
        options: SpeechOptions | None = None,
        *,
        normalize: bool = True,
    ) -> bytes:
        """Synthesize ``text`` and return the encoded audio as bytes.

        Args:
            text: The text to speak. Must be non-empty after stripping.
            options: Synthesis options; defaults to :class:`SpeechOptions`.
            normalize: When ``True``, run SSML-lite normalization first.

        Returns:
            Encoded audio bytes in ``options.audio_format``.

        Raises:
            ValueError: If ``text`` is empty after normalization.
        """
        opts = options or SpeechOptions()
        prepared = normalize_text(text) if normalize else text.strip()
        if not prepared:
            raise ValueError("Cannot synthesize empty text")
        return self._render(prepared, opts)

    def save(
        self,
        text: str,
        path: str | Path,
        options: SpeechOptions | None = None,
        *,
        normalize: bool = True,
    ) -> Path:
        """Synthesize ``text`` and write it to ``path``; return the path.

        Parent directories are created automatically.
        """
        out = Path(path)
        out.parent.mkdir(parents=True, exist_ok=True)
        data = self.synthesize(text, options, normalize=normalize)
        out.write_bytes(data)
        return out

    def __repr__(self) -> str:  # pragma: no cover - trivial
        return f"<{type(self).__name__} name={self.name!r}>"
