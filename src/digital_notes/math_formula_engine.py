"""Professional Mathematical Formula Rendering Engine.

Converts LaTeX and standard academic math expressions into crisp, print-ready
vector SVG (via Matplotlib Mathtext with STIX fonts) and structured HTML/CSS
for matrices and multi-line derivations.
"""

from __future__ import annotations

import html
import io
import re
from typing import Any, Dict, List, Optional, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


_GREEK_AND_FUNCS = [
    "alpha", "beta", "gamma", "delta", "epsilon", "theta", "lambda", "mu",
    "nu", "pi", "rho", "sigma", "tau", "phi", "omega", "Delta", "Sigma",
    "Omega", "Theta", "Lambda", "Phi", "infty",
]

_MATH_FUNCS = ["sin", "cos", "tan", "cot", "sec", "csc", "log", "ln", "exp", "lim", "max", "min"]


def normalize_to_latex(expr: str) -> str:
    """Normalize common ASCII/Unicode math notation into valid Matplotlib/LaTeX math."""
    s = expr.strip()
    if s.startswith("$$") and s.endswith("$$"):
        s = s[2:-2].strip()
    elif s.startswith("$") and s.endswith("$"):
        s = s[1:-1].strip()

    # Unicode symbol normalization
    unicode_map = {
        "±": r"\pm ",
        "×": r"\times ",
        "÷": r"\div ",
        "≤": r"\le ",
        "≥": r"\ge ",
        "≠": r"\ne ",
        "≈": r"\approx ",
        "→": r"\rightarrow ",
        "⇒": r"\Rightarrow ",
        "⇔": r"\Leftrightarrow ",
        "∞": r"\infty ",
        "∑": r"\sum ",
        "∏": r"\prod ",
        "∫": r"\int ",
        "√": r"\sqrt",
        "π": r"\pi ",
        "θ": r"\theta ",
        "α": r"\alpha ",
        "β": r"\beta ",
        "γ": r"\gamma ",
        "δ": r"\delta ",
        "Δ": r"\Delta ",
        "λ": r"\lambda ",
        "μ": r"\mu ",
        "σ": r"\sigma ",
        "Σ": r"\Sigma ",
        "Ω": r"\Omega ",
        "°": r"^{\circ}",
        "²": r"^{2}",
        "³": r"^{3}",
    }
    for ch, tex in unicode_map.items():
        s = s.replace(ch, tex)

    # ASCII & LaTeX alias normalization for Matplotlib Mathtext
    s = s.replace(r"\implies", r"\Rightarrow ")
    s = s.replace(r"\iff", r"\Leftrightarrow ")
    s = s.replace(r"\rightleftharpoons", r"\leftrightarrow ")
    s = re.sub(r"\\xrightarrow\{([^}]*)\}", r"\\stackrel{\\mathrm{\1}}{\\longrightarrow}", s)
    s = s.replace(r"\qquad", r"\;\;")
    s = s.replace(r"\quad", r"\;")
    s = s.replace(r"\dots", r"\ldots")
    s = re.sub(r"\\deg\b", r"\\mathrm{deg}", s)
    s = re.sub(r"\\text\{([^}]*)\}", r"\\mathrm{\1}", s)

    s = s.replace("+-", r"\pm ")
    s = s.replace("<=", r"\le ")
    s = s.replace(">=", r"\ge ")
    s = s.replace("!=", r"\ne ")
    s = s.replace("<->", r"\leftrightarrow ")
    s = s.replace("->", r"\rightarrow ")
    s = s.replace("=>", r"\Rightarrow ")

    # sqrt(...) -> \sqrt{...} when not already \sqrt
    s = re.sub(r"(?<!\\)\bsqrt\s*\(([^()]+)\)", r"\\sqrt{\1}", s)

    # Bare Greek names not preceded by backslash
    for g in _GREEK_AND_FUNCS:
        s = re.sub(rf"(?<!\\)\b{g}\b", rf"\\{g}", s)

    # Standard math functions not preceded by backslash
    for fn in _MATH_FUNCS:
        s = re.sub(rf"(?<!\\)\b{fn}\b", rf"\\{fn}", s)

    # Convert simple (num)/(den) or a/b when no \frac already present in that segment
    # Handle parenthesized numerator/denominator first: (a + b)/(c + d)
    s = re.sub(
        r"\(([^()]+)\)\s*/\s*\(([^()]+)\)",
        r"\\frac{\1}{\2}",
        s,
    )
    # Handle (expr)/token e.g. (-b ± \sqrt{...})/2a
    s = re.sub(
        r"\(([^()]+)\)\s*/\s*([A-Za-z0-9\\]+)",
        r"\\frac{\1}{\2}",
        s,
    )
    # Handle simple token/token e.g. r/n or a/b (avoiding URLs or already-braced)
    s = re.sub(
        r"(?<![A-Za-z0-9\\{}])([A-Za-z0-9]+)\s*/\s*([A-Za-z0-9]+)(?![A-Za-z0-9{}])",
        r"\\frac{\1}{\2}",
        s,
    )

    # Normalize multi-char exponents like ^nt -> ^{nt} if alphanumeric > 1 char
    s = re.sub(r"\^([A-Za-z0-9]{2,})", r"^{\1}", s)
    s = re.sub(r"_([A-Za-z0-9]{2,})", r"_{\1}", s)

    # Replace * with \cdot when between math tokens
    s = re.sub(r"\s*\*\s*", r" \\cdot ", s)
    return s.strip()


