#!/usr/bin/env python3
"""
Generate the Authentic 16:9 Academic Slide Design Reference Sheet
(assets/slide_layouts_reference.png & .svg) for /openbs-presentation.

Modeled directly on the exact visual geometry, 5-color soft pastel bit/cell schematics,
orange Key-Idea banners (#EF7C00), full-width bottom Navy takeaway banners (#003D7C),
and dot-separated bottom-left progress bars ("Motivation · Key idea · Design · Evaluation · Summary")
from our real MICRO / ISCA / SIGMOD presentation decks (HiCAM, XtraMAC, NeutronStar, AxCore).
"""

import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Helvetica"]
FS_TITLE = 13.0
FS_MAIN  = 9.0
FS_SUB   = 7.5

# Authentic Palette from HiCAM (MICRO'26) & XtraMAC (ISCA'26)
C_NAVY       = "#003D7C"   # NUS Navy bottom takeaway banner & headers
C_NAVY_DEEP  = "#003570"   # Vertical title bar
C_ORANGE     = "#EF7C00"   # Key Idea banner & active section highlight
C_INK        = "#1E293B"
C_SUB        = "#475569"
C_MUTED      = "#7F7F7F"
C_RULE       = "#D9DFE6"
C_WHITE      = "#FFFFFF"

# 5-Color Soft Pastel Semantic Palette for Native Schematics
C_BLUE_FILL   = "#DCE6F2"
C_BLUE_LINE   = "#2E75B6"
C_GREEN_FILL  = "#E2F0D9"
C_GREEN_LINE  = "#2E7D32"
C_ORANGE_FILL = "#FCE4CC"
C_ORANGE_LINE = "#EF7C00"
C_RED_FILL    = "#FDECEC"
C_RED_LINE    = "#C00000"
C_PURPLE_FILL = "#ECE7F6"
C_PURPLE_LINE = "#6A40A0"
C_GRAY_FILL   = "#F2F2F2"
C_GRAY_LINE   = "#A6A6A6"


def box(ax, x, y, w, h, fc=C_WHITE, ec=C_MUTED, lw=1.0, r=0.0, zorder=2):
    if r > 0:
        p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.0,rounding_size={r}",
                           facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder)
    else:
        p = Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder)
    ax.add_patch(p)
    return p


