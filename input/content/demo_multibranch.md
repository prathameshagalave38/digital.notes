# Multi-Branch Engineering & Science Notes Demo

## Unit Overview
This demonstration verifies the **multi-branch diagram, numerical, table, and reference-recreation engines** across Environmental Science (Water Cycle), Electrical (`EE`), Electronics (`EJ`), Mechanical (`ME`), Civil (`CE`), and Chemical (`CH`) engineering.

## 1. Environmental & Science: Recreated Water Cycle Diagram

Definition: The **Hydrological (Water) Cycle** describes the continuous movement of water on, above, and below the surface of the Earth through phase changes and gravitational flow.

```diagram
{
  "type": "cycle",
  "title": "Hydrological Water Cycle (Theme-Matched Vector Recreation)",
  "center_label": "Water Cycle",
  "stages": [
    {"label": "Evaporation", "sub": "Surface water -> vapor"},
    {"label": "Transpiration", "sub": "Plants release vapor"},
    {"label": "Condensation", "sub": "Vapor -> clouds"},
    {"label": "Precipitation", "sub": "Rain / snow fall"},
    {"label": "Infiltration", "sub": "Soil percolation"},
    {"label": "Collection", "sub": "Rivers & oceans"}
  ],
  "caption": "Figure 1: Original vector recreation of the 6-stage Water Cycle preserving all reference stages and flow direction.",
  "explanation": "Solar energy drives evaporation and plant transpiration into the atmosphere, where cooling causes condensation into clouds, followed by precipitation, soil infiltration, and surface/groundwater collection."
}
```

## 2. Electrical Engineering (`EE`): AC Circuits & Numerical

```diagram
{
  "type": "waveform",
  "mode": "3phase",
  "title": "Three-Phase Balanced AC Waveforms (120° Phase Shift)",
  "caption": "Figure 2: R, Y, and B phase voltages displaced by 120° electrical.",
  "explanation": "Balanced three-phase systems deliver constant instantaneous power with phases R (0°), Y (-120°), and B (-240°)."
}
```

```numerical
title: Series RLC Impedance & Current
given: R = 30 ohm; XL = 40 ohm; V = 230 V (50 Hz)
to_find: Total Impedance (Z) and Circuit Current (I)
formula: Z = \sqrt{R^2 + X_L^2} \\ I = \frac{V}{Z}
substitution: Z = sqrt(30^2 + 40^2) = 50 ohm | I = 230 / 50 = 4.6 A
result: Z = 50 ohm, I = 4.6 A
units: ohm, A
check: Power factor cos(phi) = R / Z = 30 / 50 = 0.6 (lagging)
```

## 3. Electronics (`EJ`): Digital Logic, Timing & K-Map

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
  "caption": "Figure 3: Positive-edge triggered D flip-flop timing response.",
  "explanation": "Output Q samples input D strictly on each rising edge of CLK and holds its state between clock edges."
}
```

```kmap
{
  "title": "4-Variable Karnaugh Map (Gray Code Order)",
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

## 4. Mechanical (`ME`) & Civil (`CE`): Cycles, SFD/BMD & Surveying

```diagram
{
  "type": "pv_ts_cycle",
  "cycle": "otto",
  "title": "Air-Standard Otto Cycle (P-V Diagram)",
  "caption": "Figure 4: Constant-volume heat addition Otto cycle for SI engines.",
  "explanation": "Processes 1-2 and 3-4 are isentropic compression and expansion; 2-3 and 4-1 are constant-volume heat addition and rejection."
}
```

```diagram
{
  "type": "soil_phase",
  "title": "Three-Phase Diagram of Soil (Air, Water, Solids)",
  "caption": "Figure 5: Volumetric (Va, Vw, Vs) and gravimetric (Wa=0, Ww, Ws) soil phase representation.",
  "explanation": "Void ratio e = Vv / Vs and water content w = Ww / Ws are derived directly from this 3-phase model."
}
```

```survey-table
{
  "headers": ["Station", "BS", "IS", "FS", "HI", "RL", "Remarks"],
  "rows": [
    ["BM1", "1.250", "-", "-", "101.250", "100.000", "Benchmark"],
    ["CP1", "1.800", "-", "0.950", "102.100", "100.300", "Change Point"],
    ["TBM", "-", "-", "1.400", "-", "100.700", "Final Station"]
  ],
  "arithmetic_check": "Sum(BS) - Sum(FS) = 3.050 - 2.350 = +0.700 m == Last RL - First RL (100.700 - 100.000 = +0.700 m)"
}
```

## 5. Chemical (`CH`): Process Flow Diagram

```diagram
{
  "type": "pfd",
  "title": "Continuous Chemical Process Flow Diagram (PFD)",
  "units": ["Feed Mixer", "Pre-Heater", "CSTR Reactor", "Distillation"],
  "caption": "Figure 6: Simplified PFD showing feed preparation, reaction, and separation.",
  "explanation": "Reactants are mixed, pre-heated to reaction temperature, converted in the CSTR, and separated in the distillation column."
}
```
