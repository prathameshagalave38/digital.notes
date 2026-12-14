"""Academic comparison and specification table renderer."""

from __future__ import annotations

from typing import List

from jinja2 import Environment

from .highlighting_engine import apply_semantic_formatting


def render_table_html(env: Environment, headers: List[str], rows: List[List[str]]) -> str:
    tmpl = env.get_template("comparison-table.html")
    fmt_headers = [apply_semantic_formatting(h)[0] for h in headers]
    fmt_rows = [[apply_semantic_formatting(c)[0] for c in r] for r in rows]
    return tmpl.render(headers=fmt_headers, rows=fmt_rows)
