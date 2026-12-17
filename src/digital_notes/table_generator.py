"""Academic comparison, K-Map, and Surveying specification table renderer."""

from __future__ import annotations

import html
from typing import Any, Dict, List

from jinja2 import Environment

from .highlighting_engine import apply_semantic_formatting


def render_table_html(env: Environment, headers: List[str], rows: List[List[str]]) -> str:
    tmpl = env.get_template("comparison-table.html")
    fmt_headers = [apply_semantic_formatting(h)[0] for h in headers]
    fmt_rows = [[apply_semantic_formatting(c)[0] for c in r] for r in rows]
    return tmpl.render(headers=fmt_headers, rows=fmt_rows)


def render_kmap_html(spec: Dict[str, Any]) -> str:
    """Render a 2, 3, or 4-variable Karnaugh Map (Gray-code) table with highlighted 1s."""
    vars_str = str(spec.get("variables", "A, B, C, D"))
    row_labels = spec.get("row_labels", ["00", "01", "11", "10"])
    col_labels = spec.get("col_labels", ["00", "01", "11", "10"])
    grid = spec.get("grid", [])
    title = str(spec.get("title", f"Karnaugh Map ({vars_str})"))

    ths = "".join(f"<th>{html.escape(str(c))}</th>" for c in col_labels)
    trs: List[str] = []
    for r_idx, r_lbl in enumerate(row_labels):
        row_vals = grid[r_idx] if r_idx < len(grid) else ["0"] * len(col_labels)
        tds = []
        for c_val in row_vals:
            sval = str(c_val).strip()
            cls = "kmap-one" if sval == "1" else ("kmap-dc" if sval.upper() == "X" else "")
            tds.append(f'<td class="{cls}">{html.escape(sval)}</td>')
        trs.append(f'<tr><th>{html.escape(str(r_lbl))}</th>{"".join(tds)}</tr>')

    return (
        '<div class="kmap-wrap">'
        f'<div class="kmap-title">{html.escape(title)}</div>'
        '<table class="academic-table kmap-table">'
        f'<thead><tr><th>{html.escape(vars_str)}</th>{ths}</tr></thead>'
        f'<tbody>{"".join(trs)}</tbody>'
        "</table>"
        "</div>"
    )


def render_survey_table_html(env: Environment, spec: Dict[str, Any]) -> str:
    """Render a Civil Surveying Field-Book table (HI or Rise & Fall) with Arithmetic Check."""
    headers = spec.get("headers", ["Station", "BS", "IS", "FS", "HI / Rise-Fall", "RL", "Remarks"])
    rows = spec.get("rows", [])
    check_str = str(spec.get("arithmetic_check", ""))
    tbl_html = render_table_html(env, headers, rows)
    if check_str:
        tbl_html += f'<div class="survey-check"><strong>Arithmetic Check:</strong> {html.escape(check_str)}</div>'
    return tbl_html
