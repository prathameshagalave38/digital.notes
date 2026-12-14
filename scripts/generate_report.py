"""Generate standalone quality report from existing PDF and PNGs."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from digital_notes.document_validator import write_quality_report
from digital_notes.quality_checker import check_document_quality

if __name__ == "__main__":
    slug = sys.argv[1]
    pdf_p = ROOT / "output" / "pdf" / f"{slug}.pdf"
    pngs = sorted((ROOT / "output" / "png").glob(f"{slug}_page_*.png"))
    q = check_document_quality(pdf_p, pngs, {"overall_highlight_ratio": 0.0})
    print("Report:", write_quality_report(slug, pdf_p, pngs, None, q, root=ROOT))
