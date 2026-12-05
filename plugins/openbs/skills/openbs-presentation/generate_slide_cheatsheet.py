#!/usr/bin/env python3
"""
Generate the 16:9 Academic & Research Slide Layouts Visual Reference Sheet
(assets/slide_layouts_reference.png & .svg) for /openbs-presentation.

Displays 6 canonical 16:9 slide designs:
  1. [Weekly Sync] BLUF Executive Summary & Action-Item Scorecard
  2. [Weekly Sync] Negative-Result & Root-Cause Troubleshooting Matrix
  3. [Talk / Defense] Slide-2 Executive Summary (4-Strip Architecture)
  4. [Talk / Defense] Progressive Spotlight Architecture + Right Zoom-In
  5. [Talk / Pitch] 1-Toy-Input Visual Walkthrough (Baseline vs. Ours)
  6. [Talk / Defense] Callout-Welded Result Slide + Two-Regime Attribution
"""

import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

# Strict 3-Tier Typography (zero overlap calibrated for 16x9 coord canvas)
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Arial", "Helvetica"]
FS_TITLE = 13.0
FS_MAIN  = 9.2
FS_SUB   = 7.8

# Semantic Palette
C_INK        = "#0F172A"
C_SUB        = "#334155"
C_MUTED      = "#64748B"
C_BORDER     = "#CBD5E1"
C_BG_SLIDE   = "#FFFFFF"
C_BG_CARD    = "#F8FAFC"
C_DIM        = "#E2E8F0"

C_BLUE       = "#1D4ED8"
C_BLUE_FILL  = "#DBEAFE"
C_TEAL       = "#0F766E"
C_TEAL_FILL  = "#CCFBF1"
C_RED        = "#DC2626"
C_RED_FILL   = "#FEE2E2"
C_AMBER      = "#B45309"
C_AMBER_FILL = "#FEF3C7"
C_GREEN      = "#15803D"
C_GREEN_FILL = "#DCFCE7"


def rbox(ax, x, y, w, h, fc=C_BG_CARD, ec=C_MUTED, lw=1.2, r=0.20, zorder=2):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.0,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=zorder
    )
    ax.add_patch(patch)
    return patch


def setup_mini_slide(ax, badge_label, headline, breadcrumbs=None, active_idx=-1, footer_left="", page_str="1 / 18"):
    """Draw a 16:9 mini-slide frame (coord space: 0..16 x 0..9)."""
    ax.set_xlim(-0.2, 16.2)
    ax.set_ylim(-0.2, 9.85)
    ax.set_aspect("equal")
    ax.axis("off")

    # Wide category pill above slide (fits full title cleanly)
    rbox(ax, 0.0, 9.15, 10.6, 0.54, fc=C_INK, ec=C_INK, lw=1.0, r=0.14)
    ax.text(0.32, 9.42, badge_label, fontsize=FS_MAIN, fontweight="bold", color="#FFFFFF", ha="left", va="center", zorder=4)

    # Outer 16:9 Slide Canvas
    rbox(ax, 0.0, 0.0, 16.0, 9.0, fc=C_BG_SLIDE, ec=C_INK, lw=1.8, r=0.18, zorder=1)

    # Assertion Headline (Top-Left, strictly bounded to x <= 10.5 so it never touches breadcrumbs)
    ax.text(0.45, 8.30, headline, fontsize=FS_MAIN, fontweight="bold", color=C_INK, ha="left", va="center", zorder=4)

    # Top-Right Breadcrumbs
    if breadcrumbs:
        bw = 1.02
        gap = 0.08
        sx = 15.58 - len(breadcrumbs) * (bw + gap)
        for i, btxt in enumerate(breadcrumbs):
            act = (i == active_idx)
            bx = sx + i * (bw + gap)
            rbox(ax, bx, 8.04, bw, 0.48, fc=C_BLUE if act else C_DIM, ec=C_BLUE if act else C_MUTED, lw=0.9, r=0.12, zorder=3)
            ax.text(bx + bw / 2, 8.28, btxt, fontsize=FS_SUB, fontweight="bold" if act else "normal",
                    color="#FFFFFF" if act else C_SUB, ha="center", va="center", zorder=4)

    # Header rule
    ax.plot([0.4, 15.6], [7.78, 7.78], color=C_BORDER, lw=1.2, zorder=3)

    # Footer bar
    ax.plot([0.4, 15.6], [0.68, 0.68], color=C_BORDER, lw=0.8, zorder=3)
    ax.text(0.45, 0.34, footer_left, fontsize=FS_SUB, color=C_MUTED, ha="left", va="center", zorder=4)
    ax.text(15.55, 0.34, page_str, fontsize=FS_SUB, fontweight="bold", color=C_MUTED, ha="right", va="center", zorder=4)


