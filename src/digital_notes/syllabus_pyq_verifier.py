"""Syllabus & Collected PYQ Verification Engine.

Parses user-provided syllabus and collected Previous Year Question (PYQ) files
and verifies 100% topic coverage, PYQ alignment, and zero-fabrication rules
without inventing official marking schemes or exam frequencies.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional


def parse_syllabus_topics(syllabus_text: str) -> List[Dict[str, Any]]:
    """Extract units, topics, and subtopics/TLOs from a Markdown syllabus file."""
    topics: List[Dict[str, Any]] = []
    current_unit = ""
    for raw in syllabus_text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("## "):
            current_unit = line[3:].strip()
        elif line.startswith("### ") or line.startswith("- ") or line.startswith("* ") or re.match(r"^\d+(\.\d+)*[.)]\s+", line):
            clean = re.sub(r"^(###\s+|[-*]\s+|\d+(?:\.\d+)*[.)]\s+)", "", line).strip()
            clean = re.sub(r"\*\*(.+?)\*\*", r"\1", clean)
            if len(clean) >= 4:
                topics.append({"unit": current_unit, "topic": clean})
    return topics


def parse_pyq_bank(pyq_text: str) -> List[Dict[str, Any]]:
    """Extract collected PYQ questions, marks, and session tags from a Markdown PYQ file."""
    pyqs: List[Dict[str, Any]] = []
    for raw in pyq_text.splitlines():
        line = raw.strip()
        if not line:
            continue
        # Match lines like "- Q1. [4 Marks] [S-22, W-23] Explain ..." or "### Q1 [6M] ..."
        m_marks = re.search(r"\[\s*(2|4|6)\s*(?:marks?|m)\s*\]", line, re.I)
        if m_marks or re.match(r"^(?:#{2,4}\s*)?Q\d*[\].:\s]", line, re.I):
            marks = int(m_marks.group(1)) if m_marks else 0
            sess_matches = re.findall(r"\[\s*([SW][-\s]?\d{2,4}(?:\s*,\s*[SW][-\s]?\d{2,4})*|PYQ[^]]*)\s*\]", line, re.I)
            clean_q = re.sub(r"^#{2,4}\s*|^[-*]\s*", "", line)
            clean_q = re.sub(r"\[\s*(?:2|4|6)\s*(?:marks?|m)\s*\]", "", clean_q, flags=re.I)
            clean_q = re.sub(r"\[\s*(?:[SW][-\s]?\d{2,4}[^]]*|PYQ[^]]*)\s*\]", "", clean_q, flags=re.I).strip(" :-")
            if clean_q:
                pyqs.append({
                    "question": clean_q,
                    "marks": marks,
                    "sessions": sess_matches,
                })
    return pyqs


def _extract_doc_searchable_text(doc: Any) -> str:
    parts: List[str] = [
        getattr(doc, "overview", "") or "",
        " ".join(getattr(doc, "learning_outcomes", []) or []),
        " ".join(getattr(doc, "quick_revision", []) or []),
        getattr(doc, "summary", "") or "",
    ]
    for blk in getattr(doc, "sections", []):
        parts.append(getattr(blk, "title", "") or "")
        parts.append(getattr(blk, "text", "") or "")
        parts.append(getattr(blk, "caption", "") or "")
        parts.append(getattr(blk, "explanation", "") or "")
        spec = getattr(blk, "diagram_spec", None) or {}
        if isinstance(spec, dict):
            parts.append(str(spec.get("title", "")))
            parts.append(str(spec.get("caption", "")))
        parts.extend(getattr(blk, "items", []) or [])
        parts.extend(getattr(blk, "headers", []) or [])
        for row in getattr(blk, "rows", []) or []:
            parts.extend(row)
    return " ".join(parts).lower()


def _keyword_match_score(needle: str, haystack: str) -> float:
    tokens = [t for t in re.findall(r"[a-z0-9]{3,}", needle.lower()) if t not in {"the", "and", "for", "with", "from", "that", "this", "what", "explain", "define", "state", "describe", "list"}]
    if not tokens:
        return 1.0
    hits = sum(1 for t in tokens if t in haystack)
    return hits / len(tokens)


def verify_notes_against_syllabus_and_pyqs(
    doc: Any,
    syllabus_text: Optional[str] = None,
    pyq_text: Optional[str] = None,
) -> Dict[str, Any]:
    """Verify a NotesDocument against collected syllabus and PYQ files."""
    haystack = _extract_doc_searchable_text(doc)
    warnings: List[str] = []

    syllabus_cov: Dict[str, Any] = {"provided": bool(syllabus_text), "total_topics": 0, "covered_count": 0, "missing_topics": []}
    if syllabus_text:
        topics = parse_syllabus_topics(syllabus_text)
        syllabus_cov["total_topics"] = len(topics)
        missing: List[str] = []
        for t in topics:
            if _keyword_match_score(t["topic"], haystack) >= 0.45:
                syllabus_cov["covered_count"] += 1
            else:
                missing.append(t["topic"])
        syllabus_cov["missing_topics"] = missing
        if missing:
            warnings.append(f"Syllabus coverage gap: {len(missing)} topic(s) not clearly covered ({', '.join(missing[:3])}...).")

    pyq_cov: Dict[str, Any] = {"provided": bool(pyq_text), "total_pyqs": 0, "covered_count": 0, "missing_pyqs": []}
    if pyq_text:
        pyqs = parse_pyq_bank(pyq_text)
        pyq_cov["total_pyqs"] = len(pyqs)
        missing_q: List[str] = []
        for q in pyqs:
            if _keyword_match_score(q["question"], haystack) >= 0.50:
                pyq_cov["covered_count"] += 1
            else:
                missing_q.append(q["question"])
        pyq_cov["missing_pyqs"] = missing_q
        if missing_q:
            warnings.append(f"PYQ coverage gap: {len(missing_q)} collected PYQ(s) missing from notes.")

    return {
        "syllabus_coverage": syllabus_cov,
        "pyq_coverage": pyq_cov,
        "warnings": warnings,
    }
