import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from digital_notes import ContentBlock, DocumentMetadata, NotesDocument
from digital_notes.html_renderer import render_document_html
from digital_notes.pdf_exporter import export_html_to_pdf
from digital_notes.png_exporter import export_pdf_to_pngs


def test_pdf_and_png_export():
    doc = NotesDocument(
        metadata=DocumentMetadata(subject_name="Test Subject", unit_title="Test Unit", is_demonstration=True),
        overview="Test overview paragraph.",
        sections=[ContentBlock(block_type="paragraph", text="Sample body content for export test.")],
    )
    html_str, _ = render_document_html(doc, root=ROOT)
    pdf_path = export_html_to_pdf(html_str, "pytest_export_test", overwrite=True, root=ROOT)
    assert pdf_path.exists() and pdf_path.stat().st_size > 2000
    pngs = export_pdf_to_pngs(pdf_path, "pytest_export_test", dpi=300, overwrite=True, root=ROOT)
    assert len(pngs) == 1 and pngs[0].exists()
