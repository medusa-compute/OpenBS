# Academic & Research Slide Design Canon: Essence, Specifications, 6-Category Outlines & 12 Single-Slide Wireframe Templates

> **What this file is.** A complete design manual and slide-by-slide template library for Computer Science, Systems, Architecture, Database, and ML presentations. It synthesizes:
> - **Assertion-Evidence (A-E) Slide Architecture** (Michael Alley, Penn State & Jean-Luc Doumont, *Trees, Maps, and Theorems*)
> - **Top Systems & Architecture Conference Talk Conventions** (ISCA/MICRO/OSDI/SOSP/SIGMOD: Slide-2 Executive Summary, Progressive Spotlight Builds, Toy-Input Walkthroughs, and Callout-Anchored Plots)
> - **Engineering BLUF (Bottom-Line Up Front) Weekly Sync Framework** (Action Titles, Status Scorecards, Troubleshooting Matrices, and Decision Tables)
> - **Prof. Bingsheng He's Presentation & Defense Canon** (`1 slide ≈ 1 min`, `<50 words / 3–4 lines max`, Museum Panorama Map Slide for multi-paper talks, and the 4-Move Q&A Framework with Backup Parking-Lot Slides)

---

## Part 1. The 5 Design Principles (Slides 设计的五大精髓)

### 1. Assertion-Evidence Architecture (断言-证据结构：干掉废话标题与文字列表)
- **The Headline is an Assertion (`<= 14 words`, max 2 lines):** Every slide title MUST be a complete declarative sentence stating the **conclusion or takeaway** of that slide, never a generic topic noun.
  - ❌ **Topic Title:** `"Experimental Results: Graph Random Walk"` or `"Motivation"`
  - ✅ **Assertion Title:** `"[System] achieves up to 71× speedup over GPU baselines by eliminating HBM random-access stalls"`
  - ✅ **Assertion Title:** `"Existing GPU implementations utilize < 0.9% of peak memory bandwidth once graphs exceed L2 cache"`
- **The Body is Visual Evidence (Not Bullet Lists):** 75%–85% of the slide area below the headline must be a diagram, annotated chart, structured comparison table, or step-by-step visual walkthrough. Text on the slide is capped at **3–4 lines (~40–50 words total)**.

### 2. The "Slide-2 Executive Summary" Rule (第 2 页一页纸总览法则)
In any conference talk, seminar, or defense, audience attention peaks in the first 90 seconds and some attendees leave early or zone out midway. Immediately after the Title Slide (or after a 1-slide hook), place a **1-Slide Executive Summary** with 4 compact horizontal strips:
1. **`Problem:`** 1-line statement of the bottleneck.
2. **`Key Observation / Insight:`** 1-line root cause or mathematical/hardware property discovered.
3. **`Key Mechanism:`** 1-line summary of your architecture/algorithm.
4. **`Headline Results:`** 2–3 bold numbers (`"71× faster"`, `"1.9% area overhead"`).

### 3. Progressive Spotlight Dimming (复杂架构图的“渐进聚光灯”拆解法)
Never project a dense 15-block system diagram and talk over it for 5 minutes:
- **Build 0 (Full Map):** Show the high-level pipeline (3–5 macro stages) so the audience sees the mental map.
- **Build 1 (Spotlight Stage A):** Dim Stages B & C to **25% opacity (`#CBD5E1` light slate)** and highlight Stage A in full saturation (`100% opacity`) with a zoom-in callout box on the right.
- **Build 2 (Spotlight Stage B):** Dim Stage A to 25% opacity and spotlight Stage B.

### 4. One Concrete Toy Walkthrough Over Equations/Code (用 1 个玩具输入走完全流程)
Never paste raw C++/Verilog code or multi-line equations on a presentation slide. Instead:
- Pick **one concrete micro-input** (e.g., a 4-element `3-bit` vector `[5, 2, 7, 1]`, a 5-vertex graph, or a 2-query batch).
- Animate how that exact input fails/stalls on the **Baseline (Top/Left, in Muted Red)** vs. how it flows smoothly through **Your Mechanism (Bottom/Right, in Hero Blue/Teal)** cycle by cycle.

### 5. Callout-Welded Result Charts (把结论焊死在实验图上)
Audience members in row 15 cannot read a 6-item legend and mentally divide bar heights in 30 seconds:
- Place a **direct annotation banner + arrow** pointing to your bar/curve: **`"71.0× faster (reaches 78% peak HBM BW)"`**.
- Always state the **metric polarity** prominently under or next to the axis title: **`↑ Higher is better`** or **`↓ Lower is better`**.
- Put the hardware/dataset setup in a compact pill badge in the corner (`Platform: AMD Alveo U250 | 6 Real Graphs`).

