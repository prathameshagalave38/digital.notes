"""Multi-Branch Academic SVG & Matplotlib Diagram Renderers.

Supports theme-matched vector diagrams across all engineering branches:
- cycle (e.g., Water Cycle, SDLC, PDCA)
- waveform (AC, 3-phase, AM/FM, Digital Timing CLK/Q)
- pv_ts_cycle (Carnot, Otto, Diesel, Rankine P-V / T-S)
- sfd_bmd (Beam Load, Shear Force, Bending Moment)
- stress_strain (Ductile vs Brittle)
- soil_phase (Civil 3-Phase Air/Water/Solids)
- rcc_section (Civil RCC Beam Cross-Section)
- cpm_pert (Critical Path Network)
- register_bits (8/16-bit Microcontroller SFR)
- er_diagram (DBMS Entities, Attributes, Cardinality)
- uml_class (3-Compartment Class Diagram)
- packet_header (CN Bit-Layout Header)
- neural_network (AI/ML Multi-Layer Perceptron)
- pfd (Chemical Process Flow Diagram)
- optics_ray (Physics Lens Ray Diagram)
- circuit / logic_gate (Electrical RLC & IEEE Logic Gates)
"""

from __future__ import annotations

import html
import io
import math
from typing import Any, Dict, List, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


_MAX_SVG_WIDTH = 680


def get_theme_diagram_palette(theme: str = "academy-publication") -> Dict[str, str]:
    if theme == "academy-publication":
        return {
            "primary": "#B91C1C",
            "secondary": "#111111",
            "fill_soft": "#FEF2F2",
            "fill_alt": "#F8FAFC",
            "fill_accent": "#FEF3C7",
            "text_dark": "#111111",
            "muted": "#444444",
        }
    return {
        "primary": "#1D4ED8",
        "secondary": "#0F2942",
        "fill_soft": "#EFF6FF",
        "fill_alt": "#F0FDF4",
        "fill_accent": "#FEF3C7",
        "text_dark": "#0F2942",
        "muted": "#52606D",
    }


def _svg_open(width: int, height: int, pal: Dict[str, str]) -> str:
    w = min(width, _MAX_SVG_WIDTH)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{w}" style="max-width:100%;height:auto;background:#FFFFFF;">'
        "<defs>"
        '<marker id="br-arrow" viewBox="0 0 10 10" refX="9" refY="5" '
        'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        f'<path d="M 0 1 L 10 5 L 0 9 z" fill="{pal["primary"]}"/></marker>'
        "</defs>"
    )


def _fig_to_svg(fig: plt.Figure) -> str:
    buf = io.StringIO()
    fig.savefig(buf, format="svg", bbox_inches="tight")
    plt.close(fig)
    svg = buf.getvalue()
    idx = svg.find("<svg")
    return svg[idx:] if idx != -1 else svg


def _trunc(s: str, n: int = 22) -> str:
    s = str(s).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


# 1. Circular Cycle (Water Cycle, SDLC, PDCA, etc.)
def render_cycle_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    stages = spec.get("stages", spec.get("nodes", []))
    if not stages:
        return ""
    center_label = str(spec.get("center_label", spec.get("title", "Cycle")))
    title = str(spec.get("title", ""))
    n = len(stages)
    width, height = 520, 340
    cx, cy = width / 2, (height + 16) / 2
    rx, ry = 175, 110
    elems = [_svg_open(width, height, pal)]
    if title:
        elems.append(
            f'<text x="{cx}" y="20" text-anchor="middle" font-family="Cambria, Georgia, serif" '
            f'font-size="13" font-weight="700" fill="{pal["secondary"]}">{html.escape(title)}</text>'
        )

    # Center label
    elems.append(
        f'<circle cx="{cx}" cy="{cy}" r="46" fill="{pal["fill_soft"]}" stroke="{pal["primary"]}" stroke-width="1.5"/>'
        f'<text x="{cx}" y="{cy + 4}" text-anchor="middle" font-family="Cambria, Georgia, serif" '
        f'font-size="12" font-weight="700" fill="{pal["primary"]}">{html.escape(_trunc(center_label, 16))}</text>'
    )

    pts: List[Tuple[float, float]] = []
    for i in range(n):
        ang = -math.pi / 2 + (2 * math.pi * i / n)
        pts.append((cx + rx * math.cos(ang), cy + ry * math.sin(ang)))

    box_w, box_h = 112, 36
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1
        dist = math.hypot(dx, dy) or 1.0
        sx, sy = x1 + (dx / dist) * 58, y1 + (dy / dist) * 24
        ex, ey = x2 - (dx / dist) * 58, y2 - (dy / dist) * 24
        elems.append(
            f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" '
            f'stroke="{pal["primary"]}" stroke-width="1.8" marker-end="url(#br-arrow)"/>'
        )

    for i, st in enumerate(stages):
        px, py = pts[i]
        lbl = st.get("label", st) if isinstance(st, dict) else str(st)
        sub = st.get("sub", "") if isinstance(st, dict) else ""
        elems.append(
            f'<rect x="{px - box_w / 2:.1f}" y="{py - box_h / 2:.1f}" width="{box_w}" height="{box_h}" rx="6" '
            f'fill="#FFFFFF" stroke="{pal["secondary"]}" stroke-width="1.5"/>'
        )
        ty = py + (0 if sub else 4)
        elems.append(
            f'<text x="{px:.1f}" y="{ty:.1f}" text-anchor="middle" font-family="Cambria, Georgia, serif" '
            f'font-size="11" font-weight="700" fill="{pal["text_dark"]}">{html.escape(_trunc(lbl, 16))}</text>'
        )
        if sub:
            elems.append(
                f'<text x="{px:.1f}" y="{py + 12:.1f}" text-anchor="middle" font-family="Cambria, Georgia, serif" '
                f'font-size="8.5" fill="{pal["muted"]}">{html.escape(_trunc(sub, 18))}</text>'
            )

    elems.append("</svg>")
    return "\n".join(elems)


