import os
import subprocess
import sys
import threading
import time
from datetime import datetime, timezone

import pytest

from mcutriage.diagnostics import diagnose
from mcutriage.models import Device, EnvironmentCheck, PortScan, Snapshot

pytestmark = pytest.mark.gui


@pytest.fixture(scope="module")
def tk_available():
    # Some macOS sandboxes abort in native AppKit before Python can raise an error.
    # Probe in a child so one unavailable display cannot kill the entire test suite.
    try:
        result = subprocess.run(
            [sys.executable, "-c", "import tkinter as tk; r=tk.Tk(); r.withdraw(); r.destroy()"],
            capture_output=True,
            timeout=10,
            check=False,
        )
        available = result.returncode == 0
        reason = f"isolated Tk probe returned {result.returncode}"
    except (OSError, subprocess.TimeoutExpired):
        available = False
        reason = "isolated Tk probe could not start or timed out"
    if not available:
        if os.environ.get("MCUTRIAGE_REQUIRE_GUI") == "1":
            pytest.fail(f"A working Tk display is required: {reason}")
        pytest.skip(f"Tk display is unavailable: {reason}")


@pytest.fixture
def app(tk_available):
    import tkinter as tk

    from mcutriage.gui import MCUTriageApp

    root = tk.Tk()
    root.withdraw()
    instance = MCUTriageApp(root, auto_start=False)
    scan = PortScan((Device("COM7", vid=0x303A, pid=0x1001, serial_number="sample"),))
    instance.snapshot = Snapshot(
        datetime.now(timezone.utc),
        "Test",
        scan,
        (EnvironmentCheck("Python", "found", "test"),),
        diagnose(scan),
    )
    instance._render()
    yield instance
    if not instance.closed:
        instance.close()


def test_language_change_preserves_log_selection_and_results(app):
    app.tree.selection_set("0")
    app.log.insert("1.0", "Resource busy\nexit status 1")
    app.analyze()
    app.language_box.current(1)
    app._switch_language()
    assert app.root.title().startswith("MCUTriage — board")
    assert app.log.get("1.0", "end-1c") == "Resource busy\nexit status 1"
    assert "Possible cause" in app.texts["diagnosis"].get("1.0", "end")
    assert app.tree.selection() == ("0",)


def test_edit_preview_and_save_exact_edited_content(app, tmp_path, monkeypatch):
    import tkinter as tk

    from mcutriage import gui

    destination = tmp_path / "reviewed.txt"
    monkeypatch.setattr(gui.filedialog, "asksaveasfilename", lambda **_: str(destination))
    monkeypatch.setattr(gui.messagebox, "showinfo", lambda *_, **__: None)
    app.root.deiconify()
    app.root.update()
    app.preview_report()
    window = next(w for w in app.root.winfo_children() if isinstance(w, tk.Toplevel))

    # ScrolledText has a Frame wrapper; walk descendants to find the actual Text widget.
    def descendants(widget):
        for child in widget.winfo_children():
            yield child
            yield from descendants(child)

    text = next(w for w in descendants(window) if isinstance(w, tk.Text))
    text.delete("1.0", "end")
    text.insert("1.0", "Reviewed / 確認済み")
    button = next(
        w
        for w in descendants(window)
        if w.winfo_class() == "TButton" and w.cget("text") == app.t("save")
    )
    button.invoke()
    assert destination.read_text(encoding="utf-8") == "Reviewed / 確認済み"


def test_background_scan_is_single_flight_and_does_not_block_tk(app):
    started, release = threading.Event(), threading.Event()
    calls = []

    def slow_scan():
        calls.append(True)
        started.set()
        release.wait(2)
        return PortScan()

    app.collect_ports = slow_scan
    app.collect_environment = lambda: ()
    app.refresh()
    assert started.wait(1)
    app.refresh()  # ignored while busy
    app.root.update()
    assert app.busy
    release.set()
    deadline = time.monotonic() + 2
    while app.messages.empty() and time.monotonic() < deadline:
        time.sleep(0.005)
    app._drain()
    assert not app.busy
    assert app.snapshot.scan.devices == ()
    assert len(calls) == 1


def test_clear_log_discards_previous_diagnosis(app):
    app.log.insert("1.0", "Permission denied")
    app.analyze()
    app.clear_log()
    assert app.log.get("1.0", "end-1c") == ""
    assert not app.log.edit_modified()
    assert app.snapshot.findings[-1].code == "log.empty"


