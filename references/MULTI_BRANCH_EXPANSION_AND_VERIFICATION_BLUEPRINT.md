# Multi-Branch Expansion, Syllabus/PYQ Verification & AI Implementation Blueprint

> **Skill Root:** `D:\AI-Skills\professional-digital-notes-engine\`  
> **Document Type:** Master Analysis, Verification Specification & Implementation Prompt Guide *(Analysis Only — No Code Modified)*

---

## 1. Executive Summary

The `professional-digital-notes-engine` skill currently excels at **Computer Engineering (`CO`), Information Technology (`IF`), and Basic Mathematics (`BMS`)** with four specialized engines (`math_formula_engine.py`, `programming_notes_engine.py`, `msbte_answer_engine.py`, `academic_diagram_engine.py`) and the `academy-publication` textbook PDF design system.

To make this skill **universally production-grade across ALL MSBTE / Polytechnic / Engineering branches**, this blueprint provides:
1. A **complete branch-by-branch & subject-by-subject audit** (ensuring zero branches or subjects are missed).
2. Exact **missing diagram types, notations, tables, and numerical formats** per branch.
3. A **Syllabus + Collected PYQ + Content Accuracy Verification Framework** (using your collected previous-year question papers).
4. **Detailed technical instructions AND ready-to-use AI prompts** for every single requirement so you can upgrade the skill step-by-step whenever you are ready.

---

## 2. Complete Branch & Subject Coverage Audit (All Branches Checked)

| Branch Code | Branch Name | Core Subjects Covered in Audit | Current Status |
| :--- | :--- | :--- | :--- |
| **`CO` / `IF` / `AI` / `DS`** | Computer, IT, AI & ML, Data Science | C, C++, Python, Java, DBMS, OSY, SEN, STE, CN/DCC, NIS, WPD, MAD, ML/AI | **85% Ready** *(Needs ER/UML/DFD/Subnet/NN diagrams + Test-case tables)* |
| **`EE` / `EP`** | Electrical & Power Engineering | BEE, AC Circuits, DC Machines & Transformers, Power Systems, Switchgear & Protection, Power Electronics, Estimation | **35% Ready** *(Needs Circuit, Phasor, Waveform, SLD, Wiring diagrams + SI-unit numerical solver)* |
| **`EJ` / `ET` / `EN` / `EC`** | Electronics, ENTC, Instrumentation | Basic Electronics, Digital Techniques (DTE), Analog Circuits, 8085/8086/8051, Communication Systems, VLSI, Embedded, Measurements | **35% Ready** *(Needs Logic Gates, K-Maps, Truth Tables, Timing/Modulation plots, Pinouts, ASM/Embedded C)* |
| **`ME` / `AE` / `PG` / `MK`** | Mechanical, Automobile, Production, Mechatronics | Engineering Mechanics, SOM, Thermodynamics, FMHM, TOM, Manufacturing, Machine Design, RAC, Metrology, CNC, Hydraulics & Pneumatics | **30% Ready** *(Needs P-V/T-S cycles, FBD, SFD/BMD, Stress-Strain, Gears/Pneumatics, CNC G-Code)* |
| **`CE` / `CR`** | Civil & Rural Engineering | Surveying, MOS, Concrete Tech, Building Construction, Hydraulics, Geotech, Steel & RCC Design, Highway/Railway, PHE, Estimating, CPM/PERT | **30% Ready** *(Needs Survey Field-Book + Arithmetic Check, BBS, 3-Phase Soil, RCC Sections, CPM/PERT)* |
| **`CH` / `PS` / `TX` / `ML`** | Chemical, Plastic, Textile, Metallurgy | Process Calculations, Fluid/Heat/Mass Transfer, Reaction Engineering, Material/Energy Balance, Phase Diagrams | **25% Ready** *(Needs PFD/P&ID symbols, Stoichiometry/Reaction arrows, Phase Diagrams, Balance tables)* |
| **`BMS` / `BSC` / `ENG` / `EGG` / `MAN` / `ICT`** | First-Year Common & Management | Basic Math, Applied Physics, Applied Chemistry, English, Engineering Graphics, Management, Entrepreneurship | **55% Ready** *(Math ready; needs Physics Ray/Band diagrams, Chemistry cells, EGG projections, BEP/CPM)* |

---

## 3. Detailed Branch-by-Branch Gap Analysis

### 3.1 Computer, IT, AI & ML, Data Science (`CO`, `IF`, `AI`, `DS`)
Even though `CO` is our strongest branch, several non-coding CS/IT subjects need specialized visual & tabular blocks:
- **DBMS / SQL:** Entity-Relationship (**ER**) diagrams (rectangles, ovals, diamonds, `1:1`, `1:N`, `M:N` cardinality), Relational Schema arrows, Normalization progression (`UNF → 1NF → 2NF → 3NF → BCNF`), SQL query + tabular output.
- **Software Engineering & Testing (`SEN`, `STE`):** **DFD** (Level 0 Context, Level 1), **UML** (Use Case, Class, Sequence, Activity diagrams), and **Software Test Case Tables** (`TC_ID | Module | Precondition | Input | Expected Output | Actual Output | Status`).
- **Computer Networks & Security (`CN`, `DCC`, `NIS`):** Packet/Frame header **bit-layout diagrams** (IPv4, TCP, UDP, Ethernet), **Subnetting calculation tables** (Network ID, Broadcast, First/Last Host, Mask), Star/Mesh/Ring/Bus topology SVGs, Symmetric vs Asymmetric crypto flow.
- **AI / ML / Data Science (`AIM`, `ML`, `DS`):** **Neural Network / Perceptron** layer diagrams, **Confusion Matrix** ($TP, FP, FN, TN$ + Precision/Recall/F1 formulas), Decision Tree splits, Gradient Descent / Activation plots (`ReLU`, `Sigmoid`, `Tanh`).
- **Mobile & Web (`MAD`, `WPD`):** Activity/Component **Lifecycle state diagrams**, UI layout wireframes, REST API request/response blocks.

### 3.2 Electrical Engineering (`EE`, `EP`)
- **Missing Diagrams:**
  - **Circuit Schematics (SVG):** Series/Parallel RLC, Star-Delta ($\text{Y}-\Delta$), Single-Phase & 3-Phase Transformer equivalent circuits, DC Shunt/Series/Compound motor wiring, Bridge Rectifier, SCR/Triac circuits.
  - **Phasor Diagrams:** Voltage/Current phase angle ($\phi$) for R, L, C, RL, RC, RLC, and Transformer no-load/on-load phasors.
  - **AC & Power Electronics Waveforms (Matplotlib SVG):** 3-phase $120^\circ$ waveforms, half/full-wave controlled rectifier firing angle ($\alpha$) vs output voltage waveforms.
  - **Single-Line Diagrams (SLD):** Power plant → Step-up Transformer → Transmission Line → Substation → Distribution.
- **Missing Content & Numerical Standards:**
  - **Structured Numerical Solver Block:** `Given Data (SI Units) → Circuit/Phasor Diagram → Formula → Step-by-Step Substitution → Final Answer with Unit`.
  - **Complex/Polar Notation:** $Z = R + jX_L = |Z|\angle\theta$.
  - **PLC Ladder Rung Diagrams:** Normally Open (`-| |-`), Normally Closed (`-|/|-`), Output Coil (`-( )-`).

### 3.3 Electronics, ENTC & Instrumentation (`EJ`, `ET`, `EN`, `EC`)
- **Missing Diagrams:**
  - **Logic Gates & Digital Circuits:** IEEE/ANSI gate symbols (AND, OR, NOT, NAND, NOR, XOR, XNOR), Half/Full Adder, MUX/DEMUX, SR/JK/D/T Flip-Flops, Ripple/Synchronous Counters.
  - **Digital Timing Diagrams:** Multi-channel square-wave plots (`CLK`, `D`, `Q`, `\bar{Q}`) showing rising/falling edge triggers.
  - **Analog & Instrumentation Circuits:** Op-Amp 741 (Inverting, Non-Inverting, Summing, Integrator), 555 Timer, Wheatstone/Maxwell/Schering AC Bridges, LVDT/Thermocouple signal conditioning.
  - **Communication Waveforms:** Carrier + Modulating Signal → AM, FM, ASK, FSK, PSK, PCM waveforms.
  - **IC Pinout & SFR Bit-Field Diagrams:** 8-pin/16-pin/40-pin DIP pinout SVGs (e.g., 8051, 8085, 555, 741) and 8-bit register bit-boxes (`Bit 7 ... Bit 0` like `TMOD`, `TCON`, `PSW`).
- **Missing Tables & Code:**
  - **Truth Tables & Excitation Tables** with clean `0`/`1`/`X` formatting.
  - **Karnaugh Maps (K-Maps):** 2, 3, and 4-variable Gray-code (`00, 01, 11, 10`) grids with highlighted minterm groups.
  - **Assembly (`asm`) & Embedded C (`c`)** highlighting with register/flag impact notes.

### 3.4 Mechanical, Automobile, Production & Mechatronics (`ME`, `AE`, `PG`, `MK`)
- **Missing Diagrams:**
  - **Thermodynamic Cycle Plots (Matplotlib SVG):** `P-V` and `T-S` diagrams for Carnot, Otto, Diesel, Dual, Rankine, and `P-h` for VCR refrigeration cycles.
  - **Free-Body Diagrams (FBD):** Inclined planes, trusses, pulleys, friction blocks, beam reactions ($R_A, R_B$).
  - **Shear Force & Bending Moment Diagrams (SFD & BMD):** Aligned 3-tier plot (Load Diagram → Shear Force Diagram → Bending Moment Diagram).
  - **Stress-Strain Curves:** Mild steel (ductile) vs Cast Iron (brittle) with labeled yield point, UTS, and breaking point.
  - **Pneumatic & Hydraulic Circuits (ISO 1219):** 3/2, 5/2 Directional Control Valves (DCV), single/double-acting cylinders, FRL unit.
  - **Engineering Metrology & Drawing:** Limits/Fits/Tolerance zone diagrams (Hole-basis vs Shaft-basis), Surface roughness symbols, Gear tooth nomenclature.
- **Missing Content & Code:**
  - **CNC Part Programming (`gcode`):** `G00`, `G01`, `G02`, `G03`, `M03`, `M06` with coordinate table and toolpath plot.
  - **Design Problem Structure:** `Given → Factor of Safety / Standard Assumption → Formula → Substitution → Result + Units → Design Safety Check`.

### 3.5 Civil & Rural Engineering (`CE`, `CR`)
- **Missing Diagrams:**
  - **RCC & Steel Structural Cross-Sections:** Singly/Doubly reinforced beam, T-beam, Column footing showing $b$, $d$, $D$, clear cover, stirrups, tension/compression bars, Neutral Axis $x_u$.
  - **3-Phase Soil Diagram:** Stacked proportional blocks (`Air`, `Water`, `Solids`) with $V_a, V_w, V_v, V_s$ on left and $W_a=0, W_w, W_s$ on right.
  - **Highway, Railway & Dam Sections:** Road camber/super-elevation cross-section, Railway track (rail, sleeper, ballast, formation), Gravity dam / Retaining wall profile.
  - **CPM / PERT Network Diagrams:** Activity-on-Arrow (AOA) / Activity-on-Node (AON) networks with `ES, EF, LS, LF`, Float, and highlighted **Critical Path**.
- **Missing Tables:**
  - **Surveying Field-Book Tables:** Height of Instrument (HI) & Rise-and-Fall tables with mandatory **Arithmetic Check** row ($\sum BS - \sum FS = \sum Rise - \sum Fall = \text{Last RL} - \text{First RL}$).
  - **Bar Bending Schedule (BBS) & Estimating Tables:** `Item No. | Description | Bar Dia | No. | Cut Length | Total Length | Weight (kg)`.
  - **IS Code Guardrail:** Cite IS codes (`IS 456:2000`, `IS 800:2007`, `IS 1200`) **only** when verified from source material — never invent clause numbers.

### 3.6 Chemical Engineering & Applied Sciences (`CH`, `BSC`, `EGG`, `ENG`, `MAN`)
- **Chemical (`CH`):** Process Flow Diagrams (**PFD**) with reactor, heat exchanger, distillation column, pump symbols; **Stoichiometric & Material/Energy Balance tables**; Balanced chemical equations with state symbols `(s)`, `(l)`, `(g)`, `(aq)` and reaction conditions (`\xrightarrow{\Delta,\ \text{cat.}}`, `\rightleftharpoons`); **Iron-Carbon / Binary Phase Diagrams**.
- **Physics & Chemistry (`BSC`):** Ray optics diagrams (concave/convex lens & mirror), Semiconductor energy-band diagrams, Galvanic/Electrolytic cells, Hardness/Titration numericals.
- **Engineering Graphics (`EGG`):** First-Angle vs Third-Angle projection symbol SVGs, Conic section construction steps.
- **Management & English (`MAN`, `ENG`):** Break-Even Point (BEP) graph, Organization charts, SWOT 2×2 matrix, Business Letter / Technical Report / Email format templates.

---

## 4. Syllabus, Content & Collected PYQ Verification System

Because you have collected **Syllabi and Previous Year Question Papers (PYQs)** for all subjects, the skill must enforce a strict **3-Way Verification Pipeline** before finalizing any notes PDF:

### 4.1 Recommended Folder Organization for Your Collected Material
```text
input/
├── syllabus/
│   └── <course_code>_syllabus.md        # Official Units, Topics, Subtopics, TLOs/COs, Marks Weightage
├── pyqs/
│   └── <course_code>_pyqs.md            # Collected Summer/Winter PYQs with [Session, Marks]
└── content/
    └── <course_code>_unit<N>.md         # Authored notes ready for PDF/PNG generation
