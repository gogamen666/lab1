"""Signal emission.

In the real system this would drive an LED strip / buzzer / radio packet.
Here we keep it as a small, well-tested class that just logs and stores
the last emitted signal, so the rest of the application can be tested
in isolation.
"""
from __future__ import annotations

import logging
from typing import Optional

from src.weather_classifier import WeatherState

log = logging.getLogger("signaler")


class Signaler:
    """Emit a human-readable signal and remember the last one."""

    SIGNAL_MAP = {
        WeatherState.SUN: "☀  SUN DETECTED — green light ON",
        WeatherState.CLOUD: "☁  CLOUDS DETECTED — yellow light ON",
        WeatherState.UNKNOWN: "?  UNKNOWN — all lights OFF",
    }

    def __init__(self) -> None:
        self._last: Optional[WeatherState] = None

    def signal(self, state: WeatherState) -> str:
        """Emit the signal for the given weather state, return the message."""
        message = self.SIGNAL_MAP.get(state, self.SIGNAL_MAP[WeatherState.UNKNOWN])
        # Only log a transition — avoids flooding the console.
        if state != self._last:
            log.info(message)
            self._last = state
        return message

    @property
    def last_state(self) -> Optional[WeatherState]:
        return self._last