def draw_panel_1_weekly_bluf(ax):
    setup_mini_slide(
        ax,
        "1. [Weekly Sync] BLUF Scorecard Slide",
        "BLUF: Sampler hit 3.8x speedup; bank conflict blocks 64-node scaling",
        footer_left="Weekly Advisor Sync | Zero Background Fluff",
        page_str="1 / 5"
    )
    # Left Card: Bottom-Line Takeaways + Ask
    rbox(ax, 0.45, 0.95, 6.75, 6.55, fc=C_BLUE_FILL, ec=C_BLUE, lw=1.4)
    ax.text(0.75, 7.05, "Key Takeaways & Today's Decisions", fontsize=FS_MAIN, fontweight="bold", color=C_BLUE, ha="left", va="center")
    lines = [
        "• Done: FP8 kernel sustains 450 MHz",
        "  (78% peak HBM BW across 6 graphs).",
        "• Blocker: Efficiency drops at 64 nodes",
        "  due to HBM bank conflict (Slide 3).",
        "",
        "★ Decisions Needed Today:",
        "  1. Approve Option A (XOR Swizzler)",
        "     vs. Option B (Slide 4).",
        "  2. Lock venue: ISCA vs. MICRO."
    ]
    for i, ln in enumerate(lines):
        ax.text(0.75, 6.42 - i * 0.56, ln, fontsize=FS_SUB, fontweight="bold" if "★" in ln else "normal",
                color=C_INK, ha="left", va="center")

    # Right Top: Action-Item Scorecard Table
    rbox(ax, 7.45, 3.35, 8.10, 4.15, fc=C_BG_CARD, ec=C_MUTED, lw=1.2)
    ax.text(7.75, 7.05, "Action-Item Scorecard (vs. Last Week)", fontsize=FS_MAIN, fontweight="bold", color=C_INK, ha="left", va="center")
    rows = [
        ("1. Out-of-Order Sampler", "DONE", C_GREEN_FILL, C_GREEN, "Slide 2 (+3.8x)"),
        ("2. Large Graph Eval (LJ)", "70% RUN", C_AMBER_FILL, C_AMBER, "ETA: Wed"),
        ("3. 64-Node Scaling Test", "BLOCKED", C_RED_FILL, C_RED, "Slide 3 Cause"),
    ]
    for idx, (task, status, s_fc, s_ec, note) in enumerate(rows):
        ry = 5.85 - idx * 1.05
        rbox(ax, 7.70, ry, 3.85, 0.82, fc="#FFFFFF", ec=C_BORDER, lw=0.9, r=0.10)
        ax.text(7.88, ry + 0.41, task, fontsize=FS_SUB, color=C_INK, ha="left", va="center")
        rbox(ax, 11.70, ry, 1.50, 0.82, fc=s_fc, ec=s_ec, lw=1.1, r=0.10)
        ax.text(12.45, ry + 0.41, status, fontsize=FS_SUB, fontweight="bold", color=s_ec, ha="center", va="center")
        ax.text(13.35, ry + 0.41, note, fontsize=FS_SUB, color=C_SUB, ha="left", va="center")

    # Right Bottom: Milestone Readiness
    rbox(ax, 7.45, 0.95, 8.10, 2.15, fc=C_TEAL_FILL, ec=C_TEAL, lw=1.2)
    ax.text(7.75, 2.68, "Paper Readiness Tracker (Due in 18 Days)", fontsize=FS_MAIN, fontweight="bold", color=C_TEAL, ha="left", va="center")
    ax.text(7.75, 2.02, "• Draft: Sec 1-3 Done | Sec 4 (80%) | Sec 5 (50%)", fontsize=FS_SUB, color=C_INK, ha="left", va="center")
    ax.text(7.75, 1.42, "• Figures: Fig. 1-3 Locked | Fig. 4-5 awaiting fix", fontsize=FS_SUB, color=C_INK, ha="left", va="center")