def setup_authentic_slide(ax, badge_label, title, subtitle="", orange_banner="",
                          takeaway="", active_sec=0, page_num="4",
                          sections=("Motivation", "Key idea", "Design", "Evaluation", "Summary")):
    """Draw a 16:9 mini-slide with authentic HiCAM / XtraMAC master chrome."""
    ax.set_xlim(-0.2, 16.2)
    ax.set_ylim(-0.2, 9.85)
    ax.set_aspect("equal")
    ax.axis("off")

    # Top dark badge above slide (full width so text never overflows)
    box(ax, 0.0, 9.15, 16.0, 0.54, fc=C_INK, ec=C_INK, lw=1.0, r=0.12)
    ax.text(0.30, 9.42, badge_label, fontsize=FS_MAIN, fontweight="bold", color=C_WHITE, ha="left", va="center", zorder=4)

    # 16:9 Slide Canvas
    box(ax, 0.0, 0.0, 16.0, 9.0, fc=C_WHITE, ec=C_INK, lw=1.8, r=0.14, zorder=1)

    # Left vertical Navy accent bar (#003570) + Title
    box(ax, 0.45, 8.02, 0.11, 0.65, fc=C_NAVY_DEEP, ec=C_NAVY_DEEP, lw=0, zorder=3)
    ax.text(0.72, 8.34, title, fontsize=FS_MAIN + 0.4, fontweight="bold", color=C_INK, ha="left", va="center", zorder=4)

    # Subtitle or Orange Key-Idea Banner (#EF7C00)
    if orange_banner:
        box(ax, 0.45, 7.12, 15.10, 0.68, fc=C_ORANGE, ec=C_ORANGE, lw=1.0, r=0.10, zorder=3)
        ax.text(0.75, 7.46, f"★  {orange_banner}", fontsize=FS_SUB + 0.4, fontweight="bold", color=C_WHITE, ha="left", va="center", zorder=4)
    elif subtitle:
        ax.text(0.72, 7.52, subtitle, fontsize=FS_SUB + 0.2, color=C_SUB, ha="left", va="center", zorder=4)

    # Full-Width Bottom Navy Takeaway Banner (#003D7C)
    if takeaway:
        box(ax, 0.45, 0.92, 15.10, 0.68, fc=C_NAVY, ec=C_NAVY, lw=1.0, zorder=3)
        ax.text(8.00, 1.26, takeaway, fontsize=FS_SUB + 0.3, fontweight="bold", color=C_WHITE, ha="center", va="center", zorder=4)

    # Bottom Divider Line (#D9DFE6)
    ax.plot([0.45, 15.55], [0.72, 0.72], color=C_RULE, lw=1.0, zorder=3)

    # Bottom-Left Dot-Separated Progress Bar ("Motivation  ·  Key idea  ·  Design  ·  Evaluation  ·  Summary")
    cx = 0.48
    for idx, sec in enumerate(sections):
        if idx > 0:
            ax.text(cx, 0.36, "·", fontsize=FS_SUB, color=C_MUTED, ha="center", va="center", zorder=4)
            cx += 0.28
        is_act = (idx == active_sec)
        ax.text(cx, 0.36, sec, fontsize=FS_SUB, fontweight="bold" if is_act else "normal",
                color=C_ORANGE if is_act else C_MUTED, ha="left", va="center", zorder=4)
        cx += len(sec) * 0.145 + 0.22

    # Bottom-Right Slide Number
    ax.text(15.50, 0.36, str(page_num), fontsize=FS_SUB, fontweight="bold", color=C_MUTED, ha="right", va="center", zorder=4)


