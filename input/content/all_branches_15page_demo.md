# Multi-Branch Engineering & Applied Sciences Master Notes

## Unit Overview
This comprehensive demonstration compiles **7 engineering & science modules** into a single **Academy Publication** A4 textbook PDF: **Basic Mathematics (`BMS`)**, **Computer/IT/AI (`CO/IF/AI`)**, **Electrical (`EE`)**, **Electronics/ENTC (`EJ`)**, **Mechanical/Auto (`ME/AE`)**, **Civil (`CE`)**, and **Chemical/Sciences (`CH/BSC`)**. Every module includes verified formulas, complete code/outputs, SI-unit numericals, recreated vector diagrams, specialized tables, and MSBTE 2/4/6-mark Q&A aligned with the attached syllabus and collected PYQs.

## Learning Outcomes
1. Apply vector-typeset mathematical formulas, matrices, integrals, and function plots (`BMS`).
2. Implement complete Python algorithms, ER/UML/network/NN diagrams, and mark-calibrated MSBTE answers (`CO/IF/AI`).
3. Solve AC circuit numericals with SI units and analyze 3-phase waveforms (`EE`).
4. Design digital circuits using timing diagrams, 4-variable K-Maps, 8051 SFR registers, and Assembly code (`EJ`).
5. Analyze Otto cycles, SFD/BMD, stress-strain curves, and mechanical design problems (`ME/AE`).
6. Interpret 3-phase soil models, RCC sections, surveying field-books with arithmetic checks, and CPM/PERT networks (`CE`).
7. Explain the Water Cycle, chemical Process Flow Diagrams (PFD), and convex lens optics (`CH/BSC`).

## Module 1: Basic Mathematics (`BMS`)

### Quadratic Equation Roots and Discriminant Analysis

Definition: A **quadratic equation** in one variable $x$ is a second-degree polynomial equation of the standard form $ax^2 + bx + c = 0$, where __a, b, and c are real coefficients and a != 0__.

```formula
name: Quadratic Formula (Roots & Discriminant)
expr: x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
variables: a = quadratic coefficient; b = linear coefficient; c = constant term
units: Dimensionless (or same units as x)
conditions: a != 0; real roots exist when b^2 - 4ac >= 0
example: For x^2 - 5x + 6 = 0, x = (5 ± sqrt(25 - 24))/2 => x = 3 or x = 2
```

- **Positive Discriminant ($b^2 - 4ac > 0$):** Two distinct real roots where the parabola crosses the x-axis twice.
- **Zero Discriminant ($b^2 - 4ac = 0$):** One repeated real root where the vertex touches the x-axis.
- **Negative Discriminant ($b^2 - 4ac < 0$):** Complex conjugate roots; no real x-intercepts.

```diagram
{
  "type": "math_graph",
  "title": "Graph of Quadratic Function y = x^2 - 5x + 6",
  "function": "x**2 - 5*x + 6",
  "xmin": 0,
  "xmax": 5,
  "xlabel": "x",
  "ylabel": "y",
  "caption": "Figure 1.1: Parabola intersecting the x-axis at roots x = 2 and x = 3.",
  "explanation": "Since a = 1 > 0, the parabola opens upward with vertex at (2.5, -0.25) and real roots at x = 2 and x = 3."
}
```

### Definite Integrals, Summations, and Matrix Operations

```formula
name: Arithmetic Mean, Definite Integral, and 2x2 Matrix
expr: \bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i \\ \int_{0}^{1} x^2 \, dx = \frac{1}{3}
variables: n = total observations; x_i = i-th observation
```

```formula
name: 2x2 Coefficient Matrix
expr: A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}
variables: a_ij = element in row i and column j
```

Warning: Never assume matrix multiplication is commutative; in general $AB \neq BA$ even for square matrices of the same order.

## Module 2: Computer, IT & AI Engineering (`CO / IF / AI`)

### Binary Search Algorithm, Flowchart, and Complete Python Implementation

Definition: **Binary Search** is a __divide-and-conquer searching algorithm__ that locates a target value inside a **sorted** array by repeatedly halving the search interval in $O(\log_2 n)$ time.

