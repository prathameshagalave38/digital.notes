import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from digital_notes.highlighting_engine import apply_semantic_formatting


def test_highlighting_limits_and_markup():
    txt = "**Term** and __key phrase__ and ==exam point== and [[concept]] and !!warning!!."
    html_out, stats = apply_semantic_formatting(txt, max_highlight_ratio=0.50, max_colors_per_paragraph=1)
    assert "<strong>Term</strong>" in html_out
    assert 'class="hl-underline"' in html_out
    assert 'class="hl-yellow"' in html_out
    # Second color in same paragraph must be downgraded to bold
    assert 'class="hl-blue"' not in html_out
    assert stats["highlight_ratio"] <= 0.50
