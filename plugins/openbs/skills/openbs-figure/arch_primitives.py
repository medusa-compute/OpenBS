#!/usr/bin/env python3
"""
Reusable Computer Architecture & Systems Schematic Primitives (`arch_primitives.py`)
Part of `/openbs-figure` in OpenBS (https://github.com/medusa-compute/OpenBS).

Provides publication-grade matplotlib vector primitives for ISCA, MICRO, HPCA,
ASPLOS, OSDI, SOSP, and SIGMOD figures:
  - Strict 3-tier typography constants (FS_TITLE, FS_MAIN, FS_SUB)
  - Digital datapath primitives: Isosceles MUX, V-Notch ALU/Adder, Operator Circle,
    Edge-Triggered D-FF Register, Multi-Stage Cascaded Shift Register
  - Wire & bus primitives: Forward-Slash Bit-Width (/ Nb), Electrical Solder Dot (•),
    Non-Connecting Wire Bridge Hop (⌒), Wide Block Bus Arrow (==>)
  - Memory & 2.5D/3D packaging primitives: Banked 2D SRAM + Decoder, DRAM DIMM Stick,
    3D HBM Stack with TSVs on 2.5D Interposer, Microbumps vs. Zero-Gap Cu Hybrid Bonding (HBF)
  - Queue & OS primitives: Slotted FIFO / Instruction Queue, Process Container & Wavy Threads
"""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, Polygon, Arc
import numpy as np

# ---------------------------------------------------------------------------
# Strict 3-Tier Typography Constants (Designed for ~16 x 10 inch canvas -> 2-col print)
# ---------------------------------------------------------------------------
FS_TITLE = 14.2  # Tier 1: Subfigure titles & major headers (Bold)
FS_MAIN  = 11.5  # Tier 2: Component labels, primary signals, legend items (Bold)
FS_SUB   = 9.8   # Tier 3: Bit-widths (/16b), MUX ports (0/1), register timing notes

COLORS = {
    "bg": "#FFFFFF",
    "panel_border": "#94A3B8",
    "val_pe_fill": "#D5E8D4",       # Light sage green (Compute / Value-PE / FIFO)
    "val_pe_stroke": "#2E5A27",
    "scale_pe_fill": "#E1D5E7",     # Light lavender (Scale-PE / DRAM / FP32)
    "scale_pe_stroke": "#5B3E6E",
    "scale_fill": "#FFF2CC",        # Muted yellow (Scale / Shifter / Controller)
    "scale_stroke": "#8C6D1F",
    "scale_arrow": "#B8860B",
    "int_path": "#111827",          # Black / dark charcoal for integer datapaths
    "operand_path": "#475569",      # Slate gray for operands
    "carry_path": "#1D4ED8",        # Muted blue dashed for integer carry / logic die
    "fp32_path": "#6D28D9",         # Muted purple solid for FP32 history / TSVs / threads
    "ctrl_path": "#64748B",         # Cool gray for 1-bit control signals
    "preload_path": "#64748B",      # Gray dotted for preloading
    "reg_fill": "#E2E8F0",
    "reg_stroke": "#1E293B",
    "mux_fill": "#F1F5F9",
    "mux_stroke": "#1E293B",
    "highlight_fill": "#FEF3C7",
    "highlight_stroke": "#D97706",
    "badge_fill": "#FFFBEB",
    "badge_stroke": "#B45309",
    "text_dark": "#0F172A",
    "text_muted": "#334155",
}


def configure_matplotlib_rc():
    """Configure matplotlib for TrueType font embedding (ACM/IEEE PDF compliant)."""
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "mathtext.fontset": "dejavusans",
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "svg.fonttype": "none",
    })


