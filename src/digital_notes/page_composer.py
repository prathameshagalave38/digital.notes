"""Composes NotesDocument blocks into styled HTML components."""

from __future__ import annotations

import html
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from jinja2 import Environment, FileSystemLoader

from . import ContentBlock, NotesDocument, get_project_root, load_configs
from .diagram_generator import render_diagram_from_spec
from .formula_renderer import render_formula_html
from .highlighting_engine import apply_semantic_formatting
from .msbte_answer_engine import render_msbte_question_header_html
from .numerical_solver_engine import render_numerical_html
from .programming_notes_engine import render_code_block_html
from .table_generator import render_kmap_html, render_survey_table_html, render_table_html


def compose_blocks(
    doc: NotesDocument,
    root: Optional[Path] = None,
) -> Tuple[List[str], Dict[str, float]]:
    base = root or get_project_root()
    configs = load_configs(base)
    hl_cfg = configs["highlighting"]
    max_ratio = float(hl_cfg.get("max_highlight_ratio", 0.15))
    max_colors = int(hl_cfg.get("max_colors_per_paragraph", 1))

    env = Environment(loader=FileSystemLoader(str(base / "templates")), autoescape=False)
    rendered: List[str] = []

    total_chars = 0.0
    total_hl = 0.0

    def _fmt(txt: str) -> str:
        nonlocal total_chars, total_hl
        out, st = apply_semantic_formatting(txt, max_highlight_ratio=max_ratio, max_colors_per_paragraph=max_colors)
        total_chars += st["total_chars"]
        total_hl += st["highlighted_chars"]
        return out

    box_map = {
        "exam_point_box": ("callout-exam", "Important for Exam"),
        "remember_box": ("callout-remember", "Remember"),
        "warning_box": ("callout-warning", "Warning / Common Mistake"),
        "example_box": ("callout-example", "Worked Example"),
    }

    for blk in doc.sections:
        bt = blk.block_type
        if bt == "section_heading":
            rendered.append(f'<h2 class="section-heading">{_fmt(blk.text)}</h2>')
        elif bt == "subheading":
            rendered.append(f'<h3 class="subheading">{_fmt(blk.text)}</h3>')
        elif bt == "sub_subheading":
            rendered.append(f'<h4 class="sub-subheading">{_fmt(blk.text)}</h4>')
        elif bt == "minor_label":
            rendered.append(f'<h5 class="minor-label">{_fmt(blk.text)}</h5>')
        elif bt == "paragraph":
            rendered.append(f"<p>{_fmt(blk.text)}</p>")
        elif bt == "bullet_list":
            lis = "".join(f"<li>{_fmt(it)}</li>" for it in blk.items)
            rendered.append(f"<ul>{lis}</ul>")
        elif bt == "numbered_list":
            lis = "".join(f"<li>{_fmt(it)}</li>" for it in blk.items)
            start_attr = f' start="{blk.list_start}"' if getattr(blk, "list_start", 1) > 1 else ""
            rendered.append(f"<ol{start_attr}>{lis}</ol>")
        elif bt == "definition_box":
            tmpl = env.get_template("definition-box.html")
            rendered.append(tmpl.render(title=blk.title, body_html=_fmt(blk.text)))
        elif bt == "formula_box":
            rendered.append(
                render_formula_html(
                    env,
                    blk.title,
                    blk.formula or blk.text,
                    blk.variables,
                    units=blk.units,
                    conditions=blk.conditions,
                    example=blk.example,
                )
            )
        elif bt in box_map:
            cls, lbl = box_map[bt]
            tmpl = env.get_template("exam-tip.html")
            rendered.append(tmpl.render(box_class=cls, box_label=lbl, title=blk.title, body_html=_fmt(blk.text)))
        elif bt == "table":
            rendered.append(render_table_html(env, blk.headers, blk.rows))
        elif bt == "kmap":
            rendered.append(render_kmap_html(blk.diagram_spec or {}))
        elif bt == "survey_table":
            rendered.append(render_survey_table_html(env, blk.diagram_spec or {}))
        elif bt == "numerical_box":
            rendered.append(render_numerical_html(env, blk.diagram_spec or {}))
        elif bt == "diagram":
            theme = getattr(doc.metadata, "theme", "academy-publication")
            svg_html = blk.svg or (render_diagram_from_spec(blk.diagram_spec, theme=theme) if blk.diagram_spec else "")
            tmpl = env.get_template("diagram-section.html")
            expl_html = _fmt(blk.explanation) if blk.explanation else ""
            rendered.append(tmpl.render(svg_html=svg_html, caption=blk.caption, explanation_html=expl_html))
        elif bt == "code_block":
            rendered.append(render_code_block_html(blk.text, language=blk.language, title=blk.title))
        elif bt == "msbte_question":
            rendered.append(
                render_msbte_question_header_html(
                    _fmt(blk.text),
                    marks=blk.marks or 4,
                    command_word=blk.command_word,
                    provenance_tag=blk.provenance_tag or "Practice Question",
                )
            )

    hl_summary = {
        "total_chars": total_chars,
        "highlighted_chars": total_hl,
        "overall_highlight_ratio": round(total_hl / max(1.0, total_chars), 4),
    }
    return rendered, hl_summary
