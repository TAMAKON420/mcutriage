import pytest

from mcutriage.diagnostics import MAX_LOG_LENGTH, RULES, classify_log, diagnose, format_findings
from mcutriage.i18n import MESSAGES, tr
from mcutriage.models import Device, PortScan


@pytest.mark.parametrize(
    ("message", "code"),
    [
        ("avrdude: ser_open(): Resource busy\nexit status 1", "busy"),
        ("could not open port: Permission denied", "permission"),
        ("avrdude: ser_open(): /dev/cu.usbmodem1: No such file or directory", "port_missing"),
        ("could not open port COM8: The system cannot find the file specified.", "port_missing"),
        (
            "A fatal error occurred: Failed to connect to ESP32: No serial data received.",
            "esp_connect",
        ),
        ("Wrong boot mode detected (0x13)!", "esp_boot"),
        ("avrdude: stk500_getsync(): not in sync", "avr_sync"),
        ("fatal error: M5Unified.h: No such file or directory\nexit status 1", "m5_library"),
        ("fatal error: 'Arduino.h' file not found", "missing_library"),
        ("Missing FQBN (Fully Qualified Board Name)", "board_config"),
        ("Platform 'esp32:esp32' is not installed", "board_config"),
        ("sketch.ino:4:2: error: 'foo' was not declared in this scope", "compile"),
        ("exit status 1", "generic"),
    ],
)
def test_known_signatures_with_generic_summary(message, code):
    findings = classify_log(message)
    assert findings[0].code == f"log.{code}"
    assert all(f.code != "log.generic" for f in findings) or code == "generic"
    assert findings[0].certainty != "observed"


def test_unknown_and_no_error_are_distinct():
    assert classify_log("")[0].code == "log.empty"
    assert classify_log("success? arbitrary new error")[0].code == "log.unknown"


def test_no_such_file_header_is_not_a_serial_error():
    findings = classify_log("fatal error: Wire.h: No such file or directory")
    assert [f.code for f in findings] == ["log.missing_library"]


def test_multiple_errors_are_retained_without_raw_log():
    findings = classify_log("Permission denied private-user\nresource busy\nexit status 1")
    assert {f.code for f in findings} == {"log.permission", "log.busy"}
    assert all("private-user" not in f.evidence for f in findings)


def test_log_length_limit():
    with pytest.raises(ValueError, match="log.too_large"):
        classify_log("x" * (MAX_LOG_LENGTH + 1))
    assert classify_log("x" * MAX_LOG_LENGTH)[0].certainty == "unknown"


@pytest.mark.parametrize(
    ("scan", "code", "certainty"),
    [
        (PortScan(), "ports.none", "observed"),
        (PortScan(error="ports.failed"), "ports.error", "unknown"),
        (PortScan((Device("COM1"),)), "ports.unconfirmed", "unknown"),
        (PortScan((Device("COM1", vid=0x303A),)), "ports.present", "observed"),
    ],
)
def test_port_evidence_is_not_hardware_diagnosis(scan, code, certainty):
    finding = diagnose(scan)[0]
    assert (finding.code, finding.certainty) == (code, certainty)


def test_all_diagnostic_text_is_available_in_both_languages():
    codes = [f"log.{code}" for code in RULES]
    codes += [
        "log.empty",
        "log.unknown",
        "ports.none",
        "ports.error",
        "ports.present",
        "ports.unconfirmed",
    ]
    for code in codes:
        for suffix in ["title", "cause", "steps"]:
            assert all(MESSAGES[f"{code}.{suffix}"])
    for lang in ["ja", "en"]:
        text = format_findings(diagnose(PortScan(), "Resource busy"), lang)
        assert tr("possible", lang) in text
        assert tr("steps", lang) in text


def test_unsupported_language_fails_explicitly():
    with pytest.raises(ValueError):
        tr("unknown", "xx")


def test_distinct_compiler_error_is_not_hidden_by_a_missing_header():
    findings = classify_log(
        "fatal error: Wire.h: No such file or directory\n"
        "main.cpp:9: error: example was not declared in this scope"
    )
    assert [(f.code, f.evidence) for f in findings] == [
        ("log.missing_library", "L1"),
        ("log.compile", "L2"),
    ]


def test_missing_header_does_not_imply_a_missing_com_port():
    findings = classify_log("fatal error: COM1.h: No such file or directory")
    assert [f.code for f in findings] == ["log.missing_library"]


def test_board_error_does_not_hide_an_independent_linker_error():
    findings = classify_log(
        "Platform 'esp32:esp32' is not installed\nundefined reference to example"
    )
    assert {f.code for f in findings} == {"log.board_config", "log.compile"}


@pytest.mark.parametrize(
    ("message", "expected"),
    [
        ("Error: Device or resource busy", ["log.busy"]),
        ("Error: Failed to connect to ESP32", ["log.esp_connect"]),
        ("Error: an unfamiliar uploader failure", ["log.unknown"]),
    ],
)
def test_error_prefix_alone_is_not_evidence_of_compilation(message, expected):
    assert [finding.code for finding in classify_log(message)] == expected


def test_observed_pyserial_lock_failure_is_a_possible_busy_port():
    text = "[Errno 35] Could not exclusively lock port <PORT>: [Errno 35] Resource temporarily unavailable"
    (finding,) = classify_log(text)
    assert (finding.code, finding.certainty) == ("log.busy", "possible")


def test_resource_temporarily_unavailable_alone_does_not_identify_a_port():
    assert classify_log("Network resource temporarily unavailable")[0].code == "log.unknown"


@pytest.mark.parametrize(
    ("message", "code"),
    [
        ("Failed uploading: no upload port provided", "port_unselected"),
        ("Could not open COM9, the port is busy or doesn't exist.", "port_open_uncertain"),
        ("avrdude: ser_open(): can’t set com-state for COM5", "com_state"),
        (
            "Failed to connect to ESP32-S3: Wrong boot mode detected (0x8) An error occurred",
            "esp_boot",
        ),
        (
            "A fatal error occurred: This chip is ESP32-S3, not ESP32. Wrong --chip argument?",
            "esp_chip",
        ),
        (
            "A serial exception error occurred: read failed: [Errno 6] Device not configured",
            "serial_io",
        ),
        (
            "A serial exception error occurred: could not open port COM7: Access is denied",
            "permission",
        ),
        ("\x1b[31mfatal error: 'M5GFX.h'\x1b[0m file not found", "m5_library"),
        (r"fatal error: 'C:\Projects\Example\config.hpp' file not found", "missing_library"),
        ("Compilation error: text section exceeds available space in board", "sketch_size"),
        ("Error: board esp32:esp32:demo not found", "board_config"),
        ("Sketch uses 3000 bytes (80%) of program storage space.", "unknown"),
        ("Cloud sync client is not in sync", "unknown"),
        ("The network resource busy warning came from the browser", "unknown"),
        ("Failed to connect to ESPN", "unknown"),
        ("Game board texture not found", "unknown"),
    ],
)
def test_specific_diagnoses_and_near_misses(message, code):
    assert [f.code for f in classify_log(message)] == [f"log.{code}"]
