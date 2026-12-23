# English quick start

Start with the board disconnected. Requirements: macOS, Python 3.11+ and Tkinter.

1. Extract the source ZIP. In the normal macOS Terminal, type `cd `, drag the
   `MCUTriage` folder containing `pyproject.toml` into Terminal, and press Return.
2. Run these commands in that folder.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install .
.venv/bin/python -m mcutriage --lang en
```

3. Check USB / serial, then connect the board with a data-capable cable. Existing
   Bluetooth ports can remain visible when no board is connected.
4. Paste an IDE error, select Analyze error, and distinguish observations,
   possible causes and unknown results.
5. Review and edit the report before saving. No report is uploaded.

For later launches, run only the last command from the same folder. If the app fails to open, test Tk with `python3 -m tkinter`. See [how to read errors](ERROR_GUIDE.md).

Use Command on macOS (Control on the planned Windows/Linux UI): L focuses input,
Return analyzes, 1–4 select tabs, R refreshes, Shift+L switches language and
Shift+E opens a report. Tab/Shift+Tab move focus; Escape closes the report editor.

See the [support matrix](SUPPORT.md), [macOS troubleshooting](MAC_START.ja.md)
and [hardware procedure](HARDWARE_STICKS3.ja.md) for verification limits.
