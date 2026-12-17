"""Intelligent Academic Diagram and Visual Learning Engine.

Generates clean, textbook-grade, print-ready SVG diagrams (<= 640px width)
across multiple academic diagram types:
- flowchart (process, decision, start/end, labeled branches)
- architecture / layered / block diagrams
- tree / hierarchy diagrams
- memory_layout / array / stack diagrams
- er_diagram / uml_class diagrams
- math_graph (via Matplotlib -> vector SVG)
"""

from __future__ import annotations

import html
import io
import math
import re
from typing import Any, Dict, List, Optional

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


_MAX_SVG_WIDTH = 680

_DIAGRAM_TRIGGER_KEYWORDS = [
    "architecture",
    "block diagram",
    "flowchart",
    "lifecycle",
    "working principle",
    "memory layout",
    "pipeline",
    "topology",
    "er diagram",
    "uml",
    "draw and explain",
    "osi model",
    "tcp/ip",
    "state diagram",
    "data flow",
]


def _svg_open(width: int, height: int) -> str:
    w = min(width, _MAX_SVG_WIDTH)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{w}" style="max-width:100%;height:auto;background:#FFFFFF;">'
        "<defs>"
        '<marker id="acad-arrow" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        '<path d="M 0 1 L 10 5 L 0 9 z" fill="#1D4ED8"/></marker>'
        "</defs>"
    )


def _wrap_label(text: str, max_len: int = 24) -> str:
    s = text.strip()
    return s if len(s) <= max_len else s[: max_len - 1] + "…"


def render_flowchart_svg(
    nodes: List[Any],
    direction: str = "horizontal",
    title: str = "",
) -> str:
    """Render a clean academic flowchart with support for process, start/end, and decision nodes."""
    if not nodes:
        return ""
    box_w, box_h, gap, pad = 148, 44, 34, 18
    title_h = 26 if title else 0

    if direction == "vertical":
        title_w = (len(title) * 7 + 40) if title else 0
        width = min(_MAX_SVG_WIDTH, max(240, box_w + 2 * pad, title_w))
        height = title_h + len(nodes) * box_h + (len(nodes) - 1) * gap + 2 * pad
    else:
        width = len(nodes) * box_w + (len(nodes) - 1) * gap + 2 * pad
        height = title_h + box_h + 2 * pad

    elems = [_svg_open(width, height)]
    if title:
        elems.append(
            f'<text x="{width / 2}" y="20" text-anchor="middle" '
            f'font-family="Inter, Segoe UI, Arial, sans-serif" font-size="12.5" '
            f'font-weight="700" fill="#0F2942">{html.escape(title)}</text>'
        )

    for idx, item in enumerate(nodes):
        if isinstance(item, dict):
            label = str(item.get("label", ""))
            kind = str(item.get("kind", "process")).lower()
        else:
            label = str(item)
            kind = "start" if idx == 0 and label.lower() in ("start", "begin") else (
                "end" if idx == len(nodes) - 1 and label.lower() in ("stop", "end") else "process"
            )

        if direction == "vertical":
            x = (width - box_w) / 2
            y = title_h + pad + idx * (box_h + gap)
        else:
            x = pad + idx * (box_w + gap)
            y = title_h + pad

        if kind in ("start", "end"):
            elems.append(
                f'<rect x="{x}" y="{y}" width="{box_w}" height="{box_h}" rx="22" '
                f'fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.6"/>'
            )
        elif kind == "decision":
            cx, cy = x + box_w / 2, y + box_h / 2
            pts = f"{cx},{y - 4} {x + box_w + 6},{cy} {cx},{y + box_h + 4} {x - 6},{cy}"
            elems.append(
                f'<polygon points="{pts}" fill="#FEF3C7" stroke="#D97706" stroke-width="1.6"/>'
            )
        else:
            elems.append(
                f'<rect x="{x}" y="{y}" width="{box_w}" height="{box_h}" rx="6" '
                f'fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.6"/>'
            )

        elems.append(
            f'<text x="{x + box_w / 2}" y="{y + box_h / 2 + 4}" text-anchor="middle" '
            f'font-family="Inter, Segoe UI, Arial, sans-serif" font-size="11.5" '
            f'font-weight="600" fill="#0F2942">{html.escape(_wrap_label(label, 22))}</text>'
        )

        if idx < len(nodes) - 1:
            if direction == "vertical":
                x1, y1 = x + box_w / 2, y + box_h
                x2, y2 = x1, y1 + gap - 2
            else:
                x1, y1 = x + box_w, y + box_h / 2
                x2, y2 = x1 + gap - 2, y1
            elems.append(
                f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" '
                f'stroke="#1D4ED8" stroke-width="1.8" marker-end="url(#acad-arrow)"/>'
            )

    elems.append("</svg>")
    return "\n".join(elems)


