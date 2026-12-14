"""Main CLI entry point for Professional Digital Notes Engine."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from digital_notes import DocumentMetadata, load_configs, setup_logger
from digital_notes.content_analyzer import analyze_markdown_source
from digital_notes.content_structurer import structure_markdown_to_document
from digital_notes.document_validator import validate_notes_document, write_quality_report
from digital_notes.html_renderer import render_document_html
from digital_notes.pdf_exporter import export_html_to_pdf
from digital_notes.png_exporter import export_pdf_to_pngs, export_preview_grid
from digital_notes.quality_checker import check_document_quality

logger = setup_logger("digital_notes.cli", ROOT)


def run_pipeline(
    input_path: Path,
    subject_name: str,
    unit_title: str,
    output_name: str,
    course_code: str = "",
    branch: str = "",
    academic_year: str = "",
    semester: str = "",
    unit_number: str = "",
    topic: str = "",
    theme: str = "academy-publication",
    overwrite: bool = False,
    is_demo: bool = False,
    institute_name: str = "",
    document_title: str = "",
) -> int:
    if not input_path.exists():
        logger.error("Input file not found: %s", input_path)
        return 1

    raw = input_path.read_text(encoding="utf-8")
    if input_path.suffix.lower() == ".json":
        doc = validate_notes_document(json.loads(raw))
        if theme:
            doc.metadata.theme = theme  # type: ignore[assignment]
    else:
        meta = DocumentMetadata(
            institute_name=institute_name,
            document_title=document_title,
            course_code=course_code,
            subject_name=subject_name,
            branch=branch,
            academic_year=academic_year,
            semester=semester,
            unit_number=unit_number,
            unit_title=unit_title,
            topic=topic,
            theme=theme,  # type: ignore[arg-type]
            is_demonstration=is_demo,
        )
        doc = structure_markdown_to_document(raw, meta)

    html_str, hl_stats = render_document_html(doc, root=ROOT)
    pdf_path = export_html_to_pdf(html_str, output_name, overwrite=overwrite, root=ROOT)
    png_paths = export_pdf_to_pngs(pdf_path, output_name, dpi=300, overwrite=overwrite, root=ROOT)
    preview_path = export_preview_grid(png_paths, output_name, root=ROOT)

    configs = load_configs(ROOT)
    max_hl = float(configs["highlighting"].get("max_highlight_ratio", 0.15))
    quality = check_document_quality(pdf_path, png_paths, hl_stats, max_highlight_ratio=max_hl, doc=doc)
    rep_path = write_quality_report(output_name, pdf_path, png_paths, preview_path, quality, root=ROOT)

    print(f"Generated {len(png_paths)} PNG page(s) -> {png_paths[0].parent}")
    print(f"Generated PDF -> {pdf_path}")
    print(f"Preview grid -> {preview_path}")
    print(f"Quality report -> {rep_path} (passed={quality['passed']}, highlight_ratio={quality['highlight_ratio']:.2%})")
    return 0 if quality["passed"] else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Professional Digital Notes Engine CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_an = sub.add_parser("analyze", help="Analyze source Markdown/text material")
    p_an.add_argument("--input", required=True)

    p_gen = sub.add_parser("generate", help="Generate professional A4 PDF and 300-DPI PNG notes")
    p_gen.add_argument("--input", required=True, help="Path to Markdown (.md) or JSON (.json) notes file")
    p_gen.add_argument("--subject", default="Academic Subject")
    p_gen.add_argument("--course-code", default="")
    p_gen.add_argument("--branch", default="")
    p_gen.add_argument("--year", default="")
    p_gen.add_argument("--semester", default="")
    p_gen.add_argument("--unit-no", default="")
    p_gen.add_argument("--unit-title", default="Unit Notes")
    p_gen.add_argument("--topic", default="")
    p_gen.add_argument("--theme", choices=["academic-classic", "smart-revision", "technical-engineering", "academy-publication"], default="academy-publication")
    p_gen.add_argument("--output-name", default="digital_notes")
    p_gen.add_argument("--overwrite", action="store_true")
    p_gen.add_argument("--demo", action="store_true")
    p_gen.add_argument("--institute", default="")
    p_gen.add_argument("--doc-title", default="")

    p_val = sub.add_parser("validate", help="Validate a generated quality report JSON")
    p_val.add_argument("--report", required=True)

    args = parser.parse_args()
    if args.command == "analyze":
        txt = Path(args.input).read_text(encoding="utf-8")
        print(json.dumps(analyze_markdown_source(txt), indent=2))
        return 0
    if args.command == "generate":
        return run_pipeline(
            input_path=Path(args.input),
            subject_name=args.subject,
            unit_title=args.unit_title,
            output_name=args.output_name,
            course_code=args.course_code,
            branch=args.branch,
            academic_year=args.year,
            semester=args.semester,
            unit_number=args.unit_no,
            topic=args.topic,
            theme=args.theme,
            overwrite=args.overwrite,
            is_demo=args.demo,
            institute_name=args.institute,
            document_title=args.doc_title,
        )
    if args.command == "validate":
        rep = json.loads(Path(args.report).read_text(encoding="utf-8"))
        print(json.dumps(rep.get("quality", {}), indent=2))
        return 0 if rep.get("quality", {}).get("passed") else 1
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
