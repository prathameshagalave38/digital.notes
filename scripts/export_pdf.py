"""Export HTML file to A4 PDF."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from digital_notes.pdf_exporter import export_html_to_pdf

if __name__ == "__main__":
    html_file = Path(sys.argv[1])
    slug = sys.argv[2] if len(sys.argv) > 2 else html_file.stem
    print("Exported PDF:", export_html_to_pdf(html_file.read_text(encoding="utf-8"), slug, overwrite=True, root=ROOT))
