# Software Requirements Specification

**Project:** Sun / Cloud Signaler
**Lab:** Practical Lab 1 — *Development and Testing*
**Variant:** 6 — *A program for signaling about the sun or clouds*
**Author:** _<student name>_
**Group:** _<group>_
**Mentor:** _<mentor>_
**Version:** 1.0

---

## 1. Introduction

### 1.1 Purpose
This document describes the functional and non-functional requirements for the
**Sun / Cloud Signaler** application, developed as part of Practical Lab 1
("Software engineering: Development and testing") at the Moscow Aviation Institute.

### 1.2 Scope
The application observes a video stream (webcam or single image), determines
whether the sky is sunny or cloudy, and emits a visual signal. Operation is
controlled by **QR-code commands** (`START` / `STOP`) so that an operator can
turn the signaler on and off without touching the host machine.

### 1.3 Definitions
| Term | Meaning |
|------|---------|
| Frame | A single image read from the camera or a file. |
| Sky region | The upper half of a frame, used as input to the classifier. |
| Signal | Human-readable message produced by the `Signaler` class. |
| Command | One of: `START`, `STOP`, encoded as a QR-code payload. |

---

## 2. Overall description

### 2.1 Product perspective
The application is a standalone Python program. It can be embedded later as a
component in a UAV (drone) ground-station, where the same QR-code mechanism
would be used to start/stop flights and the weather signal would feed into the
flight-decision module.

### 2.2 User classes
- **Operator** — runs the program, holds up QR codes, observes signals.
- **Developer / mentor** — reviews the code and runs the test suite.

### 2.3 Operating environment
- Python 3.10+
- OpenCV 4.8+ (`opencv-python`)
- NumPy 1.24+
- Webcam or pre-recorded images

### 2.4 Constraints
- The classifier must be **deterministic** (no model training).
- The application must run on Windows and Linux without changes.
- All non-trivial functions must be covered by unit tests.

---

## 3. Functional requirements

| ID | Requirement |
|------|------------|
| **FR-1** | The system shall accept frames from a webcam or a file path. |
| **FR-2** | The system shall detect QR codes in each frame. |
| **FR-3** | A QR code with payload `START` shall enable signaling. |
| **FR-4** | A QR code with payload `STOP` shall disable signaling. |
| **FR-5** | While signaling is enabled, each frame shall be classified as `SUN`, `CLOUD`, or `UNKNOWN`. |
| **FR-6** | The system shall emit a textual signal corresponding to the current state. |
| **FR-7** | The system shall log only state **transitions** to avoid log flooding. |
| **FR-8** | Malformed or empty frames shall not crash the application. |

---

## 4. Non-functional requirements

| ID | Requirement |
|------|------------|
| **NFR-1** | Startup time ≤ 3 seconds on a typical laptop. |
| **NFR-2** | Per-frame processing time ≤ 100 ms on a 720p frame. |
| **NFR-3** | ≥ 90 % unit-test coverage of the `src/` package. |
| **NFR-4** | All public functions shall have docstrings and type hints. |
| **NFR-5** | Source code shall be stored in a Git repository with at least the commits required by the lab. |

---

## 5. External interfaces

### 5.1 Command-line interface
```
python app.py [--image PATH] [--camera N]
```

### 5.2 Programmatic interface
- `src.qr_reader.read_command(image) -> Command | None`
- `src.weather_classifier.classify_image(image) -> WeatherState`
- `src.signaler.Signaler.signal(state) -> str`

---

## 6. Acceptance criteria

The lab is considered passed when:

1. `python -m pytest tests/ -v` reports **all tests passing**.
2. The application runs end-to-end on a webcam, reacting to `START` / `STOP`.
3. The Git repository contains the history described in `git_workflow.md`.
4. The mentor receives **SRS.md**, **backlog.md** and **ui_prototype.html**.