```

### 4.2 Three-Stage Verification Rules

#### Stage A: Syllabus Coverage Verification (`100% Topic Mapping`)
1. Parse every **Unit**, **Topic**, **Subtopic**, and **TLO (Topic Learning Outcome)** from `input/syllabus/<course_code>_syllabus.md`.
2. Cross-check against headings and content blocks in `input/content/<course_code>_unit<N>.md`.
3. Generate a **Coverage Matrix** in the quality report:
   - `covered_topics`: Topics present with sufficient depth.
   - `missing_topics`: Any syllabus subtopic completely absent from the notes → **WARN/FAIL** before export.
   - `tlo_alignment`: Verify every TLO listed on Page 1 is addressed by at least one section, example, or solved numerical.

#### Stage B: Collected PYQ Cross-Verification (`Zero-Fabrication Rule`)
1. Read all collected questions from `input/pyqs/<course_code>_pyqs.md` for that Unit.
2. For every PYQ:
   - **Exact Question Preservation:** Match the question wording and command word (`Define`, `Explain`, `Draw and Explain`, `Differentiate`, `Calculate`, `Write a Program`).
   - **Verified Session & Marks Tag:** Attach the exact tag from your collected paper, e.g., `[4 Marks | PYQ S-22, W-23]`.
   - **Real Frequency Only:** If a question appeared 3 times in your collected PYQ files, you may mark `[Repeated 3x in PYQs]`. **NEVER invent exam frequency or official marking schemes** if not present in your collected files.
   - **Answer Depth & Component Check:**
     - `2M` → concise definition + 2 points.
     - `4M` → intro + 3–5 explained points + table/formula/example/diagram.
     - `6M` → full structure + 5–8 points + diagram/flowchart/table/numerical/program.
3. Flag any PYQ from `input/pyqs/` that is **missing** from the unit's Q&A bank!

#### Stage C: Technical Content Accuracy Verification
1. **Math & Formulas:** All equations use vector typesetting (`$$...$$` / ```` ```formula ````); balanced delimiters; zero raw `\implies`/`\deg`/`\neq` in output.
2. **Numericals (EE/ME/CE/CH):** Every numerical includes `Given`, `Formula`, `Substitution`, and `Final Answer with SI Units`.
3. **Code (CO/IF/EJ/ME):** Complete executable code + verified/expected output block.
4. **Diagrams:** Every topic that requires visual explanation (circuits, cycles, SFD/BMD, logic gates, architectures, flowcharts) has a clean, unclipped SVG (`<= 620px`) with caption and explanation.

