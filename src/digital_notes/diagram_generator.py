"""Technical SVG diagram and flowchart generator (delegates to academic_diagram_engine)."""

from __future__ import annotations

from typing import Any, Dict, List

from .academic_diagram_engine import (
    render_diagram_from_spec as _render_diagram_from_spec,
    render_flowchart_svg,
)


def generate_flowchart_svg(nodes: List[str], direction: str = "horizontal") -> str:
    """Generate a clean, crisp SVG block/flowchart diagram from node labels."""
    return render_flowchart_svg(nodes, direction=direction)


def render_diagram_from_spec(spec: Dict[str, Any], theme: str = "academy-publication") -> str:
    return _render_diagram_from_spec(spec, theme=theme)
