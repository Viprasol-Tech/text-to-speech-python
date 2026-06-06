<p align="center"><img src="docs/assets/logo.png" width="120"></p>

# Text To Speech Python

**A clean, offline-first Python text-to-speech library with one unified API over multiple engines.**

*Built and maintained by [Viprasol Tech](https://viprasol.com) — Fintech Experts. Full-Stack Builders.*

<p align="center">
<img alt="CI" src="https://img.shields.io/github/actions/workflow/status/Viprasol-Tech/text-to-speech-python/ci.yml?branch=main&style=flat-square">
<img alt="License" src="https://img.shields.io/badge/license-MIT-blue?style=flat-square">
<img alt="Python" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-blue?style=flat-square">
<img alt="Ruff" src="https://img.shields.io/badge/lint-ruff-%23261230?style=flat-square">
<img alt="Telegram" src="https://img.shields.io/badge/Telegram-help-26A5E4?style=flat-square&logo=telegram">
<img alt="Stars" src="https://img.shields.io/github/stars/Viprasol-Tech/text-to-speech-python?style=flat-square">
</p>

---

`viprasol-tts` gives you a single, provider-agnostic API for turning text into
speech. Swap between a fully offline engine, your operating system's voices, or
a premium cloud voice — without changing your calling code.

## ✨ Features

- 🎯 **One unified API** — `synthesize()` for bytes, `save()` for files, across every engine.
- 🔌 **Provider ABC** — implement `TTSEngine` once and drop in any backend.
- 📴 **Fully offline by default** — the deterministic `FakeTTS` engine needs no network and no system daemon.
- 🎼 **Valid WAV output** — clips are real PCM WAVs written via the stdlib `wave` module.
- 🔁 **Deterministic** — identical inputs produce byte-identical audio, perfect for tests and CI.
- 🗣️ **SSML-lite normalization** — strips tags, expands abbreviations, and speaks numbers as words.
- 🎚️ **Rich options** — voice, rate, volume, pitch, sample rate, and output format.
- 🧩 **Lazy adapters** — optional `pyttsx3` (offline OS voices) and `ElevenLabs` (cloud) engines.
- 🧪 **Typed & tested** — `mypy --strict`, `ruff`, and a generous offline test suite.
- 🖥️ **Batteries-included CLI** — `viprasol-tts "Hello"` writes a WAV out of the box.
- 🐳 **Docker-ready** — ships a slim image for reproducible runs.

## 🚀 Quickstart

```bash
pip install viprasol-tts            # core (offline FakeTTS engine)
pip install "viprasol-tts[all]"     # + pyttsx3 and ElevenLabs adapters
```

CLI:

```bash
viprasol-tts "Hello from Viprasol Tech" -o hello.wav
viprasol-tts --list-voices
```

## 🧑‍💻 Usage

```python
from viprasol_tts import FakeTTS, SpeechOptions, Voice

engine = FakeTTS()

# Get audio as bytes...
audio: bytes = engine.synthesize("Welcome to Text To Speech Python.")

# ...or save straight to a file with custom options.
engine.save(
    "Numbers like 2025 are spoken as words.",
    "out.wav",
    SpeechOptions(voice=Voice(id="fake-soprano"), rate=160, volume=0.9),
)
```

Switching to a real engine is a one-line change — the API is identical:

```python
from viprasol_tts import ElevenLabsTTS

engine = ElevenLabsTTS()  # reads ELEVENLABS_API_KEY from the environment
audio = engine.synthesize("This time, in a premium cloud voice.")
```

Run the offline demo:

```bash
python examples/demo.py
```

## 🗺️ Roadmap

- [ ] Streaming/chunked synthesis for long documents
- [ ] Additional cloud adapters (Azure, Google, Amazon Polly)
- [ ] Full SSML parsing (prosody, phonemes, marks)
- [ ] MP3/OGG encoding for the offline engine
- [ ] Async API surface

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) and our
[Code of Conduct](CODE_OF_CONDUCT.md) before opening a PR.

## 📬 Contact — Viprasol Tech Private Limited

- 🌐 Website: [viprasol.com](https://viprasol.com)
- ✉️ Email: [support@viprasol.com](mailto:support@viprasol.com)
- 💬 Telegram: [t.me/viprasol_help](https://t.me/viprasol_help) · 📱 WhatsApp: +91 96336 52112
- 🐙 GitHub: [@Viprasol-Tech](https://github.com/Viprasol-Tech) · 💼 [LinkedIn](https://www.linkedin.com/in/viprasol/) · 𝕏 [@viprasol](https://twitter.com/viprasol)

> *Viprasol Tech — fintech software, algorithmic trading systems, MT4/MT5 bots, AI voice agents, and B2B SaaS. Need a custom build? [Get in touch](mailto:support@viprasol.com).*

---

Licensed under the [MIT License](LICENSE) — © 2025 Viprasol Tech Private Limited.
