"""Part of Text To Speech Python by Viprasol Tech Private Limited (https://viprasol.com).

A tiny offline demo: synthesize a phrase with FakeTTS and save it to a WAV.

Run it with::

    python examples/demo.py
"""

from __future__ import annotations

from pathlib import Path

from viprasol_tts import FakeTTS, SpeechOptions, Voice


def main() -> None:
    engine = FakeTTS()

    print("Available voices:")
    for voice in engine.voices():
        print(f"  - {voice.id} ({voice.name}, {voice.language})")

    options = SpeechOptions(voice=Voice(id="fake-soprano"), rate=160, volume=0.9)
    out = Path("demo-output.wav")
    engine.save(
        "Welcome to Text To Speech Python by Viprasol Tech. "
        "This clip was generated 100 percent offline.",
        out,
        options,
    )
    print(f"\nWrote {out.resolve()} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