# 2. Waveforms (AC / 3-Phase / AM-FM / Digital Timing)
def render_waveform_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    mode = str(spec.get("mode", "ac")).lower()
    title = str(spec.get("title", "Waveform Diagram"))
    fig = plt.figure(figsize=(5.5, 2.9), dpi=150)

    if mode == "digital":
        signals = spec.get("signals", [
            {"name": "CLK", "values": [0, 1, 0, 1, 0, 1, 0, 1]},
            {"name": "D", "values": [0, 0, 1, 1, 0, 0, 1, 1]},
            {"name": "Q", "values": [0, 0, 0, 1, 1, 0, 0, 1]},
        ])
        ax = fig.add_subplot(111)
        for idx, sig in enumerate(reversed(signals)):
            vals = sig.get("values", [0, 1, 0, 1])
            offset = idx * 1.6
            xs = np.arange(len(vals) + 1)
            ys = [v + offset for v in vals] + [vals[-1] + offset]
            ax.step(xs, ys, where="post", linewidth=1.8, color=pal["primary"] if idx == 0 else pal["secondary"])
            ax.text(-0.25, offset + 0.45, str(sig.get("name", f"S{idx}")), ha="right", va="center", fontsize=9, fontweight="bold")
        ax.set_yticks([])
        ax.set_xlabel("Clock Cycles", fontsize=9)
        ax.set_xlim(-0.8, len(signals[0]["values"]) + 0.2)
        ax.grid(True, axis="x", linestyle="--", alpha=0.4)
        ax.set_title(title, fontsize=10.5, fontweight="bold", color=pal["secondary"])
    elif mode in ("am", "fm"):
        t = np.linspace(0, 2, 600)
        vm = np.sin(2 * np.pi * 1.5 * t)
        if mode == "am":
            y = (1 + 0.6 * vm) * np.sin(2 * np.pi * 14 * t)
        else:
            y = np.sin(2 * np.pi * 12 * t + 3.0 * np.sin(2 * np.pi * 1.5 * t))
        ax1 = fig.add_subplot(211)
        ax1.plot(t, vm, color=pal["secondary"], linewidth=1.5)
        ax1.set_title(title, fontsize=10.5, fontweight="bold", color=pal["secondary"])
        ax1.set_ylabel("m(t)", fontsize=8.5)
        ax1.grid(True, linestyle="--", alpha=0.4)
        ax2 = fig.add_subplot(212)
        ax2.plot(t, y, color=pal["primary"], linewidth=1.3)
        ax2.set_ylabel(mode.upper(), fontsize=8.5)
        ax2.set_xlabel("Time (t)", fontsize=8.5)
        ax2.grid(True, linestyle="--", alpha=0.4)
    else:
        t = np.linspace(0, 2 * np.pi, 400)
        ax = fig.add_subplot(111)
        if mode == "3phase":
            ax.plot(t, np.sin(t), label="R (0°)", color=pal["primary"], linewidth=1.8)
            ax.plot(t, np.sin(t - 2 * np.pi / 3), label="Y (-120°)", color="#D97706", linewidth=1.8)
            ax.plot(t, np.sin(t - 4 * np.pi / 3), label="B (-240°)", color="#1D4ED8", linewidth=1.8)
            ax.legend(fontsize=8, loc="upper right")
        else:
            phi = math.radians(float(spec.get("phase_deg", 45)))
            ax.plot(t, np.sin(t), label="Voltage V(t)", color=pal["secondary"], linewidth=1.8)
            ax.plot(t, 0.75 * np.sin(t - phi), label=f"Current I(t) (φ={int(math.degrees(phi))}°)", color=pal["primary"], linewidth=1.8, linestyle="--")
            ax.legend(fontsize=8, loc="upper right")
        ax.axhline(0, color="#64748B", linewidth=0.8)
        ax.grid(True, linestyle="--", alpha=0.4)
        ax.set_title(title, fontsize=10.5, fontweight="bold", color=pal["secondary"])
        ax.set_xlabel("ωt (radians)", fontsize=9)
        ax.set_ylabel("Amplitude", fontsize=9)

    fig.tight_layout()
    return _fig_to_svg(fig)


