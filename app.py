"""
Sun/Cloud Signaling Application — Practical Lab 1, Variant 6
MAI, Software Engineering: Development and Testing.

The application:
  1. Listens for a START / STOP command via QR code (camera or image file).
  2. While running, classifies each frame as 'sun' or 'cloud'
     and emits a corresponding signal.
"""
from __future__ import annotations

import argparse
import logging
import sys
import time
from pathlib import Path

import cv2

from src.qr_reader import read_command, Command
from src.weather_classifier import classify_image, WeatherState
from src.signaler import Signaler

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
log = logging.getLogger("app")


def run_camera_loop(camera_index: int = 0, poll_seconds: float = 1.0) -> None:
    """Main loop: read frames, react to QR commands, signal weather."""
    cap = cv2.VideoCapture(camera_index)
    if not cap.isOpened():
        log.error("Cannot open camera %s", camera_index)
        sys.exit(1)

    signaler = Signaler()
    flying = False

    log.info("Application started. Show a QR with 'START' to begin.")
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                log.warning("Empty frame, retrying...")
                continue

            cmd = read_command(frame)
            if cmd is Command.START and not flying:
                flying = True
                log.info("Received START — signaling enabled.")
            elif cmd is Command.STOP and flying:
                flying = False
                log.info("Received STOP — signaling paused.")

            if flying:
                state = classify_image(frame)
                signaler.signal(state)

            time.sleep(poll_seconds)
    except KeyboardInterrupt:
        log.info("Interrupted by user.")
    finally:
        cap.release()
        cv2.destroyAllWindows()


def run_single_image(image_path: Path) -> int:
    """Demo mode: classify one image and print the signal. Returns exit code."""
    if not image_path.exists():
        log.error("File not found: %s", image_path)
        return 2

    frame = cv2.imread(str(image_path))
    if frame is None:
        log.error("Cannot read image: %s", image_path)
        return 2

    state = classify_image(frame)
    Signaler().signal(state)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Sun/Cloud signaler")
    parser.add_argument("--image", type=Path, help="Run on a single image")
    parser.add_argument("--camera", type=int, default=0, help="Camera index")
    args = parser.parse_args()

    if args.image:
        return run_single_image(args.image)

    run_camera_loop(camera_index=args.camera)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
# minor tweak 1