---

## Part 2. Hard Visual, Typography, Color & Layout Specifications (硬性排版规范)

### 2.1 Canvas & Spatial Grid (`16:9` Widescreen Standard)
- **Aspect Ratio:** `16:9` (`1920 × 1080 px` or `13.333 × 7.5 inches` in PowerPoint/Keynote/Beamer/Typst).
- **Safe Margins:** `0.5 in` (`60 px`) left/right, `0.4 in` (`45 px`) top/bottom.
- **3-Zone Vertical Allocation:**
  1. **Top Header Zone (Top `15%` of height):** Left-aligned **Assertion Headline** (1–2 lines) + Top-Right **Section Breadcrumb Bar** (`Problem | Bottleneck | Design | Eval | Conclusion`).
  2. **Center Evidence Canvas (Middle `77%` of height):** Single visual, split `50/50` comparison, or `65% Visual + 35% Takeaway Callout Card`.
  3. **Bottom Footer Bar (Bottom `8%` of height):** Bottom-Left **Source/Venue Citation** (`[Author et al., ISCA 2026]`) + Bottom-Right **Slide Number (`k / N`)**.

### 2.2 Strict 3-Tier Slide Typography (字号三级铁律：严禁小于 14pt)
| Tier | Element | Recommended Size (`16:9` Deck) | Weight & Style |
| :--- | :--- | :--- | :--- |
| **Tier 1 (`FS_HEADLINE`)** | Slide Assertion Headline & Hero Numbers (`71×`) | **`24 pt – 28 pt`** *(max 2 lines)* | **Bold**, Sans-serif (`Helvetica Neue` / `Arial` / `Inter` / `Calibri`) |
| **Tier 2 (`FS_BODY`)** | Callout Box Headers, Axis Titles, Key Takeaways | **`18 pt – 22 pt`** | **Semi-Bold / Regular**, high contrast |
| **Tier 3 (`FS_LABEL`)** | Diagram Internal Labels, Tick Labels, Footer Citations, Page `k/N` | **`14 pt – 16 pt`** *(Hard floor: **never `< 14 pt`**)* | Regular (`#475569` for footers, `#0F172A` for diagram labels) |

### 2.3 Semantic Color Palette (高对比语义配色)
- **Background:** Pure White (`#FFFFFF`) or Ultra-Light Warm Grey (`#FAFAFA`). Avoid dark backgrounds for technical diagrams unless every figure is custom-drawn for dark mode.
- **Primary Text & Borders:** Deep Slate (`#0F172A` / `#1E293B`).
- **Hero Accent (`Ours` / Active Mechanism):** Deep Navy/Cobalt (`#1D4ED8`) or Teal (`#0F766E`), with soft fill (`#DBEAFE` / `#CCFBF1`).
- **Bottleneck / Baseline Flaw / Stall Alert:** Crimson Red (`#DC2626`) or Amber (`#D97706`), with soft fill (`#FEE2E2` / `#FEF3C7`).
- **Baselines / Inactive Dimmed Context:** Muted Slate (`#64748B` stroke, `#E2E8F0` or `#F1F5F9` fill at `25%–40%` opacity).

---

## Part 3. The 6 Slide Categories & Complete Slide-by-Slide Master Outlines

### Category 1: Weekly R&D Sync / 1-on-1 Advisor Meeting (`weekly` — 5–10 min, 5–8 slides)
- **Core Rule:** **Zero background introduction.** Your advisor already knows the project motivation. Start immediately with **BLUF (Bottom-Line Up Front)**, hard data, root-cause diagnostics of roadblocks, and concrete options requiring a decision.
- **Slide-by-Slide Master Outline:**
  - **Slide 1 — Executive Summary & Action-Item Scorecard (`BLUF`)**: Left column = 2-sentence bottom line of the week; Right column = Table of last week's promised tasks with status badges (`🟢 Done` / `🟡 In Progress` / `🔴 Blocked`) + today's 1–2 decision questions.
  - **Slide 2–3 — New Experimental Evidence & Diagnostic Breakdown**: Left `65%` = primary performance plot + companion diagnostic plot (e.g., latency breakdown, bandwidth utilization, or stall cycles); Right `35%` = 3 concise observations explaining *why* the curve moved.
  - **Slide 4 — Roadblock & Root-Cause Troubleshooting Matrix *(Essential when results are negative)***: Never just say "it didn't work." Show a structured table: `Hypothesis 1..3 | Diagnostic Test Run | Measured Outcome | Root Cause Verdict (Ruled Out vs. Confirmed)`.
  - **Slide 5 — Architecture/Algorithm Decision Matrix (For Advisor Sign-Off)**: Compare `Option A (Recommended)` vs. `Option B` across `Implementation Cost`, `Expected Gain`, and `Risk`, and state your recommendation explicitly.
  - **Slide 6 — Next Week's Concrete Deliverables & Paper/Milestone Tracker**: 3 falsifiable tasks with target completion dates + current status of paper sections/figures.

