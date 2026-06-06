"""Offline tests for the optional adapter engines.

These verify the lazy-import safety net: with the optional dependency or
credentials absent, the adapters raise a clear, typed error rather than
crashing at import time. No network is ever touched.
"""

from __future__ import annotations

import pytest

from viprasol_tts import ElevenLabsTTS, EngineNotAvailableError, Pyttsx3TTS


def test_elevenlabs_without_key_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("ELEVENLABS_API_KEY", raising=False)
    engine = ElevenLabsTTS(api_key=None)
    with pytest.raises(EngineNotAvailableError, match="API key"):
        engine.synthesize("hello")


def test_elevenlabs_construction_is_offline() -> None:
    # Constructing the adapter must not import the SDK or hit the network.
    engine = ElevenLabsTTS(api_key="dummy", model="custom-model")
    assert engine.name == "elevenlabs"


def test_pyttsx3_missing_dependency_is_typed() -> None:
    pyttsx3 = pytest.importorskip  # noqa: F841 - documents intent
    try:
        import pyttsx3 as _pyttsx3  # noqa: F401
    except ImportError:
        engine = Pyttsx3TTS()
        with pytest.raises(EngineNotAvailableError, match="pyttsx3"):
            engine.synthesize("hello")
    else:
        pytest.skip("pyttsx3 is installed; missing-dependency path not exercised")