def draw_panel_1_ram_vs_cam(ax):
    setup_authentic_slide(
        ax,
        "1. [Motivation Archetype] Cell-by-Cell Toy Comparison (RAM vs. Parallel CAM)",
        "Looking up one ID: Sequential RAM vs. Parallel CAM",
        subtitle="Same task for both: is key = 7 stored in the sorted list {0, 2, 3, 5, 7, 8}?",
        takeaway="A CAM compares all entries in parallel: O(N) memory accesses become O(1)",
        active_sec=0, page_num="4"
    )
    # Left: RAM
    ax.text(0.60, 6.82, "RAM:  address in  →  data out", fontsize=FS_SUB + 0.4, fontweight="bold", color=C_INK)
    box(ax, 0.60, 4.15, 1.35, 0.62, fc=C_ORANGE_FILL, ec=C_ORANGE_LINE, lw=1.4)
    ax.text(1.27, 4.46, "key = 7", fontsize=FS_SUB, fontweight="bold", color=C_INK, ha="center", va="center")
    vals = [0, 2, 3, 5, 7, 8]
    for i, v in enumerate(vals):
        ry = 6.05 - i * 0.58
        ax.text(2.85, ry + 0.24, f"addr {i}", fontsize=FS_SUB - 0.5, color=C_SUB, ha="right", va="center")
        box(ax, 3.05, ry, 1.15, 0.48, fc=C_WHITE, ec=C_MUTED, lw=1.0)
        ax.text(3.62, ry + 0.24, str(v), fontsize=FS_SUB, fontweight="bold", color=C_INK, ha="center", va="center")
        hit = (v == 7)
        box(ax, 4.40, ry + 0.04, 1.20, 0.40, fc=C_GREEN_FILL if hit else C_RED_FILL, ec=C_GREEN_LINE if hit else C_RED_LINE, lw=1.0)
        ax.text(5.00, ry + 0.24, "= 7 ✓" if hit else "≠ 7", fontsize=FS_SUB - 0.3, fontweight="bold",
                color=C_GREEN_LINE if hit else C_RED_LINE, ha="center", va="center")
    box(ax, 0.60, 1.85, 6.60, 0.58, fc=C_GRAY_FILL, ec=C_GRAY_LINE, lw=1.0)
    ax.text(3.90, 2.14, "Reads one address per cycle, compares sequentially", fontsize=FS_SUB, color=C_INK, ha="center", va="center")

    # Right: CAM
    ax.text(8.20, 6.82, "CAM:  content in  →  match out", fontsize=FS_SUB + 0.4, fontweight="bold", color=C_NAVY)
    box(ax, 8.20, 4.15, 1.35, 0.62, fc=C_ORANGE_FILL, ec=C_ORANGE_LINE, lw=1.4)
    ax.text(8.87, 4.46, "key = 7", fontsize=FS_SUB, fontweight="bold", color=C_INK, ha="center", va="center")
    # Broadcast orange bus
    ax.plot([9.85, 9.85], [3.35, 6.30], color=C_ORANGE, lw=2.2, zorder=3)
    ax.plot([9.55, 9.85], [4.46, 4.46], color=C_ORANGE, lw=2.2, zorder=3)
    for i, v in enumerate(vals):
        ry = 6.05 - i * 0.58
        ax.plot([9.85, 10.35], [ry + 0.24, ry + 0.24], color=C_ORANGE, lw=1.5, zorder=3)
        box(ax, 10.35, ry, 1.10, 0.48, fc=C_BLUE_FILL, ec=C_BLUE_LINE, lw=1.0)
        ax.text(10.90, ry + 0.24, str(v), fontsize=FS_SUB, fontweight="bold", color=C_INK, ha="center", va="center")
        hit = (v == 7)
        box(ax, 11.60, ry + 0.04, 0.65, 0.40, fc=C_GREEN_FILL if hit else C_RED_FILL, ec=C_GREEN_LINE if hit else C_RED_LINE, lw=1.0)
        ax.text(11.92, ry + 0.24, "✓" if hit else "✗", fontsize=FS_SUB, fontweight="bold",
                color=C_GREEN_LINE if hit else C_RED_LINE, ha="center", va="center")
        ax.text(12.40, ry + 0.24, f"entry {i}", fontsize=FS_SUB - 0.5, color=C_SUB, ha="left", va="center")
    box(ax, 13.55, 3.45, 1.85, 0.80, fc=C_GREEN_FILL, ec=C_GREEN_LINE, lw=1.5)
    ax.text(14.47, 3.85, "match:\nentry 4 ✓", fontsize=FS_SUB, fontweight="bold", color=C_GREEN_LINE, ha="center", va="center")
    box(ax, 8.20, 1.85, 7.20, 0.58, fc=C_GRAY_FILL, ec=C_GRAY_LINE, lw=1.0)
    ax.text(11.80, 2.14, "The key is broadcast to every cell at once (1-cycle match)", fontsize=FS_SUB, color=C_INK, ha="center", va="center")


