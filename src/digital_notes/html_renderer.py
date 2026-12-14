"""Bundles CSS, Jinja2 templates, and composed content into a complete HTML5 document."""

from __future__ import annotations

from pathlib import Path
from typing import Dict, Optional, Tuple

from jinja2 import Environment, FileSystemLoader

from . import NotesDocument, get_project_root, load_configs
from .academic_pdf_design_system import build_paged_media_css, extract_table_of_contents
from .highlighting_engine import apply_semantic_formatting
from .page_composer import compose_blocks
from .typography_manager import build_typography_css


def render_document_html(
    doc: NotesDocument,
    root: Optional[Path] = None,
) -> Tuple[str, Dict[str, float]]:
    base = root or get_project_root()
    configs = load_configs(base)
    theme = doc.metadata.theme or configs["settings"].get("default_theme", "academic-classic")
    theme_label = configs["design"]["themes"].get(theme, {}).get("label", theme)

    styles_dir = base / "styles"
    css_parts = [build_typography_css(theme=theme, root=base)]
    for css_name in ("base.css", "typography.css", "layout.css", "components.css", "print.css", "themes.css"):
        p = styles_dir / css_name
        if p.exists():
            css_parts.append(p.read_text(encoding="utf-8"))
    css_parts.append(build_paged_media_css(doc.metadata, theme=theme, root=base))
    css_bundle = "\n".join(css_parts)

    rendered_blocks, hl_stats = compose_blocks(doc, root=base)
    toc = extract_table_of_contents(doc)

    env = Environment(loader=FileSystemLoader(str(base / "templates")), autoescape=False)
    base_tmpl = env.get_template("base.html")

    overview_html = apply_semantic_formatting(doc.overview)[0] if doc.overview else ""
    lo_html = [apply_semantic_formatting(lo)[0] for lo in doc.learning_outcomes]
    qr_html = [apply_semantic_formatting(q)[0] for q in doc.quick_revision]
    summary_html = apply_semantic_formatting(doc.summary)[0] if doc.summary else ""

    running = f"{doc.metadata.course_code} {doc.metadata.subject_name}".strip()
    if doc.metadata.unit_title:
        running = f"{running} - {doc.metadata.unit_title}"

    html_out = base_tmpl.render(
        doc_title=f"{doc.metadata.subject_name} - {doc.metadata.unit_title}".strip(" -"),
        running_title=running[:80],
        css_bundle=css_bundle,
        theme=theme,
        theme_label=theme_label,
        metadata=doc.metadata,
        overview=overview_html,
        learning_outcomes=lo_html,
        toc=toc,
        rendered_blocks=rendered_blocks,
        quick_revision=qr_html,
        summary=summary_html,
    )
    return html_out, hl_stats
