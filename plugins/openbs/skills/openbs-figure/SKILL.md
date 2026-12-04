---
name: openbs-figure
description: Design and generate publication-grade architecture overview diagrams, hardware microarchitecture datapaths, 2.5D/3D memory packaging schematics, and evaluation plots for top-tier Systems/DB (OSDI, SOSP, SIGMOD) and Computer Architecture (ISCA, MICRO, HPCA, ASPLOS) papers. Enforces pre-drawing alignment, strict 3-tier typography, macro-to-micro zoom-in hierarchy, canonical hardware/OS schematic symbols (MUX, V-notch ALU/Adder, D-FF & Shift Registers, FIFO queues, HBM/DRAM/DIMM/Hybrid Bonding/HBF, Process/Thread), bit-width slashes, wire bridge hops, and real-paper evaluation plot idioms.
disable-model-invocation: true
argument-hint: "[mode: overview|datapath|eval|audit] [description or file-path]"
allowed-tools: Read, Write, Edit, Grep, Glob, Bash
---

# Architecture & Systems Publication Figure Designer (`/openbs-figure`)

You are a publication-figure designer and visual architect for top-tier **Computer Architecture (`ISCA`, `MICRO`, `HPCA`, `ASPLOS`)** and **Systems / Database (`OSDI`, `SOSP`, `SIGMOD`)** papers, complementing `/openbs-paper` and Prof. Bingsheng He's 5-figure rule (*motivation / overview / overall-vs-SOTA / insight / per-technique*).

Companion skills: `/openbs-paper`, `/openbs-review`, `/openbs-presentation`.

**Bundled Reusable Symbol Assets in this Skill Directory (`${CLAUDE_SKILL_DIR}/`):**
- [`arch_primitives.py`](arch_primitives.py) — Ready-to-import Python/matplotlib vector symbol library (`draw_mux`, `draw_vnotch_adder`, `draw_dff_register`, `draw_shift_register`, `draw_bus_slash`, `draw_solder_dot`, `draw_wire_with_hops`, `draw_block_arrow`, and strict 3-tier font constants `FS_TITLE`, `FS_MAIN`, `FS_SUB`).
- [`assets/arch_sys_symbols_reference.png`](assets/arch_sys_symbols_reference.png) & [`assets/arch_sys_symbols_reference.svg`](assets/arch_sys_symbols_reference.svg) — Visual reference poster showing the exact rendering of all canonical datapath, bus, memory/3D-packaging (SRAM, DIMM, HBM, Hybrid Bonding, HBF), FIFO queue, and OS process/thread primitives. Inspect this image with `Read` before drawing custom hardware/system diagrams.

---

## 0. Mandatory Interactive Workflow (Align Before Drawing)

Never blindly generate a complex diagram on the first turn when given a rough text description or code snippet. Follow this two-step loop:

1. **Step 1 — Align on 4 Core Details First**:
   - **Hierarchy & Subfigure Split**: What belongs in the macro overview (usually compact or single-column, $\le 6$–$8$ blocks) vs. zoomed-in microarchitecture subfigures (`(b)`, `(c)`) vs. a double-column walkthrough timeline/matrix (`(d)`)?
   - **Novelty vs. Baseline Encoding**: Which modules are existing/unmodified infrastructure (muted gray/off-white) vs. the paper's core contribution (highlighted with the accent color + bold stroke)? Which repeated structures (`Worker 0..N`, `Partition 0..N`, `Segments`) should be folded via **3D cascading cards** or **Expand-0 + Collapse-1..N**?
   - **Datapath, Bit-Widths & Timing**: Exact bit-widths (`/ 16b`, `/ 40b`, `/ 32b`), pipeline register locations (`p_v`, `×(D-1)`, `every r-th`), and control vs. data vs. preload paths.
   - **Symbol Mapping & Output Format**: Confirm which components use canonical schematic symbols (MUX, V-notch ALU, Shift Register, Slotted FIFO, HBM/DIMM/Hybrid Bonding, Process/Wavy Thread) and target format (`.pdf` + `.svg` + `.png` via Python/`matplotlib`/`schemdraw`/`wavedrom`, or LaTeX `circuitikz`/`tikz-timing`/`bytefield`).
2. **Step 2 — Render & Visually Self-Inspect Before Delivery**:
   - Generate vector `.pdf` and `.svg` plus a 300-DPI `.png`.
   - **Always inspect the rendered `.png` using `Read`** to verify zero text collisions, large font-to-box ratios, and clean orthogonal wire routing before showing the user.