def draw_panel_2_key_idea_packing(ax):
    setup_authentic_slide(
        ax,
        "2. [Key Idea Archetype] Orange Idea Banner + Dataflow Cells",
        "Key idea: compressed-domain search",
        orange_banner="Idea: process the lists in compressed form — sorted neighbor IDs share high bits",
        takeaway="Compression reduces data movement; a denser CAM raises intersection throughput",
        active_sec=1, page_num="8"
    )
    # Row 1: Prior Design
    ax.text(0.55, 5.75, "Prior SOTA [2]\n1 ID per cell", fontsize=FS_SUB, fontweight="bold", color=C_SUB, ha="left", va="center")
    box(ax, 2.45, 5.35, 0.95, 0.80, fc=C_GRAY_FILL, ec=C_GRAY_LINE, lw=1.2)
    ax.text(2.92, 5.75, "DDR", fontsize=FS_SUB, fontweight="bold", color=C_INK, ha="center", va="center")
    ax.text(3.75, 6.38, "6 × 32-bit words = 192 bits from DDR", fontsize=FS_SUB - 0.3, color=C_SUB, ha="left", va="center")
    words = ["1024", "1025", "1031", "1088", "5000", "5001"]
    for i, w in enumerate(words):
        box(ax, 3.75 + i * 0.92, 5.42, 0.86, 0.62, fc=C_WHITE, ec=C_MUTED, lw=1.0)
        ax.text(3.75 + i * 0.92 + 0.43, 5.73, w, fontsize=FS_SUB - 0.3, color=C_INK, ha="center", va="center")
    ax.text(9.75, 6.38, "CAM: 6 cells (DSP48E2), 1 ID each", fontsize=FS_SUB - 0.3, fontweight="bold", color=C_NAVY, ha="left", va="center")
    box(ax, 9.75, 5.32, 5.65, 0.82, fc=C_WHITE, ec=C_NAVY, lw=1.5)
    for i, w in enumerate(words):
        box(ax, 9.88 + i * 0.90, 5.42, 0.82, 0.62, fc=C_BLUE_FILL, ec=C_BLUE_LINE, lw=1.0)
        ax.text(9.88 + i * 0.90 + 0.41, 5.73, w, fontsize=FS_SUB - 0.5, color=C_INK, ha="center", va="center")

    # Row 2: Our Design
    ax.text(0.55, 3.95, "[Our System]\nup to 3 IDs/cell", fontsize=FS_SUB, fontweight="bold", color=C_ORANGE, ha="left", va="center")
    box(ax, 2.45, 3.55, 0.95, 0.80, fc=C_GRAY_FILL, ec=C_GRAY_LINE, lw=1.2)
    ax.text(2.92, 3.95, "DDR", fontsize=FS_SUB, fontweight="bold", color=C_INK, ha="center", va="center")
    ax.text(3.75, 4.58, "3 × 48-bit tuples = 144 bits from DDR", fontsize=FS_SUB - 0.3, fontweight="bold", color=C_ORANGE, ha="left", va="center")
    tuples = [("1024 | +1 | +7", C_BLUE_FILL, C_BLUE_LINE), ("1088 | —", C_GRAY_FILL, C_MUTED), ("5000 | +1", C_ORANGE_FILL, C_ORANGE_LINE)]
    for i, (t_str, fc, ec) in enumerate(tuples):
        box(ax, 3.75 + i * 1.84, 3.62, 1.74, 0.62, fc=fc, ec=ec, lw=1.2)
        ax.text(3.75 + i * 1.84 + 0.87, 3.93, t_str, fontsize=FS_SUB - 0.3, fontweight="bold", color=C_INK, ha="center", va="center")
    ax.text(9.75, 4.58, "CAM: 3 cells, compared in compressed form", fontsize=FS_SUB - 0.3, fontweight="bold", color=C_ORANGE, ha="left", va="center")
    box(ax, 9.75, 3.52, 5.65, 0.82, fc=C_WHITE, ec=C_ORANGE, lw=1.5)
    for i, (t_str, fc, ec) in enumerate(tuples):
        box(ax, 9.90 + i * 1.80, 3.62, 1.68, 0.62, fc=fc, ec=ec, lw=1.2)
        ax.text(9.90 + i * 1.80 + 0.84, 3.93, t_str, fontsize=FS_SUB - 0.4, fontweight="bold", color=C_INK, ha="center", va="center")

    # Bottom dual callouts
    box(ax, 0.45, 1.90, 7.35, 0.95, fc=C_ORANGE_FILL, ec=C_ORANGE_LINE, lw=1.2)
    ax.text(4.12, 2.37, "↓ Fewer bytes from DDR: 192 → 144 bits here\n   (8–23% fewer bytes on dense graphs)", fontsize=FS_SUB, fontweight="bold", color=C_INK, ha="center", va="center")
    box(ax, 8.15, 1.90, 7.40, 0.95, fc=C_ORANGE_FILL, ec=C_ORANGE_LINE, lw=1.2)
    ax.text(11.85, 2.37, "↑ Denser CAM: 6 → 3 DSP48E2 cells here;\n   each cell holds up to 3 IDs in one cycle", fontsize=FS_SUB, fontweight="bold", color=C_INK, ha="center", va="center")


