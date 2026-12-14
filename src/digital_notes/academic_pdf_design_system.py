"""Professional Academic PDF Design System.

Provides configurable A4 page borders, dynamic 3-column headers/footers,
Table of Contents extraction, and 5-level academic typography CSS rules
for Chromium print-to-PDF rendering.
"""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict, List, Optional

from . import DocumentMetadata, NotesDocument, get_project_root, load_configs


def _css_str(val: str) -> str:
    """Escape a string safely for CSS content: '...'."""
    cleaned = re.sub(r"\s+", " ", val or "").strip()
    return cleaned.replace("\\", "\\\\").replace("'", "\\'")


def extract_table_of_contents(doc: NotesDocument) -> List[str]:
    """Extract major section headings for the opening Table of Contents."""
    toc: List[str] = []
    for blk in doc.sections:
        if blk.block_type == "section_heading" and blk.text.strip():
            toc.append(blk.text.strip())
    return toc


def build_header_footer_fields(metadata: DocumentMetadata) -> Dict[str, str]:
    """Build resolved, non-empty header and footer strings from document metadata.

    Never leaves unresolved placeholders in the exported PDF.
    """
    # Top-left: Institute/Brand (if set) or Board + Branch
    top_left_parts: List[str] = []
    inst = getattr(metadata, "institute_name", "").strip()
    if inst:
        top_left_parts.append(inst)
    elif metadata.board_or_university.strip():
        top_left_parts.append(metadata.board_or_university.strip())
    if metadata.branch.strip():
        top_left_parts.append(metadata.branch.strip())
    top_left = " | ".join(top_left_parts)

    # Top-right: Subject + Unit
    top_right_parts: List[str] = []
    if metadata.subject_name.strip():
        top_right_parts.append(metadata.subject_name.strip())
    if metadata.unit_number.strip():
        top_right_parts.append(f"Unit {metadata.unit_number.strip()}")
    elif metadata.unit_title.strip():
        top_right_parts.append(metadata.unit_title.strip())
    top_right = " — ".join(top_right_parts)
    if len(top_right) > 64:
        top_right = top_right[:61].rstrip() + "..."

    # Bottom-left: Document Title / Institute / Subject
    doc_title = getattr(metadata, "document_title", "").strip()
    bottom_left = doc_title or inst or metadata.subject_name.strip() or "Academic Study Notes"
    if len(bottom_left) > 42:
        bottom_left = bottom_left[:39].rstrip() + "..."

    # Bottom-center: Course Code + Unit / Semester
    center_parts: List[str] = []
    if metadata.course_code.strip():
        center_parts.append(metadata.course_code.strip())
    if metadata.unit_number.strip():
        center_parts.append(f"(Unit {metadata.unit_number.strip()})")
    elif metadata.semester.strip():
        center_parts.append(metadata.semester.strip())
    bottom_center = " ".join(center_parts)

    return {
        "top_left": top_left,
        "top_right": top_right,
        "bottom_left": bottom_left,
        "bottom_center": bottom_center,
    }


def build_paged_media_css(
    metadata: DocumentMetadata,
    theme: str = "academic-classic",
    root: Optional[Path] = None,
) -> str:
    """Generate @page rules for A4 page border, padding, running header, and 3-column footer."""
    base = root or get_project_root()
    configs = load_configs(base)
    layout = configs["layout"]
    colors = configs["colors"].get(theme) or configs["colors"]["academic-classic"]

    margins = layout.get("margins_mm", {"top": 14, "bottom": 15, "left": 12, "right": 12})
    border_cfg = layout.get("page_border", {})
    border_enabled = bool(border_cfg.get("enabled", True))
    border_width = float(border_cfg.get("width_pt", 0.9))
    pad = border_cfg.get("padding_mm", {"top": 6, "bottom": 6, "left": 7, "right": 7})

    frame_color = colors.get("frame_border", "#1E293B")
    footer_color = colors.get("footer_accent", colors.get("heading_primary", "#0F2942"))
    header_color = colors.get("muted_text", "#52606D")

    hf = build_header_footer_fields(metadata)
    border_css = f"border: {border_width}pt solid {frame_color};" if border_enabled else ""
    first_border_css = f"border: {border_width + 0.3:.1f}pt solid {colors.get('heading_primary', frame_color)};" if border_enabled else ""

    header_enabled = bool(layout.get("header_enabled", True))
    footer_enabled = bool(layout.get("footer_page_numbers", True))

    top_left_css = f"@top-left {{ content: '{_css_str(hf['top_left'])}'; font-family: var(--font-sans, sans-serif); font-size: 8.5pt; font-weight: 600; color: {header_color}; vertical-align: bottom; padding-bottom: 2.5mm; }}" if header_enabled and hf["top_left"] else ""
    top_right_css = f"@top-right {{ content: '{_css_str(hf['top_right'])}'; font-family: var(--font-sans, sans-serif); font-size: 8.5pt; font-weight: 600; color: {header_color}; vertical-align: bottom; padding-bottom: 2.5mm; }}" if header_enabled and hf["top_right"] else ""

    bot_left_css = f"@bottom-left {{ content: '{_css_str(hf['bottom_left'])}'; font-family: var(--font-sans, sans-serif); font-size: 8.5pt; font-weight: 700; color: {footer_color}; vertical-align: top; padding-top: 2.5mm; }}" if footer_enabled and hf["bottom_left"] else ""
    bot_center_css = f"@bottom-center {{ content: '{_css_str(hf['bottom_center'])}'; font-family: var(--font-sans, sans-serif); font-size: 8.5pt; font-weight: 700; color: {footer_color}; vertical-align: top; padding-top: 2.5mm; }}" if footer_enabled and hf["bottom_center"] else ""
    bot_right_css = f"@bottom-right {{ content: 'Page ' counter(page) ' of ' counter(pages); font-family: var(--font-sans, sans-serif); font-size: 8.5pt; font-weight: 700; color: {footer_color}; vertical-align: top; padding-top: 2.5mm; }}" if footer_enabled else ""

    return f"""
@page {{
  size: {layout.get('format', 'A4')} {layout.get('orientation', 'portrait')};
  margin: {margins['top']}mm {margins['right']}mm {margins['bottom']}mm {margins['left']}mm;
  padding: {pad['top']}mm {pad['right']}mm {pad['bottom']}mm {pad['left']}mm;
  {border_css}
  {top_left_css}
  {top_right_css}
  {bot_left_css}
  {bot_center_css}
  {bot_right_css}
}}

@page :first {{
  {first_border_css}
  @top-left {{ content: ""; }}
  @top-right {{ content: ""; }}
}}
""".strip()
