"""Small immutable values shared by collectors, diagnostics and UI."""

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Device:
    port: str
    description: str | None = None
    vid: int | None = None
    pid: int | None = None
    serial_number: str | None = None
    manufacturer: str | None = None
    product: str | None = None
    location: str | None = None

    @property
    def usb_id(self) -> str | None:
        if self.vid is None or self.pid is None:
            return None
        return f"{self.vid:04X}:{self.pid:04X}"

    @property
    def usb_evidence(self) -> bool:
        return any(value is not None for value in (self.vid, self.pid, self.location))


@dataclass(frozen=True)
class PortScan:
    devices: tuple[Device, ...] = ()
    error: str | None = None


@dataclass(frozen=True)
class ConnectionEvent:
    kind: str
    device: Device
    timestamp: datetime


@dataclass(frozen=True)
class EnvironmentCheck:
    name: str
    status: str  # found, not_detected, unknown; never "broken"
    evidence: str = ""
    detail_key: str = "env.scope"


@dataclass(frozen=True)
class Finding:
    code: str
    certainty: str  # observed, possible, unknown
    evidence: str = ""


@dataclass(frozen=True)
class Snapshot:
    timestamp: datetime
    system: str
    scan: PortScan
    environment: tuple[EnvironmentCheck, ...]
    findings: tuple[Finding, ...]
    events: tuple[ConnectionEvent, ...] = ()
