"""High-resolution 300-DPI A4 PNG exporter and multi-page preview grid generator."""

from __future__ import annotations

from pathlib import Path
from typing import List, Optional

import pymupdf
from PIL import Image

from . import get_project_root, load_configs
from .pdf_exporter import resolve_output_path


def export_pdf_to_pngs(
    pdf_path: Path,
    output_name: str,
    dpi: int = 300,
    overwrite: bool = False,
    root: Optional[Path] = None,
) -> List[Path]:
    base = root or get_project_root()
    configs = load_configs(base)
    png_dir = base / configs["settings"]["paths"]["output_png"]
    png_dir.mkdir(parents=True, exist_ok=True)

    zoom = dpi / 72.0
    mat = pymupdf.Matrix(zoom, zoom)
    doc = pymupdf.open(pdf_path)
    saved: List[Path] = []
    for idx, page in enumerate(doc, start=1):
        pix = page.get_pixmap(matrix=mat, alpha=False)
        out_png = resolve_output_path(png_dir / f"{output_name}_page_{idx:02d}.png", overwrite=overwrite)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        img.save(out_png, format="PNG", dpi=(dpi, dpi))
        saved.append(out_png)
    doc.close()
    return saved


def export_preview_grid(
    png_paths: List[Path],
    output_name: str,
    max_pages: int = 4,
    root: Optional[Path] = None,
) -> Optional[Path]:
    if not png_paths:
        return None
    base = root or get_project_root()
    prev_dir = base / load_configs(base)["settings"]["paths"]["output_previews"]
    prev_dir.mkdir(parents=True, exist_ok=True)
    out_path = prev_dir / f"{output_name}_preview.png"

    thumbs = []
    for p in png_paths[:max_pages]:
        with Image.open(p) as im:
            t = im.copy()
            t.thumbnail((800, 1131))
            thumbs.append(t)

    cols = 2 if len(thumbs) > 1 else 1
    rows = (len(thumbs) + cols - 1) // cols
    tw, th = thumbs[0].size
    pad = 24
    grid = Image.new("RGB", (cols * tw + (cols + 1) * pad, rows * th + (rows + 1) * pad), (241, 245, 249))
    for i, t in enumerate(thumbs):
        r, c = divmod(i, cols)
        x = pad + c * (tw + pad)
        y = pad + r * (th + pad)
        grid.paste(t, (x, y))
    grid.save(out_path, format="PNG")
    return out_path
