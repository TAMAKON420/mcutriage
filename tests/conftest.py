"""All tests must be offline and must never open a real serial port."""

import socket

import pytest
import serial


@pytest.fixture(autouse=True)
def forbid_network_and_serial_open(monkeypatch):
    attempts = []

    def forbidden(*args, **kwargs):
        attempts.append(True)
        raise AssertionError("Tests may not use network or open serial ports")

    monkeypatch.setattr(socket.socket, "connect", forbidden)
    monkeypatch.setattr(socket.socket, "connect_ex", forbidden)
    monkeypatch.setattr(socket.socket, "sendto", forbidden)
    for name in (
        "getaddrinfo",
        "gethostbyname",
        "gethostbyname_ex",
        "gethostbyaddr",
        "create_connection",
    ):
        monkeypatch.setattr(socket, name, forbidden)
    monkeypatch.setattr(serial, "Serial", forbidden)
    monkeypatch.setattr(serial, "serial_for_url", forbidden)
    monkeypatch.setattr(serial.serialutil.SerialBase, "__init__", forbidden)
    yield
    assert not attempts, "The code attempted a forbidden operation, even if it caught the exception"
