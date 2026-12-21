from pathlib import Path

from aihuman.core.scanner import scan_path


def test_scanner_finds_python_eval(tmp_path: Path) -> None:
    (tmp_path / "sample.py").write_text("result = eval(user_input)\n", encoding="utf-8")
    findings = scan_path(tmp_path)
    assert len(findings) == 1
    assert findings[0].rule_id == "PY-SEC-001"
    assert findings[0].line == 1


def test_scanner_does_not_execute_source(tmp_path: Path) -> None:
    marker = tmp_path / "should_not_exist"
    source = tmp_path / "sample.py"
    source.write_text(
        f"from pathlib import Path\nPath({str(marker)!r}).write_text('executed')\n",
        encoding="utf-8",
    )
    scan_path(tmp_path)
    assert not marker.exists()


def test_scanner_skips_excluded_directories(tmp_path: Path) -> None:
    excluded = tmp_path / ".venv"
    excluded.mkdir()
    (excluded / "sample.py").write_text("eval(x)", encoding="utf-8")
    assert scan_path(tmp_path) == []