def draw_panel_2_troubleshooting(ax):
    setup_mini_slide(
        ax,
        "2. [Weekly Sync] Root-Cause Troubleshooting Matrix",
        "Throughput drops 42% at 64 nodes; root cause is HBM bank conflict",
        footer_left="Show Systematic Engineering Diagnosis — Not Just 'It Failed'",
        page_str="3 / 5"
    )
    # Symptom strip
    rbox(ax, 0.45, 6.55, 15.1, 0.98, fc=C_RED_FILL, ec=C_RED, lw=1.3)
    ax.text(0.75, 7.04, "Observed Symptom: Scaling efficiency drops from 89% (32 nodes) to 51% (64 nodes) on skewed graphs.",
            fontsize=FS_SUB, fontweight="bold", color=C_RED, ha="left", va="center")

    # Table Header
    cols = [(0.45, 3.6, "Suspected Hypothesis"), (4.15, 3.9, "Diagnostic Test Run"),
            (8.15, 4.3, "Measured Evidence"), (12.55, 3.0, "Verdict")]
    for cx, cw, ctitle in cols:
        rbox(ax, cx, 5.55, cw, 0.80, fc=C_INK, ec=C_INK, lw=1.0, r=0.08)
        ax.text(cx + cw / 2, 5.95, ctitle, fontsize=FS_SUB, fontweight="bold", color="#FFFFFF", ha="center", va="center")

    t_rows = [
        ("H1: L2 Cache Thrashing", "Profiled L2 hit rate counters", "Hit rate stays > 91.4%", "RULED OUT", C_BG_CARD, C_MUTED),
        ("H2: Atomic Contention", "Thread-local buffer test", "Latency unchanged (14.2 ms)", "RULED OUT", C_BG_CARD, C_MUTED),
        ("H3: HBM Bank Conflict", "Applied XOR address hash", "Bank stalls dropped 74%->9%", "CONFIRMED ★", C_GREEN_FILL, C_GREEN),
    ]
    for r_idx, (h_txt, test_txt, ev_txt, verd_txt, v_fc, v_ec) in enumerate(t_rows):
        ry = 4.35 - r_idx * 1.15
        vals = [h_txt, test_txt, ev_txt]
        for c_i, val in enumerate(vals):
            cx, cw, _ = cols[c_i]
            rbox(ax, cx, ry, cw, 1.02, fc="#FFFFFF", ec=C_BORDER, lw=1.0, r=0.08)
            ax.text(cx + 0.18, ry + 0.51, val, fontsize=FS_SUB, color=C_INK, ha="left", va="center")
        vx, vw, _ = cols[3]
        rbox(ax, vx, ry, vw, 1.02, fc=v_fc, ec=v_ec, lw=1.3, r=0.08)
        ax.text(vx + vw / 2, ry + 0.51, verd_txt, fontsize=FS_SUB, fontweight="bold", color=v_ec, ha="center", va="center")

    # Fix bar
    rbox(ax, 0.45, 0.95, 15.1, 0.92, fc=C_BLUE_FILL, ec=C_BLUE, lw=1.3)
    ax.text(0.75, 1.41, "Next Action: Integrate 1-cycle XOR Bank Swizzler into Address Unit (ETA: Wednesday; see Slide 4).",
            fontsize=FS_SUB, fontweight="bold", color=C_BLUE, ha="left", va="center")


