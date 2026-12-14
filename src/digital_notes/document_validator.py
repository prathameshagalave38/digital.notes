"""Document schema validator and quality report writer."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional

from . import NotesDocument, get_project_root, load_configs, save_json


def validate_notes_document(data: Dict[str, Any]) -> NotesDocument:
    """Validate raw dict against the NotesDocument Pydantic schema."""
    return NotesDocument.model_validate(data)


def write_quality_report(
    output_name: str,
    pdf_path: Path,
    png_paths: List[Path],
    preview_path: Optional[Path],
    quality_result: Dict[str, Any],
    root: Optional[Path] = None,
) -> Path:
    base = root or get_project_root()
    rep_dir = base / load_configs(base)["settings"]["paths"]["output_reports"]
    rep_dir.mkdir(parents=True, exist_ok=True)
    rep_path = rep_dir / f"{output_name}_report.json"

    payload = {
        "schema_version": "1.0.0",
        "output_name": output_name,
        "pdf_path": str(pdf_path),
        "png_pages": [str(p) for p in png_paths],
        "preview_path": str(preview_path) if preview_path else None,
        "quality": quality_result,
    }
    save_json(rep_path, payload)
    return rep_path
