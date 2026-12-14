import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from digital_notes import DocumentMetadata
from digital_notes.content_analyzer import analyze_markdown_source
from digital_notes.content_structurer import structure_markdown_to_document


def test_content_analysis_and_structuring():
    md = """# Demo
## Unit Overview
Overview text with **Logarithm** and `log_a(x)`.

## Learning Outcomes
1. Solve problems using laws of logarithms.

## Laws
Definition: A **logarithm** is the inverse of exponentiation.
"""
    inv = analyze_markdown_source(md)
    assert inv["word_count"] > 10
    assert "Logarithm" in inv["technical_terms"]

    doc = structure_markdown_to_document(md, DocumentMetadata(subject_name="Basic Mathematics", unit_title="Algebra"))
    assert doc.overview != ""
    assert len(doc.learning_outcomes) == 1
    assert any(b.block_type == "definition_box" for b in doc.sections)