def draw_panel_3_exec_summary(ax):
    secs = ["Prob", "Gap", "Design", "Eval"]
    setup_mini_slide(
        ax,
        "3. [Talk / Defense] Slide-2 Executive Summary",
        "Executive Summary: [System] achieves 71x speedup over SOTA",
        breadcrumbs=secs, active_idx=0,
        footer_left="[Author et al., ISCA '26] | 4-Strip Summary in First 90 Seconds",
        page_str="2 / 18"
    )
    strips = [
        ("1. PROBLEM", "GPU accelerators utilize < 0.9% of peak HBM bandwidth once graphs exceed L2 cache.", C_RED_FILL, C_RED),
        ("2. KEY INSIGHT", "Markovian walks confine state to current vertex, enabling stateless decomposition.", C_AMBER_FILL, C_AMBER),
        ("3. MECHANISM", "Co-designs (a) Out-of-Order Sampler and (b) Shared Bit-Group Datapath (II = 1).", C_BLUE_FILL, C_BLUE),
        ("4. RESULTS", "71.0x faster than SOTA GPU (geomean 18.4x)  |  3.4x energy eff.  |  1.92% area.", C_GREEN_FILL, C_GREEN),
    ]
    for idx, (tag, body, fc, ec) in enumerate(strips):
        sy = 6.18 - idx * 1.68
        rbox(ax, 0.45, sy, 3.25, 1.38, fc=fc, ec=ec, lw=1.4, r=0.14)
        ax.text(2.07, sy + 0.69, tag, fontsize=FS_MAIN, fontweight="bold", color=ec, ha="center", va="center")
        rbox(ax, 3.90, sy, 11.65, 1.38, fc="#FFFFFF", ec=ec, lw=1.2, r=0.14)
        ax.text(4.20, sy + 0.69, body, fontsize=FS_SUB, fontweight="bold" if idx == 3 else "normal", color=C_INK, ha="left", va="center")