---

### Category 2: Idea Pitch / New Project Proposal (`pitch` — 15–20 min, 10–12 slides)
- **Core Rule:** Prove **Novelty (Exact Delta vs. Nearest SOTA)** and **Feasibility (2-Day Motivational Profiling Hook + Cheap Pilot Test)**.
- **Slide-by-Slide Master Outline:**
  - **Slide 1 — The 1-Slide Idea Card**: Project working title + 1-sentence ABT (`[Trend] and [Need], BUT [Exact SOTA Bottleneck], THEREFORE we propose [Core Mechanism] to achieve [Target Claim]`).
  - **Slide 2 — Why Now? (Workload or Hardware Shift)**: Concrete shift in model scale, memory hierarchy (e.g., HBM/CXL/HBF), or deployment cost that creates the problem.
  - **Slide 3 — Nearest Prior Work & The Exact Delta (`✓/✗` Matrix)**: Compare the 3 closest top-venue papers across 4 dimensions; pinpoint the exact regime where all 3 fail.
  - **Slide 4–5 — Motivational Quantitative Hook (Your 2-Day Pilot Profiling)**: Real profiling numbers measured on existing code/hardware proving the bottleneck is severe (e.g., `"62% of execution time is spent in auxiliary bit-unpacking"`).
  - **Slide 6 — Key Insight ("The Aha! Moment")**: What structural/mathematical/hardware property makes this solvable without incurring the traditional trade-off?
  - **Slide 7–8 — Proposed Mechanism via Toy Walkthrough**: Side-by-side comparison of Baseline vs. Proposed Idea on a 4-item toy example.
  - **Slide 9 — Evaluation Plan & Target Baselines/Venues**: Which venue (`ISCA`/`OSDI`/`SIGMOD`), which baselines, and what headline figure will win the paper.
  - **Slide 10 — Top 2 Risks & 2-Week "Cheapest Kill Test" Plan**: What could kill this idea, and what 2-week prototype will validate it before investing 3 months.

---

### Category 3: Conference Paper Presentation (`talk` — 15–20 min, 18–20 slides; plus 3-min Lightning Teaser)
- **Core Rule:** `1 slide ≈ 1 minute`. Every slide title is an **Assertion Sentence**. Never try to cover the whole paper; sell the **1 core insight + 2 main mechanisms** so people read the paper.
- **Slide-by-Slide Master Outline (20-Minute Slot = 16–18 min talk + 3–4 min Q&A):**
  - **Slide 1 — Title, Authors, Venue, and a 12-Word Tagline**.
  - **Slide 2 — Executive Summary (The 4-Strip Summary: `Problem → Observation → Key Mechanism → Headline Results`)**.
  - **Slide 3–4 — Context & Problem Definition**: Why this workload/hardware matters now, illustrated visually.
  - **Slide 5–6 — Prior Art Taxonomy & Quantitative Bottleneck**: Classify existing solutions into 2 categories (e.g., *Approach A: Bit-Space Inefficiency* vs. *Approach B: Data-Type Incompatibility*) + show the motivating profiling chart.
  - **Slide 7 — Key Insight & System Overview Map**: State the core insight in bold + show the top-level architecture diagram (`Build 0: Full Map`).
  - **Slide 8–10 — Deep Dive 1: Core Mechanism A (Spotlight + Toy Walkthrough)**: Dim the rest of the architecture to 25%, zoom into Module A, and step through a concrete toy input in 3 builds.
  - **Slide 11–12 — Deep Dive 2: Core Mechanism B / Co-Design Optimization**: Spotlight Module B + show how it resolves the secondary challenge (e.g., skew, timing closure, or dynamic scheduling).
  - **Slide 13 — Experimental Methodology**: Compact visual dashboard of Hardware Platform, Workloads/Datasets, and Optimized SOTA Baselines.
  - **Slide 14–15 — Headline End-to-End Results**: Assertion title stating the exact speedup (`"X achieves up to 71× speedup over SOTA"`) + annotated bar/line chart + 2-bullet root-cause attribution (`Why we win on large graphs` + `Why we still win on small cached graphs`).
  - **Slide 16 — Ablation Study / Breakdown / Bottleneck Shift**: Prove each mechanism contributes (`Baseline → +M1 → +M2 (Full)`) and show hardware resource/area overhead (`1.92% area`).
  - **Slide 17 — Sensitivity / Trade-off / Honest Scope Boundary**: Show where the sweet spot lies or the break-even point.
  - **Slide 18 — Conclusion (Strictly 3 Bullets) + Open-Source QR Code**: ① Why the problem matters; ② What our approach is; ③ Headline achievement.
  - **Slides B1–B5 — Backup Parking-Lot Slides**: Extra datasets, formal theorem statements, hardware synthesis tables, and anticipated reviewer questions.

