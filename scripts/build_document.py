"""Build validated NotesDocument JSON from Markdown."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from digital_notes import DocumentMetadata
from digital_notes.content_structurer import structure_markdown_to_document

if __name__ == "__main__":
    src = Path(sys.argv[1])
    out = Path(sys.argv[2])
    doc = structure_markdown_to_document(src.read_text(encoding="utf-8"), DocumentMetadata(subject_name=src.stem))
    out.write_text(doc.model_dump_json(indent=2), encoding="utf-8")
    print("Built:", out)
