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
  - `academic_diagram_engine.py` & `branch_diagrams.py` — Multi-branch SVG/Matplotlib diagrams (`flowchart`, `architecture`, `tree`, `memory_layout`, `math_graph`, `cycle`, `waveform`, `pv_ts_cycle`, `sfd_bmd`, `stress_strain`, `soil_phase`, `rcc_section`, `cpm_pert`, `register_bits`, `er_diagram`, `uml_class`, `packet_header`, `neural_network`, `pfd`, `optics_ray`, `circuit`, `logic_gate`)
  - `numerical_solver_engine.py` — Structured engineering numericals (`Given -> Formula -> Substitution -> Result + SI Units -> Check`)
  - `syllabus_pyq_verifier.py` — 100% syllabus topic & collected PYQ coverage verification
  - `content_depth_engine.py` — Weightage-driven (`--unit-marks`) & topic-importance depth scaling and auditing
  - `msbte_compliance_auditor.py` — 100-point 5-pillar MSBTE strict compliance audit (`overall_score`, `grade`, `action_items`)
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
- Respect mark-category depth (**2x Comprehensive Standard**):
  - **2 Marks (`>= 36 words`)**: Direct, accurate definition + 2–4 well-explained technical points and a brief example.
  - **4 Marks (`>= 130 words`)**: Detailed definition/intro + 4–6 thoroughly explained technical points + example, syntax, formula, table, or small diagram.
  - **6 Marks (`>= 280 words`)**: Comprehensive introduction + 6–10 detailed points + step-by-step working + diagram/table/formula/example + advantages/applications + conclusion. Never reduce a 6-mark answer to brief stubs.
- Match the command word (`Define`, `Explain`, `Describe`, `Differentiate` → table, `Draw and Explain` → diagram, `Write a Program` → complete code + output, `Calculate` → formula + substitution + result).
- Distinguish verified PYQs from practice questions; never fabricate official MSBTE marking schemes.

### 4. Intelligent Academic Diagram & Real Internet Image Engine (`academic_diagram_engine`)
- **Mandatory Real, Clean, Unbranded Internet Images ONLY (`![caption](path)`):**
  1. **NO AI-generated or synthetic ```` ```diagram ```` blocks in final notes:** Always search the internet / browser / Wikimedia Commons / open-license textbook & engineering repositories to find **authentic, crisp, real-world diagrams, flowcharts, schematics, and photos** for every diagram-worthy topic.
  2. **Strict No-Watermark, No-Logo & No-Brand-Name Policy:** NEVER use any image that contains a website watermark, stock-photo overlay, channel/brand logo, or publisher name. Inspect every downloaded image visually before embedding; crop out old textbook figure captions or reject and replace any branded image.
  3. **High Diagram Quantity (Topic-by-Topic + Inside Q&A Answers):** Include diagrams wherever a topic, subtopic, flowchart, or **MSBTE 4-Mark / 6-Mark Q&A answer** benefits visually—never omit a diagram in an exam answer that requires a sketch/flowchart.
  4. **Download & Embed Locally:** Save verified clean images into `input/assets/<course_slug>/` (PNG/JPG/SVG) and embed them directly in Markdown using `![Figure X.Y: Clear Academic Caption](input/assets/<course_slug>/diagram_name.png)`.
- Always include a clear academic caption and component/flow explanation alongside every diagram.

### 5. Branch & Subject Playbooks (All Engineering Branches)
Automatically adapt structure, diagrams, tables, and numericals based on `--branch` and `--subject`:
- **`CO / IF / AI / DS` (Computer / IT / AI):** Algorithm + Flowchart + Complete Verified Code + Output + `er_diagram` / `uml_class` / `packet_header` / `neural_network` + MSBTE Q&A.
- **`EE / EP` (Electrical):** Principle + `circuit` / `waveform` (AC/3-phase) / SLD + ```` ```numerical ```` (`Given -> Formula -> Substitution -> Result + SI Units`).
- **`EJ / ET / EN` (Electronics / ENTC):** `logic_gate` / `register_bits` / `waveform` (digital timing, AM/FM) + Truth Table + ```` ```kmap ```` + `asm` / `c` code.
- **`ME / AE / MK` (Mechanical / Auto):** Working Principle + `pv_ts_cycle` / `sfd_bmd` / `stress_strain` + ```` ```numerical ```` (with FOS & Design Check) + `gcode` where relevant.
- **`CE / CR` (Civil):** Theory/Verified IS Code + `soil_phase` / `rcc_section` / `sfd_bmd` / `cpm_pert` + ```` ```survey-table ```` (with Arithmetic Check) / BBS table.
- **`CH / BSC / EGG / MAN` (Chemical & Sciences):** Balanced reactions (`\xrightarrow`, `\rightleftharpoons`) + `pfd` / `cycle` / `optics_ray` + Material Balance / BEP / Projections.

### 6. Syllabus & Collected PYQ Frequency Analysis (`syllabus_pyq_verifier`)
- When syllabus or collected PYQ files exist (`input/syllabus/`, `input/pyqs/`, or `d:\ALL DIPLOMA MSBTE\...\Previous Year\`), ALWAYS extract and inspect all previous year question papers first and pass `--syllabus <path>` and `--pyqs <path>` to `scripts/main.py generate`.
- **PYQ-Frequency Driven Depth & IMP Marking:** Count which topics and question styles appear repeatedly in MSBTE PYQs. Flag high-frequency PYQ topics as high-importance (`[IMP — Asked in MSBTE PYQ]`) and expand them with maximum conceptual depth, solved examples, comparison tables, and exam-ready diagrams both in the main topic section and inside the Q&A answers.
- Verify 100% syllabus topic/TLO coverage and exact `[Marks | PYQ Session]` alignment without ever fabricating exam frequency or official marking schemes.

### 7. Weightage-Driven & Topic-Importance Content Depth (`content_depth_engine` — 2x Standard)
- **Scale total content depth by Unit Marks Weightage (`--unit-marks <N>`):**
  - **Tier 1 (`<= 10 Marks`):** Focused 2x depth (`>= 1,900 words`, `>= 4` worked examples/numericals/code blocks, `>= 4` diagrams, `>= 2` tables, `>= 8` Q&As).
  - **Tier 2 (`11–16 Marks`):** Detailed 2x depth (`>= 3,000 words`, `>= 6` worked examples/numericals/code blocks, `>= 6` diagrams, `>= 4` tables, `>= 12` Q&As).
  - **Tier 3 (`>= 17 Marks`):** Deep comprehensive 2x depth (`>= 4,800 words`, `>= 10` worked examples/numericals/code blocks, `>= 8` diagrams, `>= 6` tables, `>= 16` Q&As).
- **Mandatory Deep Concept Explanation Rule:** Every single concept—not just headings—must be explained in full textbook detail: **Definition → Physical/Engineering Principle → Step-by-Step Mechanism → Concrete Worked Example → Advantages/Limitations/Applications**. Never leave concepts as 1-line bullet stubs.
- **Clean Textbook Presentation Rules:**
  - Every major topic (`## ...` inside chapter content) automatically starts on a **new page**.
  - Never print internal audit labels like `2x Tier 1 Bank`, `Tier 2`, or `Theme:` in visible document headings or metadata.
  - Inspect `engine_audits["msbte_compliance_audit"]` in the generated JSON report (`overall_score >= 82`, `grade: A/A+`, `compliant: true`) before final delivery.