---

## 5. Requirement-by-Requirement Instructions & Ready-to-Use AI Prompts

Below are **8 self-contained implementation instructions + copy-pasteable AI prompts**. Whenever you want to implement any upgrade, copy the corresponding prompt and give it to Antigravity.

---

### Requirement 1: Syllabus & Collected PYQ Verification Engine (`syllabus_pyq_verifier.py`)
- **Technical Instruction:** Create `src/digital_notes/syllabus_pyq_verifier.py` with functions `parse_syllabus_topics(syllabus_text)`, `parse_pyq_bank(pyq_text)`, and `verify_notes_against_syllabus_and_pyqs(doc, syllabus_text, pyq_text)`. Integrate optional `--syllabus <path>` and `--pyqs <path>` flags into `scripts/main.py generate` and attach `syllabus_coverage` + `pyq_coverage` results into `quality_checker.py` reports.
- **Ready-to-Use AI Prompt:**
> *"Upgrade `D:\AI-Skills\professional-digital-notes-engine\` by adding a Syllabus & PYQ Verification Engine (`src/digital_notes/syllabus_pyq_verifier.py`). It should accept optional `--syllabus` and `--pyqs` Markdown files in `scripts/main.py generate`, check that 100% of syllabus topics/subtopics and collected PYQ questions for that unit are covered in the generated notes, verify mark-wise depth (`2M/4M/6M`) and command-word compliance, never fabricate exam frequency or marking schemes, and log `syllabus_coverage` and `pyq_coverage` inside `output/reports/<slug>_report.json`. Update `SKILL.md` and add pytest unit tests."*

