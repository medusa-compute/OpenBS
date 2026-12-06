#!/usr/bin/env python3
"""
Authentic Systems & Architecture Slide Builder (python-pptx) for /openbs-presentation.
Directly modeled on the exact visual geometry, color palettes, bit-level/cell-level
native PowerPoint schematics, multi-slide progressive builds, and bottom takeaway
banners from our real MICRO / ISCA / SIGMOD decks (HiCAM, XtraMAC, NeutronStar, AxCore).

Key Visual DNA Enforced:
  1. Two Authentic Master Chrome Styles:
     - Style A (HiCAM / NUS Classic):
       * Top Title (28pt Bold, L=0.60", T=0.32") + 1-line Subtitle/Premise (18pt, T=1.20")
         or Top Orange Idea Banner (#EF7C00, L=0.60", T=1.45", W=12.13", H=0.62")
       * Full-Width Bottom Navy Takeaway Banner (#003D7C, L=0.60", T=6.16", W=12.13", H=0.62", 20pt Bold White)
       * Bottom-Left Dot-Separated Progress Bar (L=0.60", T=6.98", 16pt):
         "Motivation   ·   Key idea   ·   Design   ·   Evaluation   ·   Summary" (active section highlighted)
       * Bottom-Right Slide Number (L=12.10", T=6.98", 16pt)
     - Style B (XtraMAC / Vertical Navy Bar + 4-Color Pastel Pipeline):
       * Left Vertical Navy Accent Bar (#003570, L=0.50", T=0.45", W=0.09", H=0.65")
       * Title (24-28pt Bold Arial, L=0.74", T=0.40") + 1-Line Premise Subtitle (16-18pt, L=0.74", T=1.02")
       * Bottom Divider Line (#D9DFE6, L=0.50", T=7.05", W=12.40", H=0.01")
       * Full-Width Bottom Takeaway Strip (#003570 Navy or #EEF6EE Pastel, L=0.55", T=6.02", W=12.25", H=0.52")
  2. Fine-Grained Native Shape Schematics (Never giant text-wall boxes!):
     - Bit-level cells (0.22"x0.24" in Consolas), Memory/CAM word arrays, 4-Stage Pipeline columns
       with the 5-color soft pastel semantic palette:
       * Soft Blue   (#DCE6F2 / #E6EFF8, border #2E75B6 / #003570)
       * Soft Green  (#E2F0D9 / #E3F1E7, border #2E7D32)
       * Soft Orange (#FCE4CC / #FDECE0, border #EF7C00 / #E87A29)
       * Soft Red    (#FDECEC / #FDE8E8, border #C00000 / #C62828)
       * Soft Purple (#ECE7F6 / #F3D6E8, border #6A40A0 / #C0504D)
  3. Multi-Slide Progressive Builds & Hardware-State Toggling:
     - Worked example walkthroughs built across consecutive slides (Stage 1 -> Stage 2 -> Stage 3 -> Stage 4)
     - Regime toggle slides ("Same hardware as previous slide; only the routing table changes")
  4. Evaluation Table + Red Highlight Callout Box + Right Regime Commentary + Bottom Geomean Banner.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ==============================================================================
# 1. AUTHENTIC COLOR PALETTE (Extracted from HiCAM MICRO'26 & XtraMAC ISCA'26)
# ==============================================================================
FONT_SANS = "Arial"
FONT_MONO = "Consolas"

# Primary Brand & Ink Colors
C_NAVY_NUS    = RGBColor(0x00, 0x3D, 0x7C)  # #003D7C (HiCAM bottom takeaway banner)
C_NAVY_DEEP   = RGBColor(0x00, 0x35, 0x70)  # #003570 (XtraMAC left vertical bar & headers)
C_ORANGE_NUS  = RGBColor(0xEF, 0x7C, 0x00)  # #EF7C00 (HiCAM Key Idea banner & active wires)
C_ORANGE_WARM = RGBColor(0xE8, 0x7A, 0x29)  # #E87A29 (XtraMAC Stage 3 & category header)
C_INK         = RGBColor(0x1E, 0x29, 0x3B)
C_SUBINK      = RGBColor(0x47, 0x55, 0x69)
C_MUTED       = RGBColor(0x7F, 0x7F, 0x7F)
C_RULE_GRAY   = RGBColor(0xD9, 0xDF, 0xE6)
C_WHITE       = RGBColor(0xFF, 0xFF, 0xFF)

# 5-Color Soft Pastel Semantic Palette for Schematics & Bit Cells
C_BLUE_FILL   = RGBColor(0xDC, 0xE6, 0xF2)  # #DCE6F2 (Stage 1 / CAM Cell / Group 0)
C_BLUE_LINE   = RGBColor(0x2E, 0x75, 0xB6)  # #2E75B6
C_GREEN_FILL  = RGBColor(0xE2, 0xF0, 0xD9)  # #E2F0D9 (Stage 2 / Match ✓ / INT Path)
C_GREEN_LINE  = RGBColor(0x2E, 0x7D, 0x32)  # #2E7D32
C_ORANGE_FILL = RGBColor(0xFC, 0xE4, 0xCC)  # #FCE4CC (Search Key / Stage 3 / Highlight)
C_ORANGE_LINE = RGBColor(0xEF, 0x7C, 0x00)  # #EF7C00
C_RED_FILL    = RGBColor(0xFD, 0xEC, 0xEC)  # #FDECEC (Mismatch ✗ / Sign Bit / Bottleneck)
C_RED_LINE    = RGBColor(0xC0, 0x00, 0x00)  # #C00000
C_PURPLE_FILL = RGBColor(0xEC, 0xE7, 0xF6)  # #ECE7F6 (Stage 4 / FP Path / Group 2)
C_PURPLE_LINE = RGBColor(0x6A, 0x40, 0xA0)  # #6A40A0
C_GRAY_FILL   = RGBColor(0xF2, 0xF2, 0xF2)  # #F2F2F2 (Neutral memory / DDR block)
C_GRAY_LINE   = RGBColor(0xA6, 0xA6, 0xA6)


def create_widescreen_deck() -> Presentation:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


def add_blank_slide(prs: Presentation):
    return prs.slides.add_slide(prs.slide_layouts[6])


def add_box(slide, left, top, width, height, text="", font_size=16, bold=False,
            color=C_INK, fill_rgb=None, line_rgb=None, line_pt=1.0,
            align=PP_ALIGN.CENTER, font_name=FONT_SANS, rounded=False):
    """Draw a clean native rectangle/rounded-rect cell (for bit boxes, memory words, stage headers, or banners)."""
    stype = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(stype, Inches(left), Inches(top), Inches(width), Inches(height))
    if rounded and hasattr(shp, "adjustments") and len(shp.adjustments) > 0:
        shp.adjustments[0] = 0.08
    if fill_rgb is not None:
        shp.fill.solid()
        shp.fill.fore_color.rgb = fill_rgb
    else:
        shp.fill.background()

    if line_rgb is not None and line_pt > 0:
        shp.line.color.rgb = line_rgb
        shp.line.width = Pt(line_pt)
    else:
        shp.line.fill.background()

    if text != "":
        tf = shp.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = Inches(0.06)
        tf.margin_right = Inches(0.06)
        tf.margin_top = Inches(0.02)
        tf.margin_bottom = Inches(0.02)
        for idx, line_str in enumerate(text.split("\n")):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.text = line_str
            p.alignment = align
            p.font.name = font_name
            p.font.size = Pt(font_size)
            p.font.bold = bold
            p.font.color.rgb = color
    return shp


def add_text(slide, left, top, width, height, text, font_size=18, bold=False,
             color=C_INK, align=PP_ALIGN.LEFT, font_name=FONT_SANS):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for idx, line_str in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.text = line_str
        p.alignment = align
        p.font.name = font_name
        p.font.size = Pt(font_size)
        p.font.bold = bold
        p.font.color.rgb = color
        p.space_after = Pt(3)
    return tb


def add_hicam_chrome(slide, title: str, subtitle: str = "", active_sec: int = 0,
                     takeaway_banner: str = "", page_num: int = 1,
                     sections=("Motivation", "Key idea", "Design", "Evaluation", "Summary"),
                     orange_idea_banner: str = ""):
    """
    Apply authentic HiCAM (MICRO'26) + XtraMAC (ISCA'26) hybrid slide chrome:
      - Left vertical navy accent bar (0.50", 0.36", 0.08" x 0.62", #003D7C)
      - Title (28pt Bold, L=0.68", T=0.32")
      - Optional 1-line subtitle (18pt, L=0.68", T=1.12") OR Orange Idea Banner (#EF7C00, T=1.22")
      - Full-width Bottom Navy Takeaway Banner (#003D7C, L=0.60", T=6.16", W=12.13", H=0.58", White 19pt Bold)
      - Bottom divider line (#D9DFE6, T=6.88")
      - Bottom-left dot-separated section progress bar (L=0.60", T=6.98", 15pt) with active section bolded in Navy/Orange
      - Bottom-right slide number (L=12.10", T=6.98", 15pt Bold)
    """
    # 1. Left vertical navy bar + Title
    add_box(slide, 0.50, 0.35, 0.09, 0.62, fill_rgb=C_NAVY_NUS)
    add_text(slide, 0.68, 0.32, 11.95, 0.68, title, font_size=26, bold=True, color=C_INK)

    # 2. Subtitle or Orange Idea Banner
    if orange_idea_banner:
        add_box(slide, 0.60, 1.18, 12.13, 0.56, text=f"  ★ {orange_idea_banner}",
                font_size=18, bold=True, color=C_WHITE, fill_rgb=C_ORANGE_NUS,
                line_rgb=C_ORANGE_NUS, align=PP_ALIGN.LEFT, rounded=True)
    elif subtitle:
        add_text(slide, 0.68, 1.04, 11.95, 0.38, subtitle, font_size=17, bold=False, color=C_SUBINK)

    # 3. Full-Width Bottom Navy Takeaway Banner (Signature HiCAM / XtraMAC move)
    if takeaway_banner:
        add_box(slide, 0.60, 6.16, 12.13, 0.58, text=takeaway_banner,
                font_size=18, bold=True, color=C_WHITE, fill_rgb=C_NAVY_NUS,
                line_rgb=C_NAVY_NUS, align=PP_ALIGN.CENTER, rounded=False)

    # 4. Bottom thin rule
    add_box(slide, 0.60, 6.88, 12.13, 0.015, fill_rgb=C_RULE_GRAY)

    # 5. Bottom-Left Dot-Separated Progress Bar ("Motivation  ·  Key idea  ·  Design  ·  Evaluation  ·  Summary")
    if sections:
        tb = slide.shapes.add_textbox(Inches(0.60), Inches(6.96), Inches(10.0), Inches(0.36))
        tf = tb.text_frame
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        for idx, sec in enumerate(sections):
            if idx > 0:
                r_sep = p.add_run()
                r_sep.text = "   ·   "
                r_sep.font.name = FONT_SANS
                r_sep.font.size = Pt(15)
                r_sep.font.color.rgb = C_MUTED
            r = p.add_run()
            r.text = sec
            r.font.name = FONT_SANS
            r.font.size = Pt(15)
            if idx == active_sec:
                r.font.bold = True
                r.font.color.rgb = C_ORANGE_NUS
            else:
                r.font.bold = False
                r.font.color.rgb = C_MUTED

    # 6. Bottom-Right Slide Number
    add_text(slide, 11.80, 6.96, 0.93, 0.36, str(page_num),
             font_size=15, bold=True, color=C_MUTED, align=PP_ALIGN.RIGHT)


def style_data_table(table, col_widths, highlight_rows=()):
    for idx, w in enumerate(col_widths):
        table.columns[idx].width = Inches(w)
    for r_idx, row in enumerate(table.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r_idx == 0:
                cell.fill.fore_color.rgb = C_NAVY_NUS
            elif r_idx in highlight_rows:
                cell.fill.fore_color.rgb = C_ORANGE_FILL
            else:
                cell.fill.fore_color.rgb = C_WHITE if r_idx % 2 == 1 else C_GRAY_FILL
            for p in cell.text_frame.paragraphs:
                p.font.name = FONT_SANS
                p.font.size = Pt(13.5)
                p.font.bold = (r_idx == 0 or c_idx == 0 or r_idx in highlight_rows)
                p.font.color.rgb = C_WHITE if r_idx == 0 else C_INK


# ==============================================================================
# 2. CONFERENCE TALK TEMPLATE (Modeled after HiCAM MICRO'26 & XtraMAC ISCA'26)
# ==============================================================================
def build_conference_talk_deck(output_path: str):
    prs = create_widescreen_deck()

    # --------------------------------------------------------------------------
    # Slide 1: Authentic Title Slide (HiCAM / XtraMAC style)
    # --------------------------------------------------------------------------
    s1 = add_blank_slide(prs)
    add_text(s1, 0.60, 1.15, 12.13, 1.45,
             "[System Name]: Accelerating [Target Workload]\nvia [Core Hardware/System Mechanism]",
             font_size=32, bold=True, color=C_INK)
    # Two-tone accent bar under title (Navy + Orange, exact HiCAM Slide 1 coordinates)
    add_box(s1, 0.60, 2.85, 1.25, 0.06, fill_rgb=C_NAVY_NUS)
    add_box(s1, 1.92, 2.85, 0.45, 0.06, fill_rgb=C_ORANGE_NUS)
    add_text(s1, 0.60, 3.15, 12.13, 0.45, "Presenter: [First Author]", font_size=22, bold=True, color=C_NAVY_NUS)
    add_text(s1, 0.60, 3.80, 12.13, 0.45,
             "[Author 1]¹, [Author 2]², [Author 3]², [Senior Author]²", font_size=19, color=C_INK)
    add_text(s1, 0.60, 4.35, 12.13, 0.75,
             "¹ [University / Lab 1]    ² [School of Computing, National University of Singapore]",
             font_size=17, color=C_SUBINK)
    add_box(s1, 0.60, 5.45, 5.20, 0.52, text="MICRO / ISCA / OSDI 2026  ·  [Location]",
            font_size=18, bold=True, color=C_WHITE, fill_rgb=C_NAVY_NUS, rounded=True)

    # --------------------------------------------------------------------------
    # Slide 2: Background Toy Comparison — "Looking up one ID: RAM vs. CAM" (HiCAM Slide 4 archetype)
    # --------------------------------------------------------------------------
    s2 = add_blank_slide(prs)
    add_hicam_chrome(
        s2,
        title="Baseline Bottleneck: Sequential Address Lookup vs. Parallel Content Search",
        subtitle="Same task for both: is search key = 7 stored in the sorted list {0, 2, 3, 5, 7, 8}?",
        active_sec=0,
        takeaway_banner="A content-addressable pipeline compares all entries in parallel: O(N) memory accesses become O(1)",
        page_num=2
    )
    # Left Half: RAM (Sequential address in -> data out)
    add_text(s2, 0.60, 1.62, 5.80, 0.36, "Conventional RAM:   address in  →  data out (O(N) probes)", font_size=17, bold=True, color=C_INK)
    add_box(s2, 0.65, 3.15, 1.15, 0.50, text="key = 7", font_size=15, bold=True, fill_rgb=C_ORANGE_FILL, line_rgb=C_ORANGE_LINE, line_pt=1.5)
    ram_vals = [0, 2, 3, 5, 7, 8]
    for i, val in enumerate(ram_vals):
        ry = 2.15 + i * 0.46
        add_text(s2, 2.05, ry + 0.08, 0.85, 0.34, f"addr {i}", font_size=13, color=C_SUBINK, align=PP_ALIGN.RIGHT)
        add_box(s2, 3.00, ry, 1.00, 0.42, text=str(val), font_size=14, bold=True, fill_rgb=C_WHITE, line_rgb=C_MUTED)
        is_hit = (val == 7)
        add_box(s2, 4.18, ry + 0.04, 1.05, 0.34, text="= 7  ✓" if is_hit else "≠ 7  ✗",
                font_size=13, bold=True,
                fill_rgb=C_GREEN_FILL if is_hit else C_RED_FILL,
                line_rgb=C_GREEN_LINE if is_hit else C_RED_LINE)
    add_box(s2, 0.60, 5.18, 5.65, 0.48, text="Reads 1 address per cycle -> 68% cycles stalled on memory latency",
            font_size=14, bold=True, fill_rgb=C_GRAY_FILL, line_rgb=C_GRAY_LINE)

    # Right Half: Parallel CAM / Ours (Content in -> match out)
    add_text(s2, 6.85, 1.62, 5.85, 0.36, "Parallel CAM Engine:   key broadcast  →  1-cycle match out", font_size=17, bold=True, color=C_NAVY_NUS)
    add_box(s2, 6.85, 3.15, 1.15, 0.50, text="key = 7", font_size=15, bold=True, fill_rgb=C_ORANGE_FILL, line_rgb=C_ORANGE_LINE, line_pt=1.5)
    # Broadcast bus bar
    add_box(s2, 8.20, 2.25, 0.06, 2.55, fill_rgb=C_ORANGE_NUS)
    for i, val in enumerate(ram_vals):
        ry = 2.15 + i * 0.46
        add_box(s2, 8.50, ry, 1.00, 0.42, text=str(val), font_size=14, bold=True, fill_rgb=C_BLUE_FILL, line_rgb=C_BLUE_LINE)
        is_hit = (val == 7)
        add_box(s2, 9.65, ry + 0.04, 0.55, 0.34, text="✓" if is_hit else "✗",
                font_size=13, bold=True,
                fill_rgb=C_GREEN_FILL if is_hit else C_RED_FILL,
                line_rgb=C_GREEN_LINE if is_hit else C_RED_LINE)
        add_text(s2, 10.30, ry + 0.08, 0.90, 0.34, f"cell {i}", font_size=13, color=C_SUBINK)
    add_box(s2, 11.25, 3.85, 1.45, 0.65, text="Match:\nentry 4 ✓", font_size=14, bold=True,
            fill_rgb=C_GREEN_FILL, line_rgb=C_GREEN_LINE, line_pt=1.5)
    add_box(s2, 6.85, 5.18, 5.85, 0.48, text="Key is broadcast to all cells at once -> 1-cycle parallel intersection",
            font_size=14, bold=True, fill_rgb=C_BLUE_FILL, line_rgb=C_BLUE_LINE)

    # --------------------------------------------------------------------------
    # Slide 3: Where Existing Designs Lose Efficiency (XtraMAC Slide 8 3-Column Comparison Archetype)
    # --------------------------------------------------------------------------
    s3 = add_blank_slide(prs)
    add_hicam_chrome(
        s3,
        title="Where Existing Hardware Designs Lose Efficiency",
        subtitle="Existing accelerators treat the datapath as a fixed-bitwidth black box, wasting 68%–91% of bit space",
        active_sec=0,
        takeaway_banner="All prior designs face a rigid trade-off between bit-space efficiency and runtime unpacking overhead",
        page_num=3
    )
    cols = [
        (0.60, "Category 1: Operand Upcasting", C_ORANGE_WARM, C_ORANGE_FILL,
         "Cast INT4 → BF16, run on fixed BF16 unit\n→ Only 24.4% DSP bit utilization",
         [("INT4 (4b)", C_ORANGE_FILL, C_ORANGE_LINE, 1.1), ("Unused Zero Padding (12b Waste)", C_RED_FILL, C_RED_LINE, 2.4)]),
        (4.76, "Category 2: Spatial Replication", C_NAVY_DEEP, C_BLUE_FILL,
         "Dedicated engines per datatype pair\n→ 62% dark silicon when workload shifts",
         [("INT8 Unit (Active)", C_GREEN_FILL, C_GREEN_LINE, 1.7), ("FP8 / INT4 Units (Idle)", C_GRAY_FILL, C_GRAY_LINE, 1.8)]),
        (8.92, "Category 3: Software Bit-Packing", C_PURPLE_LINE, C_PURPLE_FILL,
         "Pack sub-byte values into wide registers\n→ 58% dynamic instructions wasted on shift/mask",
         [("Useful Mul", C_GREEN_FILL, C_GREEN_LINE, 1.2), ("Shift + Mask + Sign-Ext Overhead", C_RED_FILL, C_RED_LINE, 2.3)]),
    ]
    for lx, ctitle, hdr_rgb, body_fill, bottom_note, bars in cols:
        add_box(s3, lx, 1.55, 3.80, 4.35, fill_rgb= RGBColor(0xFB, 0xFB, 0xFD), line_rgb=C_RULE_GRAY, line_pt=1.0)
        add_box(s3, lx, 1.55, 3.80, 0.52, text=ctitle, font_size=16, bold=True, color=C_WHITE, fill_rgb=hdr_rgb)
        # Visual bit-space bar inside column
        bx = lx + 0.15
        for b_label, b_fc, b_ec, bw in bars:
            add_box(s3, bx, 2.55, bw, 1.35, text=b_label, font_size=13, bold=True, fill_rgb=b_fc, line_rgb=b_ec, line_pt=1.2)
            bx += bw
        add_box(s3, lx + 0.15, 4.35, 3.50, 1.30, text=bottom_note, font_size=14, bold=True, fill_rgb=body_fill, line_rgb=hdr_rgb)

    # --------------------------------------------------------------------------
    # Slide 4: Key Idea — Compressed-Domain / Bit-Group Dataflow (HiCAM Slide 8 Archetype)
    # --------------------------------------------------------------------------
    s4 = add_blank_slide(prs)
    add_hicam_chrome(
        s4,
        title="Key Idea: Compressed-Domain Tuple Packing & In-Place Matching",
        orange_idea_banner="Idea: Process data in compressed tuple form — adjacent elements share high prefix bits",
        active_sec=1,
        takeaway_banner="Compression cuts off-chip DDR traffic by 25%–50% while tripling per-DSP cell density",
        page_num=4
    )
    # Row 1: Prior Design (1 ID per cell)
    add_text(s4, 0.60, 2.15, 1.90, 0.70, "Prior Design [2]\n1 word per cell", font_size=15, bold=True, color=C_SUBINK)
    add_box(s4, 2.55, 2.15, 0.85, 0.65, text="DDR", font_size=14, bold=True, fill_rgb=C_GRAY_FILL, line_rgb=C_GRAY_LINE)
    add_text(s4, 3.65, 1.88, 4.80, 0.28, "6 × 32-bit words = 192 bits fetched from DDR", font_size=13, color=C_SUBINK)
    for i, wval in enumerate(["1024", "1025", "1031", "1088", "5000", "5001"]):
        add_box(s4, 3.65 + i * 0.80, 2.22, 0.76, 0.50, text=wval, font_size=13, fill_rgb=C_WHITE, line_rgb=C_MUTED)
    add_text(s4, 8.85, 1.88, 3.80, 0.28, "Hardware Engine: 6 DSP cells (1 ID each)", font_size=13, color=C_NAVY_NUS, bold=True)
    add_box(s4, 8.85, 2.18, 3.88, 0.58, fill_rgb=C_WHITE, line_rgb=C_NAVY_NUS, line_pt=1.5)
    for i, wval in enumerate(["1024", "1025", "1031", "1088", "5000", "5001"]):
        add_box(s4, 8.93 + i * 0.62, 2.24, 0.58, 0.46, text=wval, font_size=12, fill_rgb=C_BLUE_FILL, line_rgb=C_BLUE_LINE)

    # Row 2: Our Design (Up to 3 IDs packed per tuple)
    add_text(s4, 0.60, 3.65, 1.90, 0.70, "[Our System]\nUp to 3 IDs/cell", font_size=15, bold=True, color=C_ORANGE_NUS)
    add_box(s4, 2.55, 3.65, 0.85, 0.65, text="DDR", font_size=14, bold=True, fill_rgb=C_GRAY_FILL, line_rgb=C_GRAY_LINE)
    add_text(s4, 3.65, 3.38, 5.20, 0.28, "3 × 48-bit tuples = 144 bits from DDR (anchor + delta offsets)", font_size=13, bold=True, color=C_ORANGE_NUS)
    tuples = [("1024 | +1 | +7", C_BLUE_FILL, C_BLUE_LINE), ("1088 | —", C_GRAY_FILL, C_MUTED), ("5000 | +1", C_ORANGE_FILL, C_ORANGE_LINE)]
    for i, (t_str, t_fc, t_ec) in enumerate(tuples):
        add_box(s4, 3.65 + i * 1.60, 3.72, 1.54, 0.50, text=t_str, font_size=13, bold=True, fill_rgb=t_fc, line_rgb=t_ec)
    add_text(s4, 8.85, 3.38, 3.88, 0.28, "Hardware Engine: Only 3 DSP cells needed!", font_size=13, bold=True, color=C_ORANGE_NUS)
    add_box(s4, 8.85, 3.68, 3.88, 0.58, fill_rgb=C_WHITE, line_rgb=C_ORANGE_NUS, line_pt=1.5)
    for i, (t_str, t_fc, t_ec) in enumerate(tuples):
        add_box(s4, 8.95 + i * 1.25, 3.74, 1.18, 0.46, text=t_str, font_size=12, bold=True, fill_rgb=t_fc, line_rgb=t_ec)

    # Two side-by-side benefit callout boxes at T=4.65" (exact HiCAM Slide 8 pattern)
    add_box(s4, 0.60, 4.65, 5.95, 0.68,
            text="↓ Fewer bytes from DDR: 192 → 144 bits here (23% less memory traffic)",
            font_size=15, bold=True, fill_rgb=C_ORANGE_FILL, line_rgb=C_ORANGE_LINE)
    add_box(s4, 6.78, 4.65, 5.95, 0.68,
            text="↑ Denser Hardware: 6 → 3 DSP48E2 cells; each cell matches 3 IDs in 1 cycle",
            font_size=15, bold=True, fill_rgb=C_GREEN_FILL, line_rgb=C_GREEN_LINE)

    # --------------------------------------------------------------------------
    # Slide 5: 4-Stage Pipeline Worked Example Walkthrough (XtraMAC Slide 25 Archetype)
    # --------------------------------------------------------------------------
    s5 = add_blank_slide(prs)
    add_hicam_chrome(
        s5,
        title="Walking Through [System] — One Worked Numerical Example",
        subtitle="Mixed-precision P = A × B + C computed in one unified 4-stage pipeline (II = 1)",
        active_sec=2,
        takeaway_banner="4-cycle latency  ·  II = 1  ·  datatype switchable every cycle — same pipeline runs INT, FP8, and BF16",
        page_num=5
    )
    # Top Worked Example Banner (L=0.60", T=1.50", W=12.13", H=0.72", #E6EFF8)
    add_box(s5, 0.60, 1.48, 12.13, 0.68,
            text="Worked Input:   A = INT4 = −3 (1101₂)   ×   B = BF16 = +1.5 (1.1₂ × 2⁰)   +   C = FP8 = +0.5   ⇒   Expected P = −4.0 (BF16)",
            font_size=15, bold=True, color=C_NAVY_DEEP, fill_rgb=C_BLUE_FILL, line_rgb=C_BLUE_LINE)

    stages = [
        (0.60, "STAGE 1: Bit Mapping", C_BLUE_FILL, C_BLUE_LINE,
         "Decode → sign · exp · mant\n\nA = −3  →  [1][1][0][1]₂\nMagnitude |A| = 3 (011₂)\n\nB = 1.5 → restore hidden 1\nSignificand = 1.1₂ (3 int)\n→ DSP sees integers only!"),
        (3.68, "STAGE 2: Shared Integer Mul", C_GREEN_FILL, C_GREEN_LINE,
         "Datatype-Invariant Multiply\n\n|A| × mantissa(B)\n= 3 × 1.5_mant\n= −4.5 (unnormalized)\n\n→ Exact same multiplier\n   used for INT & FP!"),
        (6.76, "STAGE 3: Post-Compute", C_ORANGE_FILL, C_ORANGE_LINE,
         "Rebuild → sign · exp · mant\n\nSign: 1 ⊕ 0 = 1 (−)\nExp:  e_B + Δ = 2²\nMant: [1][0][0][1]₂ + LZC\n\n→ Product = −4.5 (BF16)"),
        (9.84, "STAGE 4: Decoupled Adder", C_PURPLE_FILL, C_PURPLE_LINE,
         "Route by OUTPUT Datatype\n\nOutput is BF16 → FP Adder:\n  −4.5 + 0.5\n  = −4.0 (BF16)  ✓\n\n→ Output type picks adder!"),
    ]
    for sx, st_title, s_fc, s_ec, s_body in stages:
        add_box(s5, sx, 2.38, 2.88, 0.72, text=st_title, font_size=15, bold=True, color=C_INK, fill_rgb=s_fc, line_rgb=s_ec, line_pt=1.5)
        add_box(s5, sx, 3.25, 2.88, 2.68, text=s_body, font_size=13.5, bold=False, color=C_INK, fill_rgb=s_fc, line_rgb=s_ec, line_pt=1.2, align=PP_ALIGN.LEFT)

    # --------------------------------------------------------------------------
    # Slide 6: Dynamic Hardware Reconfiguration — Low-Degree vs. High-Degree (HiCAM Slides 11-12 Archetype)
    # --------------------------------------------------------------------------
    s6 = add_blank_slide(prs)
    add_hicam_chrome(
        s6,
        title="Run-Time Hardware Regrouping: Adapting to Workload Skew in 1 Cycle",
        orange_idea_banner="Idea: Regroup hardware blocks per query via a 1-cycle routing table — zero bitstream reconfiguration",
        active_sec=2,
        takeaway_banner="Adaptive parallelism at the hardware-block level: balances both many short queries and single giant queries",
        page_num=6
    )
    # Left Half: Mode A (Low-Degree / Short Queries -> Task Parallelism)
    add_box(s6, 0.60, 1.92, 5.90, 4.02, fill_rgb=C_WHITE, line_rgb=C_BLUE_LINE, line_pt=1.5)
    add_box(s6, 0.60, 1.92, 5.90, 0.46, text="Mode A: Short Lists — 4 Independent Groups (Task Parallel)",
            font_size=15, bold=True, color=C_WHITE, fill_rgb=C_NAVY_NUS)
    add_text(s6, 0.80, 2.48, 5.50, 0.30, "Routing Table: Each block gets a distinct Group ID", font_size=14, bold=True, color=C_INK)
    rt_a = [("B0 → G0", C_BLUE_FILL, C_BLUE_LINE), ("B1 → G1", C_GREEN_FILL, C_GREEN_LINE),
            ("B2 → G2", C_PURPLE_FILL, C_PURPLE_LINE), ("B3 → G3", C_ORANGE_FILL, C_ORANGE_LINE)]
    for i, (txt, fc, ec) in enumerate(rt_a):
        add_box(s6, 0.80 + i * 1.35, 2.85, 1.25, 0.44, text=txt, font_size=13, bold=True, fill_rgb=fc, line_rgb=ec)
        add_box(s6, 0.80 + i * 1.35, 3.55, 1.25, 0.72, text=f"Block {i}\nQuery {i}", font_size=13, bold=True, fill_rgb=fc, line_rgb=ec, line_pt=1.5)
        add_box(s6, 0.80 + i * 1.35, 4.48, 1.25, 0.38, text=f"Match {i} ✓", font_size=12, bold=True, fill_rgb=fc, line_rgb=ec)
    add_text(s6, 0.80, 5.05, 5.50, 0.70, "• 4 different keys searched in parallel (4 matches/cycle)\n• Ideal for power-law tail of short adjacency lists", font_size=13.5, color=C_INK)

    # Right Half: Mode B (High-Degree / Giant Query -> Data Parallelism)
    add_box(s6, 6.83, 1.92, 5.90, 4.02, fill_rgb=C_WHITE, line_rgb=C_ORANGE_LINE, line_pt=1.5)
    add_box(s6, 6.83, 1.92, 5.90, 0.46, text="Mode B: Giant List — All Blocks Merged into Group 0",
            font_size=15, bold=True, color=C_WHITE, fill_rgb=C_ORANGE_NUS)
    add_text(s6, 7.03, 2.48, 5.50, 0.30, "Same Hardware! Only Routing Table Entries Change:", font_size=14, bold=True, color=C_ORANGE_NUS)
    for i in range(4):
        add_box(s6, 7.03 + i * 1.35, 2.85, 1.25, 0.44, text=f"B{i} → G0", font_size=13, bold=True, fill_rgb=C_BLUE_FILL, line_rgb=C_BLUE_LINE)
        add_box(s6, 7.03 + i * 1.35, 3.55, 1.25, 0.72, text=f"Block {i}\nPart {i+1}/4", font_size=13, bold=True, fill_rgb=C_BLUE_FILL, line_rgb=C_BLUE_LINE, line_pt=1.5)
    add_box(s6, 7.03, 4.48, 5.30, 0.38, text="Broadcast Same Key  →  Combined OR Match ✓", font_size=13, bold=True, fill_rgb=C_ORANGE_FILL, line_rgb=C_ORANGE_LINE)
    add_text(s6, 7.03, 5.05, 5.50, 0.70, "• 1 giant list partitioned across all 4 blocks\n• Regrouping takes 1 clock cycle at runtime", font_size=13.5, color=C_INK)

    # --------------------------------------------------------------------------
    # Slide 7: Evaluation Table + Red Highlight Box + Right Regime Attribution (HiCAM Slide 14 & XtraMAC Slide 32)
    # --------------------------------------------------------------------------
    s7 = add_blank_slide(prs)
    add_hicam_chrome(
        s7,
        title="Kernel Performance & Resource Efficiency vs. State-of-the-Art Baselines",
        subtitle="Table 4: Execution time (ms), LUT/DSP utilization, and speedup on AMD Alveo U250 (lower time is better ↓)",
        active_sec=3,
        takeaway_banner="Geomean across 9 benchmarks: 10.6× faster than Vitis Library and 3.5× faster than prior SOTA FPGA design",
        page_num=7
    )
    t7_shape = s7.shapes.add_table(6, 5, Inches(0.60), Inches(1.62), Inches(7.90), Inches(3.95))
    t7 = t7_shape.table
    h7 = ["Graph / Workload", "Vitis Lib [7]", "Prior SOTA [2]", "[Ours] (1-Ch)", "[Ours] (4-Ch ★)"]
    r7 = [
        ["WG (Small Cached)", "12.4 ms", "4.8 ms", "2.1 ms (2.3×)", "0.9 ms (5.3×)"],
        ["Pokec (Medium)", "84.0 ms", "29.5 ms", "8.4 ms (3.5×)", "2.7 ms (10.9×)"],
        ["LiveJournal (Large)", "310.2 ms", "112.0 ms", "24.8 ms (4.5×)", "7.1 ms (15.8×)"],
        ["Orkut (Dense)", "890.5 ms", "340.1 ms", "68.5 ms (5.0×)", "19.2 ms (17.7×)"],
        ["Geomean Speedup", "1.0× (Base)", "3.0×", "4.7× vs. [7]", "10.6× / 3.5× ★"]
    ]
    for c, h in enumerate(h7):
        t7.cell(0, c).text = h
    for r, row_data in enumerate(r7, start=1):
        for c, val in enumerate(row_data):
            t7.cell(r, c).text = val
    style_data_table(t7, [2.10, 1.40, 1.40, 1.50, 1.50], highlight_rows=(5,))

    # Signature Red Callout Outline Box around the Geomean row (exact HiCAM Slide 14 move!)
    add_box(s7, 0.58, 4.86, 7.94, 0.72, fill_rgb=None, line_rgb=C_RED_LINE, line_pt=2.5)

    # Right Commentary Column (L=8.75", W=3.98")
    add_box(s7, 8.75, 1.62, 3.98, 4.25, fill_rgb=C_GRAY_FILL, line_rgb=C_GRAY_LINE, line_pt=1.0)
    add_text(s7, 8.95, 1.78, 3.65, 3.90,
             "Why [Ours] Wins Across Regimes:\n\n"
             "• Single channel (4.7× / 1.5×):\n"
             "  Compressed tuple matching alone cuts\n"
             "  off-chip DDR bytes by 23%.\n\n"
             "• Four channels (10.6× / 3.5×):\n"
             "  Dense graphs (LJ, Orkut) scale linearly\n"
             "  via 1-cycle dynamic block regrouping.\n\n"
             "• Hardware Cost:\n"
             "  33.1% fewer LUTs, 50% fewer DSPs.",
             font_size=14.5, color=C_INK)

    # --------------------------------------------------------------------------
    # Slide 8: Summary + Open-Source Artifact Slide (HiCAM Slide 18-19 & XtraMAC Slide 34)
    # --------------------------------------------------------------------------
    s8 = add_blank_slide(prs)
    add_hicam_chrome(
        s8,
        title="Summary: Co-Designing [Compression] and [Reconfigurable Hardware]",
        active_sec=4,
        takeaway_banner="Thank you!   ·   Code & Hardware RTL: github.com/Xtra-Computing/[Repo]   ·   Questions?",
        page_num=8
    )
    add_box(s8, 0.60, 1.35, 7.60, 4.50, fill_rgb=C_WHITE, line_rgb=C_NAVY_NUS, line_pt=1.5)
    add_text(s8, 0.85, 1.55, 7.15, 4.10,
             "1. The Problem:\n"
             "   Irregular memory accesses & sub-byte datatype mismatches leave\n"
             "   >75% of FPGA/GPU compute and bandwidth underutilized.\n\n"
             "2. Key Idea & Design:\n"
             "   • Compressed-domain processing + unified bit-group datapath\n"
             "   • 1-cycle run-time block regrouping for skewed workloads\n\n"
             "3. Headline Results on Alveo U250:\n"
             "   • 10.6× / 3.5× faster than FPGA SOTA  |  2.7× faster than 32-core CPU\n"
             "   • 5.8× lower energy consumption with 50% fewer DSP slices.",
             font_size=16, color=C_INK)
    add_box(s8, 8.45, 1.35, 4.28, 4.50,
            text="[Insert Miniature System Overview Fig. 3 Here]\n\n\n★ Open-Source Artifact:\ngithub.com/Xtra-Computing/[Repo]\n\nDOI: 10.5281/zenodo.xxxxxxx",
            font_size=15, bold=True, color=C_NAVY_NUS, fill_rgb=C_BLUE_FILL, line_rgb=C_BLUE_LINE)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)


# ==============================================================================
# 3. THESIS DEFENSE / SEMINAR MULTI-PAPER TEMPLATE (Modeled after Approximate Computing + HiCAM)
# ==============================================================================
def build_thesis_defense_deck(output_path: str):
    prs = create_widescreen_deck()
    secs = ("Vision", "Panorama", "Work 1", "Work 2", "Work 3", "Future")

    # Slide 1: The Museum Panorama Map Slide
    s1 = add_blank_slide(prs)
    add_hicam_chrome(
        s1,
        title="Dissertation Panorama: Co-Designing Efficient AI & Graph Accelerators",
        subtitle="Three interlocking contributions spanning Algorithmic Compression, Runtime Scheduling, and Silicon Arithmetic",
        active_sec=1, sections=secs,
        takeaway_banner="Overarching Thesis: Eliminating data-movement and bit-level waste requires cross-layer hardware-software co-design",
        page_num=5
    )
    pillars = [
        (0.60, "Work 1: Algorithmic & Memory Layer", "[MICRO '26]", C_BLUE_FILL, C_BLUE_LINE,
         "• Target Bottleneck: Random DDR accesses in graph analytics\n"
         "• Key Mechanism: Compressed-domain CAM + 1-cycle regrouping\n"
         "• Impact: 10.6× speedup, 5.8× lower energy on Alveo U250\n"
         "  ↓ Shifts bottleneck from off-chip memory to arithmetic density"),
        (4.76, "Work 2: Silicon Arithmetic Layer", "[ISCA '26]", C_GREEN_FILL, C_GREEN_LINE,
         "• Target Bottleneck: Mixed-precision LLM MAC underutilization\n"
         "• Key Mechanism: Datatype-invariant DSP multiply + decoupled add\n"
         "• Impact: 94% DSP bit efficiency, 50% fewer DSPs, II = 1\n"
         "  ↓ Shifts bottleneck to ultra-low-bit approximate inference"),
        (8.92, "Work 3: Approximate Systolic Layer", "[DAC / ISCA]", C_ORANGE_FILL, C_ORANGE_LINE,
         "• Target Bottleneck: FP multiplier area/power in W4A16 LLMs\n"
         "• Key Mechanism: Multiplier-free FPMA + subnormal compensation\n"
         "• Impact: 6.4× TOPS/W improvement with lossless LLM perplexity\n"
         "  ✓ Completes the full-stack efficiency agenda!"),
    ]
    for lx, ptitle, pvenue, pfc, pec, pbody in pillars:
        add_box(s1, lx, 1.60, 3.80, 0.55, text=f"{ptitle}\n({pvenue})", font_size=14, bold=True, color=C_WHITE, fill_rgb=pec)
        add_box(s1, lx, 2.15, 3.80, 3.75, text=pbody, font_size=14, color=C_INK, fill_rgb=pfc, line_rgb=pec, line_pt=1.5, align=PP_ALIGN.LEFT)

    # Slide 2: Multi-Paper Pivot / Bridge Slide (Exact "Approximate Computing" Slide 16 + 20 Archetype)
    s2 = add_blank_slide(prs)
    add_hicam_chrome(
        s2,
        title="Bridging Work 1 to Work 2: A Timely Question",
        subtitle="Once off-chip memory traffic is compressed, where is the next efficiency wall?",
        active_sec=3, sections=secs,
        takeaway_banner="[2] First Author et al., '[Work 2]: An Efficient MAC Architecture for Mixed-Precision LLM Inference on FPGA,' ISCA",
        page_num=16
    )
    add_box(s2, 0.60, 1.65, 5.60, 4.10,
            text="✓ Completed in Work 1 (Memory Layer — MICRO):\n\n"
                 "• Solved off-chip bandwidth bottleneck via\n"
                 "  compressed-domain tuple matching.\n"
                 "• Achieved 10.6× kernel speedup.\n\n"
                 "⚠ Remaining Limitation:\n"
                 "  On-chip DSP slices remain fixed-precision\n"
                 "  black boxes — wasting 75% bit-space on\n"
                 "  mixed-precision quantized models!",
            font_size=15, color=C_INK, fill_rgb=C_GRAY_FILL, line_rgb=C_GRAY_LINE, align=PP_ALIGN.LEFT)
    add_box(s2, 6.55, 1.65, 6.18, 4.10,
            text="🎯 Key Question for Work 2 (Arithmetic Layer — ISCA):\n\n"
                 "  Can a single FPGA DSP array natively execute\n"
                 "  ANY mixed-precision MAC (INT4, INT8, FP8, BF16)\n"
                 "  with 100% bit utilization and cycle-by-cycle\n"
                 "  runtime datatype switching?\n\n"
                 "→ Our Answer: Decompose MAC into Datatype-Invariant\n"
                 "  Integer Multiply + Output-Typed Decoupled Addition!",
            font_size=15, bold=True, color=C_NAVY_DEEP, fill_rgb=C_BLUE_FILL, line_rgb=C_BLUE_LINE, align=PP_ALIGN.LEFT)

    # Slide 3: Backup Resource Utilization & Energy Slide (Exact HiCAM Slides 20 & 22 Archetype)
    s3 = add_blank_slide(prs)
    add_hicam_chrome(
        s3,
        title="Backup: FPGA Resource Breakdown and Energy Efficiency on Alveo U250",
        subtitle="Table 8 & 10: Single-channel and 4-channel synthesis results at 280–450 MHz",
        active_sec=4, sections=secs,
        takeaway_banner="Fewer DSPs at the same frequency; 5.8× / 2.3× lower total energy than Vitis Library / prior FPGA SOTA",
        page_num=20
    )
    t3_shape = s3.shapes.add_table(5, 6, Inches(0.60), Inches(1.65), Inches(7.70), Inches(3.95))
    t3 = t3_shape.table
    h3 = ["Design / Module", "LUT (%)", "FF (%)", "BRAM (%)", "DSP48E2 (%)", "Freq / Energy"]
    r3 = [
        ["Vitis Library [7]", "18.4%", "12.1%", "22.0%", "31.2%", "250 MHz / 42.8 J"],
        ["DSP-CAM [2]", "24.6%", "19.5%", "18.5%", "48.0%", "280 MHz / 17.0 J"],
        ["[Ours] (1-Channel)", "14.2%", "11.0%", "14.0%", "16.0% (3× less)", "280 MHz / 7.4 J"],
        ["[Ours] (4-Channel ★)", "52.8%", "41.2%", "56.0%", "64.0%", "280 MHz / 2.9 J ★"]
    ]
    for c, h in enumerate(h3):
        t3.cell(0, c).text = h
    for r, row_data in enumerate(r3, start=1):
        for c, val in enumerate(row_data):
            t3.cell(r, c).text = val
    style_data_table(t3, [1.85, 1.05, 1.05, 1.10, 1.35, 1.30], highlight_rows=(3, 4))

    add_box(s3, 8.55, 1.65, 4.18, 3.95, fill_rgb=C_BLUE_FILL, line_rgb=C_BLUE_LINE)
    add_text(s3, 8.75, 1.80, 3.85, 3.65,
             "Resource & Power Insights:\n\n"
             "• 3× fewer DSPs per channel:\n"
             "  Each DSP48E2 cell now stores and\n"
             "  compares up to 3 compressed IDs.\n\n"
             "• Energy = Board Power × Time:\n"
             "  Shorter execution time far outweighs\n"
             "  the tiny tuple-decompressor LUT cost.\n\n"
             "• Bottleneck Bound:\n"
             "  4-channel build is HBM-bandwidth bound.",
             font_size=14.5, color=C_INK)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)


# ==============================================================================
# 4. WEEKLY R&D SYNC TEMPLATE (Upgraded with HiCAM/XtraMAC Visual Polish)
# ==============================================================================
def build_weekly_sync_deck(output_path: str):
    prs = create_widescreen_deck()
    secs = ("BLUF Scorecard", "New Results", "Root-Cause Debug", "Decision Needed", "Next Week")

    # Slide 1: BLUF Scorecard
    s1 = add_blank_slide(prs)
    add_hicam_chrome(
        s1,
        title="Weekly BLUF: [4-Channel Build] Hit 10.6× Speedup; [Routing Table Timing] Needs Decision",
        subtitle="Project: [System Name]  ·  Target Venue: [MICRO / ISCA]  ·  Days to Deadline: [18]",
        active_sec=0, sections=secs,
        takeaway_banner="Bottom Line: Single- & 4-channel evaluations are complete; need sign-off on Option A (XOR Swizzler) today",
        page_num=1
    )
    add_box(s1, 0.60, 1.60, 5.55, 4.30, fill_rgb=C_BLUE_FILL, line_rgb=C_BLUE_LINE, line_pt=1.5)
    add_text(s1, 0.80, 1.75, 5.20, 4.00,
             "1. Key Progress This Week:\n"
             "   • Completed 4-channel Alveo U250 build @ 280 MHz\n"
             "   • Achieved 10.6× geomean speedup over Vitis Lib\n"
             "   • Verified 23% DDR traffic reduction on SNAP graphs\n\n"
             "2. Decisions Needed Today (Slide 4):\n"
             "   • Approve Option A (1-cycle XOR bank hash) vs.\n"
             "     Option B (host graph relabeling) for skewed graphs\n"
             "   • Lock Table 4 & Fig. 5 layout for paper Section 5",
             font_size=15, color=C_INK)

    t1_shape = s1.shapes.add_table(5, 3, Inches(6.40), Inches(1.60), Inches(6.33), Inches(4.30))
    t1 = t1_shape.table
    h1 = ["Promised Action Item (from Last Week)", "Status", "Result / Location"]
    r1 = [
        ["1. Bit-efficient CAM cell RTL + timing", "DONE ✓", "280 MHz closed (Slide 2)"],
        ["2. 9-graph SNAP benchmark sweep vs. GPU", "DONE ✓", "10.6× geomean (Slide 2)"],
        ["3. Power-law high-degree skew stress test", "DEBUGGED", "Root cause found (Slide 3)"],
        ["4. Draft Section 4 (Runtime Grouping)", "85% WIP", "Sending PDF by Friday"]
    ]
    for c, h in enumerate(h1):
        t1.cell(0, c).text = h
    for r, row_data in enumerate(r1, start=1):
        for c, val in enumerate(row_data):
            t1.cell(r, c).text = val
    style_data_table(t1, [3.20, 1.25, 1.88], highlight_rows=(3,))

    # Slide 2: Root-Cause Troubleshooting Matrix
    s2 = add_blank_slide(prs)
    add_hicam_chrome(
        s2,
        title="Root-Cause Diagnosis: Why High-Degree Graphs Stalled on 4 Channels",
        orange_idea_banner="Symptom: Bandwidth utilization dropped from 84% to 49% on power-law graph Orkut",
        active_sec=2, sections=secs,
        takeaway_banner="Root Cause Confirmed: DDR pseudo-channel bank collision — fixed via 1-cycle XOR address swizzling (+0.1% LUTs)",
        page_num=3
    )
    t2_shape = s2.shapes.add_table(4, 4, Inches(0.60), Inches(1.95), Inches(12.13), Inches(3.95))
    t2 = t2_shape.table
    h2 = ["Hypothesis Tested", "Diagnostic Experiment", "Measured Hardware Counter", "Verdict"]
    r2 = [
        ["H1: Tuple Decompressor Bubble", "Simulated ideal 0-cycle decompressor", "Throughput changed by < 1.2%", "RULED OUT ✗"],
        ["H2: Host PCIe Transfer Bottleneck", "Timed kernel-only vs. end-to-end", "PCIe transfer is < 4% of total time", "RULED OUT ✗"],
        ["H3: DDR Bank Stride Collision", "Added 1-cycle XOR hash on vertex ID", "Row-buffer hit rate jumped 41% → 89%", "CONFIRMED ★"]
    ]
    for c, h in enumerate(h2):
        t2.cell(0, c).text = h
    for r, row_data in enumerate(r2, start=1):
        for c, val in enumerate(row_data):
            t2.cell(r, c).text = val
    style_data_table(t2, [2.80, 3.40, 3.63, 2.30], highlight_rows=(3,))

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)


if __name__ == "__main__":
    base_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")
    build_weekly_sync_deck(os.path.join(base_dir, "weekly_sync_template.pptx"))
    build_conference_talk_deck(os.path.join(base_dir, "conference_talk_template.pptx"))
    build_thesis_defense_deck(os.path.join(base_dir, "thesis_defense_template.pptx"))
    print("Rebuilt all 3 native .pptx templates using authentic HiCAM/XtraMAC visual DNA in:", base_dir)