def render_architecture_svg(layers: List[Dict[str, Any]], title: str = "") -> str:
    """Render a layered system architecture or block diagram."""
    if not layers:
        return ""
    width = 580
    pad = 16
    layer_h = 54
    gap = 18
    title_h = 28 if title else 0
    height = title_h + len(layers) * layer_h + (len(layers) - 1) * gap + 2 * pad

    elems = [_svg_open(width, height)]
    if title:
        elems.append(
            f'<text x="{width / 2}" y="20" text-anchor="middle" '
            f'font-family="Inter, Segoe UI, Arial, sans-serif" font-size="12.5" '
            f'font-weight="700" fill="#0F2942">{html.escape(title)}</text>'
        )

    palette = [
        ("#EFF6FF", "#1D4ED8"),
        ("#F0FDF4", "#15803D"),
        ("#FEF3C7", "#D97706"),
        ("#F8FAFC", "#334155"),
    ]

    for idx, layer in enumerate(layers):
        fill, stroke = palette[idx % len(palette)]
        y = title_h + pad + idx * (layer_h + gap)
        lname = str(layer.get("name", f"Layer {idx + 1}"))
        blocks = layer.get("blocks", [])

        elems.append(
            f'<rect x="{pad}" y="{y}" width="{width - 2 * pad}" height="{layer_h}" rx="6" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
        )
        if blocks:
            elems.append(
                f'<text x="{pad + 10}" y="{y + 17}" font-family="Inter, Segoe UI, Arial, sans-serif" '
                f'font-size="10.5" font-weight="700" fill="#0F2942">{html.escape(lname)}</text>'
            )
            inner_w = (width - 2 * pad - 20 - (len(blocks) - 1) * 8) / max(1, len(blocks))
            for b_idx, blk in enumerate(blocks):
                bx = pad + 10 + b_idx * (inner_w + 8)
                by = y + 23
                elems.append(
                    f'<rect x="{bx}" y="{by}" width="{inner_w}" height="24" rx="4" '
                    f'fill="#FFFFFF" stroke="{stroke}" stroke-width="1.1"/>'
                )
                elems.append(
                    f'<text x="{bx + inner_w / 2}" y="{by + 16}" text-anchor="middle" '
                    f'font-family="Inter, Segoe UI, Arial, sans-serif" font-size="10" '
                    f'font-weight="600" fill="#1F2933">{html.escape(_wrap_label(str(blk), 20))}</text>'
                )
        else:
            elems.append(
                f'<text x="{width / 2}" y="{y + layer_h / 2 + 4}" text-anchor="middle" '
                f'font-family="Inter, Segoe UI, Arial, sans-serif" font-size="11.5" '
                f'font-weight="700" fill="#0F2942">{html.escape(lname)}</text>'
            )

        if idx < len(layers) - 1:
            cx = width / 2
            y1 = y + layer_h
            y2 = y1 + gap - 2
            elems.append(
                f'<line x1="{cx}" y1="{y1}" x2="{cx}" y2="{y2}" '
                f'stroke="#475569" stroke-width="1.6" marker-end="url(#acad-arrow)"/>'
            )

    elems.append("</svg>")
    return "\n".join(elems)