def test_cancel_and_failed_save_are_handled(app, tmp_path, monkeypatch):
    import tkinter as tk

    from mcutriage import gui

    failures = []
    paths = iter(["", str(tmp_path / "missing" / "report.txt")])
    monkeypatch.setattr(gui.filedialog, "asksaveasfilename", lambda **_: next(paths))
    monkeypatch.setattr(gui.messagebox, "showerror", lambda *args, **_: failures.append(args))
    app.root.deiconify()
    app.root.update()
    app.preview_report()
    window = next(w for w in app.root.winfo_children() if isinstance(w, tk.Toplevel))
    buttons = [
        child
        for frame in window.winfo_children()
        for child in frame.winfo_children()
        if child.winfo_class() == "TButton" and child.cget("text") == app.t("save")
    ]
    buttons[0].invoke()
    assert failures == []
    buttons[0].invoke()
    assert len(failures) == 1
    assert not (tmp_path / "missing").exists()


def test_close_during_scan_does_not_wait_for_worker(app):
    release = threading.Event()

    def slow_scan():
        release.wait(2)
        return PortScan()

    app.collect_ports = slow_scan
    app.collect_environment = lambda: ()
    app.refresh()
    start = time.monotonic()
    app.close()
    release.set()
    assert app.closed
    assert time.monotonic() - start < 1


def test_failed_scan_stays_unknown_after_queued_selection_events(app):
    from dataclasses import replace

    failed = PortScan(error="ports.failed")
    app.tree.selection_set("0")
    app.snapshot = replace(app.snapshot, scan=failed, findings=diagnose(failed))
    app._render()
    app.root.update()
    assert app.t("ports.failed") in app.detail.get("1.0", "end")
    assert app.t("report.empty") not in app.detail.get("1.0", "end")


def test_unchanged_poll_does_not_rebuild_rows_or_reset_scroll(app, monkeypatch):
    from mcutriage.gui import _replace

    app.root.deiconify()
    app.root.update()
    app.notebook.select(app.tabs["environment"])
    widget = app.texts["environment"]
    text = "\n".join(f"Example line {index}" for index in range(200))
    _replace(widget, text)
    app.root.update()
    widget.yview_moveto(0.6)
    before = widget.yview()
    _replace(widget, text)
    assert widget.yview() == before
    app.tree.selection_set("0")

    def unexpected_delete(*args):
        raise AssertionError("Unchanged devices should not rebuild the table")

    monkeypatch.setattr(app.tree, "delete", unexpected_delete)
    app._render()
    assert app.tree.selection() == ("0",)


def test_keyboard_only_analyze_language_report_and_escape(app):
    import platform
    import tkinter as tk

    modifier = "Command" if platform.system() == "Darwin" else "Control"
    app.root.deiconify()
    app.root.update()
    app.root.focus_force()  # Test fixture only; the application never forces focus.
    app.root.event_generate(f"<{modifier}-l>")
    app.root.update()
    assert app.root.focus_get() == app.log
    app.log.insert("1.0", "Resource busy")
    app.log.event_generate(f"<{modifier}-Return>")
    app.root.update()
    assert app.notebook.select() == str(app.tabs["diagnosis"])
    assert app.snapshot.findings[-1].code == "log.busy"
    assert app.root.focus_get() == app.texts["diagnosis"]
    app.root.focus_get().event_generate(f"<{modifier}-Shift-L>")
    app.root.update()
    assert app.language == "en"
    app.root.focus_get().event_generate(f"<{modifier}-Shift-E>")
    app.root.update()
    window = next(w for w in app.root.winfo_children() if isinstance(w, tk.Toplevel))
    window.event_generate("<Escape>")
    app.root.update()
    assert not window.winfo_exists()


def test_tab_leaves_log_instead_of_inserting_a_character(app):
    app.root.deiconify()
    app.root.update()
    app.log.focus_force()
    app.log.insert("1.0", "example")
    app.log.event_generate("<Tab>")
    app.root.update()
    assert app.root.focus_get() != app.log
    assert app.log.get("1.0", "end-1c") == "example"


def test_environment_scan_cannot_delay_usb_snapshot(app):
    started, release = threading.Event(), threading.Event()

    def slow_environment():
        started.set()
        release.wait(2)
        return (EnvironmentCheck("Python", "found", "test"),)

    app.collect_ports = lambda: PortScan((Device("COM8"),))
    app.collect_environment = slow_environment
    try:
        app.refresh()
        assert started.wait(1)
        assert app.environment_busy
        deadline = time.monotonic() + 1
        while app.messages.empty() and time.monotonic() < deadline:
            time.sleep(0.005)
        app._drain()
        assert app.snapshot.scan.devices == (Device("COM8"),)
        assert app.environment_busy
    finally:
        release.set()


def test_editing_log_marks_results_stale_and_analysis_updates_them(app):
    app.log.insert("1.0", "Resource busy")
    app.analyze()
    app.log.delete("1.0", "end")
    app.log.insert("1.0", "Missing FQBN")
    app.root.update()
    assert app.log_status.cget("text") == app.t("log.changed")
    assert app.snapshot.findings[-1].code == "log.busy"
    app.analyze()
    assert app.log_status.cget("text") == ""
    assert app.snapshot.findings[-1].code == "log.board_config"
