#!/usr/bin/env python3
"""
Visual Reference Sheet for the `arch-sys-figure` Skill:
Canonical Computer Architecture (ISCA/MICRO/HPCA/ASPLOS) & Systems (OSDI/SOSP/SIGMOD)
Schematic Symbols, Memory/Packaging Topologies, Queues, and Wire Conventions.
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, Arc
import numpy as np

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "mathtext.fontset": "dejavusans",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "svg.fonttype": "none",
})

# Strictly 3 Font Sizes
FS_TITLE = 14.0
FS_MAIN  = 11.2
FS_SUB   = 9.5

from generate_sentosa_diagram import (
    COLORS, draw_box, draw_dff_register, draw_shift_register,
    draw_mux, draw_vnotch_adder, draw_op_circle, draw_solder_dot,
    draw_bus_slash, draw_wire_with_hops, draw_arrow, draw_block_arrow,
    draw_polyline_arrow, draw_panel_frame
)


def build_panel_1_datapath(ax):
    """Panel 1: Datapath Logic Primitives (MUX, ALU/Adder, Shifter, D-FF, Shift Reg, Feedback vs Feed-Forward)."""
    draw_panel_frame(ax, 1.5, 53.0, 97.5, 45.5,
                     "1. Digital Datapath & Logic Primitives (ISCA / MICRO)")

    # (1a) MUX (Data Selector)
    ax.text(11.5, 91.5, "MUX", ha="center", va="center", fontsize=FS_MAIN, fontweight="bold")
    draw_mux(ax, 12.5, 83.5, 4.4, 9.5, orientation="right", top_port="0", bot_port="1")
    draw_arrow(ax, 4.0, 86.2, 10.3, 86.2, lw=1.6)
    draw_bus_slash(ax, 6.8, 86.2, "16b", orientation="h", text_offset=(0.0, 0.7))
    draw_arrow(ax, 4.0, 80.8, 10.3, 80.8, lw=1.6)
    draw_bus_slash(ax, 6.8, 80.8, "16b", orientation="h", text_offset=(0.0, -0.95))
    draw_arrow(ax, 14.7, 83.5, 20.5, 83.5, lw=1.6)
    draw_arrow(ax, 12.5, 75.5, 12.5, 79.8, color=COLORS["ctrl_path"], lw=1.35)
    ax.text(12.5, 75.0, "sel (ctrl)", ha="center", va="top", fontsize=FS_SUB, color=COLORS["text_muted"])

    # (1b) V-Notch ALU / Adder & Multiplier & Barrel Shifter
    ax.text(38.0, 91.5, "V-Notch ALU & Shifter", ha="center", va="center", fontsize=FS_MAIN, fontweight="bold")
    draw_vnotch_adder(ax, 32.0, 83.5, 5.2, 8.8, symbol="ALU\n$+$")
    draw_arrow(ax, 25.0, 86.2, 29.4, 86.2, lw=1.6)
    draw_arrow(ax, 25.0, 80.8, 29.4, 80.8, lw=1.6)
    draw_arrow(ax, 34.6, 83.5, 39.0, 83.5, lw=1.6)
    sh_pts = [(41.5, 87.2), (50.5, 85.8), (50.5, 81.2), (41.5, 79.8)]
    ax.add_patch(Polygon(sh_pts, closed=True, facecolor=COLORS["scale_fill"], edgecolor=COLORS["scale_stroke"], lw=1.3))
    ax.text(46.0, 83.5, r"Shift $\ll/\gg$", ha="center", va="center", fontsize=FS_SUB, fontweight="bold")

    # (1c) D-FF Pipeline Register vs Multi-Stage Shift Register
    ax.text(76.5, 91.5, "D-FF vs. Shift Register", ha="center", va="center", fontsize=FS_MAIN, fontweight="bold")
    draw_dff_register(ax, 58.0, 79.5, 3.2, 8.0, dashed=False, label_top="Fixed", label_bottom="1-cyc")
    draw_dff_register(ax, 67.5, 79.5, 3.2, 8.0, dashed=True, label_top="Opt.", label_bottom="r-th")
    draw_shift_register(ax, 78.5, 79.8, 12.0, 7.4, n_stages=4, dashed=False,
                        label_top="Shift Reg", label_bottom=r"$\times D$ delay")
    draw_arrow(ax, 75.0, 83.5, 78.5, 83.5, lw=1.5)
    draw_arrow(ax, 90.5, 83.5, 95.0, 83.5, lw=1.5)

    # (1d) Local Feedback Loop (Traditional MAC) vs Feed-Forward Spatial Pipeline
    ax.text(22.5, 69.5, "Local Feedback Loop (MAC)", ha="center", va="center",
            fontsize=FS_MAIN, fontweight="bold", color="#B91C1C")
    draw_op_circle(ax, 16.5, 62.5, 2.0, symbol="+", edgecolor="#B91C1C")
    draw_dff_register(ax, 24.5, 59.2, 3.0, 6.6, dashed=False, label_top="Acc")
    draw_arrow(ax, 9.0, 62.5, 14.5, 62.5, lw=1.5)
    draw_arrow(ax, 18.5, 62.5, 24.5, 62.5, lw=1.5)
    draw_arrow(ax, 27.5, 62.5, 34.5, 62.5, lw=1.5)
    draw_solder_dot(ax, 30.5, 62.5, color="#B91C1C")
    draw_polyline_arrow(ax, [(30.5, 62.5), (30.5, 56.2), (16.5, 56.2), (16.5, 60.5)],
                        color="#B91C1C", lw=1.6, ls="-")
    ax.text(23.5, 54.0, "1-cycle loop bottleneck", ha="center", va="bottom", fontsize=FS_SUB, color="#B91C1C")

    ax.text(71.5, 69.5, "Feed-Forward Accumulation (Sentosa)", ha="center", va="center",
            fontsize=FS_MAIN, fontweight="bold", color=COLORS["fp32_path"])
    draw_arrow(ax, 49.5, 61.5, 56.5, 61.5, color=COLORS["fp32_path"], lw=1.7)
    ax.text(52.5, 62.3, "$h_{j-1}$", ha="center", va="bottom", fontsize=FS_MAIN, fontweight="bold", color=COLORS["fp32_path"])
    draw_box(ax, 56.5, 57.8, 31.0, 7.4, text="$L$-Stage Pipelined Adder", subtext="no feedback loop",
             facecolor=COLORS["scale_pe_fill"], edgecolor=COLORS["fp32_path"], lw=1.4)
    for dx in (61.5, 82.5):
        ax.plot([dx, dx], [58.4, 64.6], color=COLORS["fp32_path"], lw=1.0, ls="--")
    draw_arrow(ax, 87.5, 61.5, 95.5, 61.5, color=COLORS["fp32_path"], lw=1.7)
    ax.text(91.5, 62.3, "$h_j$", ha="center", va="bottom", fontsize=FS_MAIN, fontweight="bold", color=COLORS["fp32_path"])


def build_panel_2_wires(ax):
    """Panel 2: Bus Widths, Wire Crossings (Bridge Hops vs Solder Dots), and Arrow Hierarchy."""
    draw_panel_frame(ax, 101.0, 53.0, 97.5, 45.5,
                     "2. Wire Crossings, Bit-Width Slashes & Bus Semantics")

    # Left: Solder Dot (Connected Junction) vs Bridge Hop (Non-connecting Overpass)
    ax.text(125.0, 91.0, "Junction (Connected) vs. Bridge Hop (Overpass)",
            ha="center", va="center", fontsize=FS_MAIN, fontweight="bold")

    # Solder Dot T-junction
    ax.plot([106.0, 122.0], [83.5, 83.5], color=COLORS["int_path"], lw=1.7)
    draw_solder_dot(ax, 114.0, 83.5, color=COLORS["int_path"], r=0.65)
    draw_arrow(ax, 114.0, 83.5, 114.0, 76.5, color=COLORS["int_path"], lw=1.7)
    ax.text(114.0, 75.8, "Solder Dot (•)\nElectrical Split", ha="center", va="top", fontsize=FS_SUB, fontweight="bold")

    # Bridge Hop crossing
    draw_arrow(ax, 136.0, 88.0, 136.0, 76.5, color=COLORS["fp32_path"], lw=1.7)
    draw_wire_with_hops(ax, 128.0, 83.5, 144.5, 83.5, hop_xs=[136.0], hop_r=0.85,
                        color=COLORS["operand_path"], lw=1.7)
    ax.text(136.0, 75.8, "Bridge Arc (Hop)\nNo Connection", ha="center", va="top", fontsize=FS_SUB, fontweight="bold")

    # Right: 5-Level Line & Bus Hierarchy
    ax.text(173.0, 91.0, "Bus & Signal Line Hierarchy", ha="center", va="center", fontsize=FS_MAIN, fontweight="bold")

    # 1. Wide Block Arrow
    draw_block_arrow(ax, 152.0, 85.5, 164.0, 85.5, width=1.3, head_w=2.3, head_l=1.4,
                     facecolor="#CBD5E1", edgecolor=COLORS["operand_path"])
    ax.text(166.0, 85.5, "Wide Packed Stream / DMA Bus", ha="left", va="center", fontsize=FS_MAIN, fontweight="bold")

    # 2. Multi-bit Datapath with Slash (/ Nb)
    draw_arrow(ax, 152.0, 79.0, 164.0, 79.0, color=COLORS["int_path"], lw=1.8)
    draw_bus_slash(ax, 157.5, 79.0, "40b", orientation="h", color=COLORS["int_path"], text_offset=(0.0, 0.75))
    ax.text(166.0, 79.0, "Multi-Bit Datapath (/ $N$b slash)", ha="left", va="center", fontsize=FS_MAIN, fontweight="bold")

    # 3. Dashed Conditional / Carry Bus
    draw_arrow(ax, 152.0, 72.5, 164.0, 72.5, color=COLORS["carry_path"], lw=1.8, ls="--")
    ax.text(166.0, 72.5, "Cross-Segment Carry / Speculative", ha="left", va="center", fontsize=FS_MAIN, fontweight="bold")

    # 4. Dotted Preload / Config Path
    draw_arrow(ax, 152.0, 66.0, 164.0, 66.0, color=COLORS["preload_path"], lw=1.6, ls=":")
    ax.text(166.0, 66.0, "Weight / Scale Preload ($B, s^B$)", ha="left", va="center", fontsize=FS_MAIN, fontweight="bold")

    # 5. Thin 1-bit Control Signal
    draw_arrow(ax, 152.0, 59.5, 164.0, 59.5, color=COLORS["ctrl_path"], lw=1.2, ls="-")
    ax.text(166.0, 59.5, "1-Bit Control Signal (no slash)", ha="left", va="center", fontsize=FS_MAIN, fontweight="bold")


def build_panel_3_memory(ax):
    """Panel 3: Memory Hierarchy & 3D Packaging (SRAM Grid, DIMM, HBM with TSVs, Microbumps vs Hybrid Bonding, HBF)."""
    draw_panel_frame(ax, 1.5, 2.0, 114.0, 48.5,
                     "3. Memory & 3D Packaging (SRAM, DIMM, HBM, HBF)")

    # (3a) SRAM / Scratchpad / RegFile (2D Banked Grid + Decoder)
    ax.text(16.0, 43.8, "SRAM / RegFile / LUT", ha="center", va="center", fontsize=FS_MAIN, fontweight="bold")
    # Address decoder trapezoid on left
    dec_pts = [(5.0, 38.5), (7.8, 40.5), (7.8, 29.5), (5.0, 31.5)]
    ax.add_patch(Polygon(dec_pts, closed=True, facecolor=COLORS["scale_fill"], edgecolor=COLORS["scale_stroke"], lw=1.1))
    ax.text(6.4, 35.0, "Dec", ha="center", va="center", fontsize=FS_SUB, rotation=90, fontweight="bold")
    # 2D Grid of SRAM cells
    gx, gy, gw, gh = 8.4, 29.5, 16.0, 11.0
    ax.add_patch(Rectangle((gx, gy), gw, gh, facecolor="#E2E8F0", edgecolor=COLORS["int_path"], lw=1.2))
    for r in range(1, 4):
        ax.plot([gx, gx + gw], [gy + r * (gh / 4), gy + r * (gh / 4)], color="#475569", lw=0.8)
    for c in range(1, 4):
        ax.plot([gx + c * (gw / 4), gx + c * (gw / 4)], [gy, gy + gh], color="#475569", lw=0.8)
    ax.text(16.4, 27.6, "Banked 2D Array", ha="center", va="top", fontsize=FS_SUB, color=COLORS["text_muted"])

    # (3b) DRAM DIMM Stick
    ax.text(16.0, 21.5, "DRAM DIMM Module", ha="center", va="center", fontsize=FS_MAIN, fontweight="bold")
    dx, dy, dw, dh = 4.5, 10.5, 22.0, 8.2
    ax.add_patch(Rectangle((dx, dy), dw, dh, facecolor=COLORS["val_pe_fill"], edgecolor=COLORS["val_pe_stroke"], lw=1.2))
    # 4 black DRAM chips on the PCB
    for i in range(4):
        ax.add_patch(Rectangle((dx + 1.4 + i * 5.0, dy + 2.2), 3.8, 4.6, facecolor="#334155", edgecolor="#0F172A", lw=0.9))
    # Gold finger strip with notch at bottom
    ax.add_patch(Rectangle((dx + 0.8, dy - 1.2), 9.5, 1.2, facecolor=COLORS["scale_fill"], edgecolor=COLORS["scale_stroke"], lw=0.9))
    ax.add_patch(Rectangle((dx + 11.8, dy - 1.2), 9.4, 1.2, facecolor=COLORS["scale_fill"], edgecolor=COLORS["scale_stroke"], lw=0.9))
    ax.text(15.5, 6.8, "PCB + Chips + Notch", ha="center", va="top", fontsize=FS_SUB, color=COLORS["text_muted"])

    # (3c) HBM 3D Stack + TSVs + 2.5D Interposer
    ax.text(50.0, 43.8, "HBM (3D DRAM + TSVs)", ha="center", va="center", fontsize=FS_MAIN, fontweight="bold")
    # 2.5D Silicon Interposer at bottom
    ax.add_patch(Rectangle((31.5, 9.0), 37.0, 3.2, facecolor="#CBD5E1", edgecolor="#334155", lw=1.1, hatch="//"))
    ax.text(50.0, 6.8, "2.5D Silicon Interposer", ha="center", va="top", fontsize=FS_SUB, fontweight="bold")
    # Accelerator/GPU on left of interposer
    draw_box(ax, 32.5, 12.8, 13.0, 9.5, text="GPU /\nASIC", facecolor=COLORS["val_pe_fill"],
             edgecolor=COLORS["val_pe_stroke"], lw=1.2, radius=0.25, fontsize=FS_MAIN)
    # HBM Base Logic Die + 4 Stacked DRAM Dies on right of interposer
    hx = 48.5
    hw = 18.0
    draw_box(ax, hx, 12.8, hw, 3.6, text="Base Logic Die", facecolor="#BFDBFE",
             edgecolor=COLORS["carry_path"], lw=1.2, radius=0.15, fontsize=FS_SUB)
    for d_i in range(4):
        ddy = 17.2 + d_i * 4.5
        draw_box(ax, hx + 0.8, ddy, hw - 1.6, 3.7, text=f"DRAM Die {d_i}",
                 facecolor=COLORS["scale_pe_fill"], edgecolor=COLORS["scale_pe_stroke"],
                 lw=1.05, radius=0.1, fontsize=FS_SUB)
    # Vertical TSV lines piercing straight through the HBM stack
    for tx in (hx + 2.5, hx + hw - 2.5):
        ax.plot([tx, tx], [13.2, 34.6], color=COLORS["fp32_path"], lw=1.6, ls="-", zorder=7)
    ax.text(hx + hw / 2.0, 36.2, "Vertical TSVs", ha="center", va="bottom",
            fontsize=FS_SUB, fontweight="bold", color=COLORS["fp32_path"])

    # (3d) Microbumps vs. Hybrid Bonding & High Bandwidth Flash (HBF)
    ax.text(92.5, 43.8, "Hybrid Bonding & HBF", ha="center", va="center", fontsize=FS_MAIN, fontweight="bold")

    # Upper comparison: Microbumps (with gap + spheres)
    ax.add_patch(Rectangle((73.5, 36.2), 16.0, 3.4, facecolor=COLORS["scale_pe_fill"], edgecolor="#334155", lw=1.1))
    ax.add_patch(Rectangle((73.5, 30.8), 16.0, 3.4, facecolor="#BFDBFE", edgecolor="#334155", lw=1.1))
    for b_i in range(5):
        ax.add_patch(Circle((75.5 + b_i * 3.0, 35.2), 0.72, facecolor="#94A3B8", edgecolor="#1E293B", lw=1.0))
    ax.text(91.0, 35.2, "Microbumps\n(gap + spheres)", ha="left", va="center", fontsize=FS_SUB, fontweight="bold")

    # Lower comparison: Hybrid Bonding / HBF (Zero-gap direct Cu-Cu pads + 3D NAND on CBA Logic)
    draw_box(ax, 71.0, 16.2, 25.5, 8.2, text="3D-NAND Arrays", subtext="HBF parallel channels",
             facecolor=COLORS["scale_fill"], edgecolor=COLORS["scale_stroke"], lw=1.2, radius=0.0)
    draw_box(ax, 71.0, 9.8, 25.5, 6.4, text="CBA Logic Wafer", subtext="direct Cu-Cu bond",
             facecolor="#BFDBFE", edgecolor=COLORS["carry_path"], lw=1.2, radius=0.0)
    for p_i in range(11):
        px_pad = 72.2 + p_i * 2.15
        ax.add_patch(Rectangle((px_pad, 15.75), 1.1, 0.9, facecolor="#D97706", edgecolor="#78350F", lw=0.7, zorder=8))
    ax.text(97.2, 16.2, "Hybrid\nBond", ha="left", va="center",
            fontsize=FS_SUB, fontweight="bold", color="#B45309")


def build_panel_4_queues_os(ax):
    """Panel 4: Queues (FIFO / Instruction Queue), Controllers/Arbiters, and OS Process vs Thread."""
    draw_panel_frame(ax, 118.0, 2.0, 80.5, 48.5,
                     "4. Queues, Controllers & OS Process / Thread")

    # (4a) FIFO / Instruction Queue / ROB (Slotted Buffer)
    ax.text(158.0, 43.8, "FIFO / Instruction Queue / Issue Queue", ha="center", va="center",
            fontsize=FS_MAIN, fontweight="bold")
    qx, qy, qw, qh = 132.0, 34.5, 44.0, 6.2
    n_slots = 8
    sw = qw / n_slots
    for i in range(n_slots):
        # First 5 slots occupied (shaded), last 3 slots free (white)
        occupied = (i >= 3)
        fill = COLORS["val_pe_fill"] if occupied else "#FFFFFF"
        ax.add_patch(Rectangle((qx + i * sw, qy), sw, qh, facecolor=fill,
                               edgecolor=COLORS["val_pe_stroke"] if occupied else "#64748B", lw=1.2))
        if occupied:
            ax.text(qx + (i + 0.5) * sw, qy + qh / 2.0, f"$I_{{{7-i}}}$",
                    ha="center", va="center", fontsize=FS_SUB, fontweight="bold")
    draw_arrow(ax, 123.0, qy + qh / 2.0, qx, qy + qh / 2.0, lw=1.7)
    ax.text(127.0, qy + qh / 2.0 + 1.0, "Push", ha="center", va="bottom", fontsize=FS_SUB, fontweight="bold")
    draw_arrow(ax, qx + qw, qy + qh / 2.0, 185.0, qy + qh / 2.0, lw=1.7)
    ax.text(181.0, qy + qh / 2.0 + 1.0, "Pop", ha="center", va="bottom", fontsize=FS_SUB, fontweight="bold")
    ax.text(qx + 3.5 * sw, qy - 0.8, "tail", ha="center", va="top", fontsize=FS_SUB, color=COLORS["text_muted"])
    ax.text(qx + 7.5 * sw, qy - 0.8, "head", ha="center", va="top", fontsize=FS_SUB, color=COLORS["text_muted"])

    # (4b) OS Process (Address Space Container) + Concurrent Threads (Wavy Arrows ~~~>)
    ax.text(140.0, 27.5, "Process & Threads", ha="center", va="center", fontsize=FS_MAIN, fontweight="bold")
    draw_box(ax, 122.0, 7.5, 36.0, 17.5, text="", facecolor="#F8FAFC",
             edgecolor=COLORS["int_path"], lw=1.8, radius=0.6)
    ax.text(140.0, 22.8, "Process (Address Space)", ha="center", va="center", fontsize=FS_MAIN, fontweight="bold")
    # 3 parallel sinusoidal wavy thread arrows inside the Process container
    t_xs = [129.0, 140.0, 151.0]
    for idx, tx in enumerate(t_xs):
        ys = np.linspace(19.8, 11.2, 80)
        xs = tx + 1.05 * np.sin((ys - 11.2) * 2.1)
        ax.plot(xs, ys, color=COLORS["fp32_path"], lw=1.75, zorder=5)
        draw_arrow(ax, xs[-2], ys[-2], tx, 9.6, color=COLORS["fp32_path"], lw=1.75, head_w=0.65, head_l=0.8)
        ax.text(tx, 20.3, f"$T_{{{idx}}}$", ha="center", va="bottom", fontsize=FS_SUB,
                fontweight="bold", color=COLORS["fp32_path"])

    # (4c) Controller (FSM + CSRs) & Arbiter
    ax.text(179.5, 27.5, "Controller & Arbiter", ha="center", va="center", fontsize=FS_MAIN, fontweight="bold")
    draw_box(ax, 163.5, 16.8, 31.5, 8.2, text="Controller (FSM)", subtext="state + CSR regs",
             facecolor=COLORS["scale_fill"], edgecolor=COLORS["scale_stroke"], lw=1.3, radius=0.35)
    # Arbiter trapezoid with round-robin indicator
    draw_mux(ax, 179.2, 10.5, 4.5, 7.8, orientation="right", top_port="", bot_port="")
    ax.text(179.2, 10.5, "Arb", ha="center", va="center", fontsize=FS_SUB, fontweight="bold")
    draw_arrow(ax, 170.0, 12.2, 176.9, 12.2, lw=1.4)
    draw_arrow(ax, 170.0, 8.8, 176.9, 8.8, lw=1.4)
    draw_arrow(ax, 181.5, 10.5, 189.0, 10.5, lw=1.6)


def main():
    fig, ax = plt.subplots(figsize=(16.0, 10.0), dpi=300)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 200)
    ax.set_ylim(0, 100)
    ax.set_aspect("equal")
    ax.axis("off")

    build_panel_1_datapath(ax)
    build_panel_2_wires(ax)
    build_panel_3_memory(ax)
    build_panel_4_queues_os(ax)

    plt.subplots_adjust(left=0.005, right=0.995, top=0.995, bottom=0.005)
    fig.savefig("/home/yufeng/Research_paper/arch_sys_symbols_reference.pdf", format="pdf", bbox_inches="tight", pad_inches=0.06)
    fig.savefig("/home/yufeng/Research_paper/arch_sys_symbols_reference.svg", format="svg", bbox_inches="tight", pad_inches=0.06)
    fig.savefig("/home/yufeng/Research_paper/arch_sys_symbols_reference.png", format="png", dpi=300, bbox_inches="tight", pad_inches=0.06)
    print("Saved arch_sys_symbols_reference.{pdf,svg,png} successfully.")


if __name__ == "__main__":
    main()
