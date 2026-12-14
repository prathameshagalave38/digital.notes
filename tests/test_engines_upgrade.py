import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from digital_notes import ContentBlock, DocumentMetadata
from digital_notes.academic_diagram_engine import audit_diagram_coverage, render_diagram_from_spec
from digital_notes.content_structurer import structure_markdown_to_document
from digital_notes.math_formula_engine import (
    parse_structured_formula_block,
    render_math_block,
    validate_formula_expr,
)
from digital_notes.msbte_answer_engine import (
    audit_msbte_answer,
    detect_command_word,
    parse_msbte_question_heading,
)
from digital_notes.programming_notes_engine import (
    audit_programming_blocks,
    render_code_block_html,
    verify_python_code,
)


def test_math_formula_engine():
    html_svg, ok = render_math_block(r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}")
    assert ok and "<svg" in html_svg

    mat_html, mat_ok = render_math_block(r"A = \begin{bmatrix} 1 & 2 \\ 3 & 4 \end{bmatrix}")
    assert mat_ok and "math-matrix-bmatrix" in mat_html

    parsed = parse_structured_formula_block(
        "name: Compound Interest\nexpr: A = P(1 + r/n)^{nt}\nvariables: P = principal; r = rate\nunits: Currency"
    )
    assert parsed["title"] == "Compound Interest"
    assert len(parsed["variables"]) == 2
    assert validate_formula_expr(r"\sum_{i=1}^{n} x_i + \int_{0}^{1} x^2 dx")["valid"] is True


def test_programming_notes_engine():
    code = "num = 5\nfact = 1\nfor i in range(1, num + 1):\n    fact *= i\nprint('Factorial:', fact)"
    res = verify_python_code(code)
    assert res["success"] is True
    assert res["stdout"] == "Factorial: 120"

    code_html = render_code_block_html(code, language="python")
    assert "code-card" in code_html and "code-ln" in code_html

    out_html = render_code_block_html("Factorial: 120", language="output")
    assert "output-card" in out_html and "Factorial: 120" in out_html

    audit = audit_programming_blocks([ContentBlock(block_type="code_block", language="python", text=code)])
    assert len(audit["warnings"]) == 1


def test_msbte_answer_engine():
    parsed = parse_msbte_question_heading("Q1. [6 Marks] [PYQ Summer 2024] Draw and explain OS architecture.")
    assert parsed is not None
    assert parsed["marks"] == 6
    assert parsed["command_word"] == "Draw and Explain"
    assert "PYQ" in parsed["provenance_tag"]

    assert detect_command_word("Differentiate between Stack and Queue") == "Differentiate"

    short_audit = audit_msbte_answer("Draw and explain OS", marks=6, answer_text="Short answer.", has_diagram=False)
    assert short_audit["passed"] is False
    assert len(short_audit["warnings"]) >= 2


def test_academic_diagram_engine():
    arch_svg = render_diagram_from_spec({
        "type": "architecture",
        "title": "Layered Architecture",
        "layers": [
            {"name": "Application Layer", "blocks": ["UI", "CLI"]},
            {"name": "Kernel Layer", "blocks": ["Scheduler", "Memory"]},
        ],
    })
    assert "<svg" in arch_svg and "Application Layer" in arch_svg

    graph_svg = render_diagram_from_spec({
        "type": "math_graph",
        "title": "Parabola",
        "function": "x**2 - 4",
        "xmin": -4,
        "xmax": 4,
    })
    assert "<svg" in graph_svg

    mem_svg = render_diagram_from_spec({
        "type": "memory_layout",
        "title": "Array",
        "cells": [{"address": "[0]", "value": "10"}, {"address": "[1]", "value": "20"}],
    })
    assert "<svg" in mem_svg

    cov = audit_diagram_coverage([
        ContentBlock(block_type="section_heading", text="System Architecture"),
        ContentBlock(block_type="paragraph", text="This describes the architecture."),
    ])
    assert "System Architecture" in cov["missing_diagram_sections"]


def test_academic_pdf_design_system():
    from digital_notes.academic_pdf_design_system import (
        build_header_footer_fields,
        build_paged_media_css,
        extract_table_of_contents,
    )

    meta = DocumentMetadata(
        institute_name="Academic Engineering Notes",
        document_title="OSY Study Guide",
        subject_name="Operating Systems",
        course_code="315319",
        branch="Computer Engineering",
        unit_number="1",
        unit_title="Overview of Operating Systems",
    )
    hf = build_header_footer_fields(meta)
    assert "Academic Engineering Notes" in hf["top_left"]
    assert "Operating Systems" in hf["top_right"]
    assert hf["bottom_left"] == "OSY Study Guide"
    assert "315319 (Unit 1)" == hf["bottom_center"]

    css = build_paged_media_css(meta, theme="academic-classic", root=ROOT)
    assert "border:" in css
    assert "@bottom-left" in css and "@bottom-center" in css and "@bottom-right" in css

    doc = structure_markdown_to_document("## Sec A\nText.\n## Sec B\nMore.", meta)
    assert extract_table_of_contents(doc) == ["Sec A", "Sec B"]
