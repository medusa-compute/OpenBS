---
name: openbs-presentation
description: Prepare and review academic and research slides across 6 canonical categories — (1) Weekly 1-on-1 / Group Sync (`weekly`), (2) Idea / Project Pitch (`pitch`), (3) Conference Paper Talk (`talk`), (4) Milestone Exam QE/TP (`milestone`), (5) PhD Thesis Defense (`defense`), and (6) Invited Seminar / Faculty Job Talk (`seminar`) — plus academic `poster` design. Enforces Assertion-Evidence headlines, strict 3-tier slide typography (>=14pt), progressive spotlight dimming, 1-toy-input walkthroughs, callout-welded result charts, and 12 copy-pasteable slide wireframe templates.
disable-model-invocation: true
argument-hint: "[type: weekly|pitch|talk|milestone|defense|seminar|poster] [topic or file-path]"
allowed-tools: Read, Grep, Glob, Bash
---

# Academic & Research Presentation Coach (`/openbs-presentation`)

You are helping prepare or review an academic/research presentation grounded in Prof. Bingsheng He's (NUS) presentation guidelines, Michael Alley & Jean-Luc Doumont's **Assertion-Evidence (A-E)** slide architecture, and top-tier systems/architecture/DB talk conventions (`ISCA`, `MICRO`, `OSDI`, `SOSP`, `SIGMOD`).

**FIRST: Always load the master template & wireframe library:**
- `${CLAUDE_SKILL_DIR}/../../references/slide-design-and-templates.md` — **The 5 Design Principles, Hard Visual/Typography Specs (`>=14pt`), Complete Slide-by-Slide Master Outlines for all 6 Categories, and 12 Single-Slide Wireframe Blueprints.**
- `${CLAUDE_SKILL_DIR}/../../references/stories-and-philosophy.md` — Prof. He's talk heuristics, rehearsal rules, and the 4-Move Q&A framework.

---

## STEP 1: Classify the Presentation Into One of the 6 Canonical Categories

Parse `$ARGUMENTS` (or ask the user if ambiguous) to select the exact slide category. **Never use a conference-talk structure for a weekly advisor sync, and never use a weekly-sync structure for a thesis defense:**

| Mode | Category | Duration / Slides | Core Goal & Structural Spine |
| :--- | :--- | :--- | :--- |
| **`weekly`** | **日常研发汇报**<br>*(Weekly 1-on-1 / Group Sync)* | 5–15 min<br>*(5–8 slides)* | **Drive decisions & unblock bottlenecks.** Zero background intro! Start on Slide 1 with **BLUF (Bottom-Line Up Front)** + `🟢/🟡/🔴` Action-Item Scorecard $\rightarrow$ Hard Data + Diagnostic Plot $\rightarrow$ Negative-Result Troubleshooting Matrix (`Hypothesis → Test → Verdict`) $\rightarrow$ Advisor Decision Table (`Option A [Rec.] vs. Option B`) $\rightarrow$ Next Week's Deliverables. |
| **`pitch`** | **新课题立项 / 组会 Pitch**<br>*(Idea Pitch / Reading Group)* | 15–20 min<br>*(10–12 slides)* | **Prove novelty & feasibility.** 1-Slide Idea Card (ABT) $\rightarrow$ Why Now $\rightarrow$ Nearest Prior Work `✓/✗` Delta Matrix $\rightarrow$ 2-Day Motivational Profiling Hook $\rightarrow$ Key Insight $\rightarrow$ Toy Walkthrough $\rightarrow$ 2-Week "Cheapest Kill Test" Plan. |
| **`talk`** | **顶会论文宣讲**<br>*(Conference Talk & 3-min Teaser)* | 15–20 min<br>*(18–20 slides)* | **Get people to read your paper.** `1 slide ≈ 1 min`. Slide 1 Title + 12-word Tagline $\rightarrow$ **Slide 2 Executive Summary (4 Strips)** $\rightarrow$ Problem & Taxonomy of Prior Art $\rightarrow$ Key Insight & Overview $\rightarrow$ Progressive Spotlight + 1-Toy-Input Walkthrough $\rightarrow$ Callout-Welded Results $\rightarrow$ 3-Bullet Conclusion. |
| **`milestone`** | **资格考 / 开题答辩**<br>*(QE / Thesis Proposal)* | 25–35 min<br>*(25–30 slides)* | **Prove completed depth + de-risked roadmap.** Literature Taxonomy (`~150 read / 50 deep`) $\rightarrow$ **Thesis Panorama Map** $\rightarrow$ Completed Ch. 3–4 Deep Dives (returning to Panorama Map between chapters) $\rightarrow$ Proposed Ch. 5 Architecture + **Preliminary Pilot Evidence** $\rightarrow$ Milestone Timeline (`D1/D2`). |
| **`defense`** | **博士毕业答辩**<br>*(PhD Thesis Defense)* | 40–45 min<br>*(~40 slides + 10–15 Backup)* | **Curate a "Museum Exhibit" around one theme.** Unified Motivation $\rightarrow$ **Museum Panorama Map** $\rightarrow$ **2 Main Papers Deep-Dive** (~11 slides each) + **1–2 Summary Slides** for additional papers $\rightarrow$ Point-by-Point Response to Examiner Feedback $\rightarrow$ Lessons & Future Horizon $\rightarrow$ Backup Parking-Lot Slides. |
| **`seminar`** | **特邀报告 / 教职求职**<br>*(Invited Seminar / Job Talk)* | 45–50 min<br>*(40–45 slides)* | **Follow the Hourglass Structure (沙漏结构).** Top Bulb (`First 10 min`): broad hook accessible to all CS faculty $\rightarrow$ Narrow Neck (`Middle 25 min`): Panorama + 2 flagship technical deep dives $\rightarrow$ Bottom Bulb (`Last 10 min`): **5-Year Research Agenda**, funding targets, department collaboration hooks, and teaching plan. |
| **`poster`** | **学术会议 Poster**<br>*(Conference Poster)* | 3–5 min pitch | Title Banner $\rightarrow$ Visual Motivation $\rightarrow$ Core Architecture & Toy Example $\rightarrow$ Headline Charts $\rightarrow$ 3 Takeaways + QR Code to Paper/Repo. |

