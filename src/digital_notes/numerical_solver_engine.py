"""Engineering Numerical Solver & SI-Unit Engine.

Parses and renders structured engineering numerical problems:
Given -> To Find -> Formula (vector SVG) -> Substitution -> Result + SI Units -> Check.
"""

from __future__ import annotations

import html
import re
from typing import Any, Dict, List

from jinja2 import Environment

from .math_formula_engine import render_math_block


def parse_numerical_block(raw_body: str) -> Dict[str, Any]:
    """Parse a ```numerical fenced block into structured engineering solver fields."""
    data: Dict[str, Any] = {
        "title": "Solved Numerical",
        "given": [],
        "to_find": "",
        "formula": "",
        "substitution": "",
        "result": "",
        "units": "",
        "check": "",
    }
    key_re = re.compile(r"^(title|name|given|to_find|find|formula|expr|substitution|steps|result|answer|units|unit|check)\s*:\s*(.*)$", re.I)
    current_key = ""
    for raw in raw_body.splitlines():
        line = raw.strip()
        if not line:
            continue
        m = key_re.match(line)
        if m:
            k = m.group(1).lower()
            v = m.group(2).strip()
            if k in ("title", "name"):
                current_key = "title"
                data["title"] = v or data["title"]
            elif k == "given":
                current_key = "given"
                if v:
                    data["given"].extend([x.strip() for x in re.split(r"[;|]", v) if x.strip()])
            elif k in ("to_find", "find"):
                current_key = "to_find"
                data["to_find"] = v
            elif k in ("formula", "expr"):
                current_key = "formula"
                data["formula"] = v
            elif k in ("substitution", "steps"):
                current_key = "substitution"
                data["substitution"] = v
            elif k in ("result", "answer"):
                current_key = "result"
                data["result"] = v
            elif k in ("units", "unit"):
                current_key = "units"
                data["units"] = v
            elif k == "check":
                current_key = "check"
                data["check"] = v
        else:
            if current_key == "given":
                data["given"].append(line.lstrip("-* "))
            elif current_key in ("substitution", "formula", "check") and data[current_key]:
                data[current_key] = f"{data[current_key]}\n{line}"
            elif current_key:
                data[current_key] = line
    return data


def render_numerical_html(env: Environment, spec: Dict[str, Any]) -> str:
    """Render a structured engineering numerical block using vector math."""
    tmpl = env.get_template("numerical-box.html")
    formula_html = ""
    if spec.get("formula"):
        formula_html, _ = render_math_block(spec["formula"], fontsize=14.0)

    sub_lines = [ln.strip() for ln in str(spec.get("substitution", "")).splitlines() if ln.strip()]
    sub_html = "<br>".join(html.escape(ln) for ln in sub_lines)

    given_items = [html.escape(g) for g in spec.get("given", [])]
    return tmpl.render(
        title=html.escape(spec.get("title", "Solved Numerical")),
        given_items=given_items,
        to_find=html.escape(spec.get("to_find", "")),
        formula_html=formula_html,
        substitution_html=sub_html,
        result=html.escape(spec.get("result", "")),
        units=html.escape(spec.get("units", "")),
        check=html.escape(spec.get("check", "")),
    )


def audit_numerical_blocks(blocks: List[Any]) -> Dict[str, Any]:
    """Verify numerical blocks include formulas and explicit units/results."""
    num_blocks = [b for b in blocks if getattr(b, "block_type", "") == "numerical_box"]
    warnings: List[str] = []
    for nb in num_blocks:
        spec = getattr(nb, "diagram_spec", None) or {}
        if not spec.get("result"):
            warnings.append(f"Numerical '{spec.get('title', 'Solved Numerical')}' is missing a final 'result'.")
        if not spec.get("units") and not any(u in str(spec.get("result", "")) for u in ("N", "V", "A", "W", "Hz", "m", "kg", "J", "Pa", "Ω", "ohm", "%")):
            warnings.append(f"Numerical '{spec.get('title', 'Solved Numerical')}' should specify SI units.")
    return {"count": len(num_blocks), "warnings": warnings}
