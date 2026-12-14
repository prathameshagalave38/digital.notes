import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from digital_notes import ContentBlock, DocumentMetadata, NotesDocument
from digital_notes.html_renderer import render_document_html
from digital_notes.pdf_exporter import export_html_to_pdf
from digital_notes.png_exporter import export_pdf_to_pngs
from digital_notes.quality_checker import check_document_quality


def test_quality_checker_passes_valid_doc():
    doc = NotesDocument(
        metadata=DocumentMetadata(subject_name="Quality Test", unit_title="Unit 1", is_demonstration=True),
        sections=[ContentBlock(block_type="paragraph", text="Clean readable text with ==one highlight==.")],
    )
    html_str, hl_stats = render_document_html(doc, root=ROOT)
    pdf_path = export_html_to_pdf(html_str, "pytest_quality_test", overwrite=True, root=ROOT)
    pngs = export_pdf_to_pngs(pdf_path, "pytest_quality_test", dpi=300, overwrite=True, root=ROOT)
    q = check_document_quality(pdf_path, pngs, hl_stats)
    assert q["passed"] is True
    assert q["page_count"] == 1
    assert q["png_checks"][0]["width_px"] >= 2400
