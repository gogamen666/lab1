# Sun / Cloud Signaler

**Practical Lab 1 — Software engineering: Development and testing**
Moscow Aviation Institute (MAI), variant 6.

A small application that:

1. Reads a **QR-code command** (`START` / `STOP`) from a webcam or image.
2. Classifies the sky as **sun** or **cloud**.
3. Emits a corresponding signal.

## Layout

```
sun_cloud_signaler/
├── app.py                  # entry point
├── src/
│   ├── qr_reader.py        # QR -> Command mapping
│   ├── weather_classifier.py
│   └── signaler.py
├── tests/                  # pytest suite (33 tests)
├── docs/
│   ├── SRS.md              # software requirements specification
│   ├── backlog.md          # backlog with time estimations
│   └── ui_prototype.html   # UI prototype
├── git_workflow.md         # required git commands log
└── requirements.txt
```

## Install

```bash
python -m venv venv
# Windows
.\venv\Scripts\activate.bat
# Linux / macOS
source venv/bin/activate

pip install -r requirements.txt
```

## Run

```bash
# Single image (demo)
python app.py --image examples/blue_sky.jpg

# Webcam loop — show a QR with payload 'START' to begin, 'STOP' to pause
python app.py --camera 0
```

## Test

```bash
python -m pytest tests/ -v
```

Expected: **33 passed**.

## QR codes

Generate two QR codes with payloads `START` and `STOP`
(any online generator works) and keep them on your phone screen.
