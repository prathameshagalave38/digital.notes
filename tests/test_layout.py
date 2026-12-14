import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from digital_notes.layout_engine import build_page_css, get_a4_layout_spec


def test_a4_layout_spec():
    spec = get_a4_layout_spec(ROOT)
    assert spec["format"] == "A4"
    assert spec["dpi"] == 300
    css = build_page_css(ROOT)
    assert "size: A4 portrait;" in css