---

### Category 4: Milestone Exam — Qualifying Exam (`QE`) & Thesis Proposal (`TP`) (`milestone` — 25–35 min, 25–30 slides)
- **Core Rule:** Balance **Completed Depth** (proving you can publish top-tier work) with **Coherent Roadmap & Feasibility** (proving your remaining chapters are de-risked and connected).
- **Slide-by-Slide Master Outline:**
  - **Slide 1 — Title, Committee Members, and Thesis Tagline**.
  - **Slide 2–4 — Unified Problem Domain & Literature Taxonomy**: Survey-grade map of the field (~150 papers read, 50 deeply studied), highlighting the 3 structural gaps your thesis targets.
  - **Slide 5 — The Thesis Panorama Map (`Museum Blueprint`)**: One master architecture/taxonomy diagram showing how **Chapter 3 (Done)**, **Chapter 4 (Done / Under Review)**, and **Chapter 5 (Proposed)** interlock around one central theme.
  - **Slide 6–14 — Completed Contribution 1 (Chapter 3 Deep Dive, ~9 slides)**: Mini-arc (`Problem → Insight → Mechanism Walkthrough → Key Results → Limitations that motivate Chapter 4`).
  - **Slide 15 — Return to Panorama Map**: Mark Chapter 3 `✔ Completed`, highlight the remaining bottleneck, and spotlight **Chapter 4**.
  - **Slide 16–22 — Completed/In-Progress Contribution 2 (Chapter 4, ~7 slides)**: Mini-arc (`Problem → Mechanism → Results`).
  - **Slide 23 — Return to Panorama Map**: Spotlight **Chapter 5 (Proposed Future Work)**.
  - **Slide 24–27 — Proposed Contribution 3 (Chapter 5 Plan + Preliminary Evidence, ~4 slides)**: Concrete problem formulation, proposed architecture, **initial feasibility pilot numbers**, and risk mitigation.
  - **Slide 28 — Concrete Timeline & Publication Plan**: Quarter-by-quarter milestone table leading to thesis submission (`D1`) and defense (`D2`) + list of published/submitted papers.

---

### Category 5: PhD Thesis Defense (`defense` — 40–45 min, ~40 slides + 10–15 Backup Slides)
- **Core Rule:** *"A thesis is not a storage room for all your work, but a museum exhibit curated around a central theme."* Select **2 main papers for deep discussion (~10–12 slides each)**; additional papers get **1–2 summary slides each** so you never rush or run over time.
- **Slide-by-Slide Master Outline:**
  - **Slide 1 — Thesis Title, Candidate, Advisor, Examiners, and 15-Word Thesis Statement**.
  - **Slide 2 — Executive Summary of the Dissertation**: The overarching thesis claim, the 3–4 chapters, and headline impacts (publications, open-source adoption, speedups).
  - **Slide 3–5 — Unified Motivation & Fundamental Tension**: The macro-trend and why prior point solutions fail to resolve the end-to-end system/theoretical tension.
  - **Slide 6 — The Museum Panorama Slide (`Master Architecture / Dimension Map`)**: Visual map positioning all thesis chapters (`Ch. 3`, `Ch. 4`, `Ch. 5`, plus optional extra works) along orthogonal axes (e.g., *Compute vs. Memory*, *Single-Node Microarchitecture vs. Distributed Runtime*, *Exact vs. Approximate*).
  - **Slide 7–17 — Deep Dive I: Chapter 3 (Foundational Work, ~11 slides)**: Full narrative with toy walkthrough and evaluation.
  - **Slide 18 — Panorama Transition Slide**: Show how Chapter 3's solution shifts the system bottleneck to the next layer, motivating Chapter 4.
  - **Slide 19–29 — Deep Dive II: Chapter 4 (Second Flagship Work, ~11 slides)**: Full narrative with toy walkthrough and evaluation.
  - **Slide 30 — Panorama Transition Slide**: Spotlight Chapter 5 (and any additional papers).
  - **Slide 31–34 — Synthesis of Chapter 5 (& Additional Works, 1–3 slides each)**: High-level problem, core trick, and 1 headline chart showing how it completes the thesis arc.
  - **Slide 35 — Point-by-Point Response to Examiner / Proposal Feedback**: Dedicated slide showing how committee comments were addressed in the final dissertation.
  - **Slide 36–37 — Broader Lessons Learned & Future Research Horizon**: What 3–5 principles outlive the specific hardware/models tested?
  - **Slide 38 — Complete List of PhD Publications & Artifacts**.
  - **Slide 39 — Conclusion (3 Crisp Takeaways) & Acknowledgements**.
  - **Slides B1–B12 — Backup "Parking Lot" Slides**: Indexed by anticipated question (`Scalability ceiling`, `Sensitivity to skew`, `Hardware synthesis breakdown`, `Formal proofs`), ready for the **4-Move Q&A Framework (`Acknowledge → Anchor Evidence → Bound Claim → Next Step`)**.

