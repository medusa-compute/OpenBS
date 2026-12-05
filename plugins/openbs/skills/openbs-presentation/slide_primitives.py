#!/usr/bin/env python3
"""
Reusable Academic & Research Slide Builder (python-pptx) for /openbs-presentation.
Enforces:
  1. 16:9 Widescreen canvas (13.333" x 7.5")
  2. Strict 3-Tier Typography (Headline: 24pt Bold, Body/Header: 18pt, Labels/Footer: 14pt; never < 14pt)
  3. Assertion-Evidence Headlines + Top-Right Section Breadcrumb Navigation Bar + Bottom-Right k/N Page Number
  4. Native editable shapes, tables, callout badges, and progressive spotlight layouts for:
     - Weekly R&D Sync (weekly_sync_template.pptx)
     - Conference Paper Talk (conference_talk_template.pptx)
     - PhD Thesis Defense / Milestone QE/TP (thesis_defense_template.pptx)
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ==============================================================================
# 1. STRICT 3-TIER TYPOGRAPHY & SEMANTIC COLOR PALETTE
# ==============================================================================
FONT_SANS = "Arial"
FS_HEADLINE = Pt(24)   # Tier 1: Assertion Headline & Hero Numbers (24-28pt Bold)
FS_BODY     = Pt(18)   # Tier 2: Card Headers, Axis Titles, Key Takeaways (18-22pt)
FS_LABEL    = Pt(14)   # Tier 3: Table Cells, Diagram Labels, Footers (Hard floor: 14pt)

C_INK        = RGBColor(0x0F, 0x17, 0x2A)  # Deep Slate primary text
C_SUBINK     = RGBColor(0x33, 0x41, 0x55)  # Secondary body text
C_MUTED      = RGBColor(0x64, 0x74, 0x8B)  # Muted slate for borders/footers
C_BG_LIGHT   = RGBColor(0xF8, 0xFA, 0xFC)  # Soft card fill
C_DIM_FILL   = RGBColor(0xE2, 0xE8, 0xF0)  # Dimmed 25% context block fill
C_WHITE      = RGBColor(0xFF, 0xFF, 0xFF)

C_HERO_BLUE  = RGBColor(0x1D, 0x4E, 0xD8)  # Primary Accent (Ours / Spotlight)
C_HERO_FILL  = RGBColor(0xDB, 0xEA, 0xFE)  # Soft blue fill
C_TEAL       = RGBColor(0x0F, 0x76, 0x6E)  # Secondary Accent (Co-design / Runtime)
C_TEAL_FILL  = RGBColor(0xCC, 0xFB, 0xF1)

C_ALERT_RED  = RGBColor(0xDC, 0x26, 0x26)  # Bottleneck / Stall / Baseline flaw
C_ALERT_FILL = RGBColor(0xFE, 0xE2, 0xE2)
C_AMBER      = RGBColor(0xD9, 0x77, 0x06)  # In-progress / Trade-off warning
C_AMBER_FILL = RGBColor(0xFE, 0xF3, 0xC7)
C_GREEN      = RGBColor(0x15, 0x80, 0x3D)  # Done / Verified
C_GREEN_FILL = RGBColor(0xDC, 0xFC, 0xE7)


def create_widescreen_deck() -> Presentation:
    """Create a 16:9 widescreen Presentation (13.333 x 7.5 inches)."""
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


def add_blank_slide(prs: Presentation):
    """Add a clean blank slide."""
    return prs.slides.add_slide(prs.slide_layouts[6])


def add_textbox(slide, left, top, width, height, text, font_size=FS_BODY,
                bold=False, color=C_INK, align=PP_ALIGN.LEFT):
    """Add a single-paragraph text box with strict font styling."""
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = align
    p.font.name = FONT_SANS
    p.font.size = font_size
    p.font.bold = bold
    p.font.color.rgb = color
    return tb


def add_card(slide, left, top, width, height, title="", bullets=None,
             fill_rgb=C_BG_LIGHT, border_rgb=C_MUTED, title_rgb=C_HERO_BLUE,
             body_size=FS_LABEL, rounded=True):
    """Add a structured visual card with a bold header and concise bullet lines."""
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    if rounded and hasattr(shp, "adjustments") and len(shp.adjustments) > 0:
        shp.adjustments[0] = 0.04
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_rgb
    shp.line.color.rgb = border_rgb
    shp.line.width = Pt(1.5)

    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Inches(0.16)
    tf.margin_right = Inches(0.16)
    tf.margin_top = Inches(0.12)
    tf.margin_bottom = Inches(0.10)

    if title:
        p0 = tf.paragraphs[0]
        p0.text = title
        p0.font.name = FONT_SANS
        p0.font.size = FS_BODY
        p0.font.bold = True
        p0.font.color.rgb = title_rgb
        p0.space_after = Pt(6)

    if bullets:
        for idx, b_text in enumerate(bullets):
            p = tf.paragraphs[0] if (not title and idx == 0) else tf.add_paragraph()
            p.text = b_text
            p.font.name = FONT_SANS
            p.font.size = body_size
            p.font.bold = False
            p.font.color.rgb = C_INK
            p.space_after = Pt(4)
    return shp


def add_assertion_chrome(slide, headline: str, sections=None, active_idx: int = -1,
                         footer_left: str = "", page_str: str = "1 / 1"):
    """
    Draw the canonical Assertion-Evidence slide frame:
      - Top-left declarative Assertion Headline (24pt Bold, <= 2 lines)
      - Top-right Section Breadcrumb pills (active section highlighted)
      - Subtle horizontal divider rule at y = 1.15"
      - Bottom-left venue/project tag + Bottom-right slide number k / N (14pt)
    """
    # 1. Top Assertion Headline
    hdr_width = 9.0 if sections else 12.3
    add_textbox(slide, 0.5, 0.22, hdr_width, 0.85, headline,
                font_size=FS_HEADLINE, bold=True, color=C_INK)

    # 2. Top-Right Section Breadcrumb Bar
    if sections:
        n_sec = len(sections)
        pill_w = 0.72
        gap = 0.06
        start_x = 12.83 - n_sec * (pill_w + gap)
        for i, sec_name in enumerate(sections):
            is_active = (i == active_idx)
            px = start_x + i * (pill_w + gap)
            pill = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGLE, Inches(px), Inches(0.28), Inches(pill_w), Inches(0.36)
            )
            pill.adjustments[0] = 0.25
            pill.fill.solid()
            pill.fill.fore_color.rgb = C_HERO_BLUE if is_active else C_DIM_FILL
            pill.line.color.rgb = C_HERO_BLUE if is_active else C_MUTED
            pill.line.width = Pt(1.0)
            tf = pill.text_frame
            tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.text = sec_name
            p.alignment = PP_ALIGN.CENTER
            p.font.name = FONT_SANS
            p.font.size = FS_LABEL
            p.font.bold = is_active
            p.font.color.rgb = C_WHITE if is_active else C_SUBINK

    # 3. Divider line under header
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(1.12), Inches(12.33), Inches(0.02))
    line.fill.solid()
    line.fill.fore_color.rgb = C_DIM_FILL
    line.line.fill.background()

    # 4. Bottom Footer Bar (Citation + Page k / N)
    if footer_left:
        add_textbox(slide, 0.5, 7.02, 8.5, 0.35, footer_left,
                    font_size=FS_LABEL, bold=False, color=C_MUTED, align=PP_ALIGN.LEFT)
    add_textbox(slide, 10.8, 7.02, 2.03, 0.35, page_str,
                font_size=FS_LABEL, bold=True, color=C_MUTED, align=PP_ALIGN.RIGHT)


def style_table(table, col_widths, header_bg=C_HERO_BLUE):
    """Apply clean 14pt+ styling to a python-pptx table."""
    for idx, w in enumerate(col_widths):
        table.columns[idx].width = Inches(w)
    for r_idx, row in enumerate(table.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r_idx == 0:
                cell.fill.fore_color.rgb = header_bg
            else:
                cell.fill.fore_color.rgb = C_WHITE if r_idx % 2 == 1 else C_BG_LIGHT
            for p in cell.text_frame.paragraphs:
                p.font.name = FONT_SANS
                p.font.size = FS_LABEL
                p.font.bold = (r_idx == 0 or c_idx == 0)
                p.font.color.rgb = C_WHITE if r_idx == 0 else C_INK


# ==============================================================================
# 2. GENERATOR FOR WEEKLY R&D SYNC TEMPLATE (weekly_sync_template.pptx)
# ==============================================================================
def build_weekly_sync_deck(output_path: str):
    prs = create_widescreen_deck()
    footer = "Project: [System Name] | Weekly Advisor Sync [YYYY-MM-DD]"

    # Slide 1: BLUF Executive Summary & Scorecard
    s1 = add_blank_slide(prs)
    add_assertion_chrome(
        s1,
        "BLUF: [Module A] achieved [3.8x] speedup on [Dataset], but [HBM bank conflict] blocks 64-node scaling",
        footer_left=footer, page_str="1 / 5"
    )
    add_card(
        s1, 0.5, 1.30, 5.6, 5.45,
        title="1. Key Takeaways & Decisions Needed Today",
        bullets=[
            "• Accomplishment: Completed [FP8 datapath / Kernel v2];",
            "  sustains [450 MHz / 78% peak BW] on [6 workloads].",
            "• Roadblock: Scaling degrades beyond [32 nodes] due to",
            "  [HBM bank hash collision] (diagnosed on Slide 3).",
            "",
            "★ Decisions Needed from Advisor Today:",
            "  1. Approve [Option A: XOR Bank Swizzling] over",
            "     [Option B: Compiler Layout Pass] (see Slide 4).",
            "  2. Confirm target venue: [ISCA '27 vs. MICRO '27]."
        ],
        fill_rgb=C_HERO_FILL, border_rgb=C_HERO_BLUE, title_rgb=C_HERO_BLUE
    )
    add_textbox(s1, 6.35, 1.30, 6.4, 0.4, "2. Action-Item Scorecard (vs. Last Week's Plan)",
                font_size=FS_BODY, bold=True, color=C_INK)
    t1_shape = s1.shapes.add_table(4, 3, Inches(6.35), Inches(1.78), Inches(6.48), Inches(2.9))
    t1 = t1_shape.table
    headers = ["Promised Task", "Status", "Evidence / Slide"]
    rows = [
        ["1. Implement [Out-of-Order Sampler]", "[DONE]", "Slide 2 (+3.8x speedup)"],
        ["2. End-to-end eval on [Large Graph LJ]", "[70%]", "Running (ETA: Wed)"],
        ["3. 64-node multi-FPGA scaling test", "[BLOCKED]", "Slide 3 (Bank conflict)"]
    ]
    for c, h in enumerate(headers):
        t1.cell(0, c).text = h
    for r, row_data in enumerate(rows, start=1):
        for c, val in enumerate(row_data):
            t1.cell(r, c).text = val
    style_table(t1, [3.2, 1.28, 2.0])

    add_card(
        s1, 6.35, 4.90, 6.48, 1.85,
        title="3. Paper & Milestone Readiness Tracker",
        bullets=[
            "• Target Deadline: [YYYY-MM-DD] ([18] days remaining)",
            "• Draft Status: Sec 1-3 Complete | Sec 4 (Design) 80% | Sec 5 (Eval) 50%",
            "• Key Figures: Fig. 1-3 locked; Fig. 4-5 awaiting 64-node fix"
        ],
        fill_rgb=C_BG_LIGHT, border_rgb=C_MUTED, title_rgb=C_TEAL
    )

    # Slide 2: Hard Experimental Data + Companion Diagnostic Breakdown
    s2 = add_blank_slide(prs)
    add_assertion_chrome(
        s2,
        "[Out-of-Order Sampler] delivers [3.8x] throughput by cutting HBM stall cycles from [68%] to [14%]",
        footer_left=footer, page_str="2 / 5"
    )
    add_card(
        s2, 0.5, 1.30, 7.6, 5.45,
        title="[Insert Paired Plots: Left = Fig. Xa Throughput | Right = Fig. Xb Stall Breakdown]",
        bullets=[
            "• Plot 1 (What): Throughput (GQPS, Higher is better) across 6 workloads.",
            "  --> Weld Callout Badge directly on bar: '★ 3.8x faster than Baseline'",
            "",
            "• Plot 2 (Why): Execution Cycle Breakdown (% of total cycles).",
            "  --> Show [Memory Stall Cycles] shrinking from 68% -> 14%.",
            "",
            "• Setup Pill: [AMD Alveo U250 @ 450 MHz | Batch Size = 64 | FP8]"
        ],
        fill_rgb=C_WHITE, border_rgb=C_HERO_BLUE, title_rgb=C_HERO_BLUE
    )
    add_card(
        s2, 8.3, 1.30, 4.53, 5.45,
        title="Mechanism Attribution",
        bullets=[
            "• Observation 1 (Large Graphs):",
            "  Gain widens to [4.9x] on [LJ] when",
            "  working set exceeds L2 cache.",
            "",
            "• Observation 2 (Small Graphs):",
            "  Still [1.8x] faster on cached [WG]",
            "  due to zero pipeline bubbles.",
            "",
            "• Remaining Gap to Peak:",
            "  Currently at [78%] of theoretical",
            "  HBM ceiling ([360 GB/s])."
        ],
        fill_rgb=C_TEAL_FILL, border_rgb=C_TEAL, title_rgb=C_TEAL
    )

    # Slide 3: Negative-Result & Root-Cause Troubleshooting Matrix
    s3 = add_blank_slide(prs)
    add_assertion_chrome(
        s3,
        "Throughput drops [42%] at [64 nodes]; root cause traced to [HBM pseudo-channel bank collision]",
        footer_left=footer, page_str="3 / 5"
    )
    add_card(
        s3, 0.5, 1.28, 12.33, 0.95,
        title="Observed Anomaly: Scaling efficiency drops from 89% (32 nodes) to 51% (64 nodes) on skewed power-law graphs.",
        bullets=[], fill_rgb=C_ALERT_FILL, border_rgb=C_ALERT_RED, title_rgb=C_ALERT_RED
    )
    t3_shape = s3.shapes.add_table(4, 4, Inches(0.5), Inches(2.40), Inches(12.33), Inches(3.3))
    t3 = t3_shape.table
    h3 = ["Suspected Hypothesis", "Diagnostic Test Executed", "Measured Hardware Evidence", "Root-Cause Verdict"]
    r3 = [
        ["H1: L2 Cache Thrashing", "Profiled L2 hit rate via perf counters", "L2 hit rate remains stable at 91.4%", "RULED OUT"],
        ["H2: Atomic Lock Contention", "Replaced global atomics with local ring", "End-to-end latency unchanged (14.2 ms)", "RULED OUT"],
        ["H3: HBM Bank Hash Conflict", "Applied XOR address permutation test", "Row-buffer conflict stalls dropped 74% -> 9%", "CONFIRMED (Root Cause)"]
    ]
    for c, h in enumerate(h3):
        t3.cell(0, c).text = h
    for r, row_data in enumerate(r3, start=1):
        for c, val in enumerate(row_data):
            t3.cell(r, c).text = val
    style_table(t3, [2.8, 3.3, 3.6, 2.63], header_bg=C_INK)
    add_card(
        s3, 0.5, 5.88, 12.33, 0.90,
        title="Immediate Fix: Integrate 1-cycle XOR Bank Swizzler into Address Generation Unit (see Slide 4 options).",
        bullets=[], fill_rgb=C_GREEN_FILL, border_rgb=C_GREEN, title_rgb=C_GREEN
    )

    # Slide 4: Advisor Decision Matrix
    s4 = add_blank_slide(prs)
    add_assertion_chrome(
        s4,
        "Decision Needed: Adopt [Option A: Hardware XOR Swizzler] to resolve bank conflicts in 3 days",
        footer_left=footer, page_str="4 / 5"
    )
    t4_shape = s4.shapes.add_table(6, 3, Inches(0.5), Inches(1.35), Inches(12.33), Inches(4.3))
    t4 = t4_shape.table
    h4 = ["Evaluation Criterion", "Option A: Hardware XOR Swizzler (★ RECOMMENDED)", "Option B: Offline Graph Reordering Pass"]
    r4 = [
        ["Core Mechanism", "1-cycle bitwise XOR hash in memory controller", "Host-side degree-aware vertex relabeling before load"],
        ["Expected Speedup", "3.4x - 3.9x across all power-law graphs", "Up to 4.2x on static graphs, 1.0x on dynamic"],
        ["Hardware / Memory Overhead", "Negligible (+0.12% LUTs, 0 extra BRAM)", "Zero hardware cost, +18s host preprocessing time"],
        ["Engineering Effort", "3 days (localized to AGU module)", "2.5 weeks (requires compiler + host runtime changes)"],
        ["Submission Risk", "Low — ready 2 weeks before deadline", "High — risks missing paper freeze"]
    ]
    for c, h in enumerate(h4):
        t4.cell(0, c).text = h
    for r, row_data in enumerate(r4, start=1):
        for c, val in enumerate(row_data):
            t4.cell(r, c).text = val
    style_table(t4, [2.8, 4.9, 4.63], header_bg=C_HERO_BLUE)
    add_card(
        s4, 0.5, 5.85, 12.33, 0.95,
        title="Recommendation: Lock Option A for conference submission; explore Option B as a complementary software pass in camera-ready.",
        bullets=[], fill_rgb=C_HERO_FILL, border_rgb=C_HERO_BLUE, title_rgb=C_HERO_BLUE
    )

    # Slide 5: Next Week's Concrete Deliverables
    s5 = add_blank_slide(prs)
    add_assertion_chrome(
        s5,
        "Next Week's Plan: Complete 64-node evaluation with XOR swizzling and freeze Section 5 plots",
        footer_left=footer, page_str="5 / 5"
    )
    add_card(
        s5, 0.5, 1.35, 12.33, 5.35,
        title="Concrete, Falsifiable Deliverables for Next Weekly Sync",
        bullets=[
            "1. [Hardware Implementation — Due Wed]: Integrate XOR Bank Swizzler into RTL, verify II=1 timing closure at 450 MHz.",
            "2. [Full Benchmark Sweep — Due Fri]: Re-run 64-node scaling and sensitivity sweeps across all 6 graphs (update Fig. 7 & Table 3).",
            "3. [Paper Drafting — Due Sun]: Complete Section 5 (Evaluation) using Claim-Audit Matrix and send draft v1 to advisor."
        ],
        fill_rgb=C_BG_LIGHT, border_rgb=C_HERO_BLUE, title_rgb=C_HERO_BLUE
    )

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)


# ==============================================================================
# 3. GENERATOR FOR CONFERENCE TALK TEMPLATE (conference_talk_template.pptx)
# ==============================================================================
def build_conference_talk_deck(output_path: str):
    prs = create_widescreen_deck()
    secs = ["Prob", "Gap", "Design", "Eval", "Concl"]
    footer = "[Paper Short Title] | [Author et al., ISCA / MICRO / OSDI / SIGMOD '26]"

    # Slide 1: Title Slide + 12-Word Tagline
    s1 = add_blank_slide(prs)
    add_card(
        s1, 0.6, 0.8, 12.13, 5.8,
        title="[System Name]: [Descriptive Paper Title in 10-14 Words]",
        bullets=[
            "",
            "★ 1-Sentence Tagline: [Bridging the memory-compute gap for irregular workloads via stateless out-of-order execution]",
            "",
            "Authors: [First Author, Second Author, Senior Author]",
            "Affiliations: [University / Research Lab]",
            "Venue: [ISCA / MICRO / OSDI / SIGMOD 2026]  |  Artifact & Code: [https://github.com/org/repo]"
        ],
        fill_rgb=C_HERO_FILL, border_rgb=C_HERO_BLUE, title_rgb=C_HERO_BLUE, body_size=FS_BODY
    )

    # Slide 2: Slide-2 Executive Summary (4 Strips)
    s2 = add_blank_slide(prs)
    add_assertion_chrome(
        s2, "Executive Summary: [System Name] eliminates [HBM stalls] to achieve [71x] speedup",
        sections=secs, active_idx=0, footer_left=footer, page_str="2 / 18"
    )
    strips = [
        ("1. PROBLEM", "Existing [GPU/FPGA] accelerators utilize < 0.9% of peak memory bandwidth on [irregular workloads] once data exceeds cache.", C_ALERT_FILL, C_ALERT_RED),
        ("2. KEY INSIGHT", "[Structural / Markovian property] confines state dependencies to a local window, enabling stateless, out-of-order decomposition.", C_AMBER_FILL, C_AMBER),
        ("3. KEY MECHANISM", "[System Name] co-designs (a) [Stateless Out-of-Order Sampler] and (b) [Shared Bit-Group Datapath] with initiation interval II = 1.", C_HERO_FILL, C_HERO_BLUE),
        ("4. KEY RESULTS", "71.0x faster than SOTA GPU (geomean 18.4x)  |  3.4x higher energy efficiency  |  Only 1.92% area overhead.", C_GREEN_FILL, C_GREEN),
    ]
    for i, (st_title, st_body, f_rgb, b_rgb) in enumerate(strips):
        y = 1.32 + i * 1.38
        add_card(s2, 0.5, y, 2.55, 1.22, title=st_title, bullets=[], fill_rgb=f_rgb, border_rgb=b_rgb, title_rgb=b_rgb)
        add_card(s2, 3.2, y, 9.63, 1.22, title="", bullets=[st_body], fill_rgb=C_WHITE, border_rgb=b_rgb, body_size=FS_BODY)

    # Slide 3: Prior-Art Taxonomy + Survey Matrix
    s3 = add_blank_slide(prs)
    add_assertion_chrome(
        s3, "Existing architectures face a rigid trade-off between [bit utilization] and [ instruction overhead]",
        sections=secs, active_idx=1, footer_left=footer, page_str="4 / 18"
    )
    add_card(
        s3, 0.5, 1.30, 6.0, 2.55,
        title="Category 1: Operand Upcasting",
        bullets=[
            "• Aligns low-bit data to standard 8b/16b lanes",
            "• Flaw: 'Bit-Space Inefficiency' (only 32.4% active bits)"
        ],
        fill_rgb=C_ALERT_FILL, border_rgb=C_ALERT_RED, title_rgb=C_ALERT_RED
    )
    add_card(
        s3, 6.83, 1.30, 6.0, 2.55,
        title="Category 2: Software Register Packing",
        bullets=[
            "• Packs multiple sub-byte operands into wide registers",
            "• Flaw: 'Data-Type Incompatibility' (62% shift/mask waste)"
        ],
        fill_rgb=C_AMBER_FILL, border_rgb=C_AMBER, title_rgb=C_AMBER
    )
    t3_shape = s3.shapes.add_table(4, 5, Inches(0.5), Inches(4.05), Inches(12.33), Inches(2.75))
    t3 = t3_shape.table
    h3 = ["Architecture", "Multi-Precision", "Bit Utilization", "Clock Frequency", "Runtime Unpacking Overhead"]
    r3 = [
        ["Category 1 (Upcasting)", "Yes", "Low (32.4%)", "High (450 MHz)", "Zero"],
        ["Category 2 (SW Packing)", "Partial", "High (88.0%)", "Medium (300 MHz)", "Severe (45%-68% dynamic instr)"],
        ["[Ours] (Co-Designed ★)", "Yes (All Formats)", "High (94.1%)", "High (450 MHz)", "Zero (Hardware Bit-Group Routing)"]
    ]
    for c, h in enumerate(h3):
        t3.cell(0, c).text = h
    for r, row_data in enumerate(r3, start=1):
        for c, val in enumerate(row_data):
            t3.cell(r, c).text = val
    style_table(t3, [2.8, 2.1, 2.2, 2.2, 3.03])

    # Slide 4: Progressive Spotlight Architecture + Zoom-In
    s4 = add_blank_slide(prs)
    add_assertion_chrome(
        s4, "[Module 1: Out-of-Order Engine] decouples memory fetches from compute with II = 1",
        sections=secs, active_idx=2, footer_left=footer, page_str="8 / 18"
    )
    add_card(
        s4, 0.5, 1.30, 7.4, 5.45,
        title="Top-Level Pipeline (Progressive Spotlight Build)",
        bullets=[
            "[ Stage 0: Query Parser ]  --> (Dimmed to 25% Slate Opacity)",
            "",
            "==========================================================",
            "★ [ STAGE 1: OUT-OF-ORDER ENGINE ] (100% Hero Blue Spotlight)",
            "==========================================================",
            "",
            "[ Stage 2: Reduction Tree ] --> (Dimmed to 25% Slate Opacity)"
        ],
        fill_rgb=C_BG_LIGHT, border_rgb=C_MUTED, title_rgb=C_INK
    )
    add_card(
        s4, 8.1, 1.30, 4.73, 5.45,
        title="Zoom-In: Stage 1 Microarchitecture",
        bullets=[
            "• Canonical Schematic Elements:",
            "  - 4:1 MUX selects active slot",
            "  - V-Notch Adder accumulates offset",
            "  - 8-Stage Shift-Reg [D|D|D]",
            "  - Explicit bit-width slashes (/ 16b)",
            "",
            "• Why It Works:",
            "  Zero lock contention; sustains 1",
            "  request/cycle (II = 1) at 450 MHz."
        ],
        fill_rgb=C_HERO_FILL, border_rgb=C_HERO_BLUE, title_rgb=C_HERO_BLUE
    )

    # Slide 5: 1-Toy-Input Visual Walkthrough
    s5 = add_blank_slide(prs)
    add_assertion_chrome(
        s5, "Walkthrough: How [Ours] processes a 4-element 3-bit vector in 1 cycle with zero shifts",
        sections=secs, active_idx=2, footer_left=footer, page_str="10 / 18"
    )
    add_card(
        s5, 0.5, 1.28, 12.33, 0.78,
        title="Concrete Toy Input:  Vector X = [ 5 (101b),  2 (010b),  7 (111b),  1 (001b) ]   |   Weight W = [ 3, -1, 2, 4 ]",
        bullets=[], fill_rgb=C_BG_LIGHT, border_rgb=C_INK, title_rgb=C_INK
    )
    add_card(
        s5, 0.5, 2.22, 6.0, 4.55,
        title="Baseline Packed Execution (4 Cycles, 68% Waste)",
        bullets=[
            "• Cycle 1: Shift & Mask Element 0   --> [Pipeline Stall]",
            "• Cycle 2: Sign-Extend Element 1    --> [Pipeline Stall]",
            "• Cycle 3: Unpack Elements 2 & 3    --> [Pipeline Stall]",
            "• Cycle 4: SIMD Multiply-Accumulate --> [1 Output]",
            "",
            "Result: 3 of 4 cycles spent on non-arithmetic bit manipulation."
        ],
        fill_rgb=C_ALERT_FILL, border_rgb=C_ALERT_RED, title_rgb=C_ALERT_RED
    )
    add_card(
        s5, 6.83, 2.22, 6.0, 4.55,
        title="Our Hardware Bit-Group Execution (1 Cycle, Zero Waste)",
        bullets=[
            "• Cycle 1 (Single-Cycle Pipelined):",
            "  1. Crossbar routes all four 3-bit slices in parallel",
            "  2. Shared LUT-DSP array computes 4 products simultaneously",
            "  3. V-Notch Adder Tree reduces sum in the same window",
            "",
            "Result: 4.0x higher throughput, 0 auxiliary instructions."
        ],
        fill_rgb=C_GREEN_FILL, border_rgb=C_GREEN, title_rgb=C_GREEN
    )

    # Slide 6: Headline Result Slide (Callout-Welded Plot + 2-Regime Attribution)
    s6 = add_blank_slide(prs)
    add_assertion_chrome(
        s6, "[Ours] achieves up to [71.0x] speedup (geomean [18.4x]) over GPU and FPGA baselines",
        sections=secs, active_idx=3, footer_left=footer, page_str="14 / 18"
    )
    add_card(
        s6, 0.5, 1.30, 7.6, 5.45,
        title="End-to-End Throughput (GQPS) — Higher is Better ↑",
        bullets=[
            "[ Place End-to-End Bar Chart Here ]",
            "",
            "• Weld Callout Arrow on Largest Dataset (LJ):",
            "  --> '★ 71.0x faster than SOTA GPU (78% peak HBM BW)'",
            "",
            "• Weld Callout Arrow on Small Cached Dataset (WG):",
            "  --> '★ Still 2.24x faster even when graph fits in GPU L2'",
            "",
            "• Setup Badge: [Alveo U250 vs. NVIDIA A100 | Runtime Packing Included]"
        ],
        fill_rgb=C_WHITE, border_rgb=C_HERO_BLUE, title_rgb=C_HERO_BLUE
    )
    add_card(
        s6, 8.3, 1.30, 4.53, 5.45,
        title="Two-Regime Result Attribution",
        bullets=[
            "1. Why we win on large graphs (LJ):",
            "   Baselines thrash L2 cache (<1% BW).",
            "   [Ours] sustains random HBM",
            "   access via out-of-order queues.",
            "",
            "2. Why we still win on small graphs:",
            "   Even when Baseline caches WG,",
            "   [Ours] wins by 2.24x by avoiding",
            "   warp divergence and lock stalls.",
            "",
            "★ Takeaway: Wins across all scales."
        ],
        fill_rgb=C_HERO_FILL, border_rgb=C_HERO_BLUE, title_rgb=C_HERO_BLUE
    )

    # Slide 7: 3-Bullet Conclusion + Backup Q&A Slide
    s7 = add_blank_slide(prs)
    add_assertion_chrome(
        s7, "Conclusion: Co-designing [A] and [B] unlocks [71x] faster [workload] execution",
        sections=secs, active_idx=4, footer_left=footer, page_str="18 / 18"
    )
    add_card(
        s7, 0.5, 1.35, 12.33, 5.35,
        title="Three Takeaways to Remember",
        bullets=[
            "1. Why It Matters: [Workload] is bottlenecked by [bit-space inefficiency & random memory stalls], wasting >90% hardware peak.",
            "2. Our Approach: [System Name] introduces [Stateless Out-of-Order Execution] + [Unified Bit-Group Datapath] with 1.92% area cost.",
            "3. Impact: Achieves up to [71.0x] speedup over SOTA GPUs/FPGAs — open-sourced at [https://github.com/org/repo]."
        ],
        fill_rgb=C_HERO_FILL, border_rgb=C_HERO_BLUE, title_rgb=C_HERO_BLUE, body_size=FS_BODY
    )

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)


# ==============================================================================
# 4. GENERATOR FOR THESIS DEFENSE / QE / TP TEMPLATE (thesis_defense_template.pptx)
# ==============================================================================
def build_thesis_defense_deck(output_path: str):
    prs = create_widescreen_deck()
    secs = ["Vision", "Map", "Ch.3", "Ch.4", "Ch.5", "Future"]
    footer = "PhD Thesis Defense / Milestone Exam | [Candidate Name]"

    # Slide 1: The Museum Panorama Map Slide (The Heart of QE/TP/Defense)
    s1 = add_blank_slide(prs)
    add_assertion_chrome(
        s1, "Thesis Panorama: Co-designing [high-throughput data systems] across algorithm, runtime, and silicon",
        sections=secs, active_idx=1, footer_left=footer, page_str="5 / 40"
    )
    add_card(
        s1, 0.5, 1.28, 12.33, 0.72,
        title="Overarching Thesis Statement: [Eliminating data-movement bottlenecks requires coordinated abstraction across all 3 system layers]",
        bullets=[], fill_rgb=C_INK, border_rgb=C_INK, title_rgb=C_WHITE
    )
    layers = [
        ("Layer 1: Algorithmic & Indexing Layer — Chapter 3 ([SIGMOD '25] ✔ Completed)",
         "• Solves: High-dimensional search skew & redundant traversal  |  Key Result: 12.4x lower I/O with theoretical (1-eps) guarantee\n  --> Bottleneck Shift: Once index pruning is optimal, execution becomes bottlenecked by cross-stage runtime idle stalls (motivates Ch. 4).",
         C_HERO_FILL, C_HERO_BLUE),
        ("Layer 2: Heterogeneous Runtime & Scheduling Layer — Chapter 4 ([ISCA '26] ✔ Completed)",
         "• Solves: Dynamic bottleneck shifts between Retrieval and LLM Generation  |  Key Result: 3.1x higher QPS/Chip via disaggregated pipelining\n  --> Bottleneck Shift: Once runtime pipelines are saturated, sub-byte arithmetic inefficiency dominates silicon area (motivates Ch. 5).",
         C_TEAL_FILL, C_TEAL),
        ("Layer 3: Microarchitecture & Silicon Datapath Layer — Chapter 5 ([MICRO '26] 🎯 Completed / Ongoing)",
         "• Solves: Bit-space inefficiency and unpacking overhead in vector/FPGA MAC units  |  Key Result: 94.1% bit efficiency, 4.2x energy reduction.",
         C_GREEN_FILL, C_GREEN)
    ]
    for i, (l_title, l_body, f_rgb, b_rgb) in enumerate(layers):
        y = 2.15 + i * 1.58
        add_card(s1, 0.5, y, 12.33, 1.44, title=l_title, bullets=[l_body], fill_rgb=f_rgb, border_rgb=b_rgb, title_rgb=b_rgb)

    # Slide 2: Point-by-Point Examiner / Proposal Feedback Response Slide
    s2 = add_blank_slide(prs)
    add_assertion_chrome(
        s2, "Summary of Revisions: All examiner and proposal committee comments have been addressed",
        sections=secs, active_idx=5, footer_left=footer, page_str="35 / 40"
    )
    t2_shape = s2.shapes.add_table(4, 3, Inches(0.5), Inches(1.35), Inches(12.33), Inches(4.5))
    t2 = t2_shape.table
    h2 = ["Committee / Examiner Comment", "New Experiments & Analysis Added", "Thesis Location"]
    r2 = [
        ["Q1: How does Ch. 3 perform under dynamic updates?", "Added streaming insertion throughput & latency CDF across 10M updates", "Chapter 3.6 (Fig. 3.11, p. 54)"],
        ["Q2: Overhead of runtime profiler in Ch. 4?", "Quantified scheduler overhead (< 0.4% of end-to-end latency at Batch=64)", "Chapter 4.5 (Table 4.3, p. 88)"],
        ["Q3: Multi-SLR timing closure on larger FPGAs?", "Verified 3-SLR floorplan on Alveo U250 with register slices (435 MHz)", "Chapter 5.4 (Fig. 5.9, p. 119)"]
    ]
    for c, h in enumerate(h2):
        t2.cell(0, c).text = h
    for r, row_data in enumerate(r2, start=1):
        for c, val in enumerate(row_data):
            t2.cell(r, c).text = val
    style_table(t2, [4.2, 5.3, 2.83])

    # Slide 3: Backup Q&A Parking-Lot Slide (4-Move Framework)
    s3 = add_blank_slide(prs)
    add_assertion_chrome(
        s3, "Backup B1: Scalability ceiling beyond 64 nodes and interconnect saturation analysis",
        sections=secs, active_idx=5, footer_left="Backup Parking-Lot Slide | 4-Move Q&A Framework", page_str="B1"
    )
    add_card(
        s3, 0.5, 1.30, 7.3, 5.45,
        title="[Insert Scaling Curve (1 to 128 Nodes) + Interconnect Bandwidth Breakdown]",
        bullets=[
            "• 1 to 64 Nodes: Near-linear scaling (82% parallel efficiency).",
            "• Beyond 64 Nodes: PCIe Gen4 / network all-to-all saturates at 28 GB/s.",
            "• Break-even threshold clearly marked at N = 64."
        ],
        fill_rgb=C_WHITE, border_rgb=C_HERO_BLUE, title_rgb=C_HERO_BLUE
    )
    add_card(
        s3, 8.0, 1.30, 4.83, 5.45,
        title="4-Move Q&A Response Script",
        bullets=[
            "1. Acknowledge:",
            "   'That is a fair concern regarding",
            "   interconnect scalability.'",
            "2. Anchor Evidence:",
            "   'In Fig. B1, we measure 82%",
            "   scaling efficiency up to 64 nodes.'",
            "3. Bound Claim Honestly:",
            "   'Beyond 64 nodes, all-to-all shuffle",
            "   saturates PCIe bandwidth.'",
            "4. Concrete Next Step:",
            "   'Hierarchical ring-aggregation",
            "   reduces traffic by 3.2x.'"
        ],
        fill_rgb=C_HERO_FILL, border_rgb=C_HERO_BLUE, title_rgb=C_HERO_BLUE
    )

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    prs.save(output_path)


if __name__ == "__main__":
    base_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")
    build_weekly_sync_deck(os.path.join(base_dir, "weekly_sync_template.pptx"))
    build_conference_talk_deck(os.path.join(base_dir, "conference_talk_template.pptx"))
    build_thesis_defense_deck(os.path.join(base_dir, "thesis_defense_template.pptx"))
    print("Generated 3 native .pptx templates in:", base_dir)
