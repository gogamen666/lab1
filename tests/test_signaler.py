"""Unit tests for the Signaler."""
import pytest

from src.signaler import Signaler
from src.weather_classifier import WeatherState


def test_signal_returns_message_for_sun():
    s = Signaler()
    msg = s.signal(WeatherState.SUN)
    assert "SUN" in msg
    assert s.last_state is WeatherState.SUN


def test_signal_returns_message_for_cloud():
    s = Signaler()
    msg = s.signal(WeatherState.CLOUD)
    assert "CLOUD" in msg
    assert s.last_state is WeatherState.CLOUD


def test_signal_returns_message_for_unknown():
    s = Signaler()
    msg = s.signal(WeatherState.UNKNOWN)
    assert "UNKNOWN" in msg
    assert s.last_state is WeatherState.UNKNOWN


def test_repeated_signal_only_logs_once(caplog):
    """Steady weather should not flood the log."""
    s = Signaler()
    with caplog.at_level("INFO", logger="signaler"):
        s.signal(WeatherState.SUN)
        s.signal(WeatherState.SUN)
        s.signal(WeatherState.SUN)
    sun_records = [r for r in caplog.records if "SUN" in r.getMessage()]
    assert len(sun_records) == 1


def test_state_transition_is_logged(caplog):
    s = Signaler()
    with caplog.at_level("INFO", logger="signaler"):
        s.signal(WeatherState.SUN)
        s.signal(WeatherState.CLOUD)
    messages = [r.getMessage() for r in caplog.records]
    assert any("SUN" in m for m in messages)
    assert any("CLOUD" in m for m in messages)


def test_initial_last_state_is_none():
    assert Signaler().last_state is None
