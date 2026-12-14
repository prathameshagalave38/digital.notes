import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from digital_notes.typography_manager import build_typography_css


def test_typography_css_variables():
    css = build_typography_css(theme="academic-classic", root=ROOT)
    assert "--size-main-title: 25pt;" in css
    assert "--size-body: 11pt;" in css
    assert "--lh-body: 1.52;" in css
    assert "--heading-primary: #0F2942;" in css
