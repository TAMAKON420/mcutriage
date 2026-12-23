from datetime import datetime, timezone
from types import SimpleNamespace

import pytest

from mcutriage.models import Device, PortScan
from mcutriage.ports import PortMonitor, scan_ports

NOW = datetime(2026, 12, 22, tzinfo=timezone.utc)


def test_enumeration_metadata_and_missing_values():
    result = scan_ports(
        lambda: [
            SimpleNamespace(device="COM2", vid=0x303A, pid=0x1001),
            SimpleNamespace(device="COM1", description="n/a"),
        ]
    )
    assert result.error is None
    assert [d.port for d in result.devices] == ["COM1", "COM2"]
    assert result.devices[0].description is None
    assert result.devices[1].usb_id == "303A:1001"


@pytest.mark.parametrize("exception", [OSError, RuntimeError, ValueError])
def test_enumeration_failure_is_unknown(exception):
    def fail():
        raise exception("private details")

    result = scan_ports(fail)
    assert result.error == "ports.failed"
    assert "private" not in repr(result)


def test_partial_enumeration_failure_is_not_reported_as_complete():
    def partial():
        yield SimpleNamespace(device="COM1")
        raise OSError()

    assert scan_ports(partial).error == "ports.failed"


def test_monitor_initial_events_failure_recovery_and_disconnect():
    monitor = PortMonitor()
    device = Device("/dev/cu.usbmodem1")
    assert monitor.update(PortScan((device,)), NOW) == ()
    assert monitor.update(PortScan(error="ports.failed"), NOW) == ()
    assert monitor.update(PortScan((device,)), NOW) == ()
    removed = monitor.update(PortScan(), NOW)
    assert [(e.kind, e.device) for e in removed] == [("disconnected", device)]
    assert monitor.update(PortScan((device,)), NOW)[0].kind == "connected"


def test_same_serial_on_multiple_interfaces_and_replacement():
    monitor = PortMonitor()
    a, b = Device("COM1", serial_number="same"), Device("COM2", serial_number="same")
    monitor.update(PortScan((a, b)), NOW)
    assert monitor.update(PortScan((a,)), NOW)[0].device == b
    replacement = Device("COM1", serial_number="different")
    assert [e.kind for e in monitor.update(PortScan((replacement,)), NOW)] == [
        "disconnected",
        "connected",
    ]


def test_missing_usb_metadata_is_not_proof_of_usb():
    assert not Device("COM1").usb_evidence
    assert Device("COM1", vid=0).usb_evidence


def test_invalid_usb_identifiers_stay_unknown_instead_of_crashing_display():
    scan = scan_ports(lambda: [SimpleNamespace(device="COM1", vid="invalid", pid=-1)])
    assert scan.error is None
    assert scan.devices[0].usb_id is None
    assert not scan.devices[0].usb_evidence


def test_missing_pyserial_is_an_actionable_unknown(monkeypatch):
    import sys

    monkeypatch.setitem(sys.modules, "serial.tools.list_ports", None)
    assert scan_ports().error == "ports.dependency"