```diagram
{
  "type": "flowchart",
  "title": "Binary Search Control Flow",
  "direction": "horizontal",
  "nodes": [
    {"label": "Start (low=0, high=n-1)", "kind": "start"},
    {"label": "mid = (low+high)//2", "kind": "process"},
    {"label": "arr[mid] == key?", "kind": "decision"},
    {"label": "Adjust low/high", "kind": "process"},
    {"label": "Return Index / -1", "kind": "end"}
  ],
  "caption": "Figure 2.1: Iterative Binary Search flowchart.",
  "explanation": "At each step the middle element is compared against the target key, discarding half of the remaining search space."
}
```

```python
from typing import List


def binary_search(arr: List[int], target: int) -> int:
    """Return index of target in sorted list arr, or -1 if not found."""
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


if __name__ == "__main__":
    data = [10, 22, 35, 47, 58, 69, 84]
    key = 58
    idx = binary_search(data, key)
    print(f"Sorted Array: {data}")
    print(f"Target {key} found at index: {idx}")
```

```verified-output
Sorted Array: [10, 22, 35, 47, 58, 69, 84]
Target 58 found at index: 4
```

```diagram
{
  "type": "memory_layout",
  "title": "Sorted Array Memory Layout (Target = 58 at Index 4)",
  "cells": [
    {"address": "[0]", "value": "10"},
    {"address": "[1]", "value": "22"},
    {"address": "[2]", "value": "35"},
    {"address": "[3]", "value": "47"},
    {"address": "[4]", "value": "58"},
    {"address": "[5]", "value": "69"},
    {"address": "[6]", "value": "84"}
  ],
  "caption": "Figure 2.2: Contiguous array indices examined during binary search.",
  "explanation": "First probe checks mid=3 (47 < 58), second probe checks mid=5 (69 > 58), third probe finds 58 at index 4."
}
```

### DBMS Entity-Relationship Diagram and UML Class Diagram

```diagram
{
  "type": "er_diagram",
  "title": "Many-to-Many (M:N) Relationship: Student Enrolls in Course",
  "entity1": "Student",
  "entity2": "Course",
  "relationship": "Enrolls",
  "card1": "M",
  "card2": "N",
  "caption": "Figure 2.3: ER diagram showing Student-Course M:N cardinality.",
  "explanation": "One student can enroll in multiple courses, and each course can have multiple enrolled students."
}
```

```diagram
{
  "type": "uml_class",
  "title": "UML Class Diagram: Linked List Node & List",
  "classes": [
    {"name": "Node", "attrs": ["- data: int", "- next: Node"], "methods": ["+ getData(): int", "+ setNext(n): void"]},
    {"name": "LinkedList", "attrs": ["- head: Node", "- size: int"], "methods": ["+ insert(val): void", "+ search(val): int"]}
  ],
  "caption": "Figure 2.4: Three-compartment UML class diagram showing attributes and methods.",
  "explanation": "LinkedList maintains a reference to head Node objects to support dynamic insertion and traversal."
}
```

### Computer Networks Packet Header and Neural Network Architecture

```diagram
{
  "type": "packet_header",
  "title": "IPv4 Header First 32-Bit Word Format",
  "fields": ["Version (4b)", "IHL (4b)", "TOS / DSCP (8b)", "Total Length (16b)"],
  "caption": "Figure 2.5: Bit-field layout of the first 32-bit row in an IPv4 packet header.",
  "explanation": "Version identifies IPv4 (4), IHL specifies header length in 32-bit words, TOS sets QoS priority, and Total Length gives packet size in bytes."
}
```

```diagram
{
  "type": "neural_network",
  "title": "Multi-Layer Perceptron (3-4-2 Architecture)",
  "layers": [3, 4, 2],
  "caption": "Figure 2.6: Feedforward neural network with 3 input, 4 hidden, and 2 output neurons.",
  "explanation": "Each neuron computes a weighted sum of inputs plus bias, passed through a non-linear activation function such as ReLU or Sigmoid."
}
```

### MSBTE Q&A Bank (`CO / IF`)

### Q1. [2 Marks] [PYQ S-23] Define an algorithm and state two essential characteristics.

An **algorithm** is a __finite, step-by-step, unambiguous procedure__ that takes zero or more inputs and produces a well-defined output to solve a computational problem.

- **Finiteness:** The algorithm must terminate after a finite number of steps for all valid inputs.
- **Definiteness:** Every instruction must be clear, exact, and unambiguous.

### Q2. [4 Marks] [PYQ W-23] Differentiate between Compiler and Interpreter.

A language translator converts high-level source code into machine-understandable form. **Compiler** and **Interpreter** differ in translation unit, execution speed, and debugging behavior:

