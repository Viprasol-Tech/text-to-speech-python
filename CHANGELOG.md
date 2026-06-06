# Changelog

All notable changes to this project are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2025-01-01

### Added

- Initial public release of **Text To Speech Python** by Viprasol Tech.
- `TTSEngine` provider abstraction with `synthesize()` and `save()` helpers.
- Deterministic, fully offline `FakeTTS` engine producing valid PCM WAV output.
- Lazy-import adapters for `pyttsx3` (offline OS voices) and ElevenLabs (cloud).
- SSML-lite text normalization: tag stripping, abbreviation and number expansion.
- `SpeechOptions` with voice, rate, volume, pitch, sample rate, and format.
- Command-line interface (`viprasol-tts`).
- Offline test suite, `ruff`, `mypy --strict`, CI matrix, and Docker image.

[0.1.0]: https://github.com/Viprasol-Tech/text-to-speech-python/releases/tag/v0.1.0
