"""Programmatic layout, resolution, highlight-balance, and PDF quality checker."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np
import pymupdf
from PIL import Image

from .academic_diagram_engine import audit_diagram_coverage
from .content_depth_engine import audit_content_depth_and_weightage
from .math_formula_engine import validate_formula_expr
from .msbte_answer_engine import audit_msbte_answer
from .msbte_compliance_auditor import run_msbte_compliance_audit
from .numerical_solver_engine import audit_numerical_blocks
from .programming_notes_engine import audit_programming_blocks
from .syllabus_pyq_verifier import verify_notes_against_syllabus_and_pyqs


def check_document_quality(
    pdf_path: Path,
    png_paths: List[Path],
    highlight_stats: Dict[str, float],
    max_highlight_ratio: float = 0.15,
    doc: Optional[Any] = None,
    syllabus_text: Optional[str] = None,
    pyq_text: Optional[str] = None,
) -> Dict[str, Any]:
    warnings: List[str] = []
    errors: List[str] = []

    if not pdf_path.exists() or pdf_path.stat().st_size < 2000:
        errors.append("PDF missing or unexpectedly small.")
        return {"passed": False, "errors": errors, "warnings": warnings}

    pdf_doc = pymupdf.open(pdf_path)
    page_count = pdf_doc.page_count
    empty_pages = []
    page_dims = []
    for idx, page in enumerate(pdf_doc, start=1):
        rect = page.rect
        page_dims.append((round(rect.width, 1), round(rect.height, 1)))
        # Check A4 portrait (~595 x 842 pt)
        if not (590 <= rect.width <= 600 and 835 <= rect.height <= 850):
            warnings.append(f"Page {idx} non-A4 dimensions: {rect.width}x{rect.height}")
        if not page.get_text("text").strip():
            empty_pages.append(idx)
    pdf_doc.close()

    if empty_pages:
        errors.append(f"Empty pages detected: {empty_pages}")

    # Check 300-DPI PNG dimensions & non-blank pixel variance
    png_checks = []
    for idx, p in enumerate(png_paths, start=1):
        with Image.open(p) as im:
            w, h = im.size
            arr = np.asarray(im)
            non_white = float(np.mean(arr < 245))
            png_checks.append({"page": idx, "width_px": w, "height_px": h, "ink_coverage": round(non_white, 4)})
            if w < 2400 or h < 3400:
                warnings.append(f"PNG page {idx} below 300-DPI A4 target ({w}x{h})")
            if non_white < 0.005:
                warnings.append(f"PNG page {idx} appears nearly blank (ink_coverage={non_white:.4f})")

    hl_ratio = highlight_stats.get("overall_highlight_ratio", 0.0)
    if hl_ratio > max_highlight_ratio:
        warnings.append(f"Highlight ratio {hl_ratio:.2%} exceeds guideline {max_highlight_ratio:.0%}")

    engine_audits: Dict[str, Any] = {}
    if doc is not None:
        blocks = getattr(doc, "sections", [])

        # 1. Formula validation
        formula_blocks = [b for b in blocks if getattr(b, "block_type", "") == "formula_box"]
        formula_errors = []
        for fb in formula_blocks:
            res = validate_formula_expr(getattr(fb, "formula", "") or getattr(fb, "text", ""))
            if not res["valid"]:
                formula_errors.extend(res["errors"])
            warnings.extend(res["warnings"])
        errors.extend(formula_errors)
        engine_audits["formulas"] = {"count": len(formula_blocks), "errors": formula_errors}

        # 2. Programming completeness audit
        prog_audit = audit_programming_blocks(blocks)
        warnings.extend(prog_audit["warnings"])
        engine_audits["programming"] = prog_audit

        # 3. Diagram coverage audit
        diag_audit = audit_diagram_coverage(blocks)
        warnings.extend(diag_audit["warnings"])
        engine_audits["diagrams"] = diag_audit

        # 4. Numerical solver audit
        num_audit = audit_numerical_blocks(blocks)
        warnings.extend(num_audit["warnings"])
        engine_audits["numericals"] = num_audit

        # 5. Syllabus & PYQ coverage verification
        if syllabus_text or pyq_text:
            sp_audit = verify_notes_against_syllabus_and_pyqs(doc, syllabus_text=syllabus_text, pyq_text=pyq_text)
            warnings.extend(sp_audit["warnings"])
            engine_audits["syllabus_pyq"] = sp_audit

        # 6. Weightage-driven content depth audit
        unit_marks = int(getattr(getattr(doc, "metadata", None), "unit_marks", 0) or 0)
        depth_audit = audit_content_depth_and_weightage(doc, unit_marks=unit_marks, syllabus_text=syllabus_text)
        warnings.extend(depth_audit["warnings"])
        engine_audits["content_depth"] = depth_audit

        # 4. MSBTE mark-wise answer audit
        qa_audits = []
        i = 0
        while i < len(blocks):
            b = blocks[i]
            if getattr(b, "block_type", "") == "msbte_question":
                ans_parts = []
                has_diag = has_tbl = has_code = has_form = False
                j = i + 1
                while j < len(blocks) and getattr(blocks[j], "block_type", "") not in ("msbte_question", "section_heading"):
                    ab = blocks[j]
                    abt = getattr(ab, "block_type", "")
                    if abt == "diagram":
                        has_diag = True
                    elif abt == "table":
                        has_tbl = True
                        ans_parts.append(" ".join(getattr(ab, "headers", [])))
                        for r in getattr(ab, "rows", []):
                            ans_parts.append(" ".join(r))
                    elif abt == "code_block":
                        has_code = True
                        ans_parts.append(getattr(ab, "text", ""))
                    elif abt == "formula_box":
                        has_form = True
                        ans_parts.append(getattr(ab, "formula", ""))
                    else:
                        ans_parts.append(getattr(ab, "text", ""))
                        ans_parts.extend(getattr(ab, "items", []))
                    j += 1
                qa_res = audit_msbte_answer(
                    question=getattr(b, "text", ""),
                    marks=getattr(b, "marks", 4) or 4,
                    answer_text=" ".join(ans_parts),
                    has_diagram=has_diag,
                    has_table=has_tbl,
                    has_code=has_code,
                    has_formula=has_form,
                )
                qa_audits.append(qa_res)
                warnings.extend(qa_res["warnings"])
                i = j
            else:
                i += 1
        engine_audits["msbte_qa"] = qa_audits

        # 7. Detailed 100-point MSBTE Compliance Audit
        engine_audits["msbte_compliance_audit"] = run_msbte_compliance_audit(
            doc=doc,
            engine_audits=engine_audits,
            highlight_ratio=hl_ratio,
            pdf_errors=errors,
        )

    return {
        "passed": len(errors) == 0 and page_count > 0,
        "page_count": page_count,
        "pdf_size_bytes": pdf_path.stat().st_size,
        "highlight_ratio": hl_ratio,
        "png_checks": png_checks,
        "engine_audits": engine_audits,
        "errors": errors,
        "warnings": warnings,
    }
