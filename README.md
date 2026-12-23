<img src="assets/logo.png" width="88" alt="MCUTriage logo">

# MCUTriage

[日本語](README.ja.md) · MIT · Python 3.11+ · macOS first · [v0.1.0](https://github.com/TAMAKON420/mcutriage/releases/tag/v0.1.0)

Offline troubleshooting for people starting with Arduino, ESP32 and M5Stack.
Compare serial ports, local Arduino environment traces and a pasted error log,
then read Japanese/English explanations and concrete next checks.
**Observations, possible causes and unknown states stay distinct.**

![Real English GUI running on macOS](assets/screenshots/gui-en.png)

The screenshot shows an earlier development build on macOS with a synthetic
error example. In v0.1.0, the log input appears above the results.

## Install and launch on macOS

1. Download `mcutriage-0.1.0-source.zip` from the [v0.1.0 release](https://github.com/TAMAKON420/mcutriage/releases/tag/v0.1.0) and extract it.
2. Open the normal macOS Terminal. Type `cd ` (including the trailing space),
   drag the `MCUTriage` folder containing this README and `pyproject.toml` from
   Finder into Terminal, then press Return.
3. Use Python 3.11+ in the normal macOS Terminal:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install .
.venv/bin/python -m mcutriage --lang en
```

The venv gives the app its own Python environment. The dot in `pip install .`
selects the local source folder. **To reopen the app, run only the last command**
from the same folder. Installing dependencies normally needs internet access.
The installed app works offline. If the window does not open, check whether
`python3 -m tkinter` opens the Tk test window.

[Quick start](docs/QUICKSTART.md) · [macOS troubleshooting (Japanese)](docs/MAC_START.ja.md)

## Use

1. Check USB / serial before connecting the board with a data-capable cable.
   Existing Bluetooth ports may remain when no board is connected.
2. Select a row for details. USB VID/PID identify a USB product, not an exact board.
3. Check Environment for standard-location and PATH traces; missing traces do not
   establish that software is absent or broken.
4. Paste the specific IDE error and the preceding lines, then select Analyze error. Editing the log prompts you to run the analysis again. See [the error guide](docs/ERROR_GUIDE.md).
5. Review/edit the report, remove remaining private information, and save locally.
   Nothing is uploaded.

Ports are checked about every two seconds. The app keeps the latest 100 events.
Environment checks run at startup and when you select Refresh.
Initial inventory is not counted as a connection. Clear log also clears its undo
history. Command+L focuses input, Command+Return analyzes, Command+1–4 switches
tabs, Command+Shift+L switches language, and Command+Shift+E opens a report.
Tab/Shift+Tab move focus; Escape closes the editor. Use Control instead of Command
on the planned Windows/Linux UI.

## Scope and known limits

- macOS is the initial target. The preserved candidate was run on Apple Silicon, macOS 27.2.1,
  Python 3.14.4 and Tcl/Tk 9.0.
- StickS3 / M5StickS3 is the hardware test device. Other Arduino, ESP32 and M5Stack
  models are not hardware-verified.
- [GitHub Actions](https://github.com/TAMAKON420/mcutriage/actions) runs logic tests on macOS, Windows and Linux, plus GUI tests on Linux using a virtual display.
  Windows/Linux hardware remains unverified and IDE/core collection is not implemented on those platforms.
- The app never opens ports, reads/writes serial data, changes DTR/RTS, resets or
  flashes boards, installs drivers, kills processes or changes system/IDE settings.
- A visible port does not prove working communication, upload success or freedom
  from another owner. Busy-port advice comes from the supplied log, not owner probing.
- Serial inventory is not an inventory of all USB devices. Missing ports cannot
  distinguish cable, driver, boot-mode, power and hardware causes.
- Environment checks read standard Arduino app/core locations and PATH. Custom
  configuration, complete libraries and actual compilation remain unknown.
- Draft reports omit raw logs, actual paths and port names, device labels, unique IDs
  and wall-clock times. Review the whole draft, including edits, before sharing.
- Polling can miss brief changes. Enumeration failure is Unknown, not a mass-disconnect event.

See the [support matrix](docs/SUPPORT.md), [preserved candidate evidence](docs/VALIDATION.ja.md), [revised candidate verification](docs/REVIEW_UPDATE.ja.md)
and [StickS3 procedure](docs/HARDWARE_STICKS3.ja.md) for measured results and limits.

## Development and distribution

```sh
python -m pip install '.[dev]'
python -m pytest
MCUTRIAGE_REQUIRE_GUI=1 python -m pytest -m gui -q -ra
python -m ruff check src tests scripts
python -m ruff format --check src tests scripts
python -m build
python scripts/normalize_sdist.py dist/mcutriage-0.1.0.tar.gz
```

Run GUI tests from a normal desktop Terminal; skipped tests are not passed tests.
pytest prioritizes `src`. After changing an installed app's source, reinstall it or
run `PYTHONPATH=src python -m mcutriage` during development. Normalize source-tarball
ownership before distributing it; a raw build can contain a local account name.
For an offline machine, prepare `wheelhouse` with `python -m pip wheel . --wheel-dir
wheelhouse` on an online machine, copy it, then use `python -m pip install --no-index
--find-links=wheelhouse mcutriage`.

[Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) ·
[Roadmap](docs/ROADMAP.md) · [License](LICENSE)

Download the source ZIP, wheel, source tarball and `SHA256SUMS` from
[GitHub Releases](https://github.com/TAMAKON420/mcutriage/releases). Distribution for v0.1.0 is through GitHub Releases.
This independent project is not affiliated with Arduino, Espressif or M5Stack.