---

### Category 6: Invited Seminar / Academic Faculty Job Talk (`seminar` / `jobtalk` — 45–50 min, 40–45 slides)
- **Core Rule:** Follow the **Hourglass Structure (沙漏结构)**:
  - **Top Bulb (`First 10 mins / Slides 1–8`):** Broad enough that **every CS faculty member** (theory, PL, security, AI, systems) understands why your problem is urgent and why your angle is fresh.
  - **Narrow Neck (`Middle 25 mins / Slides 9–33`):** Deep technical rigor on **2 flagship works** (proving you build real systems / prove real theorems), framed inside your **Research Panorama**.
  - **Bottom Bulb (`Final 10 mins / Slides 34–42`):** Expand outward to your **5-Year Research Agenda**, funding targets, cross-disciplinary collaboration hooks in the host department, and teaching portfolio.

---

## Part 4. 12 Copy-Pasteable Single-Slide Wireframe Blueprints (12 种经典单页版式模版)

Use these 12 ASCII layout blueprints when drafting slides or generating slide decks via Markdown/Slidev/Marp/Beamer/PPTX:

### Blueprint 1: `[Weekly]` BLUF Executive Summary & Scorecard Slide
```text
+----------------------------------------------------------------------------------+
| BLUF: [1-sentence main outcome of the week + 1 key blocker needing decision]     |
+---------------------------------------+------------------------------------------+
| KEY TAKEAWAYS THIS WEEK (Left 45%)    | ACTION ITEM SCORECARD (Right 55%)        |
|                                       | +--------------------+--------+--------+ |
| 1. [Result 1]: Achieved [X×] speedup  | | Promised Task      | Status | Note   | |
|    on [Dataset] after fixing [Module].| +--------------------+--------+--------+ |
|                                       | | 1. [Task A]        | 🟢 Done| Slide 2| |
| 2. [Blocker]: [Metric] degrades at    | | 2. [Task B]        | 🟡 70% | Slide 3| |
|    [Scale > N] due to [Root Cause].   | | 3. [Task C]        | 🔴 Blk | Slide 4| |
|                                       | +--------------------+--------+--------+ |
| TODAY'S DECISIONS NEEDED:             | MILESTONE TRACKER:                       |
| • Choose between [Option A] vs [B]    | • Target Venue: [ISCA'27] (Due: [Date])  |
|   for handling [Blocker] (Slide 5).   | • Draft Progress: §1-§3 Done, §4 60%     |
+---------------------------------------+------------------------------------------+
| Project: [Name] | Weekly Sync [YYYY-MM-DD]                                 1 / 6 |
+----------------------------------------------------------------------------------+
```

### Blueprint 2: `[Weekly]` Negative-Result & Root-Cause Troubleshooting Slide
```text
+----------------------------------------------------------------------------------+
| [Anomaly] occurs when [Condition]; root cause traced to [Exact Bottleneck]       |
+----------------------------------------------------------------------------------+
| OBSERVED SYMPTOM: [1-line description + mini-plot/numbers showing the drop]      |
+------------------+------------------------+-------------------+------------------+
| Hypothesis       | Diagnostic Test Run    | Measured Evidence | Verdict          |
+------------------+------------------------+-------------------+------------------+
| H1: [Cache miss  | Profiled L2 hit rate   | Hit rate stays    | ❌ Ruled Out     |
|     explosion]   | via hardware counters  | > 91% across runs |                  |
| H2: [Lock/atomic | Replaced atomic add    | Latency unchanged | ❌ Ruled Out     |
|     contention]  | with thread-local buf  | (still 14.2 ms)   |                  |
| H3: [HBM bank    | Remapped address hash  | Bank stall cycles | ✅ CONFIRMED     |
|     conflict]    | with XOR permutation   | dropped 78%→11%   | (Root Cause!)    |
+------------------+------------------------+-------------------+------------------+
| NEXT ACTION: Integrate [XOR Bank Swizzling] into main pipeline (ETA: [3 days]).  |
+----------------------------------------------------------------------------------+
```