def draw_panel_4_spotlight_arch(ax):
    secs = ["Prob", "Gap", "Design", "Eval"]
    setup_mini_slide(
        ax,
        "4. [Talk / Defense] Progressive Spotlight Architecture",
        "Out-of-Order Sampler eliminates HBM stalls via stateless split",
        breadcrumbs=secs, active_idx=2,
        footer_left="Dim Inactive Blocks to 25% Slate | Zoom In on Active Module",
        page_str="8 / 18"
    )
    # Left 60%: Top-Level Architecture with Dimmed Context + Spotlighted Stage
    rbox(ax, 0.45, 0.95, 9.1, 6.55, fc=C_BG_CARD, ec=C_MUTED, lw=1.2)
    ax.text(0.75, 7.05, "Top-Level Pipeline (Build 1: Spotlight Stage 1)", fontsize=FS_MAIN, fontweight="bold", color=C_INK, ha="left", va="center")

    # Stage 0 (Dimmed)
    rbox(ax, 0.85, 5.35, 8.3, 1.12, fc=C_DIM, ec=C_MUTED, lw=1.0, r=0.12)
    ax.text(5.0, 5.91, "Stage 0: Query Parser & Frontier Queue (Dimmed 25%)", fontsize=FS_SUB, color=C_MUTED, ha="center", va="center")

    # Stage 1 (100% Spotlight)
    rbox(ax, 0.85, 3.30, 8.3, 1.55, fc=C_BLUE_FILL, ec=C_BLUE, lw=2.2, r=0.14)
    ax.text(5.0, 4.32, "★ STAGE 1: OUT-OF-ORDER SAMPLER (100%)", fontsize=FS_MAIN, fontweight="bold", color=C_BLUE, ha="center", va="center")
    ax.text(5.0, 3.72, "Stateless Sub-Query Splitter + HBM Reorder Buffer", fontsize=FS_SUB, color=C_INK, ha="center", va="center")

    # Stage 2 (Dimmed)
    rbox(ax, 0.85, 1.65, 8.3, 1.12, fc=C_DIM, ec=C_MUTED, lw=1.0, r=0.12)
    ax.text(5.0, 2.21, "Stage 2: Reduction Tree & Writeback (Dimmed 25%)", fontsize=FS_SUB, color=C_MUTED, ha="center", va="center")

    # Projection lines to Zoom-In Box
    ax.plot([9.15, 9.85], [4.85, 7.45], color=C_BLUE, lw=1.2, ls="--")
    ax.plot([9.15, 9.85], [3.30, 0.95], color=C_BLUE, lw=1.2, ls="--")

    # Right 38%: Zoom-In Microarchitecture Card
    rbox(ax, 9.85, 0.95, 5.7, 6.55, fc=C_BLUE_FILL, ec=C_BLUE, lw=1.8)
    ax.text(10.15, 7.05, "Zoom-In: Stage 1 Datapath", fontsize=FS_MAIN, fontweight="bold", color=C_BLUE, ha="left", va="center")

    # Mini schematic inside Zoom-In
    rbox(ax, 10.15, 5.25, 2.3, 1.15, fc="#FFFFFF", ec=C_BLUE, lw=1.2, r=0.10)
    ax.text(11.3, 5.82, "4:1 MUX\n(/ 16b)", fontsize=FS_SUB, fontweight="bold", color=C_INK, ha="center", va="center")

    rbox(ax, 12.85, 5.25, 2.4, 1.15, fc="#FFFFFF", ec=C_TEAL, lw=1.2, r=0.10)
    ax.text(14.05, 5.82, "V-Notch ALU\n(Offset Add)", fontsize=FS_SUB, fontweight="bold", color=C_TEAL, ha="center", va="center")

    rbox(ax, 10.15, 3.65, 5.1, 1.12, fc="#FFFFFF", ec=C_BLUE, lw=1.2, r=0.10)
    ax.text(12.7, 4.21, "8-Slot Shift Register [D|D|D|D]", fontsize=FS_SUB, fontweight="bold", color=C_INK, ha="center", va="center")

    ax.text(10.15, 2.85, "• Initiation Interval: II = 1 cycle", fontsize=FS_SUB, fontweight="bold", color=C_GREEN, ha="left", va="center")
    ax.text(10.15, 2.22, "• Zero on-chip lock contention", fontsize=FS_SUB, color=C_INK, ha="left", va="center")
    ax.text(10.15, 1.58, "• Sustains 450 MHz on Alveo U250", fontsize=FS_SUB, color=C_INK, ha="left", va="center")


