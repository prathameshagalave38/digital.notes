"""Weightage-Driven & Topic-Importance Content Depth Engine.

Computes unit-level content depth targets from MSBTE unit marks weightage
and audits NotesDocument depth (word count, examples/numericals, diagrams,
tables, and mark-wise Q&A coverage) across all engineering branches.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional


def get_weightage_tier(unit_marks: int) -> Dict[str, Any]:
    """Return ultra-deep (4x baseline / 2x expanded) depth targets proportional to unit MSBTE marks."""
    if unit_marks <= 0:
        return {
            "tier": "Standard (Unspecified Weightage - Ultra-Deep 2x)",
            "unit_marks": 0,
            "min_words": 3400,
            "min_examples": 6,
            "min_diagrams": 6,
            "min_tables": 4,
            "min_qa_total": 10,
        }
    if unit_marks <= 10:
        return {
            "tier": "Tier 1: Focused (<= 10 Marks - Ultra-Deep 2x)",
            "unit_marks": unit_marks,
            "min_words": 4200,
            "min_examples": 8,
            "min_diagrams": 8,
            "min_tables": 4,
            "min_qa_total": 12,
        }
    if unit_marks <= 16:
        return {
            "tier": "Tier 2: Detailed (11-16 Marks - Ultra-Deep 2x)",
            "unit_marks": unit_marks,
            "min_words": 6400,
            "min_examples": 12,
            "min_diagrams": 10,
            "min_tables": 6,
            "min_qa_total": 16,
        }
    return {
        "tier": "Tier 3: Deep Comprehensive (>= 17 Marks - Ultra-Deep 2x)",
        "unit_marks": unit_marks,
        "min_words": 9800,
        "min_examples": 16,
        "min_diagrams": 12,
        "min_tables": 8,
        "min_qa_total": 20,
    }


def extract_unit_marks_from_syllabus(syllabus_text: str) -> int:
    """Extract total unit marks if mentioned in a syllabus file (e.g., 'Total Marks: 14' or '12 Marks')."""
    m = re.search(r"(?:total\s*marks|weightage)\s*[:\-]?\s*(\d{1,2})", syllabus_text, re.I)
    if m:
        return int(m.group(1))
    m2 = re.search(r"\b(\d{1,2})\s*marks\b", syllabus_text, re.I)
    if m2:
        return int(m2.group(1))
    return 0


def _count_doc_words(doc: Any) -> int:
    parts: List[str] = [
        getattr(doc, "overview", "") or "",
        " ".join(getattr(doc, "learning_outcomes", []) or []),
        " ".join(getattr(doc, "quick_revision", []) or []),
        getattr(doc, "summary", "") or "",
    ]
    for blk in getattr(doc, "sections", []):
        parts.append(getattr(blk, "title", "") or "")
        parts.append(getattr(blk, "text", "") or "")
        parts.append(getattr(blk, "explanation", "") or "")
        parts.append(getattr(blk, "example", "") or "")
        parts.extend(getattr(blk, "items", []) or [])
        parts.extend(getattr(blk, "headers", []) or [])
        for r in getattr(blk, "rows", []) or []:
            parts.extend(r)
    return len(" ".join(parts).split())


def audit_content_depth_and_weightage(
    doc: Any,
    unit_marks: int = 0,
    syllabus_text: Optional[str] = None,
) -> Dict[str, Any]:
    """Audit whether the generated notes meet depth, example, diagram, and Q&A targets for the unit marks."""
    marks = unit_marks or (extract_unit_marks_from_syllabus(syllabus_text) if syllabus_text else 0)
    tier = get_weightage_tier(marks)
    blocks = getattr(doc, "sections", [])

    word_count = _count_doc_words(doc)
    example_count = sum(
        1
        for b in blocks
        if getattr(b, "block_type", "") in ("example_box", "numerical_box", "code_block")
        or (getattr(b, "block_type", "") == "formula_box" and bool(getattr(b, "example", "")))
        or "example" in (getattr(b, "text", "") or "").lower()[:30]
    )
    diagram_count = sum(1 for b in blocks if getattr(b, "block_type", "") == "diagram")
    table_count = sum(1 for b in blocks if getattr(b, "block_type", "") in ("table", "survey_table", "kmap"))
    qa_count = sum(1 for b in blocks if getattr(b, "block_type", "") == "msbte_question")

    warnings: List[str] = []
    if marks > 0:
        if word_count < tier["min_words"]:
            warnings.append(
                f"Content depth below {tier['tier']} target: {word_count} words (recommended >= {tier['min_words']} words for {marks} marks)."
            )
        if example_count < tier["min_examples"]:
            warnings.append(
                f"Only {example_count} worked example(s)/numerical(s)/code block(s) found (recommended >= {tier['min_examples']} for {marks} marks)."
            )
        if diagram_count < tier["min_diagrams"]:
            warnings.append(
                f"Only {diagram_count} diagram(s) found (recommended >= {tier['min_diagrams']} for {marks} marks)."
            )
        if qa_count < tier["min_qa_total"]:
            warnings.append(
                f"Only {qa_count} MSBTE Q&A item(s) found (recommended >= {tier['min_qa_total']} for {marks} marks)."
            )

    return {
        "unit_marks": marks,
        "tier": tier["tier"],
        "actual": {
            "word_count": word_count,
            "examples": example_count,
            "diagrams": diagram_count,
            "tables": table_count,
            "msbte_qa": qa_count,
        },
        "targets": {
            "min_words": tier["min_words"],
            "min_examples": tier["min_examples"],
            "min_diagrams": tier["min_diagrams"],
            "min_tables": tier["min_tables"],
            "min_qa_total": tier["min_qa_total"],
        },
        "passed": len(warnings) == 0,
        "warnings": warnings,
    }