---

### Requirement 2: Numerical Solver & SI-Unit Engine (All Engineering Branches)
- **Technical Instruction:** Add a `numerical_box` block type in `src/digital_notes/__init__.py`, `content_structurer.py`, and `page_composer.py` supporting structured ````` ```numerical ````` blocks (`title`, `given`, `to_find`, `formula`, `substitution`, `result`, `units`, `check`). Add unit-presence auditing in `quality_checker.py` for `Calculate`/`Solve`/`Design` questions.
- **Ready-to-Use AI Prompt:**
> *"Upgrade `D:\AI-Skills\professional-digital-notes-engine\` with a structured Engineering Numerical Solver block (```` ```numerical `````) supporting `title`, `given`, `to_find`, `formula` (rendered via `math_formula_engine`), `substitution`, `result`, `units`, and `check`. Style it cleanly for both `academy-publication` and `academic-classic` themes, and add a quality audit warning if a `Calculate` MSBTE question lacks formula/units. Add pytest tests and a sample PDF check."*

---

### Requirement 3: Electrical & Electronics Diagram & Table Engine (`EE` & `EJ`)
- **Technical Instruction:** Extend `academic_diagram_engine.py` with `waveform` (AC sine/3-phase/rectifier/AM-FM/digital timing square waves via Matplotlib SVG), `phasor` (polar vector arrows with angles), `register_bits` (8/16-bit SFR grid), and `circuit` / `logic_gate` SVG symbol composition (`resources/svg_symbols/`). Extend `table_generator.py` with `kmap_table` (2/3/4-variable Gray-code K-Map) and `truth_table`.
- **Ready-to-Use AI Prompt:**
> *"Upgrade `D:\AI-Skills\professional-digital-notes-engine\` for Electrical (`EE`) and Electronics/ENTC (`EJ`) subjects. Add `waveform` (AC 3-phase, AM/FM, and digital CLK/Q timing diagrams), `phasor`, `register_bits` (8-bit/16-bit microcontroller registers), and basic `circuit`/`logic_gate` SVG rendering to `academic_diagram_engine.py`, plus `kmap_table` and `truth_table` presets to `table_generator.py`. Support `asm` and `ladder` code blocks in `programming_notes_engine.py`. Test with sample EE and EJ notes and inspect the rendered PDF."*

---

### Requirement 4: Mechanical & Automobile Diagram & Design Engine (`ME` & `AE`)
- **Technical Instruction:** Add Matplotlib-to-SVG generators in `academic_diagram_engine.py` for `pv_ts_cycle` (Carnot, Otto, Diesel, Rankine thermodynamic cycles), `sfd_bmd` (3-tier Beam Load + Shear Force + Bending Moment aligned plots), and `stress_strain` (Ductile vs Brittle material curves). Add `gcode` syntax support in `programming_notes_engine.py`.
- **Ready-to-Use AI Prompt:**
> *"Upgrade `D:\AI-Skills\professional-digital-notes-engine\` for Mechanical & Automobile (`ME`/`AE`) subjects. Add `pv_ts_cycle` (P-V and T-S thermodynamic cycle plots), `sfd_bmd` (aligned Beam Load, Shear Force, and Bending Moment diagrams), and `stress_strain` curve generators to `academic_diagram_engine.py`, plus `gcode` CNC part-program formatting in `programming_notes_engine.py`. Verify with pytest and a sample Mechanical PDF."*

---

### Requirement 5: Civil Engineering Diagram & Field-Book Engine (`CE`)
- **Technical Instruction:** Add SVG generators in `academic_diagram_engine.py` for `soil_phase` (3-phase Air/Water/Solids stacked block diagram), `rcc_section` (beam/footing cross-section with reinforcement & neutral axis), and `cpm_pert` (network nodes/arrows with `ES/EF/LS/LF` and highlighted Critical Path). Add `survey_table` (HI & Rise-and-Fall with automatic Arithmetic Check verification) and `bbs_table` to `table_generator.py`.
- **Ready-to-Use AI Prompt:**
> *"Upgrade `D:\AI-Skills\professional-digital-notes-engine\` for Civil Engineering (`CE`) subjects. Add `soil_phase`, `rcc_section`, and `cpm_pert` (Critical Path network) SVG generators to `academic_diagram_engine.py`, and add `survey_table` (with HI / Rise-and-Fall arithmetic check validation) and `bbs_table` (Bar Bending Schedule) to `table_generator.py`. Add pytest tests and verify with a sample Civil PDF."*

---

### Requirement 6: Chemical & Applied Sciences Engine (`CH` & `BSC`)
- **Technical Instruction:** Enhance `math_formula_engine.py` to support chemical reaction arrows (`\xrightarrow{...}`, `\rightleftharpoons`), state symbols `(s)/(l)/(g)/(aq)`, and ionic charges. Add `pfd` (Process Flow Diagram: reactor, heat exchanger, distillation column, pump) and `optics_ray` (lens/mirror ray diagram) in `academic_diagram_engine.py`, plus `material_balance` table support.
- **Ready-to-Use AI Prompt:**
> *"Upgrade `D:\AI-Skills\professional-digital-notes-engine\` for Chemical Engineering (`CH`) and Applied Sciences (`BSC`). Enhance `math_formula_engine.py` to render chemical reaction arrows (`\xrightarrow`, `\rightleftharpoons`) and ionic equations cleanly, and add `pfd` (Process Flow Diagram) and `optics_ray` SVG diagram types to `academic_diagram_engine.py`. Verify with pytest and a sample PDF."*

---

### Requirement 7: Computer/IT Non-Coding Diagrams (`ER`, `UML`, `Subnetting`, `NN`)
- **Technical Instruction:** Add `er_diagram` (entities, attributes, diamond relationships with `1:1`/`1:N`/`M:N`), `uml_class` (3-compartment class boxes + inheritance/association arrows), `packet_header` (bit-field protocol header like IPv4/TCP), and `neural_network` (input/hidden/output layer nodes + weights) to `academic_diagram_engine.py`, plus `test_case_table` preset to `table_generator.py`.
- **Ready-to-Use AI Prompt:**
> *"Upgrade `D:\AI-Skills\professional-digital-notes-engine\` for non-coding Computer/IT subjects (DBMS, SEN, STE, CN, AI/ML). Add `er_diagram`, `uml_class`, `packet_header`, and `neural_network` SVG diagram generators to `academic_diagram_engine.py`, and a `test_case_table` helper to `table_generator.py`. Verify with pytest and inspect a generated PDF."*

---

### Requirement 8: Master `SKILL.md` Branch Playbooks & Batch Unit Book Generator
- **Technical Instruction:** Update `SKILL.md` with a **Branch & Subject Playbooks** routing table (`CO/IF`, `EE`, `EJ`, `ME/AE`, `CE`, `CH`, `BSC/EGG/MAN`) so Antigravity automatically selects the right note structure, diagram types, numerical format, and verification checks based on `--branch` and `--subject`. Optionally add a `generate-book` CLI subcommand in `scripts/main.py` to compile Units 1–6 into one merged subject PDF.
- **Ready-to-Use AI Prompt:**
> *"Update `SKILL.md` in `D:\AI-Skills\professional-digital-notes-engine\` with dedicated Branch & Subject Playbooks covering `CO/IF/AI`, `EE`, `EJ`, `ME/AE`, `CE`, `CH`, and `BSC/EGG/MAN`, instructing the agent on exact note structure, required diagrams, numerical units, syllabus/PYQ verification, and anti-fabrication rules for every branch. Also add a `generate-book` CLI command in `scripts/main.py` to merge multiple unit PDFs into a single subject book."*

---

## 6. Quick Reference Checklist Before Generating Notes for Any Branch

1. **Collect Inputs:** `input/syllabus/<code_syllabus>.md` + `input/pyqs/<code_pyqs>.md` + source material.
2. **Identify Branch Playbook:** (`CO/IF`, `EE`, `EJ`, `ME/AE`, `CE`, `CH`, or `BSC`).
3. **Verify 100% Syllabus & PYQ Coverage:** Ensure every syllabus TLO/subtopic and every collected PYQ is mapped with exact `[Marks | PYQ Session]`.
4. **Verify Domain Visuals & Calculations:** Formulas in `$$...$$`/`formula`, numericals with SI units, programs with output, and branch-appropriate SVG diagrams (`<= 620px`).
5. **Generate with Default Theme (`academy-publication`):**
   ```powershell
   .\.venv\Scripts\python.exe scripts/main.py generate --input input/content/<slug>.md --subject "<Subject>" --course-code "<Code>" --branch "<Branch>" --unit-no "<N>" --unit-title "<Unit>" --output-name "<slug>" --overwrite
   ```
6. **Run Quality Validation & Visual Inspection:** Check `output/reports/<slug>_report.json` and inspect `output/previews/<slug>_preview.png` before final delivery.
