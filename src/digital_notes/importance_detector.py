"""Content importance and semantic classification detector."""

from __future__ import annotations

import re
from typing import Literal, Optional, Tuple

BoxKind = Literal["definition_box", "exam_point_box", "remember_box", "warning_box", "example_box"]


def detect_callout_type(text: str, provenance: str = "source") -> Optional[Tuple[BoxKind, str]]:
    """Detect whether a paragraph represents a definition, warning, example, or exam point."""
    s = text.strip()
    low = s.lower()
    if re.match(r"^(\*\*)?(definition|formal definition|key definition)\s*[:\-]", low):
        return ("definition_box", "Definition")
    if re.match(r"^(\*\*)?(warning|caution|common mistake|pitfall)\s*[:\-]", low):
        return ("warning_box", "Warning / Common Mistake")
    if re.match(r"^(\*\*)?(remember|key takeaway|note)\s*[:\-]", low):
        return ("remember_box", "Remember")
    if re.match(r"^(\*\*)?(example\s*\d*|worked example|solved example)\s*[:\-]", low):
        return ("example_box", "Worked Example")
    if re.match(r"^(\*\*)?(important for exam|exam tip|exam point)\s*[:\-]", low):
        if provenance == "verified_exam":
            return ("exam_point_box", "IMPORTANT FOR EXAM (Verified)")
        return ("remember_box", "Important Concept")
    return None
