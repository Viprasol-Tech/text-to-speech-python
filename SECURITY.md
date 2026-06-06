# Security Policy

## Supported versions

The latest released version on the `main` branch receives security updates.

## Reporting a vulnerability

Please report security vulnerabilities **privately** — do not open a public issue.

- ✉️ Email: [support@viprasol.com](mailto:support@viprasol.com)
- 💬 Telegram: [t.me/viprasol_help](https://t.me/viprasol_help)

Include a description, reproduction steps, and impact. We aim to acknowledge
reports within 72 hours and will keep you updated on remediation progress.

## Scope notes

- Never commit secrets. `.env`, `*.pem`, `*.key`, and `secrets/` are git-ignored.
- The ElevenLabs adapter reads `ELEVENLABS_API_KEY` from the environment only.

Thank you for helping keep Viprasol Tech projects and their users safe.
