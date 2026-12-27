"""Genomic tab dates are parsed as UTC midnight, so they must be formatted in UTC."""
import re
from pathlib import Path

GENOMIC_JS = Path(__file__).resolve().parents[1] / "Scripts" / "assets" / "genomic.js"


def test_every_genomic_date_label_is_formatted_in_utc():
    calls = re.findall(r"\.toLocaleDateString\([^)]*\)", GENOMIC_JS.read_text(encoding="utf-8"))
    assert calls
    for call in calls:
        assert 'timeZone: "UTC"' in call, call
