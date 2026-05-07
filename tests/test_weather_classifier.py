"""Unit tests for the weather classifier."""
import numpy as np
import pytest

from src.weather_classifier import (
    WeatherState,
    classify_image,
    _sky_region,
)


def _make_image(bgr_color, shape=(200, 200, 3)) -> np.ndarray:
    """Helper: create a solid-colored BGR image."""
    img = np.zeros(shape, dtype=np.uint8)
    img[:] = bgr_color
    return img


def _make_blue_sky() -> np.ndarray:
    """Bright saturated blue sky."""
    return _make_image((220, 140, 60))  # BGR — sky-blue, bright + saturated


def _make_grey_sky() -> np.ndarray:
    """Washed-out grey sky."""
    return _make_image((180, 180, 180))


def _make_dark_sky() -> np.ndarray:
    """Dim overcast sky."""
    return _make_image((90, 90, 95))


# --- Happy path ---

def test_blue_sky_is_classified_as_sun():
    assert classify_image(_make_blue_sky()) is WeatherState.SUN


def test_grey_sky_is_classified_as_cloud():
    assert classify_image(_make_grey_sky()) is WeatherState.CLOUD


def test_dark_overcast_is_classified_as_cloud():
    assert classify_image(_make_dark_sky()) is WeatherState.CLOUD


def test_sun_disk_pattern_detected_as_sun():
    """Mostly bright sky with a tiny saturated-white spot — direct sun."""
    img = _make_image((230, 200, 130))
    img[10:30, 90:110] = (255, 255, 255)  # sun disk
    assert classify_image(img) is WeatherState.SUN


# --- Edge cases ---

def test_none_input_is_unknown():
    assert classify_image(None) is WeatherState.UNKNOWN


def test_empty_array_is_unknown():
    empty = np.zeros((0, 0, 3), dtype=np.uint8)
    assert classify_image(empty) is WeatherState.UNKNOWN


def test_tiny_image_is_unknown():
    tiny = np.zeros((4, 4, 3), dtype=np.uint8)
    assert classify_image(tiny) is WeatherState.UNKNOWN


# --- Region selection ---

def test_sky_region_is_upper_half():
    img = np.zeros((100, 50, 3), dtype=np.uint8)
    sky = _sky_region(img)
    assert sky.shape == (50, 50, 3)


@pytest.mark.parametrize(
    "bgr,expected",
    [
        ((220, 140, 60), WeatherState.SUN),    # bright blue
        ((180, 180, 180), WeatherState.CLOUD), # mid-grey
        ((60, 60, 60), WeatherState.CLOUD),    # very dark
    ],
)
def test_parametrized_classification(bgr, expected):
    assert classify_image(_make_image(bgr)) is expected