def draw_panel_3_xtramac_walkthrough(ax):
    setup_authentic_slide(
        ax,
        "3. [Worked Example Archetype] 4-Stage Bit-Level Pipeline Walkthrough",
        "Walking Through [Our Architecture] — One Worked Example",
        subtitle="P = A × B + C with mixed precision, computed in one 4-stage pipeline",
        takeaway="4-cycle latency  ·  II = 1  ·  datatype switchable every cycle — same pipeline runs INT, FP, and MP",
        active_sec=2, page_num="25"
    )
    # Top Worked Example Input Strip
    box(ax, 0.45, 6.22, 15.10, 0.88, fc="#E6EFF8", ec=C_NAVY_DEEP, lw=1.2)
    ax.text(8.00, 6.66, "P = A × B + C   ⇒   expected P = −4.0 (BF16)     |     A = INT4 = −3 (1101₂),   B = BF16 = 1.5,   C = FP8 = +0.5",
            fontsize=FS_SUB, fontweight="bold", color=C_NAVY_DEEP, ha="center", va="center")

    stages = [
        (0.45, "STAGE 1: Mapping", "#E6EFF8", C_NAVY_DEEP,
         ["Decode → sign·exp·mant",
          "A = −3 : [1][1][0][1]₂",
          "         → |A| = 3",
          "B = 1.5: [0][exp][1][1]",
          "→ DSP sees integers only"]),
        (4.28, "STAGE 2: DSP Multiply", "#E3F1E7", C_GREEN_LINE,
         ["One integer multiply:",
          "|A| × mantissa(B)",
          "= 3 × 1.5_mant",
          "→ Wide integer product",
          "→ SAME mul for all types"]),
        (8.11, "STAGE 3: Post-Compute", "#FDECE0", "#E87A29",
         ["Rebuild → sign·exp·mant",
          "Sign: [1] ⊕ [0] = [1] (−)",
          "Exp:  [ e_B + Δ ]",
          "Mant: [1][0][0][1] + LZC",
          "→ −4.5 (BF16)"]),
        (11.94, "STAGE 4: Decoupled Add", "#ECE7F6", C_PURPLE_LINE,
         ["Route by OUTPUT type:",
          "Output is FP → FP Adder",
          "  −4.5 + 0.5",
          "  = −4.0 (BF16)  ✓",
          "→ Output picks adder!"]),
    ]
    for sx, st_name, fc, ec, lines in stages:
        box(ax, sx, 5.12, 3.60, 0.82, fc=fc, ec=ec, lw=1.4)
        ax.text(sx + 1.80, 5.53, st_name, fontsize=FS_SUB + 0.3, fontweight="bold", color=C_INK, ha="center", va="center")
        ax.plot([sx + 1.80, sx + 1.80], [5.12, 4.78], color=ec, lw=1.6)
        box(ax, sx, 1.88, 3.60, 2.90, fc=fc, ec=ec, lw=1.2)
        for li, ltxt in enumerate(lines):
            ax.text(sx + 0.18, 4.42 - li * 0.52, ltxt, fontsize=FS_SUB - 0.3,
                    fontweight="bold" if li in (0, 4) else "normal", color=C_INK, ha="left", va="center")


