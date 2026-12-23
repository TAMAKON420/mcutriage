"""Build a shareable draft from structured findings without raw local metadata."""

import os
import tempfile
from pathlib import Path

from . import __version__
from .diagnostics import format_findings
from .i18n import tr
from .models import Snapshot


def render_report(snapshot: Snapshot, language: str = "ja") -> str:
    t = lambda key: tr(key, language)  # noqa: E731
    current = () if snapshot.scan.error else snapshot.scan.devices
    devices = (*current, *(event.device for event in snapshot.events))
    ports = list(dict.fromkeys(device.port for device in devices))
    aliases = {port: f"<PORT-{index}>" for index, port in enumerate(ports, 1)}
    system = {"Darwin": "macOS", "Windows": "Windows", "Linux": "Linux"}.get(snapshot.system)
    lines = [
        f"{t('report.title')} / v{__version__}",
        t("report.privacy"),
        f"{t('report.os')}: {system or t('unknown')}",
        t("app.validation"),
        t("report.model"),
        "",
        t("devices"),
    ]
    if snapshot.scan.error:
        lines.append(t(snapshot.scan.error))
    elif not current:
        lines.append(t("report.empty"))
    for device in current:
        lines.extend(
            (
                f"{t('port')}: {aliases[device.port]}",
                f"  {t('usb')}: {device.usb_id or t('unknown')}",
            )
        )
    lines.extend(("", t("environment"), t("env.scope")))
    if not snapshot.environment:
        lines.append(t("unknown"))
    for check in snapshot.environment:
        lines.append(f"{check.name}: {t(check.status)}")
        lines.append("  " + t(check.detail_key))
    lines.extend(
        ("", t("diagnosis"), format_findings(snapshot.findings, language), "", t("report.history"))
    )
    for index, event in enumerate(snapshot.events, 1):
        lines.append(f"{index}. {t(event.kind)}: {aliases[event.device.port]}")
    if not snapshot.events:
        lines.append(t("history.empty"))
    return "\n".join(lines) + "\n"


def save_report(path: Path, edited_text: str) -> None:
    """Replace only after the full reviewed text is written; preserve old data on failure."""
    data = edited_text.encode("utf-8")
    temporary: Path | None = None
    try:
        # Same-directory staging keeps replacement on one filesystem. tempfile
        # creates a private file (0600 on macOS/POSIX), including on overwrite.
        with tempfile.NamedTemporaryFile(
            dir=path.parent, prefix=".mcutriage-", suffix=".tmp", delete=False
        ) as stream:
            temporary = Path(stream.name)
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
