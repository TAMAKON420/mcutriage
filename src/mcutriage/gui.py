"""Tk-only presentation; workers collect data and never touch Tk objects."""

import platform
import queue
import threading
import tkinter as tk
from collections import deque
from collections.abc import Callable
from dataclasses import replace
from datetime import datetime
from pathlib import Path
from tkinter import filedialog, messagebox, scrolledtext, ttk

from .diagnostics import MAX_LOG_LENGTH, classify_log, format_findings, port_finding
from .environment import inspect_environment
from .i18n import tr
from .models import EnvironmentCheck, PortScan, Snapshot
from .ports import PortMonitor, scan_ports
from .report import render_report, save_report


def _replace(widget: tk.Text, text: str, editable: bool = False) -> None:
    state = "normal" if editable else "disabled"
    if widget.get("1.0", "end-1c") == text:
        widget.configure(state=state)
        return
    vertical, horizontal = widget.yview()[0], widget.xview()[0]
    widget.configure(state="normal")
    widget.delete("1.0", "end")
    widget.insert("1.0", text)
    widget.yview_moveto(vertical)
    widget.xview_moveto(horizontal)
    widget.configure(state=state)


class MCUTriageApp:
    def __init__(
        self,
        root: tk.Tk,
        language: str = "ja",
        *,
        scan: Callable[[], PortScan] = scan_ports,
        environment: Callable[[], tuple[EnvironmentCheck, ...]] = inspect_environment,
        auto_start: bool = True,
    ) -> None:
        self.root, self.language = root, language
        self.collect_ports, self.collect_environment = scan, environment
        self.monitor = PortMonitor()
        self.events = deque(maxlen=100)
        self.messages: queue.Queue[tuple[datetime, PortScan]] = queue.Queue()
        self.environment_messages: queue.Queue[tuple[EnvironmentCheck, ...]] = queue.Queue()
        self.environment: tuple[EnvironmentCheck, ...] = ()
        self.environment_busy = False
        self.snapshot: Snapshot | None = None
        self._tree_signature = None
        self.log_findings = classify_log("")
        self.log_changed = False
        self.busy = False
        self.closed = False
        self.labels: list[tuple[tk.Widget, str]] = []
        self.after_ids: set[str] = set()
        self.monitoring = tk.BooleanVar(value=True)
        self.root.geometry("940x690")
        self.root.minsize(670, 540)
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self._build()
        self._configure_keyboard()
        self._translate()
        if auto_start:
            self.refresh()
            self._later(100, self._drain)
            self._later(2000, self._poll)

    def t(self, key: str) -> str:
        return tr(key, self.language)

    def _label(self, widget: tk.Widget, key: str) -> tk.Widget:
        self.labels.append((widget, key))
        return widget

    def _build(self) -> None:
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        outer = ttk.Frame(self.root, padding=16)
        outer.grid(sticky="nsew")
        outer.columnconfigure(0, weight=1)
        outer.rowconfigure(6, weight=1)
        header = ttk.Frame(outer)
        header.grid(row=0, column=0, sticky="ew")
        header.columnconfigure(0, weight=1)
        ttk.Label(header, text="MCUTriage", font=("TkDefaultFont", 20, "bold")).grid(
            row=0, column=0, sticky="w"
        )
        self.language_box = ttk.Combobox(
            header, values=("日本語", "English"), width=10, state="readonly"
        )
        self.language_box.current(0 if self.language == "ja" else 1)
        self.language_box.grid(row=0, column=1, padx=(12, 0))
        self.language_box.bind("<<ComboboxSelected>>", self._switch_language)
        self._label(ttk.Label(outer), "app.subtitle").grid(row=1, sticky="w", pady=(8, 4))
        toolbar = ttk.Frame(outer)
        toolbar.grid(row=2, sticky="ew", pady=(4, 8))
        self.refresh_button = self._label(ttk.Button(toolbar, command=self.refresh), "refresh")
        self.refresh_button.pack(side="left")
        self._label(ttk.Checkbutton(toolbar, variable=self.monitoring), "monitor").pack(
            side="left", padx=12
        )
        self.status = ttk.Label(toolbar, anchor="e")
        self.status.pack(side="right")

        self._label(ttk.Label(outer), "log.label").grid(row=3, sticky="w", pady=(4, 4))
        self.log = scrolledtext.ScrolledText(outer, height=4, wrap="word", undo=True, maxundo=20)
        self.log.grid(row=4, sticky="ew")
        self.log.bind("<<Modified>>", self._log_modified)
        actions = ttk.Frame(outer)
        actions.grid(row=5, sticky="ew", pady=8)
        self.analyze_button = self._label(ttk.Button(actions, command=self.analyze), "analyze")
        self.analyze_button.pack(side="left")
        self.clear_button = self._label(ttk.Button(actions, command=self.clear_log), "clear")
        self.clear_button.pack(side="left", padx=8)
        self.report_button = self._label(
            ttk.Button(actions, command=self.preview_report), "preview"
        )
        self.report_button.pack(side="right")
        self.report_button.configure(state="disabled")
        self.log_status = ttk.Label(actions, wraplength=195)
        self.log_status.pack(side="left")

        self.notebook = ttk.Notebook(outer)
        self.notebook.enable_traversal()
        self.notebook.grid(row=6, sticky="nsew")
        self.tabs = {}
        for key in ("devices", "environment", "diagnosis", "history"):
            frame = ttk.Frame(self.notebook, padding=10)
            frame.columnconfigure(0, weight=1)
            frame.rowconfigure(1, weight=1)
            self.notebook.add(frame, text=key)
            self.tabs[key] = frame
        device_tab = self.tabs["devices"]
        self._label(ttk.Label(device_tab, wraplength=605), "device.scope").grid(
            row=0, sticky="w", pady=(0, 8)
        )
        tree_frame = ttk.Frame(device_tab)
        tree_frame.grid(row=1, sticky="nsew")
        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)
        self.tree = ttk.Treeview(
            tree_frame,
            columns=("port", "description", "usb"),
            show="headings",
            height=5,
            selectmode="browse",
        )
        self.tree.grid(row=0, column=0, sticky="nsew")
        for name, width in (("port", 290), ("description", 350), ("usb", 180)):
            self.tree.column(name, width=width, minwidth=100)
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        horizontal = ttk.Scrollbar(tree_frame, orient="horizontal", command=self.tree.xview)
        horizontal.grid(row=1, column=0, sticky="ew")
        self.tree.configure(yscrollcommand=scrollbar.set, xscrollcommand=horizontal.set)
        self.tree.bind("<<TreeviewSelect>>", lambda _: self._device_details())
        self.detail = scrolledtext.ScrolledText(device_tab, height=4, wrap="word")
        self.detail.grid(row=2, sticky="ew", pady=(8, 0))
        self.texts = {}
        for key in ("environment", "diagnosis", "history"):
            text = scrolledtext.ScrolledText(self.tabs[key], wrap="word", height=10)
            text.grid(row=1, sticky="nsew")
            self.texts[key] = text
        self._label(ttk.Label(outer, wraplength=630), "app.safety").grid(
            row=7, sticky="w", pady=(8, 0)
        )

    @staticmethod
    def _focus_step(event, backwards: bool = False) -> str:
        target = event.widget.tk_focusPrev() if backwards else event.widget.tk_focusNext()
        target.focus_set()
        return "break"

    def _text_keyboard(self, widget: tk.Text) -> None:
        # Tab moves focus consistently instead of trapping users in a Text widget.
        # Pasted log/report text may still contain literal tabs.
        widget.bind("<Tab>", self._focus_step)
        widget.bind("<Shift-Tab>", lambda event: self._focus_step(event, True))
        widget.bind("<ISO_Left_Tab>", lambda event: self._focus_step(event, True))

    def _configure_keyboard(self) -> None:
        modifier = "Command" if platform.system() == "Darwin" else "Control"

        def select_tab(key):
            self.notebook.select(self.tabs[key])
            (self.tree if key == "devices" else self.texts[key]).focus_set()

        def toggle_language():
            self.language_box.current(1 if self.language == "ja" else 0)
            self._switch_language()

        actions = {
            "l": self.log.focus_set,
            "Return": self.analyze,
            "r": self.refresh,
            "Shift-E": self.preview_report,
            "Shift-L": toggle_language,
            **{
                str(index): lambda key=key: select_tab(key)
                for index, key in enumerate(self.tabs, 1)
            },
        }
        targets = (
            self.root,
            self.log,
            self.tree,
            self.detail,
            self.language_box,
            self.refresh_button,
            self.analyze_button,
            self.clear_button,
            self.report_button,
            *self.texts.values(),
        )
        for target in targets:
            for key, action in actions.items():

                def invoke(_event, callback=action):
                    callback()
                    return "break"

                target.bind(f"<{modifier}-{key}>", invoke)
        for text in (self.log, self.detail, *self.texts.values()):
            self._text_keyboard(text)

    def _translate(self) -> None:
        self.root.title(self.t("app.title"))
        for widget, key in self.labels:
            widget.configure(text=self.t(key))
        for key, tab in self.tabs.items():
            self.notebook.tab(tab, text=self.t(key))
        for key in ("port", "description", "usb"):
            self.tree.heading(key, text=self.t(key))
        self._render()

    def _switch_language(self, _event=None) -> None:
        self.language = "ja" if self.language_box.current() == 0 else "en"
        self._translate()

    def _later(self, milliseconds: int, callback: Callable) -> None:
        if self.closed:
            return
        token = ""

        def invoke():
            self.after_ids.discard(token)
            if not self.closed:
                callback()

        token = self.root.after(milliseconds, invoke)
        self.after_ids.add(token)

    def refresh(self) -> None:
        self._refresh_ports()
        if self.environment_busy or self.closed:
            return
        self.environment_busy = True
        self._render_environment()
        probe, results = self.collect_environment, self.environment_messages
        failed = (EnvironmentCheck("Environment", "unknown", "", "env.failed"),)

        def collect():
            try:
                environment = probe()
            except Exception:
                environment = failed
            results.put(environment)

        try:
            threading.Thread(target=collect, daemon=True, name="mcutriage-environment").start()
        except RuntimeError:
            results.put(failed)

    def _refresh_ports(self) -> None:
        if self.busy or self.closed:
            return
        self.busy = True
        self.refresh_button.configure(state="disabled")
        self.status.configure(text=self.t("scanning"))
        # Worker closures keep queues and collectors, with no references to Tk objects.
        probe, results = self.collect_ports, self.messages

        def collect():
            try:
                scan = probe()
            except Exception:
                scan = PortScan(error="ports.failed")
            results.put((datetime.now().astimezone(), scan))

        try:
            threading.Thread(target=collect, daemon=True, name="mcutriage-scan").start()
        except RuntimeError:
            results.put((datetime.now().astimezone(), PortScan(error="ports.failed")))

    def _drain(self) -> None:
        try:
            self.environment = self.environment_messages.get_nowait()
        except queue.Empty:
            pass
        else:
            self.environment_busy = False
            if self.snapshot is not None:
                self.snapshot = replace(self.snapshot, environment=self.environment)
            self._render_environment()
        try:
            timestamp, scan = self.messages.get_nowait()
        except queue.Empty:
            pass
        else:
            self.events.extend(self.monitor.update(scan, timestamp))
            self.snapshot = Snapshot(
                timestamp,
                platform.system(),
                scan,
                self.environment,
                (port_finding(scan), *self.log_findings),
                tuple(self.events),
            )
            self.busy = False
            self.refresh_button.configure(state="normal")
            self.report_button.configure(state="normal")
            self._render()
        self._later(100, self._drain)

    def _poll(self) -> None:
        if self.monitoring.get():
            self._refresh_ports()
        self._later(2000, self._poll)

    def _render(self) -> None:
        self._render_log_status()
        self._render_environment()
        if self.snapshot is None:
            _replace(self.detail, self.t("device.details"))
            self._render_findings()
            if self.busy:
                self.status.configure(text=self.t("scanning"))
            return
        snapshot = self.snapshot
        signature = (snapshot.scan.devices, self.language)
        if signature != self._tree_signature:
            selected = self.tree.selection()
            old_port = self.tree.item(selected[0], "values")[0] if selected else None
            focused = self.tree.focus()
            old_focus = self.tree.item(focused, "values")[0] if focused else None
            vertical, horizontal = self.tree.yview()[0], self.tree.xview()[0]
            self.tree.delete(*self.tree.get_children())
            for index, device in enumerate(snapshot.scan.devices):
                iid = str(index)
                self.tree.insert(
                    "",
                    "end",
                    iid=iid,
                    values=(
                        device.port,
                        device.description or self.t("unknown"),
                        device.usb_id or self.t("unknown"),
                    ),
                )
                if device.port == old_port:
                    self.tree.selection_set(iid)
                if device.port == old_focus:
                    self.tree.focus(iid)
            self.tree.yview_moveto(vertical)
            self.tree.xview_moveto(horizontal)
            self._tree_signature = signature
        self._device_details()
        self._render_findings()
        history = "\n".join(
            f"{event.timestamp:%H:%M:%S} {self.t(event.kind)}: {event.device.port}"
            for event in reversed(snapshot.events)
        )
        _replace(self.texts["history"], history or self.t("history.empty"))
        if self.busy:
            status = self.t("scanning")
        elif snapshot.scan.error:
            status = self.t("scan.failed_short")
        else:
            status = f"{self.t('updated')}: {snapshot.timestamp:%H:%M:%S}"
        self.status.configure(text=status)

    def _render_environment(self) -> None:
        env_text = [self.t("env.scope"), ""]
        if self.environment_busy:
            env_text.extend((self.t("env.scanning"), ""))
        for check in self.environment:
            env_text.extend(
                (
                    f"{check.name}: {self.t(check.status)}",
                    check.evidence,
                    self.t(check.detail_key),
                    "",
                )
            )
        _replace(self.texts["environment"], "\n".join(env_text))

    def _render_findings(self) -> None:
        findings = self.log_findings
        if self.snapshot is not None:
            usb, *log = self.snapshot.findings
            findings = (usb, *log) if not log or log[0].code == "log.empty" else (*log, usb)
        _replace(self.texts["diagnosis"], format_findings(findings, self.language))

    def _render_log_status(self) -> None:
        self.log_status.configure(text=self.t("log.changed") if self.log_changed else "")

    def _log_modified(self, _event=None) -> None:
        if self.log.edit_modified():
            self.log.edit_modified(False)
            self.log_changed = True
            self._render_log_status()

    def _device_details(self) -> None:
        if self.snapshot is not None and self.snapshot.scan.error:
            _replace(self.detail, self.t(self.snapshot.scan.error))
            return
        selected = self.tree.selection()
        if not selected or self.snapshot is None:
            if self.snapshot is not None and not self.snapshot.scan.devices:
                text = self.t("report.empty") + "\n\n" + self.t("ports.none.steps")
            else:
                text = self.t("device.details")
            _replace(self.detail, text)
            return
        device = self.snapshot.scan.devices[int(selected[0])]
        lines = [
            f"{self.t(field)}: {getattr(device, field) or self.t('unknown')}"
            for field in (
                "port",
                "description",
                "manufacturer",
                "product",
                "serial_number",
                "location",
            )
        ]
        lines.append(self.t("report.model"))
        _replace(self.detail, "\n".join(lines))

    def analyze(self, *, show_results: bool = True) -> bool:
        # Do not copy an arbitrarily large pasted log into the diagnostic engine.
        counts = self.log.count("1.0", "end-1c", "chars")
        text = (
            self.log.get("1.0", "end-1c") if not counts or counts[0] <= 2 * MAX_LOG_LENGTH else None
        )
        if text is None or len(text) > MAX_LOG_LENGTH:
            messagebox.showerror(self.t("error"), self.t("log.too_large"), parent=self.root)
            return False
        findings = classify_log(text)
        changed = findings != self.log_findings or self.log_changed or self.log.edit_modified()
        self.log_findings = findings
        self.log_changed = False
        self.log.edit_modified(False)
        if self.snapshot is not None:
            self.snapshot = replace(
                self.snapshot, findings=(port_finding(self.snapshot.scan), *self.log_findings)
            )
        self._render_findings()
        self._render_log_status()
        if changed:
            self.texts["diagnosis"].yview_moveto(0)
        if show_results:
            self.notebook.select(self.tabs["diagnosis"])
            self.texts["diagnosis"].focus_set()
        return True

    def clear_log(self) -> None:
        self.log.delete("1.0", "end")
        self.log.edit_reset()  # Do not retain private text in the undo history.
        self.analyze(show_results=False)
        self.log.focus_set()

    def preview_report(self) -> None:
        if self.snapshot is None or not self.analyze(show_results=False):
            return
        window = tk.Toplevel(self.root)
        window.title(self.t("preview"))
        window.geometry("720x500")
        window.minsize(430, 270)
        window.transient(self.root)
        window.columnconfigure(0, weight=1)
        window.rowconfigure(1, weight=1)
        notice = ttk.Label(window, text=self.t("preview.notice"), wraplength=690, padding=12)
        notice.grid(row=0, sticky="ew")
        notice.bind("<Configure>", lambda event: notice.configure(wraplength=event.width - 24))
        editor = scrolledtext.ScrolledText(window, wrap="word", undo=True)
        editor.grid(row=1, sticky="nsew", padx=12)
        editor.insert("1.0", render_report(self.snapshot, self.language))
        self._text_keyboard(editor)

        def save():
            path = filedialog.asksaveasfilename(
                parent=window,
                title=self.t("save"),
                defaultextension=".txt",
                initialfile="mcutriage-report.txt",
                filetypes=[("Text", "*.txt")],
            )
            if path:
                try:
                    save_report(Path(path), editor.get("1.0", "end-1c"))
                except (OSError, UnicodeError):
                    messagebox.showerror(self.t("error"), self.t("save.failed"), parent=window)
                else:
                    messagebox.showinfo("MCUTriage", self.t("saved"), parent=window)

        buttons = ttk.Frame(window, padding=12)
        buttons.grid(row=2, sticky="ew")
        ttk.Button(buttons, text=self.t("save"), command=save).pack(side="left")

        def close_preview():
            window.destroy()
            self.report_button.focus_set()

        ttk.Button(buttons, text=self.t("close"), command=close_preview).pack(side="right")
        modifier = "Command" if platform.system() == "Darwin" else "Control"
        window.protocol("WM_DELETE_WINDOW", close_preview)
        window.bind("<Escape>", lambda _event: close_preview())

        def save_shortcut(_event):
            save()
            return "break"

        window.bind(f"<{modifier}-s>", save_shortcut)
        editor.bind(f"<{modifier}-s>", save_shortcut)
        window.grab_set()
        editor.focus_set()

    def close(self) -> None:
        self.closed = True
        for token in self.after_ids:
            self.root.after_cancel(token)
        self.after_ids.clear()
        self.root.destroy()
