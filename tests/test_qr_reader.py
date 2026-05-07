"""Unit tests for the QR command reader."""
from unittest.mock import patch

import cv2
import numpy as np
import pytest

from src import qr_reader
from src.qr_reader import Command, read_command


class _FakeDetector:
    """Minimal stand-in for cv2.QRCodeDetector used in tests."""

    def __init__(self, payload="", raise_exc=None):
        self._payload = payload
        self._raise_exc = raise_exc

    def detectAndDecode(self, _image):
        if self._raise_exc is not None:
            raise self._raise_exc
        return (self._payload, None, None)


def _blank_image():
    return np.zeros((100, 100, 3), dtype=np.uint8)


# --- Command enum mapping ---

@pytest.mark.parametrize(
    "text,expected",
    [
        ("START", Command.START),
        ("start", Command.START),
        ("  START  ", Command.START),
        ("STOP", Command.STOP),
        ("stop", Command.STOP),
        ("PAUSE", None),
        ("", None),
        ("   ", None),
    ],
)
def test_command_from_text(text, expected):
    assert Command.from_text(text) is expected


def test_command_from_none_returns_none():
    assert Command.from_text(None) is None


# --- read_command behavior ---

def test_read_command_none_image_returns_none():
    assert read_command(None) is None


def test_read_command_empty_image_returns_none():
    empty = np.zeros((0, 0, 3), dtype=np.uint8)
    assert read_command(empty) is None


def test_read_command_no_qr_returns_none():
    """A blank image has no QR — must return None, not crash."""
    assert read_command(_blank_image()) is None


def test_read_command_with_start_payload():
    """When the underlying detector returns 'START', we get Command.START."""
    with patch.object(qr_reader, "_detector", _FakeDetector("START")):
        assert read_command(_blank_image()) is Command.START


def test_read_command_with_stop_payload():
    with patch.object(qr_reader, "_detector", _FakeDetector("STOP")):
        assert read_command(_blank_image()) is Command.STOP


def test_read_command_with_unknown_payload():
    with patch.object(qr_reader, "_detector", _FakeDetector("LAUNCH_NUKES")):
        assert read_command(_blank_image()) is None


def test_read_command_swallows_cv2_errors():
    """If OpenCV throws on a malformed frame, we must return None gracefully."""
    fake = _FakeDetector(raise_exc=cv2.error("boom"))
    with patch.object(qr_reader, "_detector", fake):
        assert read_command(_blank_image()) is None