| Parameter | Compiler | Interpreter |
| :--- | :--- | :--- |
| Translation Unit | Translates the entire program at once | Translates and executes line by line |
| Execution Speed | Faster execution after compilation | Slower due to runtime translation |
| Intermediate Object Code | Generates standalone machine/object code | Does not create standalone object code |
| Error Reporting | Lists all syntax errors together after scan | Halts immediately at the first syntax error |
| Examples | C, C++ (GCC) | Python (CPython), JavaScript |

### Q3. [6 Marks] [PYQ S-24] Draw and explain the layered architecture of an Operating System.

An **Operating System (OS)** is system software acting as an intermediary between computer hardware and user applications, managing CPU, memory, files, and I/O devices reliably.

```diagram
{
  "type": "architecture",
  "title": "Layered Operating System Architecture",
  "layers": [
    {"name": "User & Application Layer", "blocks": ["GUI / Shell", "Compilers", "User Apps"]},
    {"name": "System Call Interface", "blocks": ["POSIX / Win32 API", "Trap Handler"]},
    {"name": "OS Kernel Services", "blocks": ["Process Scheduler", "Memory Manager", "File System", "Device Drivers"]},
    {"name": "Hardware Layer", "blocks": ["CPU", "Main Memory (RAM)", "Disk & Network I/O"]}
  ],
  "caption": "Figure 2.7: Four-layer Operating System architecture.",
  "explanation": "Applications request hardware services strictly via the System Call Interface, preserving memory protection and abstraction."
}
```

1. **User & Application Layer:** Hosts shells, GUIs, and user programs running in unprivileged user mode.
2. **System Call Interface:** Switches CPU execution from user mode to kernel mode via software interrupts when OS services are requested.
3. **Process Management:** Schedules CPU time among ready processes, performs context switching, and handles synchronization/deadlocks.
4. **Memory Management:** Allocates and reclaims RAM, manages page tables for virtual memory, and isolates process address spaces.
5. **File System & Device Drivers:** Organizes persistent storage into directories/files and translates generic I/O calls into hardware-specific commands.
6. **Hardware Layer:** Physical CPU, RAM, storage controllers, and peripherals accessible only to kernel-mode routines.

Remember: Layered OS design improves modularity, debugging, and security because each layer strictly uses services of the layer immediately below it while hiding low-level hardware complexity from user applications.

## Module 3: Electrical Engineering (`EE`)

### Three-Phase Balanced AC Waveforms and Phase Displacement

Definition: A **balanced three-phase AC system** consists of three sinusoidal voltages of equal magnitude and frequency displaced in time by **120 electrical degrees** ($2\pi/3$ radians).

```diagram
{
  "type": "waveform",
  "mode": "3phase",
  "title": "Three-Phase Balanced AC Waveforms (120° Phase Shift)",
  "caption": "Figure 3.1: R (0°), Y (-120°), and B (-240°) phase voltage waveforms.",
  "explanation": "At any instant in a balanced 3-phase system, the algebraic sum of the three phase voltages equals zero."
}
```

### Series RLC Circuit Impedance, Power Factor, and Numerical Analysis

```diagram
{
  "type": "circuit",
  "title": "Series RLC AC Circuit Schematic",
  "caption": "Figure 3.2: Resistor (R), Inductor (L), and Capacitor (C) connected in series with AC supply V.",
  "explanation": "Total impedance depends on resistance R and net reactance (XL - XC), determining current magnitude and power factor."
}
```

```numerical
title: Series RLC Circuit Impedance, Current, and Active Power
given: R = 30 ohm; XL = 50 ohm; XC = 10 ohm; V = 230 V (50 Hz)
to_find: Net Reactance (X), Impedance (Z), Current (I), Power Factor, and Active Power (P)
formula: X = X_L - X_C \\ Z = \sqrt{R^2 + X^2} \\ I = \frac{V}{Z}
substitution: X = 50 - 10 = 40 ohm | Z = sqrt(30^2 + 40^2) = 50 ohm | I = 230 / 50 = 4.6 A | cos(phi) = 30 / 50 = 0.6 | P = 230 * 4.6 * 0.6 = 634.8 W
result: Z = 50 ohm, I = 4.6 A, P = 634.8 W
units: ohm, A, W
check: Apparent power S = V * I = 230 * 4.6 = 1058 VA; P / S = 634.8 / 1058 = 0.60 (lagging since XL > XC)
```

