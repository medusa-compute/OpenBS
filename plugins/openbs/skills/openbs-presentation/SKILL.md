---
name: openbs-presentation
description: Prepare and review academic and research slides across 6 canonical categories — (1) Weekly 1-on-1 / Group Sync (`weekly`), (2) Idea / Project Pitch (`pitch`), (3) Conference Paper Talk (`talk`), (4) Milestone Exam QE/TP (`milestone`), (5) PhD Thesis Defense (`defense`), and (6) Invited Seminar / Faculty Job Talk (`seminar`) — plus academic `poster` design. Enforces Assertion-Evidence headlines, strict 3-tier slide typography (at least 14 pt), progressive spotlight dimming, 1-toy-input walkthroughs, callout-welded result charts, and 12 copy-pasteable slide wireframe templates.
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

For a weekly meeting, reuse the [evidence row](../../references/claim-evidence.md) or `/openbs-experiment warmup` note. Show the predicted and observed result, a failure or blocker and the smallest next test. Leave unmeasured fields explicit. For a short release recording, use the verified `/openbs-release` artifact version and preserve the main exception when compressing the talk.

## STEP 2: Enforce the 5 Authentic Visual & Structural Rules on Every Slide

1. **Master Chrome: Left Vertical Navy Bar + Top Orange Idea Banner + Bottom Navy Takeaway Banner:**
   - **Header:** Left vertical Navy bar (`#003570`, `L=0.50", T=0.35", W=0.09", H=0.62"`) + bold title (`24–28pt`) + either a 1-line task premise subtitle (`17–18pt`) or a full-width **Orange Key-Idea Banner** (`#EF7C00`, `L=0.60", T=1.18", W=12.13", H=0.56"`, white `18pt Bold`: *"★ Idea: process the lists in compressed form — sorted neighbor IDs share high bits"*).
   - **Bottom Takeaway Banner:** Full-width **NUS Navy Takeaway Bar** (`#003D7C`, `L=0.60", T=6.16", W=12.13", H=0.58"`, white `18–20pt Bold`) on every slide to state the 1-line conclusion.
   - **Footer Progress Bar:** Thin rule at `T=6.88"` (`#D9DFE6`), bottom-left dot-separated progress bar (`Motivation · Key idea · Design · Evaluation · Summary` with active section bolded in `#EF7C00`), and bottom-right slide number.
2. **Fine-Grained Native Cell/Bit Schematics (5-Color Soft Pastel Palette) Over Bullet Lists:**
   - Never explain a hardware/system mechanism with a wall of text bullets. Build native PowerPoint cell arrays (memory words, CAM entries, `Consolas` bit boxes `[1][1][0][1]`, 4-stage pipeline columns) using the **5-Color Soft Pastel Palette**:
     - Soft Blue (`#DCE6F2` / `#2E75B6`): Stage 1 / CAM Cell / Group 0
     - Soft Green (`#E2F0D9` / `#2E7D32`): Stage 2 / Match Hit `✓` / INT Path
     - Soft Orange (`#FCE4CC` / `#EF7C00`): Search Key / Stage 3 / Active Bus
     - Soft Red (`#FDECEC` / `#C00000`): Mismatch `✗` / Sign Bit / Bottleneck Waste
     - Soft Purple (`#ECE7F6` / `#6A40A0`): Stage 4 / FP Path / Group 2
3. **Multi-Slide Progressive Builds & Hardware-State Toggling:**
   - **4-Stage Worked Example Builds:** Top banner states the concrete numerical example (`P = A × B + C ⇒ expected P = −4.0 | A = INT4 = −3, B = BF16 = 1.5, C = +0.5`); below it, 4 pastel stage columns (`STAGE 1..4`) are populated step by step across consecutive build slides.
   - **Runtime State-Toggle Slide Pairs (`Low-Degree vs. High-Degree`):** Keep the hardware diagram at identical coordinates across two consecutive slides (`"Same hardware as the previous slide; only the routing table changes"`) and only flip the routing table entries (`B0→G0..B3→G3` vs. `B0→G0..B3→G0`) and output match wires.
4. **Evaluation Table + Red Callout Outline + Right Regime Attribution:**
   - Place the benchmark table on the left (`L=0.60", W=7.90"`), draw a **2.5pt Red Outline Box (`#C00000`, no fill)** around the key Geomean/Ours cells, place regime-by-regime commentary on the right (`Single channel: ...`, `Four channels: ...`), and put the headline Geomean speedup in the bottom Navy Takeaway Banner.
5. **Multi-Paper Panorama & Bridge Slides (For QE / TP / Defense / Seminar):**
   - Connect multiple papers via a 3-column **Dissertation Panorama Slide** (showing how Work 1's solution shifts the bottleneck to Work 2, and Work 2 to Work 3) and insert a **Bridge Question Slide** (`"A Timely Question: Can ... unlock new efficiency for LLMs?"`) at each transition.

**Bundled Raw Templates & Visual Assets (in `${CLAUDE_SKILL_DIR}/`):**
- `assets/slide_layouts_reference.png` & `.svg` — 16:9 visual reference sheet showing the 6 flagship native schematic slide layouts.
- `slide_primitives.py` & `generate_slide_cheatsheet.py` — Reusable `python-pptx` slide builder and `matplotlib` visual layout generator.
- `templates/weekly_sync_template.pptx` — Native 16:9 PowerPoint starter deck for Weekly Advisor Sync (`BLUF` Scorecard, Root-Cause Troubleshooting Matrix).
- `templates/conference_talk_template.pptx` — Native 16:9 PowerPoint starter deck for 20-min Conference Paper Talk (Title+Two-Tone Bar, Cell-by-Cell `RAM vs. CAM`, 3-Column Efficiency Loss, Compressed Tuple Dataflow with Orange Idea Banner, 4-Stage Pipeline Worked Example, Low- vs. High-Degree Runtime Regrouping, Table + Red Highlight Callout Box, and Summary).
- `templates/thesis_defense_template.pptx` — Native 16:9 PowerPoint starter deck for QE/TP/PhD Defense/Seminar (**3-Column Dissertation Panorama**, **Multi-Paper Bridge Question Slide**, and **FPGA Resource & Energy Backup Slide**).
- `templates/beamer_assertion_evidence.tex` — Ready-to-compile 16:9 LaTeX Beamer template.
- `templates/marp_academic_template.md` — Ready-to-render 16:9 Marp / Slidev Markdown slide template.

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