# 3. Thermodynamic P-V / T-S Cycle
def render_pv_ts_cycle_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    cycle_name = str(spec.get("cycle", "otto")).lower()
    title = str(spec.get("title", f"{cycle_name.upper()} Cycle (P-V Diagram)"))
    fig, ax = plt.subplots(figsize=(4.8, 3.0), dpi=150)

    if cycle_name == "diesel":
        v1 = np.linspace(1.2, 4.0, 80)
        p34 = 4.0 * (1.2 / v1) ** 1.4
        v2 = np.linspace(1.2, 2.0, 40)
        p23 = np.full_like(v2, 4.0)
        v41 = np.linspace(4.0, 1.2, 80)
        p12 = 0.6 * (4.0 / v41) ** 1.4
        ax.plot([1.2, 1.2], [p12[-1], 4.0], color=pal["primary"], lw=2)
        ax.plot(v2, p23, color=pal["primary"], lw=2)
        ax.plot([2.0] + list(np.linspace(2.0, 4.0, 60)), [4.0] + list(4.0 * (2.0 / np.linspace(2.0, 4.0, 60)) ** 1.4), color=pal["primary"], lw=2)
        ax.plot([4.0, 4.0], [4.0 * (2.0 / 4.0) ** 1.4, 0.6], color=pal["primary"], lw=2)
        ax.plot(v41, p12, color=pal["secondary"], lw=2)
        pts = [(4.0, 0.6, "1"), (1.2, p12[-1], "2"), (2.0, 4.0, "3"), (4.0, 4.0 * (2.0 / 4.0) ** 1.4, "4")]
    else:
        v = np.linspace(1.2, 4.0, 100)
        p_comp = 0.6 * (4.0 / v) ** 1.4
        p_exp = 2.2 * (4.0 / v) ** 1.4
        ax.plot(v, p_comp, color=pal["secondary"], lw=2, label="Isentropic Compression (1-2)")
        ax.plot([1.2, 1.2], [p_comp[0], p_exp[0]], color=pal["primary"], lw=2, label="Heat Addition (2-3)")
        ax.plot(v, p_exp, color=pal["primary"], lw=2, label="Isentropic Expansion (3-4)")
        ax.plot([4.0, 4.0], [p_exp[-1], p_comp[-1]], color=pal["secondary"], lw=2, linestyle="--")
        pts = [(4.0, p_comp[-1], "1"), (1.2, p_comp[0], "2"), (1.2, p_exp[0], "3"), (4.0, p_exp[-1], "4")]

    for px, py, lbl in pts:
        ax.plot(px, py, "o", color=pal["primary"], markersize=5)
        ax.annotate(lbl, (px, py), xytext=(5, 4), textcoords="offset points", fontsize=9, fontweight="bold")
    ax.set_title(title, fontsize=10.5, fontweight="bold", color=pal["secondary"])
    ax.set_xlabel(str(spec.get("xlabel", "Volume (V)")), fontsize=9)
    ax.set_ylabel(str(spec.get("ylabel", "Pressure (P)")), fontsize=9)
    ax.grid(True, linestyle="--", alpha=0.4)
    fig.tight_layout()
    return _fig_to_svg(fig)


# 4. SFD & BMD (Simply Supported Beam with Central Point Load or UDL)
def render_sfd_bmd_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    L = float(spec.get("length", 6.0))
    W = float(spec.get("load", 10.0))
    load_type = str(spec.get("load_type", "point")).lower()
    title = str(spec.get("title", "Shear Force (SFD) & Bending Moment (BMD) Diagram"))

    x = np.linspace(0, L, 200)
    if load_type == "udl":
        sf = W * (L / 2 - x)
        bm = (W * x / 2) * (L - x)
    else:
        sf = np.where(x < L / 2, W / 2, -W / 2)
        bm = np.where(x <= L / 2, (W / 2) * x, (W / 2) * (L - x))

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(5.2, 3.3), dpi=150, sharex=True)
    ax1.plot(x, sf, color=pal["primary"], lw=2)
    ax1.fill_between(x, sf, 0, color=pal["primary"], alpha=0.12)
    ax1.axhline(0, color="#334155", lw=0.9)
    ax1.set_ylabel("SF (kN)", fontsize=8.5)
    ax1.set_title(title, fontsize=10.5, fontweight="bold", color=pal["secondary"])
    ax1.grid(True, linestyle="--", alpha=0.4)

    ax2.plot(x, bm, color=pal["secondary"], lw=2)
    ax2.fill_between(x, bm, 0, color=pal["secondary"], alpha=0.12)
    ax2.axhline(0, color="#334155", lw=0.9)
    ax2.set_ylabel("BM (kN·m)", fontsize=8.5)
    ax2.set_xlabel("Beam Span x (m)", fontsize=8.5)
    ax2.grid(True, linestyle="--", alpha=0.4)
    fig.tight_layout()
    return _fig_to_svg(fig)


