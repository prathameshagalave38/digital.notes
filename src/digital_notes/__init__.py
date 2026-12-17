"""Core package for Professional Digital Notes Engine."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any, Dict, List, Literal, Optional

from pydantic import BaseModel, Field


def get_project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def load_json(path: Path) -> Dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


def load_configs(root: Optional[Path] = None) -> Dict[str, Dict[str, Any]]:
    base = root or get_project_root()
    cfg_dir = base / "config"
    return {
        "settings": load_json(cfg_dir / "settings.json"),
        "design": load_json(cfg_dir / "design-system.json"),
        "typography": load_json(cfg_dir / "typography.json"),
        "colors": load_json(cfg_dir / "color-palette.json"),
        "layout": load_json(cfg_dir / "a4-layout.json"),
        "highlighting": load_json(cfg_dir / "highlighting-rules.json"),
        "export": load_json(cfg_dir / "export-settings.json"),
    }


def setup_logger(name: str, root: Optional[Path] = None) -> logging.Logger:
    base = root or get_project_root()
    log_dir = base / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")
        fh = logging.FileHandler(log_dir / "digital_notes.log", encoding="utf-8")
        fh.setFormatter(fmt)
        sh = logging.StreamHandler()
        sh.setFormatter(fmt)
        logger.addHandler(fh)
        logger.addHandler(sh)
    return logger


class DocumentMetadata(BaseModel):
    institute_name: str = ""
    document_title: str = ""
    board_or_university: str = "MSBTE"
    branch: str = ""
    academic_year: str = ""
    semester: str = ""
    course_code: str = ""
    subject_name: str
    unit_number: str = ""
    unit_title: str = ""
    unit_marks: int = 0
    topic: str = ""
    theme: Literal["academic-classic", "smart-revision", "technical-engineering", "academy-publication"] = "academy-publication"
    is_demonstration: bool = False


class ContentBlock(BaseModel):
    block_type: Literal[
        "section_heading",
        "subheading",
        "sub_subheading",
        "minor_label",
        "paragraph",
        "bullet_list",
        "numbered_list",
        "definition_box",
        "formula_box",
        "exam_point_box",
        "remember_box",
        "warning_box",
        "example_box",
        "table",
        "diagram",
        "code_block",
        "numerical_box",
        "kmap",
        "survey_table",
        "msbte_question",
        "quick_revision",
        "summary_box",
    ]
    title: str = ""
    text: str = ""
    items: List[str] = Field(default_factory=list)
    list_start: int = 1
    headers: List[str] = Field(default_factory=list)
    rows: List[List[str]] = Field(default_factory=list)
    formula: str = ""
    variables: List[str] = Field(default_factory=list)
    units: str = ""
    conditions: str = ""
    example: str = ""
    language: str = "text"
    marks: int = 0
    command_word: str = ""
    provenance_tag: str = ""
    diagram_spec: Optional[Dict[str, Any]] = None
    svg: str = ""
    caption: str = ""
    explanation: str = ""
    provenance: Literal["source", "explanation", "verified_exam", "inferred"] = "source"


class NotesDocument(BaseModel):
    metadata: DocumentMetadata
    overview: str = ""
    learning_outcomes: List[str] = Field(default_factory=list)
    sections: List[ContentBlock] = Field(default_factory=list)
    exam_points: List[str] = Field(default_factory=list)
    quick_revision: List[str] = Field(default_factory=list)
    summary: str = ""