def draw_panel_4_runtime_regrouping(ax):
    setup_authentic_slide(
        ax,
        "4. [Hardware-State Toggle Archetype] Low- vs. High-Degree Regrouping",
        "Part ②: run-time grouping — low-degree vs. high-degree source",
        orange_banner="Idea: regroup the CAM blocks per source vertex through a routing table, at run time",
        takeaway="Adaptive parallelism at the CAM-block level; regrouping takes a single clock cycle",
        active_sec=2, page_num="11"
    )
    # Left schematic: Routing Table + Demux + 4 Blocks
    box(ax, 0.45, 5.25, 6.80, 1.45, fc=C_GRAY_FILL, ec=C_GRAY_LINE, lw=1.2)
    ax.text(0.65, 6.38, "Routing table (N entries): block → logical group ID", fontsize=FS_SUB, fontweight="bold", color=C_INK)
    rt_cells = [("B0 → G0", C_BLUE_FILL, C_BLUE_LINE), ("B1 → G1", C_GREEN_FILL, C_GREEN_LINE),
                ("B2 → G2", "#F3D6E8", "#C0504D"), ("B3 → G3", C_ORANGE_FILL, C_ORANGE_LINE)]
    for i, (rtxt, fc, ec) in enumerate(rt_cells):
        box(ax, 0.65 + i * 1.60, 5.45, 1.45, 0.62, fc=fc, ec=ec, lw=1.2)
        ax.text(0.65 + i * 1.60 + 0.72, 5.76, rtxt, fontsize=FS_SUB, fontweight="bold", color=C_INK, ha="center", va="center")

    box(ax, 0.45, 4.25, 3.25, 0.68, fc=C_ORANGE_FILL, ec=C_ORANGE_LINE, lw=1.1)
    ax.text(2.07, 4.59, "Block index counter", fontsize=FS_SUB - 0.4, fontweight="bold", color=C_INK, ha="center", va="center")
    box(ax, 4.00, 4.25, 3.25, 0.68, fc=C_ORANGE_FILL, ec=C_ORANGE_LINE, lw=1.1)
    ax.text(5.62, 4.59, "Key replication unit", fontsize=FS_SUB - 0.4, fontweight="bold", color=C_INK, ha="center", va="center")

    box(ax, 0.45, 3.42, 6.80, 0.52, fc=C_WHITE, ec=C_MUTED, lw=1.0)
    ax.text(3.85, 3.68, "1-to-N demultiplexer", fontsize=FS_SUB, color=C_INK, ha="center", va="center")

    for i, (_, fc, ec) in enumerate(rt_cells):
        bx = 0.55 + i * 1.65
        box(ax, bx, 2.35, 1.45, 0.78, fc=fc, ec=ec, lw=1.6)
        ax.text(bx + 0.72, 2.74, f"Block {i}\nN(u{i})", fontsize=FS_SUB - 0.3, fontweight="bold", color=C_INK, ha="center", va="center")
        box(ax, bx + 0.10, 1.75, 1.25, 0.42, fc=fc, ec=ec, lw=1.0)
        ax.text(bx + 0.72, 1.96, f"Match {i}", fontsize=FS_SUB - 0.4, fontweight="bold", color=C_INK, ha="center", va="center")

    # Right explanation rows aligned with schematic levels
    notes = [
        (6.05, "Routing table: short lists → each block gets its own group ID"),
        (4.85, "Update: counter loads one short list into each block"),
        (3.65, "Search: replication unit sends a distinct key to each group"),
        (2.45, "Match: 4 independent matches/cycle — max parallelism"),
    ]
    for ny, ntxt in notes:
        ax.text(7.55, ny, "• " + ntxt, fontsize=FS_SUB, fontweight="bold" if "Match:" in ntxt else "normal",
                color=C_NAVY if "Match:" in ntxt else C_INK, ha="left", va="center")