def draw_panel_5_toy_walkthrough(ax):
    secs = ["Prob", "Gap", "Design", "Eval"]
    setup_mini_slide(
        ax,
        "5. [Talk / Pitch] 1-Toy-Input Visual Walkthrough",
        "Walkthrough: Processing a 4-element 3-bit vector in 1 cycle",
        breadcrumbs=secs, active_idx=2,
        footer_left="Never Show Code/Equations — Trace 1 Concrete Toy Input!",
        page_str="10 / 18"
    )
    # Toy input banner
    rbox(ax, 0.45, 6.45, 15.1, 1.02, fc=C_BG_CARD, ec=C_INK, lw=1.3)
    ax.text(8.0, 6.96, "Concrete Toy Input:  Vector X = [ 5 (101b), 2 (010b), 7 (111b), 1 (001b) ]  *  Weight W = [ 3, -1, 2, 4 ]",
            fontsize=FS_SUB, fontweight="bold", color=C_INK, ha="center", va="center")

    # Left: Baseline Execution (Red)
    rbox(ax, 0.45, 0.95, 7.3, 5.22, fc=C_RED_FILL, ec=C_RED, lw=1.5)
    ax.text(0.75, 5.72, "Baseline Packed SIMD (4 Cycles, 68% Waste)", fontsize=FS_SUB + 0.6, fontweight="bold", color=C_RED, ha="left", va="center")
    b_steps = [
        "Cycle 1: Shift & Mask Elem 0    --> [Stall]",
        "Cycle 2: Sign-Extend Elem 1     --> [Stall]",
        "Cycle 3: Unpack Elems 2 & 3     --> [Stall]",
        "Cycle 4: SIMD Multiply-Accum    --> [Done]",
        "",
        "Bottleneck: 3 of 4 cycles wasted on shifts!"
    ]
    for i, st in enumerate(b_steps):
        ax.text(0.75, 4.98 - i * 0.65, st, fontsize=FS_SUB, fontweight="bold" if "Bottleneck" in st else "normal",
                color=C_RED if "Bottleneck" in st else C_INK, ha="left", va="center")

    # Right: Our Execution (Green)
    rbox(ax, 8.25, 0.95, 7.3, 5.22, fc=C_GREEN_FILL, ec=C_GREEN, lw=1.5)
    ax.text(8.55, 5.72, "Our Bit-Group Datapath (1 Cycle, Zero Shift)", fontsize=FS_SUB + 0.6, fontweight="bold", color=C_GREEN, ha="left", va="center")
    o_steps = [
        "Cycle 1 (Fully Pipelined, II = 1):",
        "  1. Crossbar routes all four 3b slices",
        "  2. Shared DSP-LUT array computes 4 products",
        "  3. V-Notch Adder Tree reduces sum in 1 cycle",
        "",
        "Result: 4.0x throughput, 0 auxiliary instrs!"
    ]
    for i, st in enumerate(o_steps):
        ax.text(8.55, 4.98 - i * 0.65, st, fontsize=FS_SUB, fontweight="bold" if "Result:" in st else "normal",
                color=C_GREEN if "Result:" in st else C_INK, ha="left", va="center")


