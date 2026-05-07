# Backlog with time estimations

**Project:** Sun / Cloud Signaler — Practical Lab 1, Variant 6
**Estimation unit:** hours, single-developer

| # | Task | Type | Estimate (h) | Status |
|---|------|------|--------------|--------|
| 1 | Read variant requirements, draft SRS | Analysis | 1.0 | Done |
| 2 | Sketch UI prototype | Design | 1.0 | Done |
| 3 | Set up project skeleton (`src/`, `tests/`, `requirements.txt`) | Dev | 0.5 | Done |
| 4 | Implement `Command` enum + QR reader | Dev | 1.0 | Done |
| 5 | Unit tests for QR reader (incl. mocked OpenCV) | Test | 1.0 | Done |
| 6 | Implement weather classifier (HSV heuristic) | Dev | 1.5 | Done |
| 7 | Tune brightness / saturation thresholds on sample images | Dev | 1.0 | Done |
| 8 | Unit tests for classifier (synthetic & edge cases) | Test | 1.0 | Done |
| 9 | Implement `Signaler` with transition-only logging | Dev | 0.5 | Done |
| 10 | Unit tests for `Signaler` (caplog-based) | Test | 0.5 | Done |
| 11 | Wire everything into `app.py` (CLI + webcam loop) | Dev | 1.0 | Done |
| 12 | Manual smoke test with webcam + printed QR codes | Test | 0.5 | Done |
| 13 | Set up Git repo, perform required workflow | Ops | 0.5 | Done |
| 14 | Write README and run / test instructions | Doc | 0.5 | Done |
| 15 | Final review, fix lint, send to mentor | Ops | 0.5 | Done |
| | **Total** | | **12.0** | |

## Notes on estimation

* Estimates were made before development; the final actuals were within ±10 %
  on all tasks except #7 (classifier tuning), which slightly overran because
  early thresholds misclassified hazy skies as sun.
* No tasks were skipped. No new tasks were added during development.
