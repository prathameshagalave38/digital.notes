"""Technical terminology extraction and consistency manager."""

from __future__ import annotations

import re
from typing import Dict, List


def extract_technical_terms(text: str) -> List[str]:
    """Identify capitalized multi-word terms, acronyms, and bolded terminology."""
    terms = set()
    for m in re.finditer(r"\*\*([^*]{2,60})\*\*", text):
        terms.add(m.group(1).strip())
    for m in re.finditer(r"\b([A-Z]{2,8})\b", text):
        terms.add(m.group(1))
    return sorted(terms)


def normalize_terminology(text: str, glossary: Dict[str, str] | None = None) -> str:
    """Apply consistent spelling/casing from an optional glossary."""
    if not glossary:
        return text
    out = text
    for src, target in glossary.items():
        out = re.sub(rf"\b{re.escape(src)}\b", target, out)
    return out
