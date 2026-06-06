# Part of Text To Speech Python by Viprasol Tech Private Limited (https://viprasol.com).
FROM python:3.12-slim

LABEL org.opencontainers.image.title="text-to-speech-python"
LABEL org.opencontainers.image.description="Unified, offline-first Python TTS library by Viprasol Tech."
LABEL org.opencontainers.image.url="https://viprasol.com"
LABEL org.opencontainers.image.source="https://github.com/Viprasol-Tech/text-to-speech-python"
LABEL org.opencontainers.image.licenses="MIT"

WORKDIR /app

COPY pyproject.toml README.md ./
COPY src ./src

RUN python -m pip install --no-cache-dir .

ENTRYPOINT ["viprasol-tts"]
CMD ["--help"]
