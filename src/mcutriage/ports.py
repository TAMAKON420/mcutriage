"""Enumeration only: deliberately never construct serial.Serial or toggle DTR/RTS."""

from collections.abc import Callable, Iterable
from datetime import datetime
from typing import Any

from .models import ConnectionEvent, Device, PortScan


def scan_ports(provider: Callable[[], Iterable[Any]] | None = None) -> PortScan:
    try:
        if provider is None:
            from serial.tools.list_ports import comports

            provider = comports
        devices = []
        for info in provider():
            if not isinstance(info.device, str) or not info.device:
                raise ValueError("invalid port metadata")
            values = {}
            for field in ("description", "serial_number", "manufacturer", "product", "location"):
                value = getattr(info, field, None)
                values[field] = None if value in (None, "", "n/a") else str(value)
            for field in ("vid", "pid"):
                value = getattr(info, field, None)
                values[field] = value if type(value) is int and 0 <= value <= 0xFFFF else None
            devices.append(
                Device(
                    info.device,
                    **values,
                )
            )
        # Keep interfaces separate, even when their USB serial numbers are equal.
        unique = {device.port: device for device in devices}
        return PortScan(tuple(unique[key] for key in sorted(unique)))
    except ImportError:
        return PortScan(error="ports.dependency")
    except Exception:
        # Platform APIs can raise undocumented exceptions. Do not expose private paths.
        return PortScan(error="ports.failed")


class PortMonitor:
    """Diff successful snapshots; a failed scan must never imply disconnection."""

    def __init__(self) -> None:
        self.previous: dict[str, Device] | None = None

    def update(self, scan: PortScan, timestamp: datetime) -> tuple[ConnectionEvent, ...]:
        if scan.error:
            return ()
        current = {device.port: device for device in scan.devices}
        previous = self.previous
        self.previous = current
        if previous is None:
            return ()  # Initial inventory is not a plug-in event.
        events = [
            ConnectionEvent("disconnected", previous[key], timestamp)
            for key in sorted(previous.keys() - current.keys())
        ]
        events.extend(
            ConnectionEvent("connected", current[key], timestamp)
            for key in sorted(current.keys() - previous.keys())
        )
        # Different serial or USB IDs at the same path mean a replacement.
        for key in sorted(current.keys() & previous.keys()):
            before, after = previous[key], current[key]
            if any(
                a is not None and b is not None and a != b
                for a, b in (
                    (before.serial_number, after.serial_number),
                    (before.usb_id, after.usb_id),
                )
            ):
                events.extend(
                    (
                        ConnectionEvent("disconnected", before, timestamp),
                        ConnectionEvent("connected", after, timestamp),
                    )
                )
        return tuple(events)