def draw_panel_5_eval_table_callout(ax):
    setup_authentic_slide(
        ax,
        "5. [Evaluation Archetype] Table + Red Callout Box + Right Attribution",
        "Kernel time vs. FPGA baselines",
        subtitle="Table 4: Kernel time (ms) and speedup vs. Vitis Library [7] and Prior SOTA [2]",
        takeaway="Geomean, 4 channels: 10.6× / 3.5× faster than Vitis Library / Prior SOTA",
        active_sec=3, page_num="14"
    )
    # Left Table (0.45 .. 9.65)
    cols = [(0.45, 2.15, "Graph"), (2.60, 1.65, "Vitis [7]"), (4.25, 1.75, "Prior [2]"), (6.00, 1.80, "Ours 1-Ch"), (7.80, 1.95, "Ours 4-Ch")]
    for cx, cw, chdr in cols:
        box(ax, cx, 6.10, cw, 0.68, fc=C_NAVY, ec=C_WHITE, lw=0.8)
        ax.text(cx + cw / 2, 6.44, chdr, fontsize=FS_SUB - 0.2, fontweight="bold", color=C_WHITE, ha="center", va="center")

    rows = [
        ("WG (Road)", "12.4", "4.8", "2.1 (2.3×)", "0.9 (5.3×)"),
        ("Pokec (Soc)", "84.0", "29.5", "8.4 (3.5×)", "2.7 (10.9×)"),
        ("LJ (Large)", "310.2", "112.0", "24.8 (4.5×)", "7.1 (15.8×)"),
        ("Orkut (Dense)", "890.5", "340.1", "68.5 (5.0×)", "19.2 (17.7×)"),
        ("Geomean", "1.0×", "3.0×", "4.7× / 1.5×", "10.6× / 3.5×"),
    ]
    for r_i, r_vals in enumerate(rows):
        ry = 5.32 - r_i * 0.76
        is_geo = (r_i == 4)
        for c_i, val in enumerate(r_vals):
            cx, cw, _ = cols[c_i]
            fc = C_ORANGE_FILL if is_geo else (C_WHITE if r_i % 2 == 0 else C_GRAY_FILL)
            box(ax, cx, ry, cw, 0.74, fc=fc, ec=C_RULE, lw=0.8)
            ax.text(cx + cw / 2, ry + 0.37, val, fontsize=FS_SUB - 0.2,
                    fontweight="bold" if (is_geo or c_i >= 3) else "normal", color=C_INK, ha="center", va="center")

    # Signature thick RED highlight rectangle around Our columns in Geomean row!
    box(ax, 5.98, 2.24, 3.80, 0.80, fc="none", ec=C_RED_LINE, lw=2.4, zorder=5)

    # Right Regime Commentary (10.05 .. 15.55)
    ax.text(10.05, 6.35, "Single channel: 4.7× / 1.5×", fontsize=FS_SUB + 0.3, fontweight="bold", color=C_NAVY)
    ax.text(10.05, 5.75, "— Compressed CAM cell alone\n   cuts DDR traffic by 23%.", fontsize=FS_SUB, color=C_INK)
    ax.text(10.05, 4.55, "Four channels: 10.6× / 3.5×", fontsize=FS_SUB + 0.3, fontweight="bold", color=C_ORANGE)
    ax.text(10.05, 3.80, "— Dense graphs (LJ, Orkut)\n   scale linearly via 1-cycle\n   runtime block regrouping.", fontsize=FS_SUB, color=C_INK)
    ax.text(10.05, 2.55, "Resource Efficiency:", fontsize=FS_SUB + 0.3, fontweight="bold", color=C_GREEN_LINE)
    ax.text(10.05, 2.00, "— 50% fewer DSPs, 5.8× less energy.", fontsize=FS_SUB, color=C_INK)


