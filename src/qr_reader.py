"""QR-code based command reader.

Recognized commands:
    "START"  -> Command.START
    "STOP"   -> Command.STOP
Anything else / no QR -> None
"""
from __future__ import annotations

from enum import Enum
from typing import Optional

import cv2
import numpy as np


class Command(Enum):
    START = "START"
    STOP = "STOP"

    @classmethod
    def from_text(cls, text: str) -> Optional["Command"]:
        text = (text or "").strip().upper()
        for cmd in cls:
            if cmd.value == text:
                return cmd
        return None


_detector = cv2.QRCodeDetector()


def read_command(image: np.ndarray) -> Optional[Command]:
    """Detect a QR code in the given BGR frame and map it to a Command.

    Returns None if no QR code is present or its payload is unrecognized.
    """
    if image is None or image.size == 0:
        return None

    try:
        data, _bbox, _straight = _detector.detectAndDecode(image)
    except cv2.error:
        return None

    if not data:
        return None
    return Command.from_text(data)
