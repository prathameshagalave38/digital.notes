"""Render NotesDocument JSON to HTML."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from digital_notes.document_validator import validate_notes_document
from digital_notes.html_renderer import render_document_html

if __name__ == "__main__":
    doc = validate_notes_document(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")))
    html_str, _ = render_document_html(doc, root=ROOT)
    out = Path(sys.argv[2])
    out.write_text(html_str, encoding="utf-8")
    print("Rendered HTML:", out)
