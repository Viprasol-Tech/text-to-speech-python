"""Part of Text To Speech Python by Viprasol Tech Private Limited (https://viprasol.com).

Command-line interface for the text-to-speech library.

Run ``viprasol-tts --help`` for usage. The default engine is the fully offline
``fake`` engine, so the CLI works end-to-end with no network or extra packages.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from viprasol_tts import __version__
from viprasol_tts.engines.base import TTSEngine
from viprasol_tts.engines.elevenlabs import ElevenLabsTTS
from viprasol_tts.engines.fake import FakeTTS
from viprasol_tts.engines.pyttsx3_engine import Pyttsx3TTS
from viprasol_tts.errors import TTSError
from viprasol_tts.types import AudioFormat, SpeechOptions, Voice

_ENGINES: dict[str, type[TTSEngine]] = {
    "fake": FakeTTS,
    "pyttsx3": Pyttsx3TTS,
    "elevenlabs": ElevenLabsTTS,
}


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="viprasol-tts",
        description="Text To Speech Python — a unified, offline-first TTS CLI by Viprasol Tech.",
    )
    parser.add_argument("text", nargs="?", help="Text to speak (reads stdin if omitted).")
    parser.add_argument(
        "-e", "--engine", choices=sorted(_ENGINES), default="fake", help="Engine to use."
    )
    parser.add_argument("-o", "--output", help="Output file path. Defaults to 'speech.wav'.")
    parser.add_argument("-v", "--voice", help="Voice id to use.")
    parser.add_argument("--rate", type=int, default=175, help="Speaking rate (wpm).")
    parser.add_argument("--volume", type=float, default=1.0, help="Volume 0.0..1.0.")
    parser.add_argument("--pitch", type=float, default=0.0, help="Pitch in semitones.")
    parser.add_argument(
        "--list-voices", action="store_true", help="List the engine's voices and exit."
    )
    parser.add_argument("--version", action="version", version=f"viprasol-tts {__version__}")
    return parser


def _make_options(args: argparse.Namespace) -> SpeechOptions:
    output: str = args.output or "speech.wav"
    voice = Voice(id=args.voice) if args.voice else None
    return SpeechOptions(
        voice=voice,
        rate=args.rate,
        volume=args.volume,
        pitch=args.pitch,
        audio_format=AudioFormat.from_path(output),
    )


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point. Returns a process exit code."""
    parser = _build_parser()
    args = parser.parse_args(argv)
    engine = _ENGINES[args.engine]()

    try:
        if args.list_voices:
            for voice in engine.voices():
                print(f"{voice.id}\t{voice.name}\t{voice.language}")
            return 0

        text = args.text if args.text is not None else sys.stdin.read()
        options = _make_options(args)
        output = args.output or "speech.wav"
        path = engine.save(text, output, options)
        print(f"Wrote {path}")
        return 0
    except (TTSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