def _strip_svg_header(svg_text: str) -> str:
    """Remove XML/DOCTYPE prologue and constrain SVG attributes for inline HTML."""
    idx = svg_text.find("<svg")
    if idx != -1:
        svg_text = svg_text[idx:]
    # Ensure inline-friendly vertical alignment and crisp scaling
    svg_text = re.sub(r"<svg\s+", '<svg class="math-svg" ', svg_text, count=1)
    return svg_text


def render_latex_to_svg(latex_expr: str, fontsize: float = 13.5, inline: bool = False) -> str:
    """Render a single-line LaTeX math expression to crisp vector SVG using Matplotlib."""
    tex = normalize_to_latex(latex_expr)
    if not tex:
        return ""

    prev_fontset = plt.rcParams.get("mathtext.fontset", "dejavusans")
    prev_fonttype = plt.rcParams.get("svg.fonttype", "path")
    plt.rcParams["mathtext.fontset"] = "stix"
    plt.rcParams["svg.fonttype"] = "path"

    fig = plt.figure(figsize=(0.1, 0.1), dpi=300)
    try:
        fig.text(
            0.0,
            0.0,
            f"${tex}$",
            fontsize=fontsize,
            color="#0F172A",
            verticalalignment="baseline",
        )
        buf = io.StringIO()
        pad = 0.015 if inline else 0.05
        fig.savefig(buf, format="svg", bbox_inches="tight", pad_inches=pad, transparent=True)
        return _strip_svg_header(buf.getvalue())
    finally:
        plt.close(fig)
        plt.rcParams["mathtext.fontset"] = prev_fontset
        plt.rcParams["svg.fonttype"] = prev_fonttype


def _render_matrix_html(expr: str) -> Optional[str]:
    """Render LaTeX matrix/determinant environments cleanly as HTML/CSS."""
    m = re.search(r"\\begin\{(pmatrix|bmatrix|vmatrix|matrix)\}(.*?)\\end\{\1\}", expr, re.S)
    if not m:
        return None
    env_name = m.group(1)
    body = m.group(2).strip()
    rows = [r.strip() for r in re.split(r"\\\\", body) if r.strip()]
    cells_html = []
    for r in rows:
        cols = [c.strip() for c in r.split("&")]
        tds = []
        for c in cols:
            try:
                cell_rendered = render_latex_to_svg(c, fontsize=11.5, inline=True)
            except Exception:
                cell_rendered = html.escape(c)
            tds.append(f"<td>{cell_rendered}</td>")
        cells_html.append("<tr>" + "".join(tds) + "</tr>")

    delim_cls = f"math-matrix-{env_name}"
    matrix_html = f'<span class="math-matrix {delim_cls}"><table>{"".join(cells_html)}</table></span>'

    prefix = expr[: m.start()].strip()
    suffix = expr[m.end() :].strip()
    parts = []
    if prefix:
        try:
            parts.append(render_latex_to_svg(prefix, fontsize=13.0, inline=True))
        except Exception:
            parts.append(html.escape(prefix))
    parts.append(matrix_html)
    if suffix:
        try:
            parts.append(render_latex_to_svg(suffix, fontsize=13.0, inline=True))
        except Exception:
            parts.append(html.escape(suffix))
    return '<div class="math-matrix-row">' + " ".join(parts) + "</div>"