# ---------------------------------------------------------------------------
# Basic Shapes & Datapath Logic Primitives
# ---------------------------------------------------------------------------
def draw_box(ax, x, y, w, h, text="", facecolor="#FFFFFF", edgecolor="#111827",
             lw=1.25, ls="-", radius=0.35, fontsize=FS_MAIN, fontweight="bold",
             textcolor="#0F172A", alpha=1.0, zorder=3, subtext=""):
    if radius > 0:
        patch = FancyBboxPatch(
            (x, y), w, h,
            boxstyle=f"round,pad=0,rounding_size={radius}",
            facecolor=facecolor, edgecolor=edgecolor,
            linewidth=lw, linestyle=ls, alpha=alpha, zorder=zorder
        )
    else:
        patch = Rectangle(
            (x, y), w, h,
            facecolor=facecolor, edgecolor=edgecolor,
            linewidth=lw, linestyle=ls, alpha=alpha, zorder=zorder
        )
    ax.add_patch(patch)
    if text and subtext:
        ax.text(x + w / 2.0, y + h * 0.64, text, ha="center", va="center",
                fontsize=fontsize, fontweight=fontweight, color=textcolor, zorder=zorder + 1)
        ax.text(x + w / 2.0, y + h * 0.28, subtext, ha="center", va="center",
                fontsize=FS_SUB, fontweight="normal", color=COLORS["text_muted"], zorder=zorder + 1)
    elif text:
        ax.text(x + w / 2.0, y + h / 2.0, text, ha="center", va="center",
                fontsize=fontsize, fontweight=fontweight, color=textcolor, zorder=zorder + 1)
    return patch


def draw_panel_frame(ax, x, y, w, h, title):
    frame = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=0.6",
        facecolor="#FFFFFF", edgecolor=COLORS["panel_border"],
        linewidth=1.2, zorder=1
    )
    ax.add_patch(frame)
    ax.text(x + 1.6, y + h - 2.3, title, ha="left", va="center",
            fontsize=FS_TITLE, fontweight="bold", color=COLORS["text_dark"], zorder=10)


def draw_dff_register(ax, x, y, w, h, dashed=False, label_top="", label_bottom="", zorder=6):
    """Single edge-triggered D-Flip-Flop pipeline register with clock wedge (▷)."""
    ls = "--" if dashed else "-"
    fill = "#FFFFFF" if dashed else COLORS["reg_fill"]
    rect = Rectangle((x, y), w, h, facecolor=fill, edgecolor=COLORS["reg_stroke"],
                     linewidth=1.25, linestyle=ls, zorder=zorder)
    ax.add_patch(rect)
    tw = min(0.85, w * 0.42)
    th = min(0.95, h * 0.16)
    tri = Polygon([(x + w/2 - tw, y), (x + w/2, y + th), (x + w/2 + tw, y)],
                  closed=True, facecolor="#FFFFFF", edgecolor=COLORS["reg_stroke"],
                  linewidth=1.0, zorder=zorder + 1)
    ax.add_patch(tri)
    if label_top:
        ax.text(x + w / 2, y + h + 0.45, label_top, ha="center", va="bottom",
                fontsize=FS_SUB, fontweight="bold", color=COLORS["text_dark"], zorder=zorder + 2)
    if label_bottom:
        ax.text(x + w / 2, y - 0.5, label_bottom, ha="center", va="top",
                fontsize=FS_SUB, fontweight="bold", color=COLORS["text_muted"], zorder=zorder + 2)


def draw_shift_register(ax, x, y, w, h, n_stages=3, dashed=True, label_top="", label_bottom="", zorder=6):
    """Cascaded multi-cell Shift Register ([▷|▷|▷]) for multi-cycle delay lines."""
    ls = "--" if dashed else "-"
    fill = "#FFFFFF" if dashed else COLORS["reg_fill"]
    cw = w / n_stages
    for i in range(n_stages):
        rx = x + i * cw
        rect = Rectangle((rx, y), cw, h, facecolor=fill, edgecolor=COLORS["reg_stroke"],
                         linewidth=1.2, linestyle=ls, zorder=zorder)
        ax.add_patch(rect)
        tw = min(0.55, cw * 0.36)
        th = min(0.85, h * 0.16)
        tri = Polygon([(rx + cw/2 - tw, y), (rx + cw/2, y + th), (rx + cw/2 + tw, y)],
                      closed=True, facecolor="#FFFFFF", edgecolor=COLORS["reg_stroke"],
                      linewidth=0.95, zorder=zorder + 1)
        ax.add_patch(tri)
    if label_top:
        ax.text(x + w / 2, y + h + 0.45, label_top, ha="center", va="bottom",
                fontsize=FS_SUB, fontweight="bold", color=COLORS["text_dark"], zorder=zorder + 2)
    if label_bottom:
        ax.text(x + w / 2, y - 0.5, label_bottom, ha="center", va="top",
                fontsize=FS_SUB, fontweight="bold", color=COLORS["text_dark"], zorder=zorder + 2)


