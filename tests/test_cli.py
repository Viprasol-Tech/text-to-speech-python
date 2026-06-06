"""Offline tests for the command-line interface."""

from __future__ import annotations

from pathlib import Path

import pytest

from viprasol_tts.cli import main


def test_cli_writes_file(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    out = tmp_path / "hello.wav"
    code = main(["Hello from the CLI", "-o", str(out)])
    assert code == 0
    assert out.exists()
    assert out.read_bytes()[:4] == b"RIFF"
    assert "Wrote" in capsys.readouterr().out


def test_cli_list_voices(capsys: pytest.CaptureFixture[str]) -> None:
    code = main(["--list-voices"])
    assert code == 0
    assert "fake-alto" in capsys.readouterr().out


def test_cli_empty_text_errors(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    code = main(["   ", "-o", str(tmp_path / "x.wav")])
    assert code == 1
    assert "error" in capsys.readouterr().err