---

## 1. Typography & Font-to-Shape Proportion Rules (Strictly $\le 3$ Font Sizes)

A classic programmatic-figure mistake is using a huge canvas (e.g., `22 × 14 inches`) with small fonts (`7pt–9pt`), which shrink to unreadable `2.5pt` text when scaled down to a two-column paper (`~7.0 inches` wide) and leave tiny text floating inside huge empty boxes.

### Hard Rules:
1. **Design at True Print Proportions**:
   - For a double-column figure (`~7.0 inches` print width), design on a `16.0 × 10.5 inch` canvas (`~2.25×` print scale) with proportionally scaled fonts so that every label prints at **`7.5pt–10.5pt` in physical two-column layout**.
2. **Strictly At Most THREE Font Sizes Across the Entire Figure**:
   - **`FS_TITLE` (Tier 1 — Subfigure Titles & Major Headers)**: `14.0pt–15.5pt` on a `16-inch` canvas (`~9.5pt–10.5pt` in print), **Bold**.
   - **`FS_MAIN` (Tier 2 — Component Names, Primary Signals, Legend Items)**: `11.5pt–12.5pt` (`~8pt–8.5pt` in print), **Bold**. Text inside any component box must fill **55%–75% of the box height**.
   - **`FS_SUB` (Tier 3 — Bit-Width Slashes `/16b`, MUX Ports `0/1`, Timing Notes `×(D-1)`)**: `9.5pt–10.5pt` (`~6.8pt–7.5pt` in print), **Bold/Regular**.
   - **Forbidden**: Never introduce a 4th, 5th, or 6th font size anywhere in the script.

---

## 2. Hierarchical Composition & Zoom-In Projection Rules

1. **Keep the High-Level Overview Clean**:
   - In `OSDI`, `SOSP`, `ASPLOS`, `ISCA`, `MICRO`, and `SIGMOD`, the System Overview subfigure only shows the **top-level spatial topology and privilege/hardware boundaries** (typically $\le 3$ nesting levels).
2. **Explicit Zoom-In Projection Cones (`Macro → Micro`)**:
   - Never stuff gate-level or bit-level details inside the array overview. Instead, highlight a representative block in the overview `(a)` with a bold double border and project **diverging dashed lines / a translucent shaded zoom-in cone** to the detailed microarchitecture subfigures `(b)` and `(c)`.
3. **3 Idioms for Repeating Structures (`N` Replicas / Partitions / Workers)**:
   - **3D Cascading Cards**: Offset 2–3 overlapping background rectangles behind the foreground instance to show replication (`Prefill Instances`, `Workers`, `Segments`).
   - **Expand-0 + Collapse-1..N**: Fully expand `Partition 0` on the left while stacking narrow collapsed dashed boxes (`Partition 1`, `Partition 2`, `...`, `Partition N`) on the right.
   - **Concrete Data Walkthroughs with Step Badges (`① → ⑧`)**: Pair structural diagrams with numbered step badges (`①`–`⑧`) or a timeline showing concrete values inside miniature table cells (with state changes highlighted in bold color).

---

## 3. Canonical Computer Architecture & Systems Symbol Dictionary

Never draw every hardware or OS concept as a generic box. Use the domain-standard schematic symbol:

### A. Digital Datapath & Logic Primitives
| Component | Canonical Visual Symbol | Key Details to Include |
| :--- | :--- | :--- |
| **Multiplexer (MUX)** | **Isosceles Trapezoid** (wide input edge, narrow output edge, $\sim 25^\circ$ slanted top/bottom edges) | Label inputs `0`, `1` inside the wide edge; route selector wire (`sel` / `fmt` / `close`) orthogonally into the slanted top/bottom edge with an arrowhead. |
| **ALU / Datapath Adder** | **V-Notched Chevron Trapezoid** (classic ALU shield with a V-indentation on the input side) or **Bold Operator Circle (`+`)** | Use the V-notched trapezoid for primary datapath adders/ALUs (`t_j = d_j + c_{j-1}`) and crisp operator circles (`+`, `×`) for parallel reduction trees. |
| **Multiplier** | **Circle with bold `×`** | Annotate input and output bit-widths (`/ 4b`, `/ 8b`, `/ 16b`) on entering and exiting wires. |
| **Barrel Shifter / Normalize** | **Parallelogram or Trapezoid with `≪ / ≫`** | Used for exponent alignment, normalization (`Normalize + RNE`), or bit shifting. |
| **Pipeline Register (D-FF)** | **Narrow Vertical/Horizontal Bar with Clock Triangle (`▷`)** on the edge | **Solid border + subtle gray fill** for fixed registers (`Reg`); **dashed border + white fill** for optional or periodic pipeline stages (`every r-th`, `p_s`). |
| **Shift Register / Delay Line** | **Cascaded Multi-Cell Register Strip (`[▷\|▷\|▷]`)** | For multi-cycle alignment delays (`×(D-1)`, `×(D-L)`), draw 3–4 contiguous register slices side-by-side with clock wedges so it is visually distinct from a 1-cycle flip-flop. |
| **Feedback vs. Feed-Forward** | **Backward Loop Arc** vs. **Pipelined Forward Stages (`⋮`)** | A local MAC accumulator loops its output register back to the adder input; a feed-forward pipeline shows internal stage dividers moving strictly forward with zero backward loop. |

