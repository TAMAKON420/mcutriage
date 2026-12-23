"""Read-only environment traces. Never invoke Arduino/PlatformIO executables."""

import importlib.metadata
import platform
import shutil
import stat
import sys
from collections.abc import Callable
from pathlib import Path

from .models import EnvironmentCheck


def _is_kind(path: Path, predicate: Callable[[int], bool]) -> bool:
    # Path.is_dir/is_file suppress permission errors on Python 3.14. Preserve them
    # so an inaccessible directory becomes "unknown", not "not detected".
    try:
        return predicate(path.stat().st_mode)
    except (FileNotFoundError, NotADirectoryError):
        return False


def inspect_environment(
    system: str | None = None,
    home: Path | None = None,
    which: Callable[[str], str | None] = shutil.which,
    applications: Path = Path("/Applications"),
) -> tuple[EnvironmentCheck, ...]:
    system = system or platform.system()
    home = home or Path.home()
    checks = [EnvironmentCheck("Python", "found", platform.python_version(), "env.runtime")]
    try:
        version = importlib.metadata.version("pyserial")
        checks.append(EnvironmentCheck("pySerial", "found", version, "env.runtime"))
    except importlib.metadata.PackageNotFoundError:
        checks.append(EnvironmentCheck("pySerial", "not_detected", "", "env.runtime"))
    checks.append(
        EnvironmentCheck(
            "Tkinter", "found" if "tkinter" in sys.modules else "unknown", "", "env.runtime"
        )
    )
    for name in ("arduino-cli", "pio"):
        try:
            path = which(name)
            checks.append(
                EnvironmentCheck(name, "found" if path else "not_detected", path or "", "env.path")
            )
        except Exception:
            checks.append(EnvironmentCheck(name, "unknown", "", "env.failed"))
    if system != "Darwin":
        checks.append(EnvironmentCheck("Arduino IDE / cores", "unknown", "", "env.unsupported"))
        return tuple(checks)
    try:
        paths = [
            base / name
            for base in (applications, home / "Applications")
            for name in ("Arduino IDE.app", "Arduino.app")
        ]
        found = [str(path) for path in paths if _is_kind(path, stat.S_ISDIR)]
        checks.append(
            EnvironmentCheck(
                "Arduino IDE", "found" if found else "not_detected", "; ".join(found), "env.ide"
            )
        )
    except OSError:
        checks.append(EnvironmentCheck("Arduino IDE", "unknown", "", "env.failed"))
    try:
        root = home / "Library/Arduino15/packages"
        installed = []
        # Traverse exactly four directory levels, not arbitrary user files.
        vendors = sorted(root.iterdir()) if _is_kind(root, stat.S_ISDIR) else []
        for vendor in vendors:
            hardware = vendor / "hardware"
            if not _is_kind(hardware, stat.S_ISDIR):
                continue
            for architecture in sorted(hardware.iterdir()):
                if not _is_kind(architecture, stat.S_ISDIR):
                    continue
                for version in sorted(architecture.iterdir()):
                    if _is_kind(version, stat.S_ISDIR) and _is_kind(
                        version / "platform.txt", stat.S_ISREG
                    ):
                        installed.append(f"{vendor.name}:{architecture.name}@{version.name}")
        checks.append(
            EnvironmentCheck(
                "Arduino cores",
                "found" if installed else "not_detected",
                "; ".join(installed),
                "env.cores",
            )
        )
    except OSError:
        checks.append(EnvironmentCheck("Arduino cores", "unknown", "", "env.failed"))
    return tuple(checks)