### Blueprint 3: `[Weekly / Pitch]` Advisor Decision Matrix Slide
```text
+----------------------------------------------------------------------------------+
| Decision Needed: Adopt [Option A] for [Module] to meet [Target Deadline/Metric]  |
+----------------------+-----------------------------+-----------------------------+
| Criterion            | Option A: [Name] (★ REC.)   | Option B: [Name]            |
+----------------------+-----------------------------+-----------------------------+
| Core Mechanism       | [1-line mechanism summary]  | [1-line mechanism summary]  |
| Expected Speedup     | [3.2× – 4.0×] (bounded)     | [Up to 5.5×] (workload-dep) |
| Hardware / Mem Cost  | Low ([+1.8% LUTs / 4 MB])   | High ([+14% LUTs / 64 MB])  |
| Engineering Effort   | [4 days] (reuses [Module])  | [3 weeks] (new compiler IR) |
| Main Risk            | [Minor accuracy drop <0.2%] | [May miss submission date]  |
+----------------------+-----------------------------+-----------------------------+
| RECOMMENDATION: Proceed with [Option A] now; keep [Option B] for journal ext.    |
+----------------------------------------------------------------------------------+
```

### Blueprint 4: `[Talk / Defense]` Slide-2 Executive Summary (4-Strip Architecture)
```text
+----------------------------------------------------------------------------------+
| Executive Summary: [System Name] — [10-Word Tagline]                             |
+----------------------------------------------------------------------------------+
| 1. PROBLEM        | [Workload] is bottlenecked by [Bottleneck], leaving [99%] of |
|                   | [GPU/HBM bandwidth] idle on real-world [graphs/models].      |
+-------------------+--------------------------------------------------------------+
| 2. KEY INSIGHT    | [Structural/Mathematical Property] confines [state/overhead] |
|                   | to [local scope], enabling [stateless/unified execution].    |
+-------------------+--------------------------------------------------------------+
| 3. KEY MECHANISM  | [System] co-designs (a) [Hardware/System Unit 1] and         |
|                   | (b) [Scheduling/Packing Unit 2] to eliminate [stalls].       |
+-------------------+--------------------------------------------------------------+
| 4. KEY RESULTS    | • [71.0×] faster than [SOTA GPU]  • [3.4×] higher energy eff |
|                   | • Only [1.92%] area overhead      • Open-sourced at [URL]    |
+-------------------+--------------------------------------------------------------+
| [Venue '26] | Problem | Bottleneck | Design | Evaluation | Conclusion      2 / 18|
+----------------------------------------------------------------------------------+
```

### Blueprint 5: `[Talk / Pitch]` Prior-Art Taxonomy + `✓/✗` Comparison Slide
```text
+----------------------------------------------------------------------------------+
| Existing designs face a rigid trade-off between [Efficiency] and [Flexibility]   |
+-----------------------------------------+----------------------------------------+
| CATEGORY 1: [Name, e.g., Upcasting]     | CATEGORY 2: [Name, e.g., Packing]      |
|  [Mini Schematic of Category 1]         |  [Mini Schematic of Category 2]        |
| • Pros: Simple alignment                | • Pros: High register density          |
| • Flaw: "Bit-Space Inefficiency" (32%)  | • Flaw: "Data-Type Incompatibility"    |
+-----------------------------------------+----------------------------------------+
| SURVEY OF STATE-OF-THE-ART DESIGNS:                                              |
| +----------------+---------------+---------------+---------------+-------------+ |
| | Design         | [Dim 1: MP]   | [Dim 2: Util] | [Dim 3: Freq] | [Dim 4: Ovh]| |
| +----------------+---------------+---------------+---------------+-------------+ |
| | [Baseline A]   |       ✓       |   ✗ (32.4%)   |       ✓       |     Low     | |
| | [Baseline B]   |       ✗       |       ✓       |   ✗ (<200MHz) |     High    | |
| | [Ours] (★)     |       ✓       |   ✓ (94.1%)   |   ✓ (450MHz)  |   Minimal   | |
| +----------------+---------------+---------------+---------------+-------------+ |
+----------------------------------------------------------------------------------+
```