def draw_mux(ax, cx, cy, w, h, orientation="right", top_port="0", bot_port="1", zorder=6):
    """Isosceles trapezoid Multiplexer (MUX) with port labels."""
    hw, hh = w / 2.0, h / 2.0
    inset = h * 0.24 if orientation in ("right", "left") else w * 0.24
    if orientation == "right":
        pts = [(cx - hw, cy - hh), (cx + hw, cy - hh + inset),
               (cx + hw, cy + hh - inset), (cx - hw, cy + hh)]
        poly = Polygon(pts, closed=True, facecolor=COLORS["mux_fill"],
                       edgecolor=COLORS["mux_stroke"], linewidth=1.3, zorder=zorder)
        ax.add_patch(poly)
        if top_port:
            ax.text(cx - hw + 0.9, cy + hh * 0.52, top_port, ha="left", va="center",
                    fontsize=FS_SUB, fontweight="bold", color=COLORS["text_dark"], zorder=zorder + 1)
        if bot_port:
            ax.text(cx - hw + 0.9, cy - hh * 0.52, bot_port, ha="left", va="center",
                    fontsize=FS_SUB, fontweight="bold", color=COLORS["text_dark"], zorder=zorder + 1)
    elif orientation == "down":
        pts = [(cx - hw, cy + hh), (cx + hw, cy + hh),
               (cx + hw - inset, cy - hh), (cx - hw + inset, cy - hh)]
        poly = Polygon(pts, closed=True, facecolor=COLORS["mux_fill"],
                       edgecolor=COLORS["mux_stroke"], linewidth=1.3, zorder=zorder)
        ax.add_patch(poly)
        if top_port:
            ax.text(cx - hw * 0.45, cy + hh - 0.9, top_port, ha="center", va="top",
                    fontsize=FS_SUB, fontweight="bold", color=COLORS["text_dark"], zorder=zorder + 1)
        if bot_port:
            ax.text(cx + hw * 0.45, cy + hh - 0.9, bot_port, ha="center", va="top",
                    fontsize=FS_SUB, fontweight="bold", color=COLORS["text_dark"], zorder=zorder + 1)
    return poly


def draw_vnotch_adder(ax, cx, cy, w, h, symbol="+", facecolor="#F8FAFC",
                      edgecolor="#111827", zorder=6):
    """V-Notched Chevron ALU / Adder symbol."""
    hw, hh = w / 2.0, h / 2.0
    inset = h * 0.25
    notch_x = cx - hw + w * 0.28
    notch_h = hh * 0.28
    pts = [
        (cx - hw, cy + hh),
        (cx + hw, cy + hh - inset),
        (cx + hw, cy - hh + inset),
        (cx - hw, cy - hh),
        (cx - hw, cy - notch_h),
        (notch_x, cy),
        (cx - hw, cy + notch_h),
    ]
    poly = Polygon(pts, closed=True, facecolor=facecolor, edgecolor=edgecolor,
                   linewidth=1.35, zorder=zorder)
    ax.add_patch(poly)
    ax.text(cx + w * 0.1, cy, symbol, ha="center", va="center",
            fontsize=FS_MAIN, fontweight="bold", color=edgecolor, zorder=zorder + 1)
    return poly


def draw_op_circle(ax, cx, cy, r, symbol="+", facecolor="#FFFFFF", edgecolor="#111827", zorder=6):
    c = Circle((cx, cy), r, facecolor=facecolor, edgecolor=edgecolor, linewidth=1.3, zorder=zorder)
    ax.add_patch(c)
    ax.text(cx, cy - 0.03, symbol, ha="center", va="center",
            fontsize=FS_MAIN, fontweight="bold", color=edgecolor, zorder=zorder + 1)
    return c


# ---------------------------------------------------------------------------
# Wire, Bus Slash, Solder Dot & Bridge Hop Primitives
# ---------------------------------------------------------------------------
def draw_solder_dot(ax, x, y, color="#111827", r=0.52, zorder=8):
    ax.add_patch(Circle((x, y), r, facecolor=color, edgecolor=color, zorder=zorder))


def draw_bus_slash(ax, x, y, width_str, orientation="h", color="#111827",
                   text_offset=(0.0, 0.9), zorder=8):
    s = 0.72
    if orientation == "h":
        ax.plot([x - s * 0.65, x + s * 0.65], [y - s, y + s],
                color=color, linewidth=1.35, zorder=zorder)
        ax.text(x + text_offset[0], y + text_offset[1], width_str,
                ha="center", va="bottom" if text_offset[1] >= 0 else "top",
                fontsize=FS_SUB, fontweight="bold", color=color, zorder=zorder + 1)
    else:
        ax.plot([x - s, x + s], [y - s * 0.65, y + s * 0.65],
                color=color, linewidth=1.35, zorder=zorder)
        ax.text(x + text_offset[0], y + text_offset[1], width_str,
                ha="left" if text_offset[0] >= 0 else "right", va="center",
                fontsize=FS_SUB, fontweight="bold", color=color, zorder=zorder + 1)