## Module 4: Electronics & Telecommunication (`EJ`)

### Digital Logic Gates, D Flip-Flop Timing Diagram, and 4-Variable Karnaugh Map

```diagram
{
  "type": "logic_gate",
  "gate": "NAND",
  "title": "Two-Input NAND Gate Symbol (Y = (A·B)')",
  "caption": "Figure 4.1: Standard two-input NAND universal logic gate.",
  "explanation": "Output Y is LOW (0) only when both inputs A and B are HIGH (1); otherwise Y is HIGH (1)."
}
```

```diagram
{
  "type": "waveform",
  "mode": "digital",
  "title": "D Flip-Flop Timing Diagram (CLK, D, Q)",
  "signals": [
    {"name": "CLK", "values": [0, 1, 0, 1, 0, 1, 0, 1]},
    {"name": "D",   "values": [0, 0, 1, 1, 0, 0, 1, 1]},
    {"name": "Q",   "values": [0, 0, 0, 1, 1, 0, 0, 1]}
  ],
  "caption": "Figure 4.2: Positive-edge triggered D flip-flop waveform.",
  "explanation": "Output Q latches the logic level present at D on each rising edge of CLK."
}
```

```kmap
{
  "title": "4-Variable Karnaugh Map (Gray Code Ordering)",
  "variables": "AB \\ CD",
  "row_labels": ["00", "01", "11", "10"],
  "col_labels": ["00", "01", "11", "10"],
  "grid": [
    ["1", "0", "0", "1"],
    ["0", "1", "1", "0"],
    ["0", "1", "1", "0"],
    ["1", "0", "0", "1"]
  ]
}
```

### Microcontroller 8051 TMOD Register Bit-Field and Assembly Programming

```diagram
{
  "type": "register_bits",
  "title": "8051 TMOD (Timer Mode) 8-Bit Register",
  "bits": ["GATE", "C/T'", "M1", "M0", "GATE", "C/T'", "M1", "M0"],
  "caption": "Figure 4.3: Upper nibble controls Timer 1 (bits 7-4); lower nibble controls Timer 0 (bits 3-0).",
  "explanation": "Setting TMOD = 0x01 configures Timer 0 in 16-bit timer mode (M1=0, M0=1) with internal clock (C/T'=0) and software control (GATE=0)."
}
```

```asm
; 8051 Assembly Program: Generate Square Wave on P1.0 using Timer 0 (Mode 1)
        MOV TMOD, #01H      ; Timer 0 in Mode 1 (16-bit timer)
LOOP:   MOV TL0, #00H       ; Load low byte of count
        MOV TH0, #0EEH      ; Load high byte of count
        SETB TR0            ; Start Timer 0
WAIT:   JNB TF0, WAIT       ; Wait until Timer 0 overflows (TF0 = 1)
        CLR TR0             ; Stop Timer 0
        CLR TF0             ; Clear overflow flag
        CPL P1.0            ; Toggle port pin P1.0
        SJMP LOOP           ; Repeat continuously
```

```expected-output
Pin P1.0 toggles between 0 V and +5 V on every Timer 0 overflow, producing a periodic square wave.
```

## Module 5: Mechanical & Automobile Engineering (`ME / AE`)

### Q4. [4 Marks] [PYQ W-22] Explain the Air-Standard Otto Cycle with a neat P-V diagram.

The **Air-Standard Otto Cycle** is the idealized thermodynamic cycle for **Spark-Ignition (SI) petrol engines**, consisting of two isentropic processes and two constant-volume (isochoric) processes.

```diagram
{
  "type": "pv_ts_cycle",
  "cycle": "otto",
  "title": "Air-Standard Otto Cycle (P-V Diagram)",
  "caption": "Figure 5.1: Pressure-Volume (P-V) diagram of the Otto Cycle.",
  "explanation": "1-2: Isentropic compression; 2-3: Constant-volume heat addition; 3-4: Isentropic expansion (power stroke); 4-1: Constant-volume heat rejection."
}
```

1. **Process 1–2 (Isentropic Compression):** The piston moves from BDC to TDC, compressing the air-fuel mixture reversibly and adiabatically ($PV^\gamma = \text{const}$).
2. **Process 2–3 (Constant-Volume Heat Addition):** Spark ignition occurs at TDC, causing rapid combustion and pressure rise at constant volume.
3. **Process 3–4 (Isentropic Expansion):** High-pressure gases push the piston toward BDC, producing useful mechanical work.
4. **Process 4–1 (Constant-Volume Heat Rejection):** Exhaust valve opens at BDC and heat is rejected at constant volume, completing the cycle.

