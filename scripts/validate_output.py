"""Validate a quality report JSON."""
import json
import sys
from pathlib import Path

if __name__ == "__main__":
    rep = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    q = rep.get("quality", {})
    print(json.dumps(q, indent=2))
    raise SystemExit(0 if q.get("passed") else 1)
