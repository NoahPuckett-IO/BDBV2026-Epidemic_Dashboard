"""Dates in the header, Trends slider, Context tab and charts follow the UI language."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "Scripts" / "assets"


def _js(name):
    return (ASSETS / name).read_text(encoding="utf-8")


def test_engine_has_no_hard_coded_english_month_list():
    assert not re.search(r'"Jan"\s*,\s*"Feb"', _js("engine.js"))


def test_chart_axis_dates_use_the_ui_locale():
    assert not re.search(r'toLocaleDateString\(\s*"en-', _js("charts.js"))


def test_sitrep_date_is_only_read_through_the_localised_label():
    assert '"asof_iso"' in (ROOT / "Scripts" / "common" / "payload.py").read_text(encoding="utf-8")
    # The one read left is asofLabel()'s own fallback.
    assert len(re.findall(r"\|\| PAYLOAD\.asof\b", _js("engine.js"))) == 1
    assert not re.search(r"\+ PAYLOAD\.asof\b", _js("engine.js"))
