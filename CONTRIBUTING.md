# Contributing to Text To Speech Python

Thanks for your interest in improving this project, maintained by
[Viprasol Tech](https://viprasol.com)! Contributions of all sizes are welcome.

## Getting started

```bash
git clone https://github.com/Viprasol-Tech/text-to-speech-python.git
cd text-to-speech-python
python -m pip install -e ".[dev,all]"
```

## Before you open a PR

Everything must run **fully offline** and pass the same checks CI runs:

```bash
python -m ruff check .
python -m ruff format --check .
python -m mypy src
python -m pytest
```

## Guidelines

- Keep the public API small and provider-agnostic.
- New engines subclass `TTSEngine` and implement `_render` and `voices`.
- Optional dependencies must be **lazily imported** so the core stays offline.
- Add tests for any new behavior; the suite must remain network-free.
- Run `ruff format` before committing.

## Reporting bugs

Open an issue using the bug report template with a minimal reproduction. For
security issues, please follow [SECURITY.md](SECURITY.md) instead.
