"""Entry point kept independent of Tk until arguments have been parsed."""

import argparse
import sys

from . import __version__


def main() -> int:
    parser = argparse.ArgumentParser(description="MCUTriage offline diagnostics")
    parser.add_argument("--version", action="version", version=f"MCUTriage {__version__}")
    parser.add_argument("--lang", choices=("ja", "en"), default="ja", help="Initial GUI language")
    args = parser.parse_args()
    try:
        import tkinter as tk

        from .gui import MCUTriageApp
    except ImportError:
        print(
            "Tkinter is unavailable / Tkinterが必要です。See README.ja.md / README.md.",
            file=sys.stderr,
        )
        return 1
    try:
        root = tk.Tk()
    except tk.TclError:
        print(
            "Cannot start Tk / GUIを起動できません。Check Tk installation and display.",
            file=sys.stderr,
        )
        return 1
    MCUTriageApp(root, args.lang)
    root.mainloop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
