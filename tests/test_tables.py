import sys
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from digital_notes.table_generator import render_table_html
from digital_notes.diagram_generator import generate_flowchart_svg
from digital_notes.formula_renderer import format_math_expression


def test_table_diagram_and_formula():
    env = Environment(loader=FileSystemLoader(str(ROOT / "templates")), autoescape=False)
    tbl = render_table_html(env, ["Law", "Formula"], [["Product Law", "log_a(mn) = log_a(m) + log_a(n)"]])
    assert '<table class="academic-table">' in tbl
    assert "Product Law" in tbl

    svg = generate_flowchart_svg(["Input", "Process", "Output"])
    assert "<svg" in svg and "Process" in svg

    math_html = format_math_expression("log_a(x^n) = n * log_a(x)")
    assert "<sub>a</sub>" in math_html and "<sup>n</sup>" in math_html