```formula
name: Air-Standard Otto Cycle Thermal Efficiency
expr: \eta_{\text{otto}} = 1 - \frac{1}{r^{\gamma - 1}}
variables: r = compression ratio (V1 / V2); gamma = ratio of specific heats (Cp / Cv = 1.4 for air)
conditions: r > 1; ideal air assumptions
```

### Shear Force (SFD), Bending Moment (BMD), Stress-Strain Curve & Mechanical Numerical

```diagram
{
  "type": "sfd_bmd",
  "length": 6,
  "load": 20,
  "load_type": "point",
  "title": "Simply Supported Beam (L = 6 m, Central Point Load W = 20 kN)",
  "caption": "Figure 5.2: Shear Force Diagram (SFD) and Bending Moment Diagram (BMD).",
  "explanation": "Support reactions are RA = RB = 10 kN. Shear force jumps from +10 kN to -10 kN at mid-span, where maximum bending moment reaches WL/4 = 30 kN·m."
}
```

```diagram
{
  "type": "stress_strain",
  "title": "Mild Steel Tensile Stress-Strain Curve",
  "caption": "Figure 5.3: Characteristic ductile behavior showing Yield, Ultimate Tensile Strength (UTS), and Fracture.",
  "explanation": "Hooke's law holds up to the proportional limit; plastic deformation begins at the yield point and necking occurs after UTS."
}
```

```numerical
title: Solid Circular Shaft Shear Stress Check
given: Torque T = 1200 N·m = 1.2e6 N·mm; Shaft diameter d = 50 mm; Allowable shear stress tau_allow = 55 MPa
to_find: Induced maximum shear stress (tau) and safety check
formula: \tau = \frac{16 T}{\pi d^3}
substitution: tau = (16 * 1.2e6) / (3.1416 * 50^3) = 19.2e6 / 392700 = 48.89 MPa
result: 48.89
units: MPa
check: Since induced tau (48.89 MPa) < allowable tau (55 MPa), the shaft design is SAFE.
```

## Module 6: Civil Engineering (`CE`)

### Q5. [4 Marks] [PYQ S-23] Draw the Three-Phase Diagram of Soil and define void ratio and water content.

Natural soil is a three-phase system composed of solid mineral particles, water, and air occupying the void spaces between solids.

```diagram
{
  "type": "soil_phase",
  "title": "Three-Phase Diagram of Soil (Air, Water, Solids)",
  "caption": "Figure 6.1: Volumetric (Va, Vw, Vs) and gravimetric (Wa=0, Ww, Ws) representation.",
  "explanation": "Total volume V = Va + Vw + Vs = Vv + Vs, and total weight W = Ww + Ws since air weight Wa is negligible."
}
```

- **Void Ratio ($e$):** The ratio of volume of voids ($V_v$) to the volume of soil solids ($V_s$), expressed as $e = V_v / V_s$.
- **Water Content ($w$):** The ratio of weight of water ($W_w$) to the weight of dry soil solids ($W_s$), expressed as $w = (W_w / W_s) \times 100\%$.

### RCC Beam Cross-Section, Surveying Field-Book & CPM/PERT Network

```diagram
{
  "type": "rcc_section",
  "title": "Singly Reinforced RCC Beam Cross-Section",
  "b": "230 mm",
  "d": "450 mm",
  "D": "500 mm",
  "caption": "Figure 6.2: Reinforced concrete section showing width b, effective depth d, tension steel Ast, and neutral axis xu.",
  "explanation": "Tension steel bars are placed near the bottom soffit with clear concrete cover to resist flexural tension while concrete resists compression above xu."
}
```

```survey-table
{
  "headers": ["Station", "BS", "IS", "FS", "HI", "RL", "Remarks"],
  "rows": [
    ["BM1", "1.420", "-", "-", "101.420", "100.000", "Benchmark"],
    ["P1", "-", "1.850", "-", "101.420", "99.570", "Intermediate Point"],
    ["CP1", "2.110", "-", "0.920", "102.610", "100.500", "Change Point"],
    ["TBM", "-", "-", "1.310", "-", "101.300", "Closing Station"]
  ],
  "arithmetic_check": "Sum(BS) - Sum(FS) = 3.530 - 2.230 = +1.300 m == Last RL - First RL (101.300 - 100.000 = +1.300 m)"
}
```

