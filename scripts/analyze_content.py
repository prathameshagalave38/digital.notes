"""Standalone content analysis script."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from digital_notes.content_analyzer import analyze_markdown_source

if __name__ == "__main__":
    p = Path(sys.argv[1])
    print(json.dumps(analyze_markdown_source(p.read_text(encoding="utf-8")), indent=2))
