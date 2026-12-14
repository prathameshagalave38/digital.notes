"""Export PDF pages to 300-DPI PNGs."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from digital_notes.png_exporter import export_pdf_to_pngs

if __name__ == "__main__":
    pdf_file = Path(sys.argv[1])
    slug = sys.argv[2] if len(sys.argv) > 2 else pdf_file.stem
    pages = export_pdf_to_pngs(pdf_file, slug, overwrite=True, root=ROOT)
    print(f"Exported {len(pages)} PNG page(s)")