```diagram
{
  "type": "cpm_pert",
  "title": "CPM Project Network (Critical Path Duration = 18 Days)",
  "nodes": ["Start (0)", "Excavation (4d)", "Foundation (8d)", "Slab (6d)"],
  "caption": "Figure 6.3: Sequential critical path activities with zero total float.",
  "explanation": "Any delay along Excavation -> Foundation -> Slab directly delays the 18-day project completion date."
}
```

## Module 7: Chemical & Applied Sciences (`CH / BSC`)

### Q6. [4 Marks] [PYQ W-23] Explain the Hydrological Water Cycle with a neat labeled diagram.

The **Hydrological (Water) Cycle** is the continuous solar-driven circulation of water through the atmosphere, land, and oceans via physical phase changes and gravity.

```diagram
{
  "type": "cycle",
  "title": "Hydrological Water Cycle (Theme-Matched Vector Diagram)",
  "center_label": "Water Cycle",
  "stages": [
    {"label": "Evaporation", "sub": "Liquid -> vapor"},
    {"label": "Transpiration", "sub": "Plant vapor release"},
    {"label": "Condensation", "sub": "Vapor -> clouds"},
    {"label": "Precipitation", "sub": "Rain / snow fall"},
    {"label": "Infiltration", "sub": "Soil percolation"},
    {"label": "Collection", "sub": "Rivers & oceans"}
  ],
  "caption": "Figure 7.1: Six-stage Water Cycle showing phase transitions and flow.",
  "explanation": "Heat from the sun drives evaporation and transpiration; cooling at altitude causes condensation into clouds, followed by precipitation, infiltration into groundwater, and collection in water bodies."
}
```

1. **Evaporation & Transpiration:** Solar radiation converts surface water from oceans/lakes into vapor, while plants release moisture through stomata.
2. **Condensation:** Rising warm air cools at higher altitudes, condensing water vapor into cloud droplets.
3. **Precipitation:** Condensed droplets coalesce and fall as rain, snow, or hail under gravity.
4. **Infiltration & Collection:** Water percolates into soil aquifers and flows via surface runoff back into rivers and oceans.

### Continuous Chemical Process Flow Diagram (PFD), Reaction & Convex Lens Optics

```diagram
{
  "type": "pfd",
  "title": "Continuous Chemical Process Flow Diagram (PFD)",
  "units": ["Feed Mixer", "Pre-Heater", "CSTR Reactor", "Distillation"],
  "caption": "Figure 7.2: Process flow from reactant mixing to product separation.",
  "explanation": "Feed streams are homogenized in the mixer, heated to reaction temperature, reacted in the CSTR, and purified via fractional distillation."
}
```

```formula
name: Haber-Bosch Ammonia Synthesis (Reversible Catalytic Reaction)
expr: N_2(g) + 3H_2(g) \rightleftharpoons 2NH_3(g) \quad (\Delta H = -92.4\text{ kJ/mol})
conditions: Iron catalyst, 450 °C, 200 atm pressure
```

```diagram
{
  "type": "optics_ray",
  "title": "Convex Lens Real Image Formation (Object Beyond 2F1)",
  "caption": "Figure 7.3: Ray diagram for a thin converging lens.",
  "explanation": "A ray parallel to the principal axis refracts through focus F2, while a ray through the optical center passes undeviated, forming a real, inverted image."
}
```

## Quick Revision
- **Default Theme:** `academy-publication` renders Cambria/Georgia serif typography, crimson banners, flat inline callouts, 1px black table grids, and 1pt A4 page borders with 3-column footers.
- **Branch Diagrams:** Every branch (`BMS`, `CO/IF/AI`, `EE`, `EJ`, `ME/AE`, `CE`, `CH/BSC`) renders theme-matched vector SVGs without pasting raw web images.
- **Syllabus & PYQ Check:** Run with `--syllabus` and `--pyqs` to verify 100% topic and collected PYQ coverage automatically.

## Chapter Summary
This 7-module master demonstration validates that `professional-digital-notes-engine` handles mathematics, complete verified programming, electrical/electronics circuits and waveforms, mechanical cycles and SFD/BMD, civil soil/RCC/surveying/CPM, chemical PFDs, and MSBTE mark-calibrated Q&A in one unified PDF pipeline.