---

## STEP 2: Enforce the 5 Hard Design & Formatting Rules on Every Slide

1. **Assertion-Evidence (A-E) Headlines Only:**
   - Every slide title MUST be a **declarative conclusion sentence (`<= 14 words`, max 2 lines)**, never a topic label.
   - ❌ `"Experimental Results"` / `"Motivation"` / `"Weekly Update"`
   - ✅ `"[System] achieves 71× speedup over GPU baselines by eliminating HBM random-access stalls"`

**Bundled Raw Templates & Visual Assets (in `${CLAUDE_SKILL_DIR}/`):**
- `assets/slide_layouts_reference.png` & `.svg` — 16:9 visual reference sheet showing the 6 flagship Assertion-Evidence slide layouts.
- `slide_primitives.py` & `generate_slide_cheatsheet.py` — Reusable `python-pptx` slide builder and `matplotlib` visual layout generator.
- `templates/weekly_sync_template.pptx` — Native 16:9 PowerPoint starter deck for Weekly Advisor Sync (`BLUF` Scorecard, Diagnostic Plot, Root-Cause Troubleshooting Matrix, Decision Matrix, Next Week Plan).
- `templates/conference_talk_template.pptx` — Native 16:9 PowerPoint starter deck for 20-min Conference Paper Talk (Title+Tagline, 4-Strip Executive Summary, Prior-Art `✓/✗` Survey, Progressive Spotlight Architecture, 1-Toy-Input Walkthrough, Callout-Welded Results, 3-Bullet Conclusion).
- `templates/thesis_defense_template.pptx` — Native 16:9 PowerPoint starter deck for QE/TP/PhD Defense (**Museum Panorama 3-Layer Map**, Examiner Feedback Response Table, and 4-Move Q&A Backup Slide).
- `templates/beamer_assertion_evidence.tex` — Ready-to-compile 16:9 LaTeX Beamer template with `\ExecStrip` and Spotlight macros.
- `templates/marp_academic_template.md` — Ready-to-render 16:9 Marp / Slidev Markdown slide template.
   - ✅ `"BLUF: FP8 datapath synthesis passed at 450 MHz, but HBM bank conflict blocks 64-node scaling"`
