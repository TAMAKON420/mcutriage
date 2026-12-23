"""Presentation regressions that can run without creating a native Tk window."""

from datetime import datetime, timezone
from queue import Queue
from types import SimpleNamespace

from mcutriage import gui
from mcutriage.diagnostics import diagnose
from mcutriage.i18n import tr
from mcutriage.models import PortScan, Snapshot


def test_selection_callback_cannot_replace_unknown_with_no_ports(monkeypatch):
    captured = []
    scan = PortScan(error="ports.failed")
    state = SimpleNamespace(
        tree=SimpleNamespace(selection=lambda: ()),
        snapshot=Snapshot(datetime.now(timezone.utc), "Test", scan, (), diagnose(scan)),
        detail=object(),
        t=lambda key: tr(key, "en"),
    )
    monkeypatch.setattr(gui, "_replace", lambda widget, text: captured.append(text))
    gui.MCUTriageApp._device_details(state)
    assert captured == [tr("ports.failed", "en")]


def test_usb_result_is_rendered_while_environment_result_is_pending():
    scan = PortScan()
    rendered = []
    state = SimpleNamespace(
        messages=Queue(),
        environment_messages=Queue(),
        environment=(),
        environment_busy=True,
        busy=True,
        events=[],
        monitor=gui.PortMonitor(),
        log_findings=diagnose(scan)[1:],
        refresh_button=SimpleNamespace(configure=lambda **_: None),
        report_button=SimpleNamespace(configure=lambda **_: None),
        _render=lambda: rendered.append(True),
        _later=lambda *args: None,
        _drain=lambda: None,
    )
    state.messages.put((datetime.now(timezone.utc), scan))
    gui.MCUTriageApp._drain(state)
    assert rendered == [True]
    assert not state.busy
    assert state.environment_busy
    assert state.snapshot.scan == scan
