# Supported scope and known limitations

| Area | v0.1.0 scope |
| --- | --- |
| OS | macOS is the initial target. Locally tested: Apple Silicon, macOS 27.2.1, Python 3.14.4, Tcl/Tk 9.0. Other combinations need separate validation |
| Python | Package requires 3.11+. GitHub Actions has passed the Python 3.11–3.14 logic matrix on macOS, Windows and Linux |
| Windows/Linux | Common logic is designed for portability. IDE/core collection is not implemented and returns Unknown; hardware support is unverified |
| Hardware | StickS3 / M5StickS3 is the manual-test device. Other Arduino/ESP32/M5Stack models are not hardware-verified |
| USB | Serial-port enumeration only, not all USB devices. Shared VID/PID does not establish the board model |
| Occupancy | The app does not open ports or inspect owners. It classifies a supplied busy-error log as a possible cause, not as a confirmed current lock |
| Environment | Standard macOS locations and PATH traces only. No IDE/CLI execution or build test; custom configurations can be missed |
| Logs | Bundled Japanese/English explanations for selected signatures. Unknown or translated log formats may not match; multiple causes can coexist |
| Reports | Draft omits raw logs, device-provided labels, actual paths, unique IDs and timestamps. Review any additions before sharing |
| Distribution | Source ZIP, source tarball and Python wheel. No signed/notarized app or bundled Python runtime |

The automated execution shell cannot initialize native Tk on the development
Mac, while a normal Terminal session can. This does not imply that Tk is missing.
VoiceOver coverage and other Mac/Python/Tk combinations remain unverified.

See [hardware validation](VALIDATION.ja.md), [revision validation](REVIEW_UPDATE.ja.md)
and [GitHub Actions](https://github.com/TAMAKON420/mcutriage/actions) for measured results and limitations.