# 5. Stress-Strain Curve
def render_stress_strain_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    title = str(spec.get("title", "Stress–Strain Curve (Ductile Material)"))
    eps = np.array([0.0, 0.002, 0.004, 0.02, 0.12, 0.22, 0.28])
    sig = np.array([0.0, 250.0, 260.0, 255.0, 410.0, 420.0, 350.0])
    fig, ax = plt.subplots(figsize=(4.9, 2.9), dpi=150)
    ax.plot(eps, sig, color=pal["primary"], lw=2.2)
    labels = [(0.002, 250, "Yield"), (0.17, 420, "UTS"), (0.28, 350, "Fracture")]
    for lx, ly, lt in labels:
        ax.plot(lx, ly, "o", color=pal["secondary"], markersize=5)
        ax.annotate(lt, (lx, ly), xytext=(4, 5), textcoords="offset points", fontsize=8.5, fontweight="bold")
    ax.set_title(title, fontsize=10.5, fontweight="bold", color=pal["secondary"])
    ax.set_xlabel("Strain (ε)", fontsize=9)
    ax.set_ylabel("Stress (σ, MPa)", fontsize=9)
    ax.grid(True, linestyle="--", alpha=0.4)
    fig.tight_layout()
    return _fig_to_svg(fig)


# 6. Civil 3-Phase Soil Diagram
def render_soil_phase_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    title = str(spec.get("title", "Three-Phase Diagram of Soil"))
    w, h = 440, 230
    bx, bw = 155, 130
    elems = [_svg_open(w, h, pal)]
    elems.append(f'<text x="{w/2}" y="20" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="12.5" font-weight="700" fill="{pal["secondary"]}">{html.escape(title)}</text>')
    phases = [("Air", "#F8FAFC", 46, "Va", "Wa = 0"), ("Water", "#DBEAFE", 54, "Vw", "Ww"), ("Solids", "#FEF3C7", 74, "Vs", "Ws")]
    y = 38
    for name, fill, ph, v_lbl, w_lbl in phases:
        elems.append(f'<rect x="{bx}" y="{y}" width="{bw}" height="{ph}" fill="{fill}" stroke="#111111" stroke-width="1.4"/>')
        elems.append(f'<text x="{bx + bw/2}" y="{y + ph/2 + 4}" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="11.5" font-weight="700" fill="#111111">{name}</text>')
        elems.append(f'<text x="{bx - 14}" y="{y + ph/2 + 4}" text-anchor="end" font-family="Cambria, Georgia, serif" font-size="10.5" font-weight="700" fill="{pal["primary"]}">{v_lbl}</text>')
        elems.append(f'<text x="{bx + bw + 14}" y="{y + ph/2 + 4}" text-anchor="start" font-family="Cambria, Georgia, serif" font-size="10.5" font-weight="700" fill="{pal["secondary"]}">{w_lbl}</text>')
        y += ph
    elems.append("</svg>")
    return "\n".join(elems)