def render_tree_svg(root_label: str, children: List[str], title: str = "") -> str:
    """Render a clean 2-level hierarchy/tree diagram."""
    if not children:
        return render_flowchart_svg([root_label], title=title)
    n = len(children)
    box_w = min(130, max(86, int(560 / max(1, n)) - 12))
    gap = 12
    pad = 16
    title_h = 26 if title else 0
    width = max(320, n * box_w + (n - 1) * gap + 2 * pad)
    height = title_h + 150

    elems = [_svg_open(width, height)]
    if title:
        elems.append(
            f'<text x="{width / 2}" y="20" text-anchor="middle" '
            f'font-family="Inter, Segoe UI, Arial, sans-serif" font-size="12.5" '
            f'font-weight="700" fill="#0F2942">{html.escape(title)}</text>'
        )

    rx = (width - 160) / 2
    ry = title_h + 14
    elems.append(
        f'<rect x="{rx}" y="{ry}" width="160" height="38" rx="6" '
        f'fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.7"/>'
    )
    elems.append(
        f'<text x="{width / 2}" y="{ry + 23}" text-anchor="middle" '
        f'font-family="Inter, Segoe UI, Arial, sans-serif" font-size="11.5" '
        f'font-weight="700" fill="#0F2942">{html.escape(_wrap_label(root_label, 22))}</text>'
    )

    cy = ry + 84
    for idx, ch in enumerate(children):
        cx = pad + idx * (box_w + gap)
        elems.append(
            f'<line x1="{width / 2}" y1="{ry + 38}" x2="{cx + box_w / 2}" y2="{cy - 2}" '
            f'stroke="#1D4ED8" stroke-width="1.5" marker-end="url(#acad-arrow)"/>'
        )
        elems.append(
            f'<rect x="{cx}" y="{cy}" width="{box_w}" height="38" rx="5" '
            f'fill="#EFF6FF" stroke="#1D4ED8" stroke-width="1.4"/>'
        )
        elems.append(
            f'<text x="{cx + box_w / 2}" y="{cy + 23}" text-anchor="middle" '
            f'font-family="Inter, Segoe UI, Arial, sans-serif" font-size="10.5" '
            f'font-weight="600" fill="#0F2942">{html.escape(_wrap_label(str(ch), 16))}</text>'
        )

    elems.append("</svg>")
    return "\n".join(elems)


def render_memory_layout_svg(cells: List[Dict[str, Any]], title: str = "") -> str:
    """Render a memory/array layout diagram showing indices/addresses and stored values."""
    if not cells:
        return ""
    n = len(cells)
    cell_w = min(92, max(60, int(560 / max(1, n))))
    pad = 20
    title_h = 26 if title else 0
    width = max(280, n * cell_w + 2 * pad)
    height = title_h + 92

    elems = [_svg_open(width, height)]
    if title:
        elems.append(
            f'<text x="{width / 2}" y="20" text-anchor="middle" '
            f'font-family="Inter, Segoe UI, Arial, sans-serif" font-size="12.5" '
            f'font-weight="700" fill="#0F2942">{html.escape(title)}</text>'
        )

    by = title_h + 24
    for idx, cell in enumerate(cells):
        cx = pad + idx * cell_w
        val = str(cell.get("value", "")) if isinstance(cell, dict) else str(cell)
        addr = str(cell.get("address", f"[{idx}]")) if isinstance(cell, dict) else f"[{idx}]"
        elems.append(
            f'<rect x="{cx}" y="{by}" width="{cell_w}" height="38" fill="#F8FAFC" '
            f'stroke="#334155" stroke-width="1.5"/>'
        )
        elems.append(
            f'<text x="{cx + cell_w / 2}" y="{by + 23}" text-anchor="middle" '
            f'font-family="Consolas, monospace" font-size="11.5" font-weight="700" '
            f'fill="#0F172A">{html.escape(_wrap_label(val, 10))}</text>'
        )
        elems.append(
            f'<text x="{cx + cell_w / 2}" y="{by + 54}" text-anchor="middle" '
            f'font-family="Consolas, monospace" font-size="9.5" fill="#52606D">{html.escape(addr)}</text>'
        )

    elems.append("</svg>")
    return "\n".join(elems)