def draw_panel_6_results_and_panorama(ax):
    secs = ["Vision", "Map", "Ch.3", "Ch.4", "Eval"]
    setup_mini_slide(
        ax,
        "6. [Talk / Defense] Callout-Welded Result Slide",
        "[System] achieves up to 71.0x speedup over SOTA",
        breadcrumbs=secs, active_idx=4,
        footer_left="Weld Callout Badges on Bars  +  Explain Both Small & Large Regimes",
        page_str="14 / 18"
    )
    # Left 58%: Callout-Welded Bar Chart
    rbox(ax, 0.45, 0.95, 8.8, 6.55, fc="#FFFFFF", ec=C_BLUE, lw=1.4)
    ax.text(0.75, 7.05, "Throughput (GQPS) — Higher is Better ↑", fontsize=FS_MAIN, fontweight="bold", color=C_BLUE, ha="left", va="center")

    # Draw axes & bars
    ax.plot([1.2, 8.8], [1.8, 1.8], color=C_INK, lw=1.2, zorder=3)
    ax.plot([1.2, 1.2], [1.8, 6.2], color=C_INK, lw=1.2, zorder=3)

    groups = [("WG (Cached)", 0.65, 1.45, "2.24x"), ("Pokec (Med)", 0.55, 2.85, "24.5x"), ("LJ (Large HBM)", 0.45, 4.15, "★ 71.0x")]
    for g_idx, (g_name, h_base, h_ours, badge) in enumerate(groups):
        gx = 1.75 + g_idx * 2.45
        # Baseline bar
        ax.add_patch(Rectangle((gx, 1.8), 0.72, h_base, facecolor=C_DIM, edgecolor=C_MUTED, lw=1.0, zorder=3))
        # Ours bar
        ax.add_patch(Rectangle((gx + 0.78, 1.8), 0.72, h_ours, facecolor=C_BLUE, edgecolor=C_INK, lw=1.1, zorder=3))
        # Callout pill welded directly above Ours bar
        rbox(ax, gx + 0.42, 1.92 + h_ours, 1.45, 0.48, fc=C_GREEN_FILL if "71" in badge else C_BLUE_FILL,
             ec=C_GREEN if "71" in badge else C_BLUE, lw=1.1, r=0.10, zorder=4)
        ax.text(gx + 1.14, 2.16 + h_ours, badge, fontsize=FS_SUB, fontweight="bold",
                color=C_GREEN if "71" in badge else C_BLUE, ha="center", va="center", zorder=5)
        ax.text(gx + 0.75, 1.38, g_name, fontsize=FS_SUB, color=C_INK, ha="center", va="center")

    # Right 39%: Two-Regime Attribution
    rbox(ax, 9.55, 0.95, 6.0, 6.55, fc=C_BLUE_FILL, ec=C_BLUE, lw=1.4)
    ax.text(9.85, 7.05, "Two-Regime Result Attribution", fontsize=FS_MAIN, fontweight="bold", color=C_BLUE, ha="left", va="center")
    r_lines = [
        "1. Large HBM Graphs (LJ — 71.0x):",
        "   GPU thrashes L2 (<0.9% BW).",
        "   Ours sustains 78% HBM BW via",
        "   out-of-order request queues.",
        "",
        "2. Small Cached Graphs (WG — 2.24x):",
        "   Even when GPU caches WG in L2,",
        "   Ours wins by 2.24x via II=1",
        "   pipelined sampling.",
        "",
        "★ Takeaway: Wins in both regimes."
    ]
    for i, rl in enumerate(r_lines):
        ax.text(9.85, 6.38 - i * 0.48, rl, fontsize=FS_SUB, fontweight="bold" if ("1." in rl or "2." in rl or "★" in rl) else "normal",
                color=C_INK, ha="left", va="center")


def main():
    fig, axes = plt.subplots(3, 2, figsize=(18, 15.5), dpi=300)
    fig.patch.set_facecolor("#F1F5F9")

    fig.suptitle(
        "Academic & Research Slide Design Reference Sheet (16:9 Assertion-Evidence Layouts)",
        fontsize=FS_TITLE + 2.5, fontweight="bold", color=C_INK, y=0.982
    )
    fig.text(
        0.5, 0.958,
        "Strict 3-Tier Typography (>=14pt)  |  Declarative Assertion Headlines  |  Slide-2 Executive Summary  |  Progressive Spotlight  |  1-Toy Walkthrough  |  Callout-Welded Plots",
        fontsize=FS_MAIN + 0.5, color=C_SUB, ha="center", va="center"
    )

    draw_panel_1_weekly_bluf(axes[0, 0])
    draw_panel_2_troubleshooting(axes[0, 1])
    draw_panel_3_exec_summary(axes[1, 0])
    draw_panel_4_spotlight_arch(axes[1, 1])
    draw_panel_5_toy_walkthrough(axes[2, 0])
    draw_panel_6_results_and_panorama(axes[2, 1])

    plt.subplots_adjust(left=0.025, right=0.975, top=0.935, bottom=0.02, wspace=0.06, hspace=0.10)

    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
    os.makedirs(out_dir, exist_ok=True)
    png_path = os.path.join(out_dir, "slide_layouts_reference.png")
    svg_path = os.path.join(out_dir, "slide_layouts_reference.svg")
    fig.savefig(png_path, dpi=300)
    fig.savefig(svg_path)
    plt.close(fig)
    print("Saved visual slide reference sheets to:", png_path, "and", svg_path)


if __name__ == "__main__":
    main()