# 7. Civil RCC Beam Cross-Section
def render_rcc_section_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    title = str(spec.get("title", "Singly Reinforced RCC Beam Section"))
    b_lbl = str(spec.get("b", "b"))
    d_lbl = str(spec.get("d", "d"))
    D_lbl = str(spec.get("D", "D"))
    w, h = 400, 240
    elems = [_svg_open(w, h, pal)]
    elems.append(f'<text x="{w/2}" y="20" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="12.5" font-weight="700" fill="{pal["secondary"]}">{html.escape(title)}</text>')
    rx, ry, rw, rh = 140, 40, 110, 155
    elems.append(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" fill="#F8FAFC" stroke="#111111" stroke-width="1.8"/>')
    elems.append(f'<rect x="{rx+10}" y="{ry+10}" width="{rw-20}" height="{rh-20}" fill="none" stroke="{pal["muted"]}" stroke-width="1" stroke-dasharray="4,2"/>')
    # Neutral axis
    na_y = ry + 68
    elems.append(f'<line x1="{rx-15}" y1="{na_y}" x2="{rx+rw+15}" y2="{na_y}" stroke="{pal["primary"]}" stroke-width="1.3" stroke-dasharray="5,3"/>')
    elems.append(f'<text x="{rx+rw+20}" y="{na_y+4}" font-family="Cambria, Georgia, serif" font-size="10" font-weight="700" fill="{pal["primary"]}">N.A. (xu)</text>')
    # Rebars
    for cx in (rx + 22, rx + rw / 2, rx + rw - 22):
        elems.append(f'<circle cx="{cx}" cy="{ry + rh - 18}" r="5.5" fill="#111111"/>')
    elems.append(f'<text x="{rx + rw/2}" y="{ry + rh + 18}" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="10.5" font-weight="700">{html.escape(b_lbl)}</text>')
    elems.append(f'<text x="{rx - 14}" y="{ry + rh/2}" text-anchor="end" font-family="Cambria, Georgia, serif" font-size="10.5" font-weight="700">{html.escape(D_lbl)}</text>')
    elems.append(f'<text x="{rx + rw + 20}" y="{ry + rh - 14}" font-family="Cambria, Georgia, serif" font-size="10" fill="{pal["secondary"]}">Ast (d={html.escape(d_lbl)})</text>')
    elems.append("</svg>")
    return "\n".join(elems)


# 8. Register Bits (8-bit Microcontroller SFR)
def render_register_bits_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    bits = spec.get("bits", ["D7", "D6", "D5", "D4", "D3", "D2", "D1", "D0"])
    title = str(spec.get("title", "8-Bit Register Format"))
    n = len(bits)
    cw = min(64, int(520 / max(1, n)))
    pad = 24
    w = n * cw + 2 * pad
    h = 98
    elems = [_svg_open(w, h, pal)]
    elems.append(f'<text x="{w/2}" y="20" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="12.5" font-weight="700" fill="{pal["secondary"]}">{html.escape(title)}</text>')
    for i, b in enumerate(bits):
        x = pad + i * cw
        bit_num = n - 1 - i
        elems.append(f'<text x="{x + cw/2}" y="40" text-anchor="middle" font-family="Consolas, monospace" font-size="9" fill="{pal["muted"]}">Bit {bit_num}</text>')
        elems.append(f'<rect x="{x}" y="46" width="{cw}" height="34" fill="{pal["fill_soft"]}" stroke="#111111" stroke-width="1.3"/>')
        elems.append(f'<text x="{x + cw/2}" y="67" text-anchor="middle" font-family="Consolas, monospace" font-size="10.5" font-weight="700" fill="{pal["text_dark"]}">{html.escape(_trunc(str(b), 8))}</text>')
    elems.append("</svg>")
    return "\n".join(elems)


# 9. ER Diagram / UML Class / Packet Header / Neural Network / PFD / Optics / Circuit / CPM-PERT
def render_er_diagram_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    title = str(spec.get("title", "Entity-Relationship Diagram"))
    e1 = str(spec.get("entity1", "Student"))
    e2 = str(spec.get("entity2", "Course"))
    rel = str(spec.get("relationship", "Enrolls"))
    card1 = str(spec.get("card1", "M"))
    card2 = str(spec.get("card2", "N"))
    w, h = 540, 145
    elems = [_svg_open(w, h, pal)]
    elems.append(f'<text x="{w/2}" y="20" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="12.5" font-weight="700" fill="{pal["secondary"]}">{html.escape(title)}</text>')
    elems.append(f'<rect x="35" y="60" width="125" height="44" fill="{pal["fill_soft"]}" stroke="#111111" stroke-width="1.5"/>')
    elems.append(f'<text x="97.5" y="86" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="11.5" font-weight="700">{html.escape(_trunc(e1, 16))}</text>')
    elems.append(f'<polygon points="270,50 330,82 270,114 210,82" fill="{pal["fill_accent"]}" stroke="{pal["primary"]}" stroke-width="1.5"/>')
    elems.append(f'<text x="270" y="86" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="11" font-weight="700">{html.escape(_trunc(rel, 12))}</text>')
    elems.append(f'<rect x="380" y="60" width="125" height="44" fill="{pal["fill_soft"]}" stroke="#111111" stroke-width="1.5"/>')
    elems.append(f'<text x="442.5" y="86" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="11.5" font-weight="700">{html.escape(_trunc(e2, 16))}</text>')
    elems.append(f'<line x1="160" y1="82" x2="210" y2="82" stroke="#111111" stroke-width="1.5"/>')
    elems.append(f'<line x1="330" y1="82" x2="380" y2="82" stroke="#111111" stroke-width="1.5"/>')
    elems.append(f'<text x="182" y="75" font-size="10" font-weight="700" fill="{pal["primary"]}">{html.escape(card1)}</text>')
    elems.append(f'<text x="352" y="75" font-size="10" font-weight="700" fill="{pal["primary"]}">{html.escape(card2)}</text>')
    elems.append("</svg>")
    return "\n".join(elems)


def render_uml_class_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    classes = spec.get("classes", [{"name": "ClassA", "attrs": ["- id: int"], "methods": ["+ display()"]}])
    title = str(spec.get("title", "UML Class Diagram"))
    cw, pad, gap = 165, 20, 26
    w = max(280, len(classes) * cw + (len(classes) - 1) * gap + 2 * pad)
    h = 165
    elems = [_svg_open(w, h, pal)]
    elems.append(f'<text x="{w/2}" y="20" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="12.5" font-weight="700" fill="{pal["secondary"]}">{html.escape(title)}</text>')
    for idx, cls in enumerate(classes):
        x = pad + idx * (cw + gap)
        y = 36
        elems.append(f'<rect x="{x}" y="{y}" width="{cw}" height="110" fill="#FFFFFF" stroke="#111111" stroke-width="1.4"/>')
        elems.append(f'<rect x="{x}" y="{y}" width="{cw}" height="26" fill="{pal["fill_soft"]}" stroke="#111111" stroke-width="1.4"/>')
        elems.append(f'<text x="{x+cw/2}" y="{y+17}" text-anchor="middle" font-size="11" font-weight="700">{html.escape(_trunc(cls.get("name", "Class"), 20))}</text>')
        elems.append(f'<line x1="{x}" y1="{y+68}" x2="{x+cw}" y2="{y+68}" stroke="#111111" stroke-width="1.1"/>')
        for ai, a in enumerate(cls.get("attrs", [])[:2]):
            elems.append(f'<text x="{x+8}" y="{y+43+ai*15}" font-family="Consolas, monospace" font-size="9.5">{html.escape(_trunc(a, 22))}</text>')
        for mi, m in enumerate(cls.get("methods", [])[:2]):
            elems.append(f'<text x="{x+8}" y="{y+84+mi*15}" font-family="Consolas, monospace" font-size="9.5">{html.escape(_trunc(m, 22))}</text>')
        if idx < len(classes) - 1:
            elems.append(f'<line x1="{x+cw}" y1="{y+55}" x2="{x+cw+gap-2}" y2="{y+55}" stroke="{pal["primary"]}" stroke-width="1.5" marker-end="url(#br-arrow)"/>')
    elems.append("</svg>")
    return "\n".join(elems)


def render_neural_network_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    layers = spec.get("layers", [3, 4, 2])
    title = str(spec.get("title", "Neural Network Architecture"))
    w, h = 480, 210
    elems = [_svg_open(w, h, pal)]
    elems.append(f'<text x="{w/2}" y="20" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="12.5" font-weight="700" fill="{pal["secondary"]}">{html.escape(title)}</text>')
    coords: List[List[Tuple[float, float]]] = []
    n_layers = len(layers)
    for li, count in enumerate(layers):
        lx = 80 + li * ((w - 160) / max(1, n_layers - 1))
        col_pts = []
        for ni in range(count):
            ly = 55 + (ni + 0.5) * ((h - 75) / max(1, count))
            col_pts.append((lx, ly))
        coords.append(col_pts)
    for li in range(n_layers - 1):
        for x1, y1 in coords[li]:
            for x2, y2 in coords[li + 1]:
                elems.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#94A3B8" stroke-width="1"/>')
    for li, col_pts in enumerate(coords):
        fill = pal["fill_soft"] if li == 0 else (pal["fill_accent"] if li < n_layers - 1 else pal["fill_alt"])
        for x, y in col_pts:
            elems.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{fill}" stroke="{pal["secondary"]}" stroke-width="1.5"/>')
    elems.append("</svg>")
    return "\n".join(elems)


def render_packet_header_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    fields = spec.get("fields", ["Version (4)", "IHL (4)", "TOS (8)", "Total Length (16)"])
    title = str(spec.get("title", "Protocol Packet Header Format"))
    n = len(fields)
    fw = min(135, int(540 / max(1, n)))
    pad = 20
    w = n * fw + 2 * pad
    h = 90
    elems = [_svg_open(w, h, pal)]
    elems.append(f'<text x="{w/2}" y="20" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="12.5" font-weight="700" fill="{pal["secondary"]}">{html.escape(title)}</text>')
    for i, f in enumerate(fields):
        x = pad + i * fw
        elems.append(f'<rect x="{x}" y="34" width="{fw}" height="38" fill="{pal["fill_soft"]}" stroke="#111111" stroke-width="1.3"/>')
        elems.append(f'<text x="{x+fw/2}" y="57" text-anchor="middle" font-size="10" font-weight="700">{html.escape(_trunc(str(f), 18))}</text>')
    elems.append("</svg>")
    return "\n".join(elems)


def render_cpm_pert_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    nodes = spec.get("nodes", ["Start (0)", "A (4d)", "B (6d)", "End (10d)"])
    title = str(spec.get("title", "CPM / PERT Network Diagram"))
    n = len(nodes)
    r, gap, pad = 26, 65, 36
    w = max(320, n * (2 * r) + (n - 1) * gap + 2 * pad)
    h = 115
    elems = [_svg_open(w, h, pal)]
    elems.append(f'<text x="{w/2}" y="20" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="12.5" font-weight="700" fill="{pal["secondary"]}">{html.escape(title)}</text>')
    cy = 68
    for i, lbl in enumerate(nodes):
        cx = pad + r + i * (2 * r + gap)
        elems.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{pal["fill_soft"]}" stroke="{pal["primary"]}" stroke-width="1.8"/>')
        elems.append(f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="9.5" font-weight="700">{html.escape(_trunc(str(lbl), 12))}</text>')
        if i < n - 1:
            elems.append(f'<line x1="{cx+r}" y1="{cy}" x2="{cx+r+gap-2}" y2="{cy}" stroke="{pal["primary"]}" stroke-width="2" marker-end="url(#br-arrow)"/>')
    elems.append("</svg>")
    return "\n".join(elems)


def render_pfd_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    units = spec.get("units", ["Feed Tank", "Heat Exchanger", "Reactor", "Distillation"])
    title = str(spec.get("title", "Process Flow Diagram (PFD)"))
    bw, bh, gap, pad = 112, 46, 32, 20
    w = max(320, len(units) * bw + (len(units) - 1) * gap + 2 * pad)
    h = 115
    elems = [_svg_open(w, h, pal)]
    elems.append(f'<text x="{w/2}" y="20" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="12.5" font-weight="700" fill="{pal["secondary"]}">{html.escape(title)}</text>')
    for i, u in enumerate(units):
        x = pad + i * (bw + gap)
        elems.append(f'<rect x="{x}" y="42" width="{bw}" height="{bh}" rx="4" fill="{pal["fill_alt"]}" stroke="#111111" stroke-width="1.5"/>')
        elems.append(f'<text x="{x+bw/2}" y="69" text-anchor="middle" font-size="10.5" font-weight="700">{html.escape(_trunc(str(u), 16))}</text>')
        if i < len(units) - 1:
            elems.append(f'<line x1="{x+bw}" y1="65" x2="{x+bw+gap-2}" y2="65" stroke="{pal["primary"]}" stroke-width="1.8" marker-end="url(#br-arrow)"/>')
    elems.append("</svg>")
    return "\n".join(elems)


def render_optics_ray_svg(spec: Dict[str, Any], pal: Dict[str, str]) -> str:
    title = str(spec.get("title", "Convex Lens Ray Diagram"))
    w, h = 480, 180
    cx, cy = w / 2, 100
    elems = [_svg_open(w, h, pal)]
    elems.append(f'<text x="{cx}" y="20" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="12.5" font-weight="700" fill="{pal["secondary"]}">{html.escape(title)}</text>')
    elems.append(f'<line x1="30" y1="{cy}" x2="{w-30}" y2="{cy}" stroke="#111111" stroke-width="1.2"/>')
    elems.append(f'<ellipse cx="{cx}" cy="{cy}" rx="10" ry="56" fill="#EFF6FF" stroke="{pal["secondary"]}" stroke-width="1.6"/>')
    # Object & Image
    elems.append(f'<line x1="100" y1="{cy}" x2="100" y2="62" stroke="#111111" stroke-width="2" marker-end="url(#br-arrow)"/>')
    elems.append(f'<line x1="100" y1="62" x2="{cx}" y2="62" stroke="{pal["primary"]}" stroke-width="1.5"/>')
    elems.append(f'<line x1="{cx}" y1="62" x2="380" y2="138" stroke="{pal["primary"]}" stroke-width="1.5"/>')
    elems.append(f'<line x1="100" y1="62" x2="380" y2="138" stroke="{pal["secondary"]}" stroke-width="1.3" stroke-dasharray="4,2"/>')
    elems.append(f'<line x1="380" y1="{cy}" x2="380" y2="138" stroke="{pal["primary"]}" stroke-width="2" marker-end="url(#br-arrow)"/>')
    elems.append(f'<text x="165" y="{cy+14}" font-size="9.5" font-weight="700">F1</text>')
    elems.append(f'<text x="315" y="{cy+14}" font-size="9.5" font-weight="700">F2</text>')
    elems.append("</svg>")
    return "\n".join(elems)


def render_circuit_or_gate_svg(spec: Dict[str, Any], pal: Dict[str, str], is_gate: bool = False) -> str:
    title = str(spec.get("title", "Logic Gate" if is_gate else "Series RLC Circuit"))
    w, h = 420, 140
    elems = [_svg_open(w, h, pal)]
    elems.append(f'<text x="{w/2}" y="20" text-anchor="middle" font-family="Cambria, Georgia, serif" font-size="12.5" font-weight="700" fill="{pal["secondary"]}">{html.escape(title)}</text>')
    if is_gate:
        gate = str(spec.get("gate", "AND")).upper()
        elems.append(f'<line x1="80" y1="58" x2="155" y2="58" stroke="#111111" stroke-width="1.6"/>')
        elems.append(f'<line x1="80" y1="90" x2="155" y2="90" stroke="#111111" stroke-width="1.6"/>')
        elems.append(f'<path d="M 155 44 L 205 44 A 30 30 0 0 1 205 104 L 155 104 Z" fill="{pal["fill_soft"]}" stroke="#111111" stroke-width="1.8"/>')
        elems.append(f'<text x="188" y="78" text-anchor="middle" font-size="11" font-weight="700">{html.escape(gate)}</text>')
        elems.append(f'<line x1="235" y1="74" x2="320" y2="74" stroke="#111111" stroke-width="1.6"/>')
        elems.append('<text x="68" y="62" text-anchor="end" font-size="10.5" font-weight="700">A</text>')
        elems.append('<text x="68" y="94" text-anchor="end" font-size="10.5" font-weight="700">B</text>')
        elems.append('<text x="330" y="78" font-size="10.5" font-weight="700">Y</text>')
    else:
        elems.append(f'<rect x="70" y="45" width="280" height="65" fill="none" stroke="#111111" stroke-width="1.6"/>')
        elems.append(f'<circle cx="70" cy="77" r="16" fill="#FFFFFF" stroke="{pal["primary"]}" stroke-width="1.6"/>')
        elems.append(f'<text x="70" y="81" text-anchor="middle" font-size="10" font-weight="700">V~</text>')
        for bx, lbl in ((135, "R"), (205, "L"), (275, "C")):
            elems.append(f'<rect x="{bx}" y="35" width="44" height="20" fill="{pal["fill_soft"]}" stroke="#111111" stroke-width="1.4"/>')
            elems.append(f'<text x="{bx+22}" y="49" text-anchor="middle" font-size="10.5" font-weight="700">{lbl}</text>')
    elems.append("</svg>")
    return "\n".join(elems)


def dispatch_branch_diagram(spec: Dict[str, Any], theme: str = "academy-publication") -> str | None:
    """Render any branch-specific diagram type, returning None if handled by core flowchart/arch/tree/memory/math."""
    dtype = str(spec.get("type", "flowchart")).lower()
    pal = get_theme_diagram_palette(theme)
    if dtype in ("cycle", "water_cycle", "circular"):
        return render_cycle_svg(spec, pal)
    if dtype in ("waveform", "timing", "modulation"):
        return render_waveform_svg(spec, pal)
    if dtype in ("pv_ts_cycle", "pv_cycle", "ts_cycle", "thermo_cycle"):
        return render_pv_ts_cycle_svg(spec, pal)
    if dtype in ("sfd_bmd", "beam_diagram"):
        return render_sfd_bmd_svg(spec, pal)
    if dtype in ("stress_strain",):
        return render_stress_strain_svg(spec, pal)
    if dtype in ("soil_phase", "three_phase_soil"):
        return render_soil_phase_svg(spec, pal)
    if dtype in ("rcc_section", "beam_section"):
        return render_rcc_section_svg(spec, pal)
    if dtype in ("register_bits", "sfr_bits", "bit_field"):
        return render_register_bits_svg(spec, pal)
    if dtype in ("er_diagram", "er"):
        return render_er_diagram_svg(spec, pal)
    if dtype in ("uml_class", "class_diagram"):
        return render_uml_class_svg(spec, pal)
    if dtype in ("neural_network", "nn", "perceptron"):
        return render_neural_network_svg(spec, pal)
    if dtype in ("packet_header", "protocol_header"):
        return render_packet_header_svg(spec, pal)
    if dtype in ("cpm_pert", "network_diagram"):
        return render_cpm_pert_svg(spec, pal)
    if dtype in ("pfd", "process_flow"):
        return render_pfd_svg(spec, pal)
    if dtype in ("optics_ray", "ray_diagram"):
        return render_optics_ray_svg(spec, pal)
    if dtype in ("logic_gate",):
        return render_circuit_or_gate_svg(spec, pal, is_gate=True)
    if dtype in ("circuit", "rlc_circuit"):
        return render_circuit_or_gate_svg(spec, pal, is_gate=False)
    return None
