from datetime import datetime, timezone

import pytest

from mcutriage.diagnostics import diagnose
from mcutriage.models import ConnectionEvent, Device, EnvironmentCheck, PortScan, Snapshot
from mcutriage.report import render_report, save_report


@pytest.fixture
def snapshot():
    device = Device(
        "/dev/cu.usbmodemPRIVATE123",
        description="Custom keyboard of Example Student",
        product="Synthetic school inventory label",
        manufacturer="Unique-personal-brand",
        vid=0x303A,
        pid=0x1001,
        serial_number="PRIVATE123",
        location="1-4-5",
    )
    scan = PortScan((device,))
    now = datetime(2026, 12, 22, 13, 0, tzinfo=timezone.utc)
    return Snapshot(
        now,
        "Darwin",
        scan,
        (
            EnvironmentCheck("CLI", "found", "/Users/secretuser/bin/arduino-cli"),
            EnvironmentCheck("Other tools", "found", r"Z:\SchoolShare\class-project"),
        ),
        diagnose(scan, "Resource busy token=private-secret"),
        (ConnectionEvent("connected", device, now),),
    )


@pytest.mark.parametrize("language", ["ja", "en"])
def test_report_omits_raw_log_and_unique_identifiers(snapshot, language):
    report = render_report(snapshot, language)
    for private in [
        "PRIVATE123",
        "secretuser",
        "1-4-5",
        "private-secret",
        "/dev/cu.",
        "Example Student",
        "inventory label",
        "Unique-personal-brand",
        "SchoolShare",
        "2026-12-22",
    ]:
        assert private not in report
    assert "303A:1001" in report
    assert "<PORT-1>" in report


def test_save_respects_user_edits_and_handles_failure(tmp_path):
    destination = tmp_path / "report.txt"
    edited = "利用者が確認・編集した文章\nReviewed text\n"
    save_report(destination, edited)
    assert destination.read_text(encoding="utf-8") == edited
    with pytest.raises(OSError):
        save_report(tmp_path / "absent" / "report.txt", edited)


def test_failed_scan_does_not_claim_no_devices(snapshot):
    from dataclasses import replace

    failed = replace(snapshot, scan=PortScan(error="ports.failed"))
    result = render_report(failed, "en")
    assert "Connection state is unknown" in result
    assert "No ports were detected." not in result


def test_short_device_names_cannot_corrupt_report_labels(snapshot):
    from dataclasses import replace

    device = Device("Port", vid=0x303A, pid=0x1001, serial_number="1")
    result = render_report(replace(snapshot, scan=PortScan((device,))), "en")
    assert "303A:1001" in result
    assert "Port: <PORT-1>" in result
    assert "Port: <PORT-2>" not in result
    assert "Connection detected: <PORT-2>" in result


def test_failed_encoding_does_not_truncate_an_existing_report(tmp_path):
    destination = tmp_path / "report.txt"
    destination.write_text("previous report", encoding="utf-8")
    with pytest.raises(UnicodeError):
        save_report(destination, "\ud800")
    assert destination.read_text(encoding="utf-8") == "previous report"
    assert sorted(p.name for p in tmp_path.iterdir()) == ["report.txt"]


def test_replacement_failure_preserves_existing_report_and_cleans_staging(tmp_path, monkeypatch):
    from mcutriage import report

    destination = tmp_path / "report.txt"
    destination.write_text("previous report", encoding="utf-8")

    def fail(*args):
        raise OSError("synthetic replacement failure")

    monkeypatch.setattr(report.os, "replace", fail)
    with pytest.raises(OSError):
        save_report(destination, "edited report")
    assert destination.read_text(encoding="utf-8") == "previous report"
    assert sorted(p.name for p in tmp_path.iterdir()) == ["report.txt"]
