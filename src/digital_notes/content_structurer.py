"""Structures raw Markdown or JSON input into a validated NotesDocument."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import List

from . import ContentBlock, DocumentMetadata, NotesDocument
from .importance_detector import detect_callout_type
from .math_formula_engine import parse_structured_formula_block
from .msbte_answer_engine import parse_msbte_question_heading
from .numerical_solver_engine import parse_numerical_block


def _split_table_row(row_str: str) -> List[str]:
    """Split a Markdown table row on '|' outside of $...$ math spans."""
    cells: List[str] = []
    buf: List[str] = []
    in_math = False
    for ch in row_str.strip().strip("|"):
        if ch == "$":
            in_math = not in_math
            buf.append(ch)
        elif ch == "|" and not in_math:
            cells.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    cells.append("".join(buf).strip())
    return cells


def structure_markdown_to_document(content: str, metadata: DocumentMetadata) -> NotesDocument:
    """Parse structured Markdown into a NotesDocument with semantic ContentBlocks."""
    lines = content.splitlines()
    blocks: List[ContentBlock] = []
    overview = ""
    learning_outcomes: List[str] = []
    quick_revision: List[str] = []
    summary = ""

    i = 0
    current_section = ""
    while i < len(lines):
        raw = lines[i].rstrip()
        stripped = raw.strip()
        if not stripped:
            i += 1
            continue

        # Fenced block (code, formula, diagram-svg)
        if stripped.startswith("```"):
            lang = stripped[3:].strip().lower()
            i += 1
            inner: List[str] = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                inner.append(lines[i])
                i += 1
            i += 1
            body = "\n".join(inner)
            if lang == "svg":
                blocks.append(ContentBlock(block_type="diagram", svg=body))
            elif lang == "formula":
                fmeta = parse_structured_formula_block(body)
                blocks.append(
                    ContentBlock(
                        block_type="formula_box",
                        title=fmeta["title"],
                        formula=fmeta["formula"],
                        variables=fmeta["variables"],
                        units=fmeta["units"],
                        conditions=fmeta["conditions"],
                        example=fmeta["example"],
                    )
                )
            elif lang == "numerical":
                spec = parse_numerical_block(body)
                blocks.append(ContentBlock(block_type="numerical_box", title=spec.get("title", ""), diagram_spec=spec))
            elif lang == "kmap":
                try:
                    blocks.append(ContentBlock(block_type="kmap", diagram_spec=json.loads(body)))
                except Exception:
                    blocks.append(ContentBlock(block_type="code_block", language="text", text=body))
            elif lang in ("survey-table", "survey_table"):
                try:
                    blocks.append(ContentBlock(block_type="survey_table", diagram_spec=json.loads(body)))
                except Exception:
                    blocks.append(ContentBlock(block_type="code_block", language="text", text=body))
            elif lang == "diagram":
                try:
                    spec = json.loads(body)
                    blocks.append(
                        ContentBlock(
                            block_type="diagram",
                            diagram_spec=spec,
                            caption=spec.get("caption", "") or spec.get("title", ""),
                            explanation=spec.get("explanation", ""),
                        )
                    )
                except Exception:
                    blocks.append(ContentBlock(block_type="code_block", language="text", text=body))
            else:
                blocks.append(ContentBlock(block_type="code_block", language=lang or "text", text=body))
            continue

        # Real / unbranded internet or local image ![caption](path)
        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if m_img:
            cap, img_path = m_img.group(1).strip(), m_img.group(2).strip()
            if not re.match(r"^(?:https?://|file://|data:)", img_path, re.I):
                candidate = Path(img_path)
                if not candidate.is_absolute():
                    candidate = (Path.cwd() / candidate).resolve()
                if candidate.exists():
                    img_path = candidate.as_uri()
            safe_cap = cap.replace('"', "&quot;")
            img_tag = f'<img src="{img_path}" alt="{safe_cap}" />'
            blocks.append(ContentBlock(block_type="diagram", svg=img_tag, caption=cap))
            i += 1
            continue

        # Table
        if stripped.startswith("|") and "|" in stripped[1:]:
            rows: List[List[str]] = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = _split_table_row(lines[i])
                if not all(set(c) <= {"-", ":", " "} for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                blocks.append(ContentBlock(block_type="table", headers=rows[0], rows=rows[1:]))
            continue

        # Horizontal rules
        if stripped in ("---", "***", "___"):
            i += 1
            continue

        # Headings
        if stripped.startswith("# "):
            i += 1
            continue
        if stripped.startswith("## "):
            h_txt = stripped[3:].strip()
            current_section = h_txt.lower()
            if current_section not in ("unit overview", "overview", "learning outcomes", "chapter summary", "summary", "quick revision"):
                blocks.append(ContentBlock(block_type="section_heading", text=h_txt))
            i += 1
            continue
        if stripped.startswith("#### "):
            blocks.append(ContentBlock(block_type="sub_subheading", text=stripped[5:].strip()))
            i += 1
            continue
        if stripped.startswith("##### "):
            blocks.append(ContentBlock(block_type="minor_label", text=stripped[6:].strip()))
            i += 1
            continue
        if stripped.startswith("### "):
            sub_txt = stripped[4:].strip()
            qa_info = parse_msbte_question_heading(sub_txt)
            if qa_info:
                blocks.append(
                    ContentBlock(
                        block_type="msbte_question",
                        text=qa_info["question"],
                        marks=qa_info["marks"],
                        command_word=qa_info["command_word"],
                        provenance_tag=qa_info["provenance_tag"],
                    )
                )
            else:
                blocks.append(ContentBlock(block_type="subheading", text=sub_txt))
            i += 1
            continue

        # Bullet list
        if stripped.startswith("- ") or stripped.startswith("* "):
            items: List[str] = []
            while i < len(lines) and (lines[i].strip().startswith("- ") or lines[i].strip().startswith("* ")):
                items.append(lines[i].strip()[2:].strip())
                i += 1
            if "learning outcome" in current_section:
                learning_outcomes.extend(items)
            elif "quick revision" in current_section:
                quick_revision.extend(items)
            else:
                blocks.append(ContentBlock(block_type="bullet_list", items=items))
            continue

        # Numbered list
        m_num = re.match(r"^(\d+)\.\s+", stripped)
        if m_num:
            start_num = int(m_num.group(1))
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i].strip()))
                i += 1
            if "learning outcome" in current_section:
                learning_outcomes.extend(items)
            elif "quick revision" in current_section:
                quick_revision.extend(items)
            else:
                blocks.append(ContentBlock(block_type="numbered_list", items=items, list_start=start_num))
            continue

        # Paragraph
        para_parts = [stripped]
        while i + 1 < len(lines):
            nxt = lines[i + 1].strip()
            if not nxt or nxt.startswith(("#", "-", "*", "|", "```")) or re.match(r"^\d+\.\s+", nxt):
                break
            para_parts.append(nxt)
            i += 1
        para_txt = " ".join(para_parts)
        i += 1

        if current_section in ("unit overview", "overview"):
            overview = (overview + " " + para_txt).strip()
        elif current_section in ("chapter summary", "summary"):
            summary = (summary + " " + para_txt).strip()
        elif para_txt.startswith("$$") and para_txt.endswith("$$") and len(para_txt) > 4:
            blocks.append(ContentBlock(block_type="formula_box", formula=para_txt[2:-2].strip()))
        else:
            callout = detect_callout_type(para_txt)
            if callout:
                btype, btitle = callout
                # Strip redundant prefix like "Definition:" from body text since box renders header
                clean_body = re.sub(
                    r"^(\*\*)?(definition|formal definition|key definition|warning|caution|common mistake|pitfall|remember|key takeaway|note|worked example|solved example|important for exam|exam tip|exam point)\s*[:\-]\s*",
                    "",
                    para_txt,
                    flags=re.I,
                )
                blocks.append(ContentBlock(block_type=btype, title="", text=clean_body))
            else:
                blocks.append(ContentBlock(block_type="paragraph", text=para_txt))

    return NotesDocument(
        metadata=metadata,
        overview=overview,
        learning_outcomes=learning_outcomes,
        sections=blocks,
        quick_revision=quick_revision,
        summary=summary,
    )
