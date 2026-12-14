"""Print-ready multi-page A4 PDF exporter via Headless Chromium/Edge."""

from __future__ import annotations

import os
import subprocess
import tempfile
from pathlib import Path
from typing import Optional

from . import get_project_root, load_configs

BROWSER_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]


def _find_browser() -> str:
    for p in BROWSER_CANDIDATES:
        if os.path.exists(p):
            return p
    raise FileNotFoundError("No Chromium/Edge executable found for HTML-to-PDF rendering.")


def resolve_output_path(target: Path, overwrite: bool = False) -> Path:
    if overwrite or not target.exists():
        return target
    idx = 1
    while True:
        cand = target.with_name(f"{target.stem}_{idx:02d}{target.suffix}")
        if not cand.exists():
            return cand
        idx += 1


def export_html_to_pdf(
    html_content: str,
    output_name: str,
    overwrite: bool = False,
    root: Optional[Path] = None,
) -> Path:
    base = root or get_project_root()
    configs = load_configs(base)
    pdf_dir = base / configs["settings"]["paths"]["output_pdf"]
    pdf_dir.mkdir(parents=True, exist_ok=True)
    out_pdf = resolve_output_path(pdf_dir / f"{output_name}.pdf", overwrite=overwrite)

    browser = _find_browser()
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        html_path = tmp_dir / "document.html"
        prof_dir = tmp_dir / "browser_prof"
        html_path.write_text(html_content, encoding="utf-8")
        subprocess.run(
            [
                browser,
                "--headless=new",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--user-data-dir={prof_dir}",
                f"--print-to-pdf={out_pdf}",
                f"file:///{str(html_path).replace(os.sep, '/')}",
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=120,
        )
    return out_pdf
