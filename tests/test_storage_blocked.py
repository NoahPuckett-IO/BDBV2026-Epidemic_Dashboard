"""The pages must load when the browser blocks localStorage (access throws)."""
from pathlib import Path

ENGINE_JS = Path(__file__).resolve().parents[1] / "Scripts" / "assets" / "engine.js"


def test_language_storage_access_is_guarded():
    lines = [line for line in ENGINE_JS.read_text(encoding="utf-8").splitlines()
             if "localStorage." in line and "bdbv-dashboard-lang" in line]
    assert len(lines) == 2                                  # one read, one write
    for line in lines:
        assert line.strip().startswith("try {") and "catch" in line, line