def render_math_block(expr: str, fontsize: float = 13.5) -> Tuple[str, bool]:
    """Render a mathematical formula (single-line, multi-line, or matrix) to HTML/SVG.

    Returns (rendered_html, used_svg_or_matrix).
    """
    cleaned = expr.strip()
    if not cleaned:
        return "", False

    # Matrix / determinant support
    if r"\begin{" in cleaned:
        mat_html = _render_matrix_html(cleaned)
        if mat_html:
            return mat_html, True

    # Multi-line equations (split by \\ or newline)
    raw_lines = [ln.strip() for ln in re.split(r"\\\\|\n", cleaned) if ln.strip()]
    rendered_lines: List[str] = []
    all_svg = True
    for ln in raw_lines:
        try:
            svg = render_latex_to_svg(ln, fontsize=fontsize, inline=False)
            rendered_lines.append(f'<div class="math-line">{svg}</div>')
        except Exception:
            all_svg = False
            rendered_lines.append(f'<div class="math-line math-fallback">{html.escape(ln)}</div>')

    return "\n".join(rendered_lines), all_svg


def render_inline_math_expr(expr: str, fontsize: float = 10.5) -> str:
    """Render an inline or embedded math expression (including matrices) to SVG/HTML."""
    s = expr.strip()
    if r"\begin{" in s:
        mat_html = _render_matrix_html(s)
        if mat_html:
            return f'<span class="inline-math-matrix">{mat_html}</span>'
    svg = render_latex_to_svg(s, fontsize=fontsize, inline=True)
    return f'<span class="inline-math">{svg}</span>'


def parse_structured_formula_block(raw_body: str) -> Dict[str, Any]:
    """Parse a ```formula block that may contain key-value metadata or raw math."""
    lines = raw_body.splitlines()
    meta: Dict[str, Any] = {
        "title": "",
        "formula": "",
        "variables": [],
        "units": "",
        "conditions": "",
        "example": "",
    }
    key_pattern = re.compile(r"^(name|title|formula|expr|variables|vars|units|conditions|condition|example)\s*:\s*(.+)$", re.I)
    matched_keys = 0
    expr_lines: List[str] = []
    for ln in lines:
        m = key_pattern.match(ln.strip())
        if m:
            matched_keys += 1
            k = m.group(1).lower()
            v = m.group(2).strip()
            if k in ("name", "title"):
                meta["title"] = v
            elif k in ("formula", "expr"):
                meta["formula"] = v
            elif k in ("variables", "vars"):
                meta["variables"] = [x.strip() for x in re.split(r"[;|]", v) if x.strip()]
            elif k == "units":
                meta["units"] = v
            elif k in ("conditions", "condition"):
                meta["conditions"] = v
            elif k == "example":
                meta["example"] = v
        else:
            if ln.strip():
                expr_lines.append(ln.strip())

    if matched_keys == 0 or not meta["formula"]:
        meta["formula"] = "\n".join(expr_lines) if expr_lines else raw_body.strip()
    return meta


def validate_formula_expr(expr: str) -> Dict[str, Any]:
    """Validate a mathematical expression for balanced delimiters and renderability."""
    errors: List[str] = []
    warnings: List[str] = []
    s = expr.strip()
    if not s:
        errors.append("Empty formula expression.")
        return {"valid": False, "errors": errors, "warnings": warnings}

    if s.count("{") != s.count("}"):
        errors.append("Unbalanced curly braces '{}' in formula.")
    if s.count("(") != s.count(")"):
        warnings.append("Unbalanced parentheses '()' in formula.")

    if r"\begin{" in s:
        mat_html = _render_matrix_html(s)
        if not mat_html:
            errors.append("Failed to parse matrix environment.")
    else:
        for ln in [x.strip() for x in re.split(r"\\\\|\n", s) if x.strip()]:
            try:
                svg = render_latex_to_svg(ln, fontsize=12.0)
                if "<svg" not in svg:
                    errors.append(f"Formula did not produce SVG output: {ln}")
            except Exception as exc:
                errors.append(f"Mathtext parse error in '{ln}': {exc}")

    return {"valid": len(errors) == 0, "errors": errors, "warnings": warnings}
