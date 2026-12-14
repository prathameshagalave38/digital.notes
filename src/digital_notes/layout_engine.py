"""A4 page layout configuration and CSS page-rule generator."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Optional

from . import get_project_root, load_configs


def get_a4_layout_spec(root: Optional[Path] = None) -> Dict[str, Any]:
    return load_configs(root or get_project_root())["layout"]


def build_page_css(root: Optional[Path] = None) -> str:
    spec = get_a4_layout_spec(root)
    m = spec["margins_mm"]
    return f"""
@page {{
  size: {spec['format']} {spec['orientation']};
  margin: {m['top']}mm {m['right']}mm {m['bottom']}mm {m['left']}mm;
}}
""".strip()