### Blueprint 6: `[Talk / Pitch]` Motivational Profiling Hook Slide
```text
+----------------------------------------------------------------------------------+
| Profiling reveals [68%] of runtime is wasted on [Auxiliary Unpacking / Stalls]   |
+---------------------------------------------------+------------------------------+
|                                                   | KEY OBSERVATIONS (Right 35%) |
|   [Annotated Stacked Bar / Breakdown Chart]       |                              |
|                                                   | • Observation 1 (O1):        |
|   100% |  [Crimson: 68% Unpacking / Stalls]       |   Once [working set > L2],   |
|        |  <-- Callout Arrow: "Main Bottleneck!"   |   bandwidth drops by [42%].  |
|    32% |  [Slate: 32% Actual Useful Compute]      |                              |
|        +-----------------------------------       | • Observation 2 (O2):        |
|             [Baseline A]      [Baseline B]        |   [Workload imbalance] leaves|
|                                                   |   [75%] of lanes idle.       |
|   [Setup Pill: Tested on A100 GPU, 6 Workloads]   |                              |
+---------------------------------------------------+------------------------------+
| [Author et al., Venue '26]                                                 5 / 18|
+----------------------------------------------------------------------------------+
```

### Blueprint 7: `[Talk / Defense]` Progressive Spotlight Architecture Slide
```text
+----------------------------------------------------------------------------------+
| [Module 1: Out-of-Order Sampler] eliminates [HBM stalls] via [Stateless Split]   |
+---------------------------------------------------+------------------------------+
| TOP-LEVEL ARCHITECTURE (Left 62%)                 | ZOOM-IN DETAIL (Right 38%)   |
|                                                   |                              |
|  +-----------+   +====================+   +-----+ |  [Detailed Schematic of      |
|  | Stage 0   |-->‖ ★ MODULE 1 (100%)  ‖-->|Stg 2| |   Module 1: MUX, V-ALU,      |
|  | (Dim 25%) |   ‖ [Highlighted Blue] ‖   |(25%)| |   Shift-Reg, Bit-Widths]     |
|  +-----------+   +====================+   +-----+ |                              |
|                                                   |  • Key Property: II = 1      |
|  *Inactive blocks dimmed to 25% slate opacity*    |  • Zero on-chip state lock   |
+---------------------------------------------------+------------------------------+
| [Venue '26] | Problem | Bottleneck | ★ DESIGN | Evaluation | Conclusion    8 / 18|
+----------------------------------------------------------------------------------+
```

### Blueprint 8: `[Talk / Pitch]` Concrete Toy-Example Walkthrough Slide
```text
+----------------------------------------------------------------------------------+
| Walkthrough: How [Ours] processes a [4-Element 3-Bit Vector] in [1 Cycle]        |
+----------------------------------------------------------------------------------+
| TOY INPUT:  X = [ 5 (101b),  2 (010b),  7 (111b),  1 (001b) ]                    |
+-----------------------------------------+----------------------------------------+
| ❌ BASELINE EXECUTION (4 Cycles, 6 Ops) | ✅ OUR EXECUTION (1 Cycle, Zero Shift) |
|                                         |                                        |
| Cycle 1: Shift & Mask Elem 0 -> [ Stall]| Cycle 1:                               |
| Cycle 2: Sign-Extend Elem 1  -> [ Stall]|   [Shared Bit-Group Crossbar] routes   |
| Cycle 3: Shift & Mask Elem 2 -> [ Stall]|   all 4 operands in parallel ->        |
| Cycle 4: Accumulate          -> [ Done ]|   [Unified Adder Tree] -> [ Done! ]    |
|                                         |                                        |
| Result: 62% cycles wasted on bit-shifts | Result: 4.0× throughput, 0 extra instr |
+-----------------------------------------+----------------------------------------+
```

### Blueprint 9: `[Talk / Defense]` Headline Assertion + Callout-Welded Result Slide
```text
+----------------------------------------------------------------------------------+
| [Ours] achieves up to [71.0×] speedup (geomean [18.4×]) over [SOTA Baselines]    |
+---------------------------------------------------+------------------------------+
|  Throughput (GQPS) ↑ Higher is better             | WHY WE WIN (2-Regime Proof): |
|    |                                     ★ 71.0×  |                              |
| 80 |                                     +-----+  | 1. Large Out-of-Cache Graphs:|
|    |                            ★ 24.5×  |Ours |  |    [Ours] sustains [78%] HBM |
| 40 |                   ★ 2.24×  +-----+  |     |  |    bandwidth via [Mechanism].|
|    |          +-----+  |Ours |  |     |  |     |  |                              |
|  0 +----------+-----+--+-----+--+-----+--+-----+  | 2. Small Cache-Resident (WG):|
|      Base     WG (Sm)   Pokec     LJ (Large)       |    Still [2.24×] faster due  |
|                                                   |    to [zero pipeline stalls].|
| [Platform: Alveo U250 vs. A100 GPU | 6 Datasets]  |                              |
+---------------------------------------------------+------------------------------+
| ★ Takeaway: Outperforms GPU & FPGA SOTA across both cache-fit and HBM regimes.   |
+----------------------------------------------------------------------------------+
```