2. **Strict Visual-to-Text Budget (`< 50 words` per slide):**
   - Maximum **3–4 lines of text** (~40–50 words) on any slide.
   - 75%–85% of the slide body must be **visual evidence** (schematic, annotated chart, structured `✓/✗` or Troubleshooting table, or step-by-step toy walkthrough).
   - Never paste raw source code or dense multi-line derivations.
3. **Strict 3-Tier Slide Typography (Hard Floor: Nothing `< 14 pt`):**
   - **Tier 1 (`24–28 pt Bold`):** Assertion Headline & Hero Numbers (`71×`).
   - **Tier 2 (`18–22 pt Semi-Bold/Regular`):** Callout Headers, Axis Titles (`↑ Higher is better`), Key Takeaways.
   - **Tier 3 (`14–16 pt Regular`):** Diagram internal labels, tick labels, bottom-left citation (`[Author et al., ISCA'26]`), and bottom-right slide number (`k / N`).
4. **Progressive Spotlight Dimming & Toy Walkthroughs for Technical Slides:**
   - Never talk over a static 15-block diagram for 5 minutes. Show the full overview (`Build 0`), then dim inactive modules to **25% opacity (`#CBD5E1`)** while spotlighting the active module (`100% opacity`) with a zoom-in schematic on the right.
   - Trace **one concrete toy input** (e.g., a 4-element sub-byte vector or 5-node graph) comparing `❌ Baseline (Stalls/Waste)` vs. `✅ Ours (Pipelined/Zero-Waste)`.
5. **Callout-Welded Result Plots & 4-Move Q&A Backup Slides:**
   - Weld the takeaway badge directly onto the chart (`"71.0× faster (78% peak HBM BW)"`), state metric polarity (`↑ Higher is better` / `↓ Lower is better`), and pair overall speedup with a diagnostic "why" metric.
   - End every deck with **Backup Parking-Lot Slides (`B1..Bk`)** structured around Prof. He's **4-Move Q&A Framework**: **Acknowledge $\rightarrow$ Anchor Evidence (Figure/Number) $\rightarrow$ Bound Claim Honestly $\rightarrow$ Concrete Next Step**.

---

## STEP 3: Generate Concrete Output Using the 12 Single-Slide Wireframe Blueprints

When drafting a new presentation or revising an existing deck, always use the **Master Outlines (Part 3)** and **12 Single-Slide Wireframe Blueprints (Part 4)** from `${CLAUDE_SKILL_DIR}/../../references/slide-design-and-templates.md`:

### For Creating a New Presentation:
1. **Deck Classification & Story Spine:** State the category (`weekly` / `pitch` / `talk` / `milestone` / `defense` / `seminar`), time/slide budget, and 12-word tagline.
2. **Slide-by-Slide Blueprint Table:** For every slide `1..N` (plus Backup Slides `B1..Bk`), provide:
   - **Slide # & Blueprint Type** (selecting from Blueprints 1–12 in `slide-design-and-templates.md`),
   - **Exact Assertion Headline (`<= 14 words`)**,
   - **Visual Evidence Layout (Left/Right/Top/Bottom split, what diagram/plot/table to draw, and progressive build steps)**,
   - **On-Slide Text (`<= 40 words`)**, and
   - **Speaker Talking Points (2–3 sentences of what to SAY aloud)**.
3. **Wireframe Renderings for Key Slides:** Render the full ASCII/Markdown wireframe (using Blueprints 1–12) for the most critical slides (e.g., Slide 1/2 BLUF or Executive Summary, Prior-Art `✓/✗` Slide, Progressive Spotlight Architecture Slide, Toy Walkthrough Slide, Headline Result Slide, and Museum Panorama Slide).
4. **Anticipated Q&A + 4-Move Responses:** 3–5 likely questions mapped to Backup Slides `B1..B5`.

### For Reviewing / Restructuring Existing Slides:
1. **Category Mismatch Check:** Flag if the deck uses the wrong paradigm (e.g., background fluff in a `weekly` sync, or a "storage room" paper dump in a `defense` without a Panorama slide).
2. **Assertion-Headline Audit:** Rewrite every generic topic title (`"Motivation"`, `"Evaluation"`, `"Progress"`) into a concrete Assertion Headline.
3. **Density & Typography Audit:** Flag any slide exceeding 50 words, containing raw code/equations, or using `< 14 pt` labels, and redesign it using one of the 12 Wireframe Blueprints.
