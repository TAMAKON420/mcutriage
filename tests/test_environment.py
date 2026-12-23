from pathlib import Path

from mcutriage.environment import inspect_environment


def test_standard_macos_locations_and_core_evidence(tmp_path):
    apps = tmp_path / "Applications"
    (apps / "Arduino IDE.app").mkdir(parents=True)
    core = tmp_path / "Library/Arduino15/packages/esp32/hardware/esp32/3.3.0"
    core.mkdir(parents=True)
    (core / "platform.txt").write_text("name=ESP32", encoding="utf-8")
    (core.parent / "incomplete").mkdir()
    checks = {c.name: c for c in inspect_environment("Darwin", tmp_path, lambda _: None, apps)}
    assert checks["Arduino IDE"].status == "found"
    assert checks["Arduino cores"].evidence == "esp32:esp32@3.3.0"
    assert checks["arduino-cli"].status == "not_detected"


def test_not_detected_is_limited_to_known_locations(tmp_path):
    checks = inspect_environment("Darwin", tmp_path, lambda _: None, tmp_path / "apps")
    assert next(c for c in checks if c.name == "Arduino cores").status == "not_detected"


def test_unsupported_adapter_is_unknown(tmp_path):
    checks = inspect_environment("Linux", tmp_path, lambda _: None)
    assert checks[-1].status == "unknown"
    assert checks[-1].detail_key == "env.unsupported"


def test_access_error_is_unknown(tmp_path, monkeypatch):
    def denied(_):
        raise PermissionError("private path")

    monkeypatch.setattr(Path, "iterdir", denied)
    (tmp_path / "Library/Arduino15/packages").mkdir(parents=True)
    checks = inspect_environment("Darwin", tmp_path, lambda _: None, tmp_path / "apps")
    assert checks[-1].status == "unknown"
    assert "private" not in repr(checks)


def test_permission_denied_stat_is_unknown_not_not_detected(tmp_path, monkeypatch):
    original = Path.stat

    def stat_with_denial(path, *args, **kwargs):
        if path.name == "packages":
            raise PermissionError()
        return original(path, *args, **kwargs)

    monkeypatch.setattr(Path, "stat", stat_with_denial)
    checks = inspect_environment("Darwin", tmp_path, lambda _: None, tmp_path / "apps")
    assert checks[-1].status == "unknown"
