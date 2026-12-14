"""Smart semantic highlighting and underlining engine with visual balance limits."""

from __future__ import annotations

import html
import re
from typing import Dict, Tuple


def apply_semantic_formatting(
    text: str,
    max_highlight_ratio: float = 0.15,
    max_colors_per_paragraph: int = 1,
) -> Tuple[str, Dict[str, float]]:
    """Convert semantic markup into safe HTML spans while enforcing highlight limits.

    Supported markup:
    - **term** -> <strong>term</strong>
    - __phrase__ -> <span class="hl-underline">phrase</span>
    - ==important== -> <span class="hl-yellow">important</span>
    - [[concept]] -> <span class="hl-blue">concept</span>
    - !!warning!! -> <span class="hl-red">warning</span>
    - `code` -> <code>code</code>
    """
    raw_len = max(1, len(text))
    s = html.escape(text)

    # Track highlighted character count and distinct color classes used in this block
    hl_chars = 0
    colors_used = set()

    def _allow(color_name: str, span_len: int) -> bool:
        nonlocal hl_chars
        if len(colors_used) >= max_colors_per_paragraph and color_name not in colors_used:
            return False
        if (hl_chars + span_len) / raw_len > max_highlight_ratio and hl_chars > 0:
            return False
        colors_used.add(color_name)
        hl_chars += span_len
        return True

    def _repl_yellow(m: re.Match) -> str:
        inner = m.group(1)
        if _allow("yellow", len(inner)):
            return f'<span class="hl-yellow">{inner}</span>'
        return f"<strong>{inner}</strong>"

    def _repl_blue(m: re.Match) -> str:
        inner = m.group(1)
        if _allow("blue", len(inner)):
            return f'<span class="hl-blue">{inner}</span>'
        return f"<strong>{inner}</strong>"

    def _repl_red(m: re.Match) -> str:
        inner = m.group(1)
        if _allow("red", len(inner)):
            return f'<span class="hl-red">{inner}</span>'
        return f"<strong>{inner}</strong>"

    # Protect inline `code` spans and inline `$math$` spans before markdown parsing
    code_stash: list[str] = []

    def _stash_code(m: re.Match) -> str:
        code_stash.append(f"<code>{m.group(1)}</code>")
        return f"\x00CODE{len(code_stash) - 1}\x00"

    def _stash_math(m: re.Match) -> str:
        expr = html.unescape(m.group(1)).strip()
        try:
            from .math_formula_engine import render_inline_math_expr
            code_stash.append(render_inline_math_expr(expr, fontsize=10.5))
        except Exception:
            from .formula_renderer import format_math_expression
            code_stash.append(f'<span class="inline-math-fallback">{format_math_expression(expr)}</span>')
        return f"\x00CODE{len(code_stash) - 1}\x00"

    def _stash_display_math(m: re.Match) -> str:
        expr = html.unescape(m.group(1)).strip()
        try:
            from .math_formula_engine import render_math_block
            rendered_html, _ = render_math_block(expr, fontsize=11.5)
            code_stash.append(f'<div class="embedded-display-math">{rendered_html}</div>')
        except Exception:
            code_stash.append(f'<span class="inline-math-fallback">{m.group(1)}</span>')
        return f"\x00CODE{len(code_stash) - 1}\x00"

    s = re.sub(r"`([^`]+?)`", _stash_code, s)
    s = re.sub(r"\$\$(.+?)\$\$", _stash_display_math, s, flags=re.S)
    s = re.sub(r"(?<!\$)\$(?!\$)([^$\n]+?)(?<!\$)\$(?!\$)", _stash_math, s)
    s = re.sub(r"==(.+?)==", _repl_yellow, s)
    s = re.sub(r"\[\[(.+?)\]\]", _repl_blue, s)
    s = re.sub(r"!!(.+?)!!", _repl_red, s)
    s = re.sub(r"__(.+?)__", r'<span class="hl-underline">\1</span>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", s)

    for idx, code_html in enumerate(code_stash):
        s = s.replace(f"\x00CODE{idx}\x00", code_html)

    stats = {
        "total_chars": float(raw_len),
        "highlighted_chars": float(hl_chars),
        "highlight_ratio": round(hl_chars / raw_len, 4),
    }
    return s, stats
