"""Mathematical formula formatter for clean HTML/CSS equation display."""

from __future__ import annotations

import html
import re
from typing import List

from jinja2 import Environment


def format_math_expression(expr: str) -> str:
    """Convert common math notation (fractions, powers, subscripts, Greek) to clean HTML."""
    s = html.escape(expr.strip())
    # Greek letters & symbols
    replacements = {
        "alpha": "&alpha;",
        "beta": "&beta;",
        "gamma": "&gamma;",
        "delta": "&delta;",
        "theta": "&theta;",
        "lambda": "&lambda;",
        "sigma": "&sigma;",
        "Sigma": "&Sigma;",
        "pi": "&pi;",
        "sqrt": "&radic;",
        "<=": "&le;",
        ">=": "&ge;",
        "!=": "&ne;",
        "->": "&rarr;",
        "+-": "&plusmn;",
        "×": "&times;",
    }
    for k, v in replacements.items():
        if k.isalpha():
            s = re.sub(rf"\b{k}\b", v, s)
        else:
            s = s.replace(k, v)

    # Superscripts like a^(m+n) or x^2
    s = re.sub(r"\^\(([^)]+)\)", r"<sup>\1</sup>", s)
    s = re.sub(r"\^([A-Za-z0-9\-]+)", r"<sup>\1</sup>", s)
    # Subscripts like log_b or a_{11}
    s = re.sub(r"_\{([^}]+)\}", r"<sub>\1</sub>", s)
    s = re.sub(r"_([A-Za-z0-9]+)", r"<sub>\1</sub>", s)
    return s


from .math_formula_engine import render_math_block


def _clean_meta_math(text: str) -> str:
    if not text:
        return ""
    s = html.escape(text)
    for k, v in (
        (r"\neq", "&ne;"), (r"\le", "&le;"), (r"\ge", "&ge;"), (r"\pm", "&plusmn;"),
        (r"\implies", "&rArr;"), ("!=", "&ne;"), ("<=", "&le;"), (">=", "&ge;"),
        ("+-", "&plusmn;"), ("=&gt;", "&rArr;"), ("-&gt;", "&rarr;"),
    ):
        s = s.replace(k, v)
    return s


def render_formula_html(
    env: Environment,
    title: str,
    formula: str,
    variables: List[str] | None = None,
    units: str = "",
    conditions: str = "",
    example: str = "",
) -> str:
    tmpl = env.get_template("formula-box.html")
    formula_html, used_svg = render_math_block(formula, fontsize=15.5)
    if not used_svg and not formula_html:
        formula_html = format_math_expression(formula)
    vars_html = ""
    if variables:
        vars_html = "<strong>Where:</strong> " + "; ".join(_clean_meta_math(v) for v in variables)
    return tmpl.render(
        title=title,
        formula_html=formula_html,
        variables_html=vars_html,
        units=_clean_meta_math(units),
        conditions=_clean_meta_math(conditions),
        example=_clean_meta_math(example),
    )