def draw_panel_6_multi_paper_panorama(ax):
    secs = ("Vision", "Panorama", "Work 1", "Work 2", "Work 3", "Future")
    setup_authentic_slide(
        ax,
        "6. [Seminar / Defense Archetype] Multi-Paper Panorama & Bottleneck Shift",
        "Dissertation Panorama: Full-Stack Co-Design Across Memory, DSP, and Array",
        subtitle="How our MICRO, ISCA, and DAC works interlock to eliminate AI & Graph bottlenecks",
        takeaway="Each chapter resolves one physical wall and exposes the next — forming a unified hardware-software thesis",
        active_sec=1, page_num="5", sections=secs
    )
    cards = [
        (0.45, "Work 1: Memory & CAM Layer", "[MICRO '26]", C_BLUE_FILL, C_BLUE_LINE,
         ["• Bottleneck: Random DDR accesses",
          "• Idea: Compressed-domain CAM",
          "  + 1-cycle block regrouping",
          "• Result: 10.6× speedup, 5.8× eff.",
          "",
          "↓ Next Wall: Fixed-type DSPs"]),
        (5.65, "Work 2: Silicon Arithmetic Layer", "[ISCA '26]", C_GREEN_FILL, C_GREEN_LINE,
         ["• Bottleneck: Mixed-precision MAC",
          "  wastes 75% of FPGA DSP bits",
          "• Idea: Datatype-invariant integer",
          "  multiply + output-routed adder",
          "• Result: 50% fewer DSPs, II = 1",
          "↓ Next Wall: FP Multiplier Power"]),
        (10.85, "Work 3: Approximate Systolic", "[DAC / ISCA]", C_ORANGE_FILL, C_ORANGE_LINE,
         ["• Bottleneck: W4A16 LLM energy",
          "• Idea: Multiplier-free FPMA",
          "  + subnormal error compensation",
          "• Result: 6.4× TOPS/W gain with",
          "  lossless LLM perplexity",
          "✓ Completes full-stack vision!"]),
    ]
    for cx, ctitle, cvenue, fc, ec, clines in cards:
        box(ax, cx, 6.08, 4.70, 0.85, fc=ec, ec=ec, lw=1.2)
        ax.text(cx + 2.35, 6.50, f"{ctitle}\n({cvenue})", fontsize=FS_SUB, fontweight="bold", color=C_WHITE, ha="center", va="center")
        box(ax, cx, 1.88, 4.70, 4.20, fc=fc, ec=ec, lw=1.4)
        for li, ltxt in enumerate(clines):
            ax.text(cx + 0.22, 5.65 - li * 0.58, ltxt, fontsize=FS_SUB - 0.2,
                    fontweight="bold" if ("↓" in ltxt or "✓" in ltxt or "Result:" in ltxt) else "normal",
                    color=C_INK, ha="left", va="center")


def main():
    fig, axes = plt.subplots(3, 2, figsize=(18, 15.5), dpi=300)
    fig.patch.set_facecolor("#F1F5F9")

    fig.suptitle(
        "Authentic Systems & Architecture Slide Reference Sheet (16:9 Native Schematic Layouts)",
        fontsize=FS_TITLE + 2.0, fontweight="bold", color=C_INK, y=0.982
    )
    fig.text(
        0.5, 0.958,
        "Left Vertical Navy Bar (#003570)  |  Orange Idea Banner (#EF7C00)  |  5-Color Pastel Cell/Bit Schematics  |  Bottom Navy Takeaway Bar (#003D7C)  |  Bottom Dot Progress Bar",
        fontsize=FS_MAIN + 0.4, color=C_SUB, ha="center", va="center"
    )

    draw_panel_1_ram_vs_cam(axes[0, 0])
    draw_panel_2_key_idea_packing(axes[0, 1])
    draw_panel_3_xtramac_walkthrough(axes[1, 0])
    draw_panel_4_runtime_regrouping(axes[1, 1])
    draw_panel_5_eval_table_callout(axes[2, 0])
    draw_panel_6_multi_paper_panorama(axes[2, 1])

    plt.subplots_adjust(left=0.025, right=0.975, top=0.935, bottom=0.02, wspace=0.06, hspace=0.10)

    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
    os.makedirs(out_dir, exist_ok=True)
    png_path = os.path.join(out_dir, "slide_layouts_reference.png")
    svg_path = os.path.join(out_dir, "slide_layouts_reference.svg")
    fig.savefig(png_path, dpi=300)
    fig.savefig(svg_path)
    plt.close(fig)
    print("Saved authentic visual slide reference sheets to:", png_path, "and", svg_path)


if __name__ == "__main__":
    main()
