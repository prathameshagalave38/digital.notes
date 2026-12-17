"""Complete Programming and Coding Notes Engine.

Provides Pygments-based syntax highlighting, line numbers, language/output
badges, Python execution verification, and completeness auditing.
"""

from __future__ import annotations

import html
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Optional

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import TextLexer, get_lexer_by_name


_OUTPUT_LANGS = {"output", "expected-output", "verified-output", "sample-input", "console", "stdout"}

_LANG_LABELS = {
    "python": "Python",
    "py": "Python",
    "c": "C",
    "cpp": "C++",
    "c++": "C++",
    "java": "Java",
    "javascript": "JavaScript",
    "js": "JavaScript",
    "sql": "SQL",
    "html": "HTML",
    "css": "CSS",
    "bash": "Bash",
    "powershell": "PowerShell",
    "asm": "Assembly (8085/8086/8051)",
    "nasm": "Assembly",
    "gcode": "CNC G-Code",
    "nc": "CNC G-Code",
    "ladder": "PLC Ladder Logic",
    "output": "Expected Output",
    "expected-output": "Expected Output",
    "verified-output": "Verified Output",
    "sample-input": "Sample Input",
    "console": "Console Output",
    "stdout": "Program Output",
    "text": "Text",
}


def render_code_block_html(
    code: str,
    language: str = "text",
    title: str = "",
    line_numbers: bool = True,
) -> str:
    """Render a syntax-highlighted code block or sample input/output card."""
    lang_key = (language or "text").strip().lower()
    label = title or _LANG_LABELS.get(lang_key, lang_key.upper() if lang_key else "Code")
    clean_code = code.rstrip("\n")

    if lang_key in _OUTPUT_LANGS:
        escaped = html.escape(clean_code)
        return (
            '<div class="output-card">'
            f'<div class="output-card-header">{html.escape(label)}</div>'
            f'<pre class="output-card-body">{escaped}</pre>'
            "</div>"
        )

    try:
        lexer = get_lexer_by_name(lang_key, stripall=False)
    except Exception:
        lexer = TextLexer(stripall=False)

    formatter = HtmlFormatter(
        noclasses=True,
        nowrap=True,
        style="default",
    )
    lines = clean_code.splitlines() or [""]
    show_ln = line_numbers and len(lines) >= 2 and lang_key not in ("text", "")

    highlighted_lines: List[str] = []
    for idx, line in enumerate(lines, start=1):
        hl_line = highlight(line, lexer, formatter).rstrip("\n")
        if not hl_line:
            hl_line = "&nbsp;"
        if show_ln:
            highlighted_lines.append(
                f'<div class="code-line"><span class="code-ln">{idx}</span>'
                f'<span class="code-src">{hl_line}</span></div>'
            )
        else:
            highlighted_lines.append(f'<div class="code-line"><span class="code-src">{hl_line}</span></div>')

    return (
        '<div class="code-card">'
        f'<div class="code-card-header"><span class="code-lang-badge">{html.escape(label)}</span></div>'
        f'<div class="code-card-body">{"".join(highlighted_lines)}</div>'
        "</div>"
    )


def verify_python_code(code: str, stdin_data: str = "", timeout: int = 5) -> Dict[str, Any]:
    """Execute a complete Python program in a temporary file and capture actual output."""
    with tempfile.TemporaryDirectory() as tmp:
        script_path = Path(tmp) / "program.py"
        script_path.write_text(code, encoding="utf-8")
        try:
            proc = subprocess.run(
                [sys.executable, str(script_path)],
                input=stdin_data,
                text=True,
                capture_output=True,
                timeout=timeout,
            )
            return {
                "executed": True,
                "success": proc.returncode == 0,
                "returncode": proc.returncode,
                "stdout": proc.stdout.rstrip("\n"),
                "stderr": proc.stderr.rstrip("\n"),
            }
        except subprocess.TimeoutExpired:
            return {
                "executed": True,
                "success": False,
                "returncode": -1,
                "stdout": "",
                "stderr": f"Execution timed out after {timeout}s.",
            }
        except Exception as exc:
            return {
                "executed": False,
                "success": False,
                "returncode": -1,
                "stdout": "",
                "stderr": str(exc),
            }


def audit_programming_blocks(blocks: List[Any]) -> Dict[str, Any]:
    """Check whether programming sections include complete code and expected/verified output."""
    code_blocks = [b for b in blocks if getattr(b, "block_type", "") == "code_block"]
    program_blocks = [
        b for b in code_blocks if (getattr(b, "language", "") or "text").lower() not in _OUTPUT_LANGS | {"text", ""}
    ]
    output_blocks = [
        b for b in code_blocks if (getattr(b, "language", "") or "").lower() in _OUTPUT_LANGS
    ]
    warnings: List[str] = []
    if program_blocks and not output_blocks:
        warnings.append("Programming code block(s) found without a corresponding Expected/Verified Output block.")
    return {
        "program_block_count": len(program_blocks),
        "output_block_count": len(output_blocks),
        "warnings": warnings,
    }