- **Scale per-topic detail by MSBTE Importance & Bloom's Level (`R / U / A`):**
  - **High-Importance / `A-Level` / Repeated PYQ Topics:** Provide deep multi-part coverage — Definition, Working Principle / Mechanism, Step-by-Step Explanation, Formula / Numerical / Complete Code, Real-World Worked Example, Comparison Table, Vector Diagram, Common Mistakes (`Warning:`), and 4M/6M Q&A.
  - **Medium-Importance / `U-Level` Topics:** Clear definition, 4–6 explained points, and a concrete example or comparison table.
  - **Recall / `R-Level` Topics:** Crisp, accurate definition and essential factual points without padding.
- **Never pad with filler:** Increase depth strictly with genuine technical explanations, step-by-step mechanisms, real numerical/code examples, and exam-ready diagrams.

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
4. **Generate A4 PDF & Quality Report (PNGs skipped by default; pass `--with-png` only if PNGs are requested)**:
   ```powershell
   .\.venv\Scripts\python.exe scripts/main.py generate --input <notes.md> --subject "<Subject>" --course-code "<Code>" --branch "<Branch>" --year "<Year>" --semester "<Sem>" --unit-no "<N>" --unit-title "<Unit>" --topic "<Topic>" --theme academy-publication --output-name "<slug>"
   ```
5. **Validate**:
   ```powershell
   .\.venv\Scripts\python.exe scripts/main.py validate --report output/reports/<slug>_report.json
   ```
   Review `engine_audits` (formulas, programming, diagrams, msbte_qa, numericals, syllabus_pyq) before declaring completion.

## Troubleshooting
- **Browser not found**: Install Google Chrome or Microsoft Edge on Windows; `pdf_exporter.py` locates them automatically.
- **Highlight ratio warning**: Reduce `==...==` / `[[...]]` / `!!...!!` spans so highlighted text stays under 15% of body content.
- **Empty or clipped pages**: Ensure tables and SVG diagrams fit A4 portrait width (`<= 640px` viewBox width).