### Blueprint 10: `[QE / TP / Defense]` The Museum Panorama Map Slide
```text
+----------------------------------------------------------------------------------+
| Thesis Panorama: Co-Designing [Theme] Across [Algorithm, Runtime, and Hardware]  |
+----------------------------------------------------------------------------------+
|                     OVERARCHING GOAL: [1-Line Thesis Mission]                    |
|                                                                                  |
|   +--------------------------------------------------------------------------+   |
|   | Application / Algorithm Layer                                            |   |
|   |  --> [Chapter 3: Name (SIGMOD'25 ✔)] — Solves [Algorithmic Skew]        |   |
|   +------------------------------------+-------------------------------------+   |
|                                        | Shifts bottleneck to Runtime            |
|                                        v                                         |
|   +--------------------------------------------------------------------------+   |
|   | Runtime & Scheduling Layer                                               |   |
|   |  --> [Chapter 4: Name (ISCA'26 ✔)]   — Solves [Dynamic Stage Imbalance]  |   |
|   +------------------------------------+-------------------------------------+   |
|                                        | Shifts bottleneck to Memory/Silicon     |
|                                        v                                         |
|   +--------------------------------------------------------------------------+   |
|   | Microarchitecture / Silicon Layer                                        |   |
|   |  --> [Chapter 5: Name (Ongoing 🎯)]  — Solves [Sub-Byte Datapath Waste]  |   |
|   +--------------------------------------------------------------------------+   |
+----------------------------------------------------------------------------------+
| *We return to this map after each chapter to show how the pieces interlock.*     |
+----------------------------------------------------------------------------------+
```

### Blueprint 11: `[Job Talk / Seminar]` 5-Year Research Vision & Agenda Slide
```text
+----------------------------------------------------------------------------------+
| Future Research Agenda: Building the Next Generation of [Research Vision]        |
+-------------------------+-------------------------+------------------------------+
| NEAR-TERM (Years 1–2)   | MEDIUM-TERM (Years 2–4) | LONG-TERM VISION (Years 4–5+)|
| [Extend PhD Core]       | [Cross-Layer Expansion] | [Moonshot / New Paradigm]    |
|                         |                         |                              |
| • Project 1A: [Topic]   | • Project 2A: [Topic]   | • [Big Paradigm Shift, e.g., |
| • Project 1B: [Topic]   | • Project 2B: [Topic]   |   Self-Evolving Hardware-    |
|                         |                         |   Software Stack for AGI]    |
| 🎯 Funding Targets:     | 🎯 Dept Collaborations: | 🎯 Broader Impact & Courses: |
| • [NSF CAREER / MOE T1] | • Systems + PL + Theory | • New Grad Course: [Title]   |
| • Industry: [Partners]  | • AI + Security         | • Open-Source Ecosystem      |
+-------------------------+-------------------------+------------------------------+
```

### Blueprint 12: `[All Talks]` Backup Q&A "Parking-Lot" Slide (4-Move Framework)
```text
+----------------------------------------------------------------------------------+
| Backup B1: Scalability Beyond [64 Nodes] & Sensitivity to [Extreme Skew]         |
+---------------------------------------------------+------------------------------+
|                                                   | 4-MOVE Q&A RESPONSE GUIDE:   |
|   [Diagnostic Plot: Scaling up to 128 Nodes       |                              |
|    showing Break-Even / Saturation Point at 64]   | 1. Acknowledge: "Fair point  |
|                                                   |    on interconnect scaling." |
|   • 1–64 Nodes: Linear scaling (82% efficiency)   | 2. Anchor: "Fig. B1 shows    |
|   • >64 Nodes: PCIe/Network all-to-all saturates  |    82% efficiency at 64 GPUs"|
|                                                   | 3. Bound: "Beyond 64, PCIe   |
|   [Table of Exact Synthesis / Overhead Numbers]   |    saturates at 28 GB/s."    |
|                                                   | 4. Next Step: "Hierarchical  |
|                                                   |    ring-reduce cuts this 3×."|
+---------------------------------------------------+------------------------------+
| Backup Slide | Trigger Question: "What happens when network bandwidth saturates?"|
+----------------------------------------------------------------------------------+
```
