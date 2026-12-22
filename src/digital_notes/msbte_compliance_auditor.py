"""Detailed MSBTE Compliance Audit Engine.

Performs a comprehensive 5-pillar, 100-point audit on generated notes
to verify strict MSBTE alignment:
1. Syllabus & TLO Alignment (25 pts)
2. Weightage & 2x Content Depth (25 pts)
3. MSBTE 2M / 4M / 6M Q&A & Command-Word Compliance (20 pts)
4. Clean Presentation & Anti-Leakage Check (15 pts)
5. Visual, Formula, Numerical & Print Readiness (15 pts)
"""

from __future__ import annotations

import re
from typing import Any, Dict, List


_INTERNAL_LABEL_RE = re.compile(r"\b(?:2x\s*tier|tier\s*[123]\s*bank|2x\s*comprehensive\s*bank)\b", re.I)
_RAW_LATEX_LEAK_RE = re.compile(r"\\(?:frac|implies|neq|deg|begin\{[a-z]+\})")
_RAW_MD_HEADING_RE = re.compile(r"(?:^|\n)#{1,6}\s+")


def run_msbte_compliance_audit(
    doc: Any,
    engine_audits: Dict[str, Any],
    highlight_ratio: float,
    pdf_errors: List[str],
) -> Dict[str, Any]:
    """Run a detailed 100-point MSBTE compliance audit across all content and structure."""
    checks: Dict[str, Dict[str, Any]] = {}
    action_items: List[str] = []

    # 1. Syllabus & TLO Alignment (25 pts)
    sp = engine_audits.get("syllabus_pyq", {})
    syl = sp.get("syllabus_coverage", {})
    lo_count = len(getattr(doc, "learning_outcomes", []) or [])
    syl_pts = 0
    syl_notes: List[str] = []
    if syl.get("provided"):
        total_t = max(1, syl.get("total_topics", 1))
        cov_t = syl.get("covered_count", 0)
        syl_pts += int(round(18 * (cov_t / total_t)))
        if syl.get("missing_topics"):
            syl_notes.append(f"Missing syllabus topics: {syl['missing_topics']}")
            action_items.append(f"Cover missing syllabus topics: {', '.join(syl['missing_topics'][:3])}")
    else:
        syl_pts += 14
        syl_notes.append("No external syllabus file passed; partial syllabus score awarded.")
    if lo_count > 0:
        syl_pts += 7
    else:
        syl_notes.append("Learning Outcomes (TLOs) missing on Page 1.")
        action_items.append("Add numbered Learning Outcomes (TLOs) aligned to Course Outcome.")
    checks["syllabus_and_tlo"] = {"score": syl_pts, "max": 25, "notes": syl_notes}

    # 2. Weightage & 2x Content Depth (25 pts)
    cd = engine_audits.get("content_depth", {})
    cd_warnings = cd.get("warnings", [])
    cd_pts = 25 if cd.get("passed", False) else max(5, 25 - 5 * len(cd_warnings))
    if cd_warnings:
        action_items.extend(cd_warnings)
    checks["weightage_2x_depth"] = {
        "score": cd_pts,
        "max": 25,
        "tier": cd.get("tier", "Standard"),
        "actual": cd.get("actual", {}),
        "targets": cd.get("targets", {}),
        "notes": cd_warnings,
    }

    # 3. MSBTE 2M / 4M / 6M Q&A & Command-Word Compliance (20 pts)
    qa_list = engine_audits.get("msbte_qa", [])
    if not qa_list:
        qa_pts = 0
        qa_notes = ["No MSBTE mark-wise Q&A items found."]
        action_items.append("Add 2-mark, 4-mark, and 6-mark MSBTE questions with full answers.")
    else:
        passed_q = sum(1 for q in qa_list if q.get("passed"))
        qa_pts = int(round(20 * (passed_q / len(qa_list))))
        qa_notes = [w for q in qa_list for w in q.get("warnings", [])]
        action_items.extend(qa_notes)
    checks["msbte_qa_compliance"] = {
        "score": qa_pts,
        "max": 20,
        "total_questions": len(qa_list),
        "passed_questions": sum(1 for q in qa_list if q.get("passed")),
        "notes": qa_notes,
    }

    # 4. Clean Presentation & Anti-Leakage Check (15 pts)
    leaked_labels: List[str] = []
    leaked_latex: List[str] = []
    leaked_md_hashes: List[str] = []
    for blk in getattr(doc, "sections", []):
        txt = getattr(blk, "text", "") or ""
        bt = getattr(blk, "block_type", "")
        if bt in ("section_heading", "subheading") and _INTERNAL_LABEL_RE.search(txt):
            leaked_labels.append(txt)
        if bt in ("paragraph", "bullet_list", "numbered_list"):
            combined = txt + " " + " ".join(getattr(blk, "items", []) or [])
            # Strip valid inline ($...$) and display ($$...$$) math before checking for leaked raw LaTeX
            stripped = re.sub(r"\$\$.*?\$\$|\$[^$\n]+?\$", " ", combined, flags=re.S)
            if _RAW_LATEX_LEAK_RE.search(stripped):
                leaked_latex.append(combined[:60])
            if _RAW_MD_HEADING_RE.search(combined):
                leaked_md_hashes.append(combined[:60])

    pres_pts = 15
    pres_notes: List[str] = []
    if leaked_labels:
        pres_pts -= 8
        pres_notes.append(f"Internal tier/bank labels leaked in headings: {leaked_labels}")
        action_items.append("Remove internal labels like '2x Tier 1 Bank' from visible headings.")
    if leaked_latex:
        pres_pts -= 7
        pres_notes.append(f"Potential raw LaTeX found outside math blocks: {len(leaked_latex)} instance(s)")
        action_items.append("Wrap all LaTeX expressions in $...$ or ```formula blocks.")
    if leaked_md_hashes:
        pres_pts -= 7
        pres_notes.append(f"Raw Markdown heading hashes (#) leaked in body text: {len(leaked_md_hashes)} instance(s)")
        action_items.append("Ensure ####/##### headings are parsed as minor_heading instead of raw # text.")
    pres_pts = max(0, pres_pts)
    checks["clean_presentation"] = {"score": pres_pts, "max": 15, "notes": pres_notes}

    # 5. Visual, Formula, Numerical & Print Readiness (15 pts)
    vis_pts = 15
    vis_notes: List[str] = []
    if engine_audits.get("formulas", {}).get("errors"):
        vis_pts -= 5
        vis_notes.append("Formula validation errors detected.")
    if engine_audits.get("programming", {}).get("warnings"):
        vis_pts -= 3
        vis_notes.extend(engine_audits["programming"]["warnings"])
    if engine_audits.get("numericals", {}).get("warnings"):
        vis_pts -= 3
        vis_notes.extend(engine_audits["numericals"]["warnings"])
    if highlight_ratio > 0.15:
        vis_pts -= 2
        vis_notes.append(f"Highlight ratio {highlight_ratio:.2%} exceeds 15%.")
    if pdf_errors:
        vis_pts -= 5
        vis_notes.extend(pdf_errors)
    vis_pts = max(0, vis_pts)
    checks["visual_and_print_readiness"] = {"score": vis_pts, "max": 15, "notes": vis_notes}

    total_score = sum(c["score"] for c in checks.values())
    grade = "A+" if total_score >= 92 else ("A" if total_score >= 82 else ("B" if total_score >= 70 else "Needs Revision"))
    return {
        "overall_score": total_score,
        "max_score": 100,
        "grade": grade,
        "compliant": total_score >= 82 and not leaked_labels and not pdf_errors,
        "checks": checks,
        "action_items": action_items,
    }
