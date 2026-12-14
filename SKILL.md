---
name: professional-digital-notes-engine
description: Converts academic study material, syllabi, programming topics, and MSBTE questions into textbook-quality A4 PDF and 300-DPI PNG digital notes with vector-typeset mathematics, complete verified code, mark-wise answers, intelligent SVG diagrams, and smart semantic highlighting.
---

# Professional Digital Notes Engine

A modular, CPU-friendly Python document-composition skill that transforms academic source material into clean, print-ready, textbook-grade English study notes exported as multi-page A4 PDFs and 300-DPI PNGs.

## When to Activate
Activate this skill when the user asks to:
- Create digital notes or academic study notes
- Convert study material (text, Markdown, PDF, syllabus) into structured notes
- Create MSBTE notes, unit-wise notes, mark-wise Q&A (2/4/6 marks), or exam-oriented revision notes
- Create programming or mathematical notes with typeset formulas, complete executable code, tables, and diagrams
- Generate PDF/PNG study material with clean typography

## Skill Root & Environment
All paths below are relative to the skill root (`D:\AI-Skills\professional-digital-notes-engine\`):
- Python interpreter: `.venv\Scripts\python.exe`
- Main CLI: `scripts/main.py`
- Library: `src/digital_notes/`
  - `math_formula_engine.py` — Vector SVG formula typesetting (Matplotlib Mathtext + STIX fonts) & matrix HTML/CSS rendering
  - `programming_notes_engine.py` — Pygments syntax-highlighted code cards, line numbers, sample input/output cards, Python execution verification
  - `msbte_answer_engine.py` — 2/4/6-mark answer standards, command-word intelligence, PYQ vs Practice tagging, depth auditing
  - `academic_diagram_engine.py` — Multi-type SVG diagrams (`flowchart`, `architecture`, `tree`, `memory_layout`, `math_graph`) & coverage auditing
  - `academic_pdf_design_system.py` — Vector A4 page border system, dynamic 3-column headers/footers, Table of Contents extraction, and 5-level typography hierarchy
- Configurations: `config/settings.json`, `config/design-system.json`, `config/typography.json`, `config/color-palette.json`, `config/a4-layout.json`, `config/highlighting-rules.json`, `config/export-settings.json`

## Supported Themes
- `academy-publication` (Default): Classic Cambria/Georgia serif textbook layout with 1pt black page borders, centered crimson section banners, flat inline definitions/notes, 1px black table grids, unboxed centered diagrams (`Fig:` captions), right-aligned `[Marks | PYQ]` question tags, and 3-column crimson footers.
- `academic-classic`: White paper, dark navy headings, near-black body text, restrained blue accents.
- `smart-revision`: High-clarity revision layout with yellow key-point highlights and blue concept callouts.
- `technical-engineering`: Structured engineering documentation with code blocks, formulas, tables, and diagrams.

## Core Engines & Authoring Standards

### 1. Mathematical Formula Rendering (`math_formula_engine`)
- Never leave important formulas as plain programming text (e.g., `x = (-b +- sqrt(b^2 - 4ac))/2a`).
- Use `$$ ... $$` or fenced ```` ```formula ```` blocks. Supported metadata inside ```` ```formula ````:
  - `name:`, `expr:`, `variables:` (`;` separated), `units:`, `conditions:`, `example:`.
- Supports fractions (`\frac{a}{b}`), roots (`\sqrt{...}`), superscripts/subscripts, integrals (`\int`), summations (`\sum`), products (`\prod`), limits (`\lim`), Greek letters, matrices (`\begin{bmatrix}...\end{bmatrix}`), and multi-line derivations (`\\`).
- Every formula is validated by `validate_formula_expr` before PDF export.

### 2. Complete Programming & Coding Notes (`programming_notes_engine`)
- For programming topics requiring code, follow the structured progression where relevant: Definition, Purpose, Working Principle, Syntax & Explanation, Step-by-Step Execution, Algorithm/Flowchart, **Complete Final Program**, Sample Input, **Expected/Verified Output**, Output Explanation, Common Errors, and Exam Questions.
- **Complete Final Code is mandatory**: Never stop at pseudocode or partial snippets when a topic requires a working program. Include all imports, functions, and proper indentation in the exact requested language (`python`, `c`, `cpp`, `java`, `javascript`, `sql`, etc.).
- Always pair every complete program with a ```` ```output ```` (or ```` ```sample-input ````) fenced block. When Python execution is available, run `verify_python_code` to capture actual output; otherwise label clearly as Expected Output and never invent execution results.

### 3. MSBTE Mark-Wise Question & Answer Engine (`msbte_answer_engine`)
- Format MSBTE questions as headings: `### Q1. [2 Marks] [Practice Question] Define ...` or `### Q2. [6 Marks] [PYQ Summer 2024] Draw and explain ...`.
- Respect mark-category depth:
  - **2 Marks**: Direct, accurate definition/explanation + 2 technical points or small example.
  - **4 Marks**: Definition/intro + 3–5 explained technical points + example, syntax, formula, or small diagram.
  - **6 Marks**: Introduction + 5–8 detailed points + step-by-step working + diagram/table/formula/example + advantages/applications/conclusion. Never reduce a 6-mark answer to 3–4 generic lines.
- Match the command word (`Define`, `Explain`, `Describe`, `Differentiate` → table, `Draw and Explain` → diagram, `Write a Program` → complete code + output, `Calculate` → formula + substitution + result).
- Distinguish verified PYQs from practice questions; never fabricate official MSBTE marking schemes.

### 4. Intelligent Academic Diagram Engine (`academic_diagram_engine`)
- Analyze every topic and include clean, textbook-grade diagrams wherever they materially aid understanding or exam answers.
- Use fenced ```` ```diagram ```` JSON blocks with `"type"`:
  - `"flowchart"`: `{"type": "flowchart", "title": "...", "direction": "horizontal"|"vertical", "nodes": [...], "caption": "...", "explanation": "..."}`
  - `"architecture"`: `{"type": "architecture", "title": "...", "layers": [{"name": "...", "blocks": [...]}], "caption": "...", "explanation": "..."}`
  - `"tree"`: `{"type": "tree", "title": "...", "root": "...", "children": [...], "caption": "...", "explanation": "..."}`
  - `"memory_layout"`: `{"type": "memory_layout", "title": "...", "cells": [{"address": "0x00", "value": "10"}], "caption": "...", "explanation": "..."}`
  - `"math_graph"`: `{"type": "math_graph", "title": "...", "function": "x**2", "xmin": -5, "xmax": 5, "xlabel": "x", "ylabel": "y", "caption": "...", "explanation": "..."}`
- Always include a title/caption and an `explanation` of components and flow. Keep SVG width `<= 640px`.

### 5. Professional Academic PDF Design System (`academic_pdf_design_system`)
- **Page Border System**: Every A4 page renders a crisp vector frame (`@page` border configured in `config/a4-layout.json`) with balanced inner padding so borders never overlap text, diagrams, formulas, or headers/footers.
- **Dynamic Headers & 3-Column Footers**:
  - Header (omitted on page 1): Top-left `[INSTITUTE / BOARD | BRANCH]` and top-right `[SUBJECT — UNIT]`.
  - Footer (all pages, below the bottom page border): Bottom-left `[DOCUMENT TITLE / SUBJECT]`, bottom-center `[COURSE CODE (Unit N)]`, bottom-right `Page X of Y`.
  - Optional CLI flags: `--institute "<Name>"` and `--doc-title "<Title>"`. Empty fields are omitted cleanly so unresolved placeholders never appear.
- **5-Level Typography & Table of Contents**: Automatic opening Table of Contents when >= 2 major sections exist, paired with 5-level heading hierarchy and `break-inside: avoid` rules for tables, formulas, code cards, and diagrams.

## Smart Highlighting Markup
- `**term**` — Bold for technical terms, formula names, and key processes.
- `__phrase__` — Selective underline for core definition phrases and formula conditions.
- `==point==` — Subtle yellow highlight for high-yield exam points (kept `<= 15%` of body text).
- `[[concept]]` — Light blue highlight for key concepts and distinctions.
- `!!warning!!` — Red emphasis for common mistakes, pitfalls, and critical conditions.
- Prefixed callouts: `Definition: ...`, `Remember: ...`, `Warning: ...`, `Example: ...`, `Important for Exam: ...`.

## Standard Workflow
1. **Collect Metadata & Source**: Identify Subject, Course Code, Branch, Year, Semester, Unit, Topic, and source material.
2. **Analyze Source**:
   ```powershell
   .\.venv\Scripts\python.exe scripts/main.py analyze --input input/content/<source>.md
   ```
3. **Structure & Author Content**: Preserve source terminology and facts; separate source-derived points from supplementary explanations; never fabricate exam frequency or official marking schemes.
4. **Generate A4 PDF, 300-DPI PNGs, Preview & Quality Report**:
   ```powershell
   .\.venv\Scripts\python.exe scripts/main.py generate --input <notes.md> --subject "<Subject>" --course-code "<Code>" --branch "<Branch>" --year "<Year>" --semester "<Sem>" --unit-no "<N>" --unit-title "<Unit>" --topic "<Topic>" --theme academy-publication --output-name "<slug>"
   ```
5. **Validate & Visually Inspect**:
   ```powershell
   .\.venv\Scripts\python.exe scripts/main.py validate --report output/reports/<slug>_report.json
   ```
   Review `engine_audits` (formulas, programming, diagrams, msbte_qa) and visually inspect the generated PNG pages or `output/previews/<slug>_preview.png` before declaring completion.

## Troubleshooting
- **Browser not found**: Install Google Chrome or Microsoft Edge on Windows; `pdf_exporter.py` locates them automatically.
- **Highlight ratio warning**: Reduce `==...==` / `[[...]]` / `!!...!!` spans so highlighted text stays under 15% of body content.
- **Empty or clipped pages**: Ensure tables and SVG diagrams fit A4 portrait width (`<= 640px` viewBox width).
