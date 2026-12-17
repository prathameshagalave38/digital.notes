"""MSBTE Mark-Wise Question and Answer Engine.

Provides mark-category standards (2, 4, 6 marks), command-word intelligence,
PYQ vs Practice provenance tracking, quality auditing, and styled HTML cards.
"""

from __future__ import annotations

import html
import re
from typing import Any, Dict, List, Optional, Tuple


MARK_STANDARDS: Dict[int, Dict[str, Any]] = {
    2: {
        "label": "2 Marks",
        "min_words": 36,
        "min_points": 2,
        "expected_depth": "Direct, accurate definition + 2-4 well-explained technical points and a brief example.",
    },
    4: {
        "label": "4 Marks",
        "min_words": 130,
        "min_points": 5,
        "expected_depth": "Detailed definition/intro + 4-6 thoroughly explained points + example, syntax, formula, or diagram.",
    },
    6: {
        "label": "6 Marks",
        "min_words": 280,
        "min_points": 8,
        "expected_depth": "Comprehensive intro + 6-10 detailed points + step-by-step working + diagram/table/formula/example + advantages/applications + conclusion.",
    },
}

_COMMAND_PATTERNS: List[Tuple[str, str]] = [
    (r"\bdraw\s+and\s+explain\b", "Draw and Explain"),
    (r"\bexplain\s+with\s+example\b", "Explain with Example"),
    (r"\bwrite\s+a\s+program\b|\bwrite\s+python\s+program\b|\bwrite\s+c\s+program\b", "Write a Program"),
    (r"\bdifferentiate\b|\bdistinguish\b|\bcompare\b", "Differentiate"),
    (r"\bcalculate\b|\bfind\s+the\s+value\b|\bsolve\b", "Calculate"),
    (r"\bdefine\b", "Define"),
    (r"\bexplain\b", "Explain"),
    (r"\bdescribe\b", "Describe"),
    (r"\blist\b|\benlist\b", "List"),
    (r"\bstate\b", "State"),
]


def detect_command_word(question: str) -> str:
    """Identify the MSBTE examination command word in a question."""
    low = question.lower()
    for pat, label in _COMMAND_PATTERNS:
        if re.search(pat, low):
            return label
    return "Explain"


def parse_msbte_question_heading(heading_text: str) -> Optional[Dict[str, Any]]:
    """Parse headings like 'Q1. [4 Marks] [PYQ Summer 2024] Explain ...' or 'Q2 [2M]: Define ...'."""
    s = heading_text.strip()
    m = re.search(r"\[\s*(2|4|6)\s*(?:marks?|m)\s*\]", s, re.I)
    if not m:
        return None
    marks = int(m.group(1))
    pyq_match = re.search(r"\[\s*(PYQ[^]]*|Practice[^]]*)\s*\]", s, re.I)
    provenance_tag = pyq_match.group(1).strip() if pyq_match else "Practice Question"

    clean_q = re.sub(r"\[\s*(?:2|4|6)\s*(?:marks?|m)\s*\]", "", s, flags=re.I)
    clean_q = re.sub(r"\[\s*(?:PYQ[^]]*|Practice[^]]*)\s*\]", "", clean_q, flags=re.I)
    clean_q = re.sub(r"\s{2,}", " ", clean_q).strip(" :-")
    cmd = detect_command_word(clean_q)
    return {
        "marks": marks,
        "question": clean_q,
        "command_word": cmd,
        "provenance_tag": provenance_tag,
    }


def render_msbte_question_header_html(
    question_html: str,
    marks: int,
    command_word: str = "",
    provenance_tag: str = "Practice Question",
) -> str:
    """Render clean academic question header with right-aligned marks & PYQ tag."""
    badge_cls = f"msbte-badge-{marks}m"
    tag_parts = [f"{marks} Marks"]
    if provenance_tag and provenance_tag.lower() != "practice question":
        tag_parts.append(provenance_tag)
    elif command_word:
        tag_parts.append(command_word)
    right_tag = " | ".join(tag_parts)
    return (
        '<div class="msbte-qa-header">'
        f'<div class="msbte-qa-question">{question_html}</div>'
        f'<div class="msbte-qa-right {badge_cls}">[{html.escape(right_tag)}]</div>'
        "</div>"
    )


def audit_msbte_answer(
    question: str,
    marks: int,
    answer_text: str,
    has_diagram: bool = False,
    has_table: bool = False,
    has_code: bool = False,
    has_formula: bool = False,
) -> Dict[str, Any]:
    """Audit an MSBTE answer against mark-wise depth and command-word requirements."""
    std = MARK_STANDARDS.get(marks, MARK_STANDARDS[4])
    words = len(answer_text.split())
    cmd = detect_command_word(question)
    warnings: List[str] = []

    if words < std["min_words"]:
        warnings.append(
            f"{marks}-Mark question '{question[:45]}...' has only {words} words "
            f"(minimum recommended: {std['min_words']} words)."
        )

    if cmd == "Differentiate" and not has_table:
        warnings.append(f"'{cmd}' question should include a comparison table.")
    if cmd == "Draw and Explain" and not has_diagram:
        warnings.append(f"'{cmd}' question should include a diagram.")
    if cmd == "Write a Program" and not has_code:
        warnings.append(f"'{cmd}' question must include a complete program code block.")
    if cmd == "Calculate" and not has_formula:
        warnings.append(f"'{cmd}' question should include formula and calculation steps.")

    return {
        "marks": marks,
        "command_word": cmd,
        "word_count": words,
        "passed": len(warnings) == 0,
        "warnings": warnings,
    }