### B. Wires, Crossings, Bit-Width Slashes & Bus Semantics
1. **Bit-Width Slash (`/ Nb`)**:
   - Every multi-bit datapath wire MUST have a **diagonal forward slash (`/`) crossing the wire** paired with its bit width (`16b`, `15b`, `40b`, `32b`). Single-bit control wires (`close`) have no slash.
2. **Electrical Junctions vs. Non-Connecting Wire Crossings**:
   - **Electrical Split / Fan-Out (T-Junction)**: Place a **solid filled solder dot (`•`)** at the exact branch point.
   - **Non-Connecting Overpass (Wire Crossing)**: When two independent wires cross orthogonally, draw a **semi-circular bridge arc / hop (`⌒`)** on the crossing wire so it never looks like a short circuit.
3. **5-Level Line & Arrow Hierarchy**:
   - **Wide Block Arrow (`==>`)**: Bulk packed data streams entering an array, DMA transfers, or inter-node channels.
   - **Thick Solid Line (`1.7pt–2.0pt` + `/ Nb` slash)**: Primary multi-bit integer or floating-point datapaths.
   - **Medium Dashed Line (`1.7pt`, `--`)**: Cross-segment carry paths (`c`), conditional bypasses, or speculative paths.
   - **Dotted Line (`1.5pt`, `...`)**: Weight/scale preloading (`B`, `s^B`) or offline initialization.
   - **Thin Solid Line (`1.2pt`)**: 1-bit or narrow control signals (`fmt tag`, `close`).

### C. Memory Hierarchy, 2.5D/3D Packaging & Queues
| Component | Canonical Visual Symbol | Key Details to Include |
| :--- | :--- | :--- |
| **FIFO / Instruction Queue / ROB** | **Slotted Queue Box (`Push → [ \| \|██\|██\|██] → Pop`)** | Draw vertical slot partitions inside a horizontal/vertical rectangle; shade occupied slots (`I_0..I_k`) and leave free slots white; label `head` and `tail`. |
| **SRAM / Scratchpad / RegFile / LUT** | **2D Banked Grid Array + Side Decoder Trapezoid (`Dec`)** | Draw a 2D matrix of rows/columns paired with a narrow address-decoder trapezoid on the left edge. |
| **DRAM DIMM Module** | **Horizontal PCB Stick with DRAM Chips & Bottom Edge Notch** | Rectangular board with 4–8 dark DRAM chip packages across the face and a notched gold-finger contact strip along the bottom edge. |
| **HBM (High Bandwidth Memory)** | **3D Vertical Stack of Thin DRAM Dies + Vertical TSVs + Base Logic Die** | Stack 4–8 thin `DRAM Dies` on top of a wider `Base Logic Die`, pierced vertically by parallel `TSV` lines, mounted beside the GPU/ASIC on a cross-hatched `2.5D Silicon Interposer`. |
| **Microbumps vs. Hybrid Bonding** | **Spaced Spheres (`○ ○ ○`)** vs. **Zero-Gap Flush Seam with Cu Pads (`▪▪▪▪▪`)** | Microbumps leave a visible gap filled with small circles; Hybrid Bonding fuses two dies flush together with zero gap and a dense row of tiny square copper pads along the interface. |
| **HBF (High Bandwidth Flash)** | **Vertical 3D-NAND Stack + TSVs + Hybrid-Bonded CBA Logic Wafer** | Parallel 3D-NAND sub-arrays bonded directly (zero-gap Cu-Cu hybrid bond `▪▪▪`) onto a separate CMOS-Bonded-to-Array (CBA) peripheral logic wafer. |

