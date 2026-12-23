"""Pure rule-based reasoning. A matched log is a clue, never a hardware test."""

import re

from .models import Finding, PortScan

MAX_LOG_LENGTH = 100_000

_ANSI_COLOR = re.compile(r"\x1b\[[0-9;:]{0,64}m")
_SERIAL_CONTEXT = re.compile(
    r"\b(?:ser_open|serial (?:port|exception)|(?:could not|couldn't) (?:open|configure) port)\b"
    r"|/dev/(?:cu\.|tty)|\bCOM\d+\b(?!\.)",
    re.IGNORECASE,
)
_MISSING_HEADER = r"fatal error:\s*['\"]?(?:[A-Za-z]:)?[^:\r\n]{1,512}?\.h(?:pp)?['\"]?:?\s*(?:no such file or directory|file not found)"
_PATTERNS = {
    "busy": r"resource busy|\b(?:serial )?port (?:is )?busy\b|could not exclusively lock port",
    "permission": r"\b(?:permission denied|access is denied|access denied|operation not permitted)\b",
    "port_unselected": r"\bno upload port provided\b",
    "port_open_uncertain": r"\bport is busy or (?:does not|doesn't) exist\b",
    "port_missing": r"\b(?:no such file or directory|(?:does not|doesn't) exist|cannot find the file specified|not found|couldn't find a board on the selected port)\b",
    "com_state": r"\bser_open\(\):\s*can't set com-state for COM\d+\b",
    "esp_boot": r"\bwrong boot mode detected\b",
    "esp_connect": r"\bfailed to connect to (?:ESP\d[\w-]*|the chip)\b|\bno serial data received\b|\btimed out waiting for packet header\b",
    "esp_chip": r"\bthis chip is esp\d[\w-]*,? not esp\d[\w-]*\b|\bwrong --chip argument\??",
    "serial_io": r"\ba serial exception error occurred\b|\b(?:read|write) failed:\s*\[Errno 6\]\s*Device not configured\b",
    "avr_sync": r"\b(?:stk500(?:v2)?_(?:recv|getsync|ReceiveMessage)|butterfly_recv)\b|\bavrdude:[^\r\n]{0,512}\bprogrammer (?:is not responding|did not respond)\b",
    "m5_library": r"fatal error:\s*['\"]?(?:M5Unified|M5GFX)\.h['\"]?:?\s*(?:no such file or directory|file not found)",
    "missing_library": _MISSING_HEADER,
    "board_config": r"\b(?:missing|unknown|invalid) fqbn\b|\bfqbn\s*[:=]?\s*\S{1,160}\s+(?:not found|is invalid)\b|\bplatform\s+['\"]?[\w.:-]{1,160}['\"]?\s+(?:is not installed|not found)\b|\bboard\s+['\"]?(?:[\w.-]{1,64}:){2}[\w.-]{1,64}['\"]?\s+not found\b",
    "sketch_size": r"\b(?:text section exceeds available space in board|sketch too big)\b",
    "compile": r"\.(?:ino|c|cc|cpp|cxx|h|hpp):\d+(?::\d+)?:\s*(?:fatal )?error:|\bundefined reference to\b|\b(?:collect2|ld):\s*(?:error:|library not found)|\berror:\s*(?:expected\b|stray\b)|\berror:[^\r\n]{0,512}(?:was not declared|does not name a type|no matching function)",
    "generic": r"\b(?:exit status [1-9]\d*|exit code [1-9]\d*|failed uploading|uploading error|compilation error)\b",
}
RULES = {code: re.compile(pattern, re.IGNORECASE) for code, pattern in _PATTERNS.items()}
_SPECIFIC = {
    "port_open_uncertain": ("busy", "port_missing", "serial_io"),
    "esp_boot": ("esp_connect",),
    "esp_chip": ("esp_connect",),
    "m5_library": ("missing_library", "compile", "port_missing"),
    "missing_library": ("compile", "port_missing"),
    "board_config": ("compile",),
    "sketch_size": ("compile",),
    "port_missing": ("serial_io",),
    "busy": ("serial_io",),
    "permission": ("serial_io",),
    "com_state": ("serial_io",),
}


def classify_log(text: str) -> tuple[Finding, ...]:
    if len(text) > MAX_LOG_LENGTH:
        raise ValueError("log.too_large")
    if not text.strip():
        return (Finding("log.empty", "unknown"),)
    hits = {}
    for number, raw_line in enumerate(text.splitlines(), 1):
        line = _ANSI_COLOR.sub("", raw_line).replace("’", "'")
        matched = {code for code, pattern in RULES.items() if pattern.search(line)}
        if not (_SERIAL_CONTEXT.search(line) or "selected port" in line.lower()):
            matched.discard("port_missing")
        if (
            "busy" in matched
            and not _SERIAL_CONTEXT.search(line)
            and not re.search(
                r"\bport\b|^\s*(?:Error:\s*)?(?:Device or )?Resource busy\s*$", line, re.I
            )
        ):
            matched.discard("busy")
        # Specificity only applies to this line. Keep independent errors.
        for code in tuple(matched):
            matched.difference_update(_SPECIFIC.get(code, ()))
        for code in RULES:
            if code not in hits and code in matched:
                # Preserve a location, not the user's potentially sensitive log text.
                hits[code] = Finding(
                    f"log.{code}", "unknown" if code == "generic" else "possible", f"L{number}"
                )
    if len(hits) > 1:
        hits.pop("generic", None)
    return tuple(hits.values()) or (Finding("log.unknown", "unknown"),)


def diagnose(scan: PortScan, text: str = "") -> tuple[Finding, ...]:
    return (port_finding(scan), *classify_log(text))


def port_finding(scan: PortScan) -> Finding:
    if scan.error:
        return Finding("ports.error", "unknown")
    if not scan.devices:
        return Finding("ports.none", "observed")
    if any(device.usb_evidence for device in scan.devices):
        return Finding("ports.present", "observed")
    return Finding("ports.unconfirmed", "unknown")


def format_findings(findings: tuple[Finding, ...], language: str) -> str:
    from .i18n import tr

    sections = []
    for finding in findings:
        lines = [f"[{tr(finding.certainty, language)}] {tr(finding.code + '.title', language)}"]
        if finding.evidence:
            lines.append(f"{tr('evidence', language)}: {finding.evidence}")
        lines.extend(
            (
                f"{tr('cause', language)}: {tr(finding.code + '.cause', language)}",
                tr("steps", language) + ":",
            )
        )
        lines.extend(
            f"  {index}. {step}"
            for index, step in enumerate(tr(finding.code + ".steps", language).splitlines(), 1)
        )
        sections.append("\n".join(lines))
    return "\n\n".join(sections)