def draw_arrow(ax, x0, y0, x1, y1, color="#111827", lw=1.5, ls="-",
               head_w=0.72, head_l=0.85, zorder=4):
    dx, dy = x1 - x0, y1 - y0
    length = np.hypot(dx, dy)
    if length < 1e-6:
        return
    ux, uy = dx / length, dy / length
    lx1 = x1 - ux * (head_l * 0.65)
    ly1 = y1 - uy * (head_l * 0.65)
    ax.plot([x0, lx1], [y0, ly1], color=color, linewidth=lw, linestyle=ls,
            solid_capstyle="butt", zorder=zorder)
    px, py = -uy, ux
    bx, by = x1 - ux * head_l, y1 - uy * head_l
    tri = Polygon([
        (x1, y1),
        (bx + px * (head_w / 2.0), by + py * (head_w / 2.0)),
        (bx - px * (head_w / 2.0), by - py * (head_w / 2.0)),
    ], closed=True, facecolor=color, edgecolor=color, linewidth=0.4, zorder=zorder + 1)
    ax.add_patch(tri)


def draw_wire_with_hops(ax, x0, y0, x1, y1, hop_xs=None, hop_r=0.68,
                        color="#111827", lw=1.4, ls="-", head_w=0.68, head_l=0.82, zorder=4):
    """Horizontal wire that hops over vertical wires at hop_xs with semi-circular bridge arcs."""
    if not hop_xs:
        draw_arrow(ax, x0, y0, x1, y1, color=color, lw=lw, ls=ls,
                   head_w=head_w, head_l=head_l, zorder=zorder)
        return
    hops = sorted(hop_xs)
    cur_x = x0
    for hx in hops:
        if hx - hop_r > cur_x:
            ax.plot([cur_x, hx - hop_r], [y0, y0], color=color, linewidth=lw,
                    linestyle=ls, solid_capstyle="butt", zorder=zorder)
        arc = Arc((hx, y0), width=2 * hop_r, height=2 * hop_r,
                  angle=0, theta1=0, theta2=180, color=color, linewidth=lw, zorder=zorder + 1)
        ax.add_patch(arc)
        cur_x = hx + hop_r
    draw_arrow(ax, cur_x, y0, x1, y1, color=color, lw=lw, ls=ls,
               head_w=head_w, head_l=head_l, zorder=zorder)


def draw_block_arrow(ax, x0, y0, x1, y1, width=1.1, head_w=2.0, head_l=1.3,
                     facecolor="#CBD5E1", edgecolor="#334155", zorder=4):
    dx, dy = x1 - x0, y1 - y0
    length = np.hypot(dx, dy)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    bx, by = x1 - ux * head_l, y1 - uy * head_l
    hw = width / 2.0
    hhw = head_w / 2.0
    pts = [
        (x0 + px * hw, y0 + py * hw),
        (bx + px * hw, by + py * hw),
        (bx + px * hhw, by + py * hhw),
        (x1, y1),
        (bx - px * hhw, by - py * hhw),
        (bx - px * hw, by - py * hw),
        (x0 - px * hw, y0 - py * hw),
    ]
    poly = Polygon(pts, closed=True, facecolor=facecolor, edgecolor=edgecolor,
                   linewidth=1.05, zorder=zorder)
    ax.add_patch(poly)


def draw_polyline_arrow(ax, pts, color="#111827", lw=1.5, ls="-",
                        head_w=0.72, head_l=0.85, zorder=4):
    if len(pts) < 2:
        return
    for i in range(len(pts) - 2):
        ax.plot([pts[i][0], pts[i+1][0]], [pts[i][1], pts[i+1][1]],
                color=color, linewidth=lw, linestyle=ls, solid_capstyle="projecting", zorder=zorder)
    draw_arrow(ax, pts[-2][0], pts[-2][1], pts[-1][0], pts[-1][1],
               color=color, lw=lw, ls=ls, head_w=head_w, head_l=head_l, zorder=zorder)
