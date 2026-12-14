"""Typography and theme CSS variable manager."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, Optional

from . import get_project_root, load_configs


def build_typography_css(theme: str = "academic-classic", root: Optional[Path] = None) -> str:
    """Generate CSS :root custom properties from typography.json and color-palette.json."""
    configs = load_configs(root or get_project_root())
    ty = configs["typography"]
    sz = ty["sizes_pt"]
    lh = ty["line_heights"]
    ff = ty["font_families"]
    colors = configs["colors"].get(theme) or configs["colors"]["academic-classic"]
    sans_font = "'Cambria', 'Georgia', 'Times New Roman', serif" if theme == "academy-publication" else ff["sans"]

    return f"""
:root {{
  --font-sans: {sans_font};
  --font-mono: {ff['mono']};
  --font-math: {ff['math']};
  --size-main-title: {sz['main_title']}pt;
  --size-unit-heading: {sz['unit_heading']}pt;
  --size-section-heading: {sz['section_heading']}pt;
  --size-subheading: {sz['subheading']}pt;
  --size-body: {sz['body']}pt;
  --size-table: {sz['table_text']}pt;
  --size-caption: {sz['caption']}pt;
  --lh-body: {lh['body']};
  --lh-table: {lh['table']};
  --lh-code: {lh['code']};
  --bg-color: {colors['background']};
  --heading-primary: {colors['heading_primary']};
  --heading-secondary: {colors['heading_secondary']};
  --body-text: {colors['body_text']};
  --muted-text: {colors['muted_text']};
  --accent: {colors['accent']};
  --border-color: {colors['border']};
  --surface-neutral: {colors['surface_neutral']};
  --yellow-bg: {colors['yellow_highlight_bg']};
  --yellow-border: {colors['yellow_highlight_border']};
  --blue-bg: {colors['blue_highlight_bg']};
  --blue-border: {colors['blue_highlight_border']};
  --red-bg: {colors['red_warning_bg']};
  --red-border: {colors['red_warning_border']};
  --example-bg: {colors['example_bg']};
  --example-border: {colors['example_border']};
  --formula-bg: {colors['formula_bg']};
  --formula-border: {colors['formula_border']};
}}
""".strip()
