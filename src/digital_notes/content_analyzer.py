"""Academic source content analyzer."""

from __future__ import annotations

import re
from typing import Any, Dict, List

from .terminology_manager import extract_technical_terms


def analyze_markdown_source(content: str) -> Dict[str, Any]:
    """Analyze raw Markdown/text study material into structured inventory metrics."""
    lines = content.splitlines()
    headings = [l.strip() for l in lines if l.strip().startswith("#")]
    tables = sum(1 for l in lines if l.strip().startswith("|") and "|" in l.strip()[1:])
    formulas = len(re.findall(r"\$\$.+?\$\$|\\\[.+?\\\]", content, re.S))
    terms = extract_technical_terms(content)
    words = len(content.split())

    return {
        "word_count": words,
        "line_count": len(lines),
        "heading_count": len(headings),
        "table_line_count": tables,
        "formula_block_count": formulas,
        "technical_terms": terms[:50],
    }
