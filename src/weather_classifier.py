"""Sun / cloud classifier.

Heuristic, no ML training needed:
  * Convert to HSV.
  * Look at the upper half of the frame (sky region).
  * Sunny sky  -> bright (high V), low-to-medium saturation, dominant blue hue
                  OR small region of very high brightness (the sun disk).
  * Cloudy sky -> low saturation, medium-high V, low blue purity, more grey.

The thresholds below are tuned for typical daytime photos.  They are intentionally
simple because (a) the lab is about engineering process and tests, not models,
and (b) the function must be deterministic and fully covered by unit tests.
"""
from __future__ import annotations

from enum import Enum

import cv2
import numpy as np


class WeatherState(Enum):
    SUN = "sun"
    CLOUD = "cloud"
    UNKNOWN = "unknown"


# Tunable thresholds (kept module-level so tests can monkeypatch if needed).
BRIGHTNESS_SUN_MIN = 170      # mean V channel of sky region for "sun"
SATURATION_CLOUD_MAX = 60     # mean S channel below this -> washed-out / cloudy
SUN_DISK_FRACTION = 0.005     # fraction of sky pixels with V > 245 -> direct sun
MIN_VALID_PIXELS = 100        # below this we cannot decide


def _sky_region(image: np.ndarray) -> np.ndarray:
    """Return the upper half of the image — our sky region of interest."""
    h = image.shape[0]
    return image[: h // 2, :, :]


def classify_image(image: np.ndarray) -> WeatherState:
    """Classify a BGR image as SUN, CLOUD or UNKNOWN."""
    if image is None or image.size == 0:
        return WeatherState.UNKNOWN

    sky = _sky_region(image)
    if sky.size < MIN_VALID_PIXELS * 3:
        return WeatherState.UNKNOWN

    hsv = cv2.cvtColor(sky, cv2.COLOR_BGR2HSV)
    h_chan, s_chan, v_chan = cv2.split(hsv)

    mean_v = float(np.mean(v_chan))
    mean_s = float(np.mean(s_chan))
    sun_disk_frac = float(np.mean(v_chan > 245))

    # Direct sun visible: a small, very bright spot in an otherwise bright sky.
    if sun_disk_frac > SUN_DISK_FRACTION and mean_v > BRIGHTNESS_SUN_MIN - 30:
        return WeatherState.SUN

    # Bright + colorful (blue) sky -> clear/sunny.
    if mean_v >= BRIGHTNESS_SUN_MIN and mean_s >= SATURATION_CLOUD_MAX:
        return WeatherState.SUN

    # Washed-out, low-saturation sky -> cloudy.
    if mean_s < SATURATION_CLOUD_MAX:
        return WeatherState.CLOUD

    # Dim sky -> overcast.
    if mean_v < BRIGHTNESS_SUN_MIN:
        return WeatherState.CLOUD

    return WeatherState.UNKNOWN