def render_math_graph_svg(spec: Dict[str, Any]) -> str:
    """Render a clean mathematical function graph y = f(x) to SVG using Matplotlib."""
    expr = str(spec.get("function", "x**2"))
    xmin = float(spec.get("xmin", -5))
    xmax = float(spec.get("xmax", 5))
    title = str(spec.get("title", f"Graph of y = {expr}"))
    xlabel = str(spec.get("xlabel", "x"))
    ylabel = str(spec.get("ylabel", "y"))

    safe_ns = {
        "x": None,
        "sin": np.sin,
        "cos": np.cos,
        "tan": np.tan,
        "exp": np.exp,
        "log": np.log,
        "log10": np.log10,
        "sqrt": np.sqrt,
        "abs": np.abs,
        "pi": math.pi,
        "e": math.e,
    }
    xs = np.linspace(xmin, xmax, 400)
    safe_ns["x"] = xs
    try:
        ys = eval(expr, {"__builtins__": {}}, safe_ns)
    except Exception:
        return render_flowchart_svg([f"y = {expr}"], title=title)

    fig, ax = plt.subplots(figsize=(5.4, 3.0), dpi=150)
    try:
        ax.plot(xs, ys, color="#1D4ED8", linewidth=2.0)
        ax.axhline(0, color="#64748B", linewidth=0.9)
        ax.axvline(0, color="#64748B", linewidth=0.9)
        ax.grid(True, linestyle="--", alpha=0.45, color="#CBD5E1")
        ax.set_title(title, fontsize=10.5, fontweight="bold", color="#0F2942")
        ax.set_xlabel(xlabel, fontsize=9.5, color="#1F2933")
        ax.set_ylabel(ylabel, fontsize=9.5, color="#1F2933")
        fig.tight_layout()
        buf = io.StringIO()
        fig.savefig(buf, format="svg", bbox_inches="tight")
        svg = buf.getvalue()
        idx = svg.find("<svg")
        return svg[idx:] if idx != -1 else svg
    finally:
        plt.close(fig)


def render_diagram_from_spec(spec: Dict[str, Any], theme: str = "academy-publication") -> str:
    """Dispatch diagram rendering across core and multi-branch academic diagram types."""
    from .branch_diagrams import dispatch_branch_diagram

    branch_svg = dispatch_branch_diagram(spec, theme=theme)
    if branch_svg is not None:
        return branch_svg

    dtype = str(spec.get("type", "flowchart")).lower()
    title = str(spec.get("title", ""))
    if dtype in ("architecture", "layered", "block"):
        return render_architecture_svg(spec.get("layers", []), title=title)
    if dtype in ("tree", "hierarchy"):
        return render_tree_svg(str(spec.get("root", "Root")), spec.get("children", []), title=title)
    if dtype in ("memory", "memory_layout", "array"):
        return render_memory_layout_svg(spec.get("cells", []), title=title)
    if dtype in ("math_graph", "graph", "plot"):
        return render_math_graph_svg(spec)
    return render_flowchart_svg(
        spec.get("nodes", []),
        direction=str(spec.get("direction", "horizontal")),
        title=title,
    )


def audit_diagram_coverage(blocks: List[Any]) -> Dict[str, Any]:
    """Inspect document sections to verify diagram coverage and diagram quality."""
    diagram_count = 0
    sections_needing_diagrams: List[str] = []
    current_heading = "Document"
    section_has_diagram = False
    section_needs_diagram = False

    def _flush() -> None:
        if section_needs_diagram and not section_has_diagram:
            sections_needing_diagrams.append(current_heading)

    for blk in blocks:
        bt = getattr(blk, "block_type", "")
        txt = (getattr(blk, "text", "") or "").lower()
        if bt == "section_heading":
            _flush()
            current_heading = getattr(blk, "text", "Section")
            section_has_diagram = False
            section_needs_diagram = any(kw in txt for kw in _DIAGRAM_TRIGGER_KEYWORDS)
        elif bt == "diagram":
            diagram_count += 1
            section_has_diagram = True
        else:
            if any(kw in txt for kw in _DIAGRAM_TRIGGER_KEYWORDS):
                section_needs_diagram = True

    _flush()
    warnings = [
        f"Section '{sec}' discusses diagram-worthy concepts but has no diagram block."
        for sec in sections_needing_diagrams
    ]
    return {
        "diagram_count": diagram_count,
        "missing_diagram_sections": sections_needing_diagrams,
        "warnings": warnings,
    }