### D. Operating Systems & Control Plane Symbols
| Component | Canonical Visual Symbol | Key Details to Include |
| :--- | :--- | :--- |
| **Process** | **Thick-Bordered Rounded Container** | Represents an isolated virtual address space encapsulating threads and memory tables. |
| **Thread / GPU Warp** | **Sinusoidal Wavy Execution Arrow (`~~~>`)** | Draw 1 wavy arrow for a single thread, or 3–4 parallel wavy arrows (`T_0, T_1, T_2`) for concurrent multi-threading. |
| **Controller / Scheduler / Arbiter** | **FSM + CSR Block or Trapezoid Arbiter (`Arb`)** | Pair control logic with CSR registers or a round-robin/priority arbiter trapezoid. |

---

## 4. Top-Venue Evaluation Plot Idioms (`mode: eval`)

When generating evaluation plots (`OSDI`, `SOSP`, `SIGMOD`, `ISCA`, `MICRO`, `ASPLOS`):
1. **SLO Target Line + Vertical Drop-Lines (`OSDI` idiom)**: Draw a horizontal black dashed SLA/SLO line, and from the exact point where each system curve crosses the SLO line, drop a colored vertical dashed line to the X-axis annotated with the exact sustainable throughput (`rps=1.6` vs. `rps=10`).
2. **Shaded `GEOMEAN / AVG` Summary Column + Vertical Numbers (`ISCA/MICRO` idiom)**: In grouped bar charts across benchmark suites, enclose the rightmost `GEOMEAN`/`AVG` group in a light-gray shaded vertical box (`#D9D9D9`) and print the exact numeric values rotated $90^\circ$ above the `GEOMEAN` bars only.
3. **Sorted S-Curve with Win/Loss Background Zones (`ISCA` idiom)**: For 50–100 workloads, sort workloads on the X-axis by speedup and tint the background green on the left (`Ours > Baseline`) and soft pink on the right (`Baseline > Ours`).
4. **Method-Family Swimlanes + Split Legends (`SIGMOD` idiom)**: When comparing 6–10 baselines across 3–4 methodological families, shade vertical pastel swimlanes behind each family inside every benchmark group and group the top legend into matching mini-boxes.
5. **Zoom-In Inset Plot for Distant Outliers (`SIGMOD` idiom)**: If a weak baseline falls far outside the `90%–100%` recall/accuracy range, keep the main axis zoomed into `90%–100%` and place a miniature inset box inside empty canvas space for the outlier.
6. **Pastel Fill + Geometric Hatching + Bar-Top Numbers**: Combine colorblind-safe pastel fills with distinct black hatch patterns (`//`, `\\`, `..`, `xx`) so plots survive grayscale printing.

---

## 5. Standard Open-Source Diagramming Libraries & Toolchains

Select the best-fit library from these standard open-source tools:

1. **Python Programmatic Schematics & Plots**:
   - **`matplotlib.patches` + Custom Architecture Primitives**: Best for full multi-panel architecture diagrams (`(a)–(d)`), 3D HBM/HBF stacks, custom V-notch ALUs, and evaluation plots with exact 3-tier typography.
   - **`schemdraw` (`pip install schemdraw`)**: Built-in `schemdraw.logic` (IEEE logic gates & boolean `logicparse`), `schemdraw.elements.intcircuits` (`Multiplexer`, `Ic`, `IcPin`), `schemdraw.dsp`, and `schemdraw.logic.bitfield`.
   - **`wavedrom` (`pip install wavedrom`)**: Renders cycle-by-cycle hardware timing waveforms (`CK`, `CMD`, `DATA`, valid/ready handshakes) and register/instruction bit-field layouts from concise WaveJSON specs to SVG.
2. **LaTeX / TikZ Native Packages**:
   - **`circuitikz`**: IEEE logic gates, `[flipflop D]`, `[muxdemux]`, and transistor/circuit schematics.
   - **`tikz-timing`**: Inline and multi-row hardware pipeline timing diagrams.
   - **`bytefield`**: ISA instruction formats, packed numerical tensor blocks (`MXFP4`/`FP8`), and packet headers.
3. **RTL-to-Schematic & Architecture-as-Code**:
   - **`netlistsvg` + `Yosys`**: Synthesizes Verilog/SystemVerilog into JSON netlists and routes gate/RTL schematics via the Eclipse Layout Kernel (`elkjs`).
   - **`hdelk` / `symbolator` / `d2 --layout=elk`**: Automated orthogonal block diagrams from HDL module headers or declarative text specs.
