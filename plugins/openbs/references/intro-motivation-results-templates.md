# Verbatim Sentence Templates for Introduction, Motivation & Results Across Four CS Venue Archetypes

> **What this file is.** A comparative structural guide and verbatim fill-in-the-blank sentence phrasebook for **Introduction**, **Motivation**, and **Results (Evaluation)** distilled from representative first-author papers across four major computer science research archetypes:
> 1. **Archetype A — Microarchitecture, FPGA & Bit-Level Co-Design (`MICRO`, `ISCA`, `HPCA`, `DAC`):**
>    - *HiPACK: Optimizing Short-Bitwidth Operations on Generic Vector Architectures via Enhanced Packing Management* (**MICRO 2025**)
>    - *DSP-CAM: DSP-Based Engine for Ternary Content-Addressable Memory on FPGAs* (**DAC 2025**)
>    - *RidgeWalker: A High-Throughput Graph Random Walk Architecture with Out-of-Order Execution* (**HPCA 2026**)
>    - *XtraMAC: An Efficient Multiply-Accumulate Unit Architecture for Multi-Precision and Reduced-Dimension-Sum Operations on FPGAs* (**ISCA 2026**)
>    - *Shannon: Decoupled Bit-Serial Computing for Low-Precision Deep Neural Networks* (**ISCA 2026**)
>    - *Clementi: A Hardware-Software Co-Designed FPGA Accelerator for Hyperdimensional Computing* (**SIGMOD 2025**)
> 2. **Archetype B — Heterogeneous Accelerators, RAG/LLM Serving & Algorithm-System Co-Design (`ISCA`, `ASPLOS`, `OSDI`, `PVLDB`, `MLSys`, `KDD`):**
>    - *RAGO: Systematic Performance Optimization for Retrieval-Augmented Generation Serving* (**ISCA 2025**)
>    - *PipeRAG: Fast Retrieval-Augmented Generation via Algorithm-System Co-Design* (**KDD 2024**)
>    - *Chameleon: A Heterogeneous and Disaggregated Accelerator System for Retrieval-Augmented Language Models* (**PVLDB 2024**)
>    - *MicroRec: Efficient Recommendation Inference by Hardware and Data Structure Solutions* (**MLSys 2021**)
> 3. **Archetype C — Data Systems on Emerging Hardware & Cost-Model-Guided Execution (`SIGMOD`, `TODS`, `SoCC`, `PACT`):**
>    - *Comet: Batched Stream Processing for Data Intensive Distributed Computing* (**SoCC 2010**)
>    - *Relational Query Coprocessing on Graphics Processors* (**ACM TODS 2009**)
>    - *Relational Joins on Graphics Processors* (**SIGMOD 2008**)
>    - *Mars: A MapReduce Framework on Graphics Processors* (**PACT 2008**)
> 4. **Archetype D — Algorithmic Systems, Indexing & Theory-to-Practice Bridging (`SIGMOD`, `PVLDB`, `TODS`):**
>    - *Interactive Graph Search* (**SIGMOD 2019**)
>    - *Minimal MapReduce Algorithms* (**SIGMOD 2013**)
>    - *Approximate MaxRS in Multidimensional Databases* (**PVLDB 2013**)
>    - *Quality and Efficiency in High Dimensional Nearest Neighbor Search (LSB-tree)* (**SIGMOD 2009 / ACM TODS 2010**)

---

## Part 0. Quick Selector: Which Archetype Fits Your Paper?

| Archetype | Target Venues | Signature Story Spine (`Intro` $\rightarrow$ `Motivation` $\rightarrow$ `Results`) |
| :--- | :--- | :--- |
| **Archetype A**<br>*(Microarchitecture / FPGA / Bit-Level & SIMD Co-Design)* | `MICRO`, `ISCA`, `HPCA`, `DAC`, `FPGA` | **Taxonomy of Prior Hardware Approaches $\rightarrow$ Named Hardware Inefficiency (`Bit-Space Inefficiency` vs. `Data Type Incompatibility`) + Sub-1% Bandwidth Utilization Profiling Hook $\rightarrow$ Same-Silicon/SLR Retargeting + Small-vs-Large Workload Regime Attribution** |
| **Archetype B**<br>*(Heterogeneous Systems / LLM & RAG Serving / Algorithm-System Co-Design)* | `ISCA`, `ASPLOS`, `OSDI`, `SOSP`, `PVLDB`, `MLSys`, `KDD` | **Industrial Scale Anchor $\rightarrow$ Numbered Observations `(O1–O3)` / Challenges `(C1–C3)` $\rightarrow$ Design Principles `(1)–(3)` $\rightarrow$ Co-Design Solutions `(S1–S3)` $\rightarrow$ Boxed `Takeaway N:` Callouts + "Shift in Bottleneck" Narrative** |
| **Archetype C**<br>*(Data Systems on Emerging Hardware / Cost-Model-Guided Systems)* | `SIGMOD`, `PVLDB`, `SoCC`, `ICDE`, `PACT`, `TODS` | **Production Trace / Hardware Trend $\rightarrow$ 1-to-1 Hardware Constraint $\leftrightarrow$ Design Challenge $\rightarrow$ Cost-Model-Guided Primitive Composition $\rightarrow$ Hardware-Unit-Locked Isolation + Enumerated Observations + Break-Even Point** |
| **Archetype D**<br>*(Algorithmic Systems / Indexing / Approximation / Theory-to-Practice)* | `SIGMOD`, `PVLDB`, `TODS`, `PODS`, `ICDT` | **Concrete Toy Picture (`Fig. 1a` / Alice-and-Bob Game) $\rightarrow$ Axiomatic Desiderata List ("A good solution must satisfy $K$ properties") $\rightarrow$ Pitfall-of-Baseline Diagnostic Plot + Theorem-to-Parameter Calibration + "Surge and Dip" Anomaly Explanation** |

---

## Part 1. Introduction (`§1`) Verbatim Templates

### 1.1 Archetype A: Microarchitecture, FPGA & SIMD Co-Design (`MICRO`, `DAC`, `HPCA`, `ISCA`)
Follows a tight 5-move microarchitectural funnel:

1. **Move 1 — Workload Trend + Hardware Reality Check:**
   > "In recent years, `[low-bitwidth quantization / graph random walk / ternary content-addressable memory]` has emerged as a promising approach to `[accelerating deep learning / graph analytics]` on `[generic vector architectures / FPGAs]`. However, general-purpose architectures like `[GPUs / standard SIMD engines]`, designed for workloads with `[massive regular parallelism / fixed standard bitwidths]`, are ill-suited for `[Workload]`, which features `[irregular computation / arbitrary sub-byte bitwidths / highly random memory access patterns]`. As a result, even state-of-the-art `[GPU/FPGA]`-based `[Baseline]` utilizes only **`[0.9% / 32.4%]`** of total `[random access memory bandwidth / DSP bit-space efficiency]` (see Section `[VIII-C]`), exposing a fundamental mismatch between `[Workload]` and conventional hardware." *(RidgeWalker, HPCA'26 §I & XtraMAC, ISCA'26 §I)*

2. **Move 2 — Dichotomy / Taxonomy of Existing Approaches with Coined Bottleneck Names:**
   > "To address these challenges, existing methods for `[executing low-bitwidth operations / mapping CAMs to FPGAs]` generally fall into `[two / three]` main categories:
   > - **1) `[Category A, e.g., Operand Upcasting / Extending to Standard Bitwidth]`:** This method `[aligns data with standard hardware boundaries]`. However, it results in significant underutilization of the computational unit's binary space, leading to inefficient resource usage, denoted as **`[bit-space inefficiency]`**. For instance, while executing `[3-bit]` data in an `[8-bit]` SIMD channel, only `[half]` of the channel is effectively utilized.
   > - **2) `[Category B, e.g., Register Packing / Spatial Replication]`:** This approach `[packs multiple values into a wider register]`. However, it entails substantial operational overhead when `[extracting the intended results / routing cross-lane dependencies]`, a challenge that can be characterized as **`[data type incompatibility]`**." *(HiPACK, MICRO'25 §1 & XtraMAC, ISCA'26 §I)*

3. **Move 3 — Concrete Quantitative Profiling Hook (Page 1–2):**
   > "First, `[Workload]` exhibits strong `[data dependencies and unpredictable random memory accesses]`. Our profiling of `[SOTA Baseline]` shows that once the `[graph / working set]` exceeds on-chip cache capacity, `[random access memory bandwidth utilization]` drops by up to **`[42%]`**. Second, `[concurrent query execution]` introduces significant `[workload imbalance]`... Under such an imbalance, the effective `[bandwidth utilization]` can drop below **`[2.3%]`** of the hardware's theoretical peak." *(RidgeWalker, HPCA'26 §I)*

4. **Move 4 — Root-Cause Attribution + "Our Key Insight Is That..." Pivot:**
   > "We attribute the performance gap of existing designs to the lack of **`[perfectly pipelined execution / fine-grained bit-space sharing]`**, which requires (a) `[Condition 1, e.g., runtime workload balancing]` and (b) `[Condition 2, e.g., bounded, deterministic state visibility]`. **Our key insight is that** `[mathematical or architectural property, e.g., the Markovian nature of random walks / shared integer mantissa products across FP formats]` confines `[state / alignment overhead]` to `[a local window]`, allowing `[operations]` to be decomposed into **`[stateless, independent / unified bit-group]`** primitives without compromising correctness. This property motivates us to design **`[System]`**, a `[high-throughput architecture]` that..." *(RidgeWalker, HPCA'26 §I & XtraMAC, ISCA'26 §I)*

5. **Move 5 — Action-Verb Contribution Bullets (`Unveil / Propose / Present / Conduct`):**
   > "Overall, the main contributions of this work are:
   > - We **unveil** the `[bit-space inefficiency / memory-compute mismatch]` of `[existing architectures]` and **formally analyze** the theoretical utilization bounds of `[packing / pipeline execution]`.
   > - We **propose** **`[Core Mechanism 1]`**, accompanied by **`[Hardware Unit A]`** and **`[Hardware Unit B]`**, to `[eliminate auxiliary unpacking instructions / decouple bit-serial accumulation]`.
   > - We **present** an end-to-end `[hardware-software co-design / compiler-assisted ISA extension]` and integrate it into `[RISC-V vector processor / AMD Alveo FPGA]` with minimal hardware overhead (**`[1.92%]`** area / **`[X%]`** LUTs).
   > - We **conduct** comprehensive evaluations across `[microbenchmarks and N real-world models]`, demonstrating **`[X×–Y×]`** speedup and **`[Z×]`** energy/resource efficiency over state-of-the-art baselines." *(HiPACK, MICRO'25 §1 & DSP-CAM, DAC'25 §I)*

---

### 1.2 Archetype B: Heterogeneous Systems & Algorithm-System Co-Design (`ISCA`, `KDD`, `PVLDB`, `MLSys`)
Built around **explicitly tagged cross-referenced labels** (`O1–O3`, `C1–C3`, `S1–S3`):

1. **Move 1 — Industrial Scale Anchor + Core Research Question:**
   > "`[Personalized recommendation / Retrieval-augmented generation]` is a critical workload in modern data centers, comprising up to **`[79%]`** of AI inference cycles at `[major cloud providers]` and operating over vector databases scaling to **`[tens of billions of vectors (92 TB)]`**. Despite its quality gains, `[Task]` incurs substantial system overhead... In this paper, we ask: **can we optimize the system performance of `[Task]` while preserving or even improving `[generation / model]` quality?**" *(MicroRec, MLSys'21 §1; Chameleon, PVLDB'24 §1; PipeRAG, KDD'24 §1)*

2. **Move 2A — The `(O1–O3)` $\rightarrow$ `(S1–S3)` Observation-to-Solution Mapping (*PipeRAG*, KDD'24 §1):**
   > "The foundation of **`[System]`** is established on three observations centered on performance:
   > - **Firstly,** the sequential dependencies between `[Stage A: retrieval]` and `[Stage B: generation]` lead to severe hardware underutilization, with either subsystem sitting idle at any given time (**`O1`**).
   > - **Secondly,** `[Stage B]` latency per token increases as sequence length grows, widening the `[Stage A]` window (**`O2`**).
   > - **Lastly,** `[Stage A]` exhibits a fundamental trade-off between search latency and end-to-end quality (**`O3`**).
   >
   > The key idea of **`[System]`** is to `[enable pipeline parallelism across Stage A and Stage B]`, effectively addressing the hardware inefficiencies identified in **`O1`** (**`S1`**). We then enhance this key idea with two co-designed solutions: on the **algorithm side**, we introduce `[Mechanism 2]` to bridge stale states caused by **`S1`** (**`S2`**); on the **system side**, **`[System]`** adopts a performance model informed by **`O2`** and **`O3`** to dynamically adjust `[knobs]` (**`S3`**)."

3. **Move 2B — The `(C1–C3)` Challenges $\rightarrow$ Design Principles $\rightarrow$ Materialization Spine (*RAGO*, ISCA'25 §1 & *Chameleon*, PVLDB'24 §1):**
   > "However, designing an efficient serving system for `[Workload]` presents three fundamental challenges:
   > - **`(C1)` Intrinsically heterogeneous components:** `[Component A]` is `[memory-capacity and random-access bound]`, whereas `[Component B]` is `[compute-FLOPs bound]`.
   > - **`(C2)` Substantial performance variability:** Minor shifts in `[query length, batch size, or retrieval frequency]` cause the system bottleneck to shift dynamically between `[compute, memory bandwidth, and network]`.
   > - **`(C3)` Exploding scheduling search space:** Jointly configuring `[parallelism, batching, and hardware allocation]` across stages yields an intractable combinatorial space.
   >
   > To address these challenges, we ground our approach in two key **design principles**:
   > - **Firstly, `[Workload Abstraction / Accelerator Heterogeneity]`:** We abstract `[diverse paradigms]` into a unified `[schema/abstraction]`. **Without such an abstraction, the complexity of `[scheduling / co-design]` becomes intractable, and optimization risks becoming guesswork.**
   > - **Secondly, `[Resource Disaggregation / Analytical Cost Modeling]`:** The rationale is twofold: **(a)** it enables independent scaling of `[compute and memory nodes]`, and **(b)** it allows `[coordinated scheduling across pipelines]`.
   >
   > To materialize this vision, we propose **`[System]`**, which consists of three primary components: **Firstly,** **`[Component 1]`**... **Secondly,** **`[Component 2]`**... **Lastly,** **`[Component 3]`**..."

---

### 1.3 Archetype C: Data Systems on Emerging Hardware (`SoCC`, `SIGMOD`, `PACT`, `TODS`)
1. **Production-Trace Quantitative Hook (*Comet*, SoCC'10 §1):**
   > "We have examined a `[3-month]` trace from a production data-processing cluster capturing `[13 thousand]` queries costing `[19 million]` machine-hours... The study reveals that system efficiency is far from ideal. For example, we find that over **`[50%]`** of total I/O is spent on repetitive input-data scans... Our study further reveals that this redundancy stems from two root causes: **`[temporal correlations]`** (recurring queries over sliding windows) and **`[spatial correlations]`** (concurrent queries sharing overlapping sub-expressions)."
2. **Hardware Constraint $\leftrightarrow$ 1-to-1 System Challenge (*Mars*, PACT'08 §1):**
   > "Designing `[System]` on `[Emerging Hardware]` faces three technical challenges: **First,** `[hardware lacks dynamic memory allocation / thread-safe global writes]`, making `[concurrent output]` contention-prone. **Second,** `[massive fine-grained threads]` are vulnerable to `[skew and branch divergence]`. **Third,** `[limited on-chip local memory]` requires careful partitioning. In this paper, we address each challenge via a set of reusable execution primitives (`[Lock-free 2-phase output]`, `[Coalesced access]`, `[Shared-memory tiling]`)."

---

### 1.4 Archetype D: Algorithmic Systems & Theory-to-Practice (`SIGMOD`, `PVLDB`, `TODS`)
1. **Concrete Toy Picture / Alice-and-Bob Game in §1 (*IGS*, SIGMOD'19 §1):**
   > "For an immediate illustration here, let us examine a concrete scenario in Figure 1a... More formally, one can think of the problem as a game between two players **Alice** and **Bob** on a `[directed graph / database]` `$G$`: Bob holds a hidden target `$t$`, and Alice aims to identify `$t$` by asking the minimum number of queries..."
2. **Axiomatic Desiderata List ("A Good Solution Needs to Have $K$ Properties") (*LSB-tree*, TODS'10 §1 & *Minimal MR*, SIGMOD'13 §1):**
   > "From the `[database / distributed systems]` perspective, a desirable algorithm needs to satisfy **`[four]`** properties simultaneously: **(1) `[Minimum Footprint]`:** each machine uses at most `$O(m)$` space; **(2) `[Bounded Net-Traffic]`:** total network shuffle is `$O(m)$`; **(3) `[Constant Rounds]`:** the job finishes in `$O(1)$` synchronization barriers; and **(4) `[Optimal Computation]`:** CPU time achieves optimal `$O(T_{\text{seq}}/t)$` speedup. Existing practices accomplish these goals only on a **best-effort basis** (violating `[Property 1 or 4]` under data skew). In this work, we present the first algorithm that provably guarantees all `[four]` properties."

---

## Part 2. Motivation & Background (`§2`) Verbatim Templates

### 2.1 Microarchitectural Survey Table (`✓ / ✗`) + Cycle/Instruction Waste Breakdown (`MICRO`, `DAC`, `ISCA`)
1. **The Survey Table (`✓ / ✗`) + Radar Chart Comparison (*XtraMAC* ISCA'26 Table II & *DSP-CAM* DAC'25 Fig. 1):**
   > "Table `[II]` summarizes existing `[FPGA-based MAC / CAM]` designs across five key dimensions: `[Multi-Precision (MP)]`, `[Reduced-Dimension-Sum (RDS)]`, `[DSP Bit Efficiency]`, `[Clock Frequency]`, and `[Scalability]`. As shown in Figure `[1]` and Table `[II]`, existing `[BRAM-based / LUT-based]` approaches suffer from a rigid trade-off: `[BRAM-based designs]` achieve high capacity but degrade in clock frequency (`[< 200 MHz]`), whereas `[LUT-based designs]` incur exponential routing congestion as `[depth/width]` scales."
2. **Microarchitectural Instruction / Cycle Waste Breakdown (*HiPACK* MICRO'25 §2.2):**
   > "To quantify the runtime penalty of **`[data type incompatibility]`**, we profile the dynamic instruction mix of `[packed SIMD execution]` in Figure `[2]`. Although packing `[multiple sub-byte operands]` into a single register reduces multiply instructions, **auxiliary bit-manipulation instructions (`shift`, `mask`, and `sign-extension`) account for `[45%–68%]` of total dynamic instructions**, largely negating the throughput gains of packing."

### 2.2 Roofline & Bottleneck-Shift Characterization Across Workload Regimes (`ISCA`, `PVLDB`)
1. **Stage-by-Stage Bottleneck Shift (*RAGO* ISCA'25 §2–§3):**
   > "To understand why ad-hoc optimizations fail, we characterize `[RAG serving]` across varying `[retrieval database sizes, sequence lengths, and batch sizes]` in Figure `[2]`. We make three key observations:
   > - **Observation 1 (`[Bottleneck Shift Across Stages]`):** `[Retrieval]` is strictly memory-capacity and random-access bound (`[< 5%]` compute utilization), whereas `[LLM Prefill]` is compute-bound (`[> 70%]` FLOPs utilization) and `[Decode]` is HBM-bandwidth bound.
   > - **Observation 2 (`[Sensitivity to Workload Dynamics]`):** Increasing `[top-k retrieved passages or re-ranking depth]` shifts the end-to-end bottleneck from `[LLM generation]` (`[82%]` of latency at `$k=1$`) to `[retrieval and re-ranking]` (`[65%]` of latency at `$k=64$`).
   > - **Observation 3 (`[Colocation Interference]`):** Colocating `[vector search and LLM inference]` on homogeneous GPUs leads to severe HBM capacity contention, forcing either smaller batch sizes (reducing throughput by `[3.4×]`) or expensive host-device paging."

---

## Part 3. Results & Evaluation (`§5–§8`) Verbatim Templates

### 3.1 Experimental Fairness & Setup Defenses
* **Same-Silicon / Single-SLR Retargeting for Unavailable Baseline Code (*RidgeWalker* HPCA'26 §VIII-B & *DSP-CAM* DAC'25 §V):**
  > "Since `[Baseline]`'s source code is not publicly available, we implement **`[Ours]`** on the **exact same hardware platform** (`[AMD Alveo U50 / U250]`) and compare its performance using the identical datasets and configurations reported in their paper. Furthermore, our `[engine]` is constrained to a **single super logic region (`SLR`)** since the baseline design is also implemented within a single `SLR`."
* **Including Runtime Packing / Preprocessing Overhead (*HiPACK* MICRO'25 §6.1.2):**
  > "For all end-to-end evaluations, the reported execution time of **`[Ours]`** **explicitly includes the runtime overhead of `[packing activations and weights / on-the-fly data transformation]`**."
* **Enhanced Baseline (`Baseline+`) to Isolate System vs. Algorithm (*PipeRAG* KDD'24 §4.4):**
  > "Since **`[Ours]`** not only introduces `[System Mechanism S1]` but also incorporates `[Algorithmic Modification S2]`, **it is natural to ask how the baseline would perform if equipped with the same algorithmic modification.** To isolate the system contribution of **`[S1]`**, we compare **`[Ours]`** against an enhanced baseline variant, denoted as **`[Baseline]+`**, which integrates **`[S2]`** on top of `[Baseline]`."

---

### 3.2 Analyzing Results: Two-Regime Attribution & Hardware Timing Trade-offs
1. **Why We Win on Large Out-of-Cache Datasets AND Still Win on Small Cache-Resident Datasets (*RidgeWalker* HPCA'26 §VIII-B):**
   > "**`[Ours]`** consistently outperforms `[Baseline]` across all datasets, with speedups growing substantially as dataset size increases. On the largest dataset (`[LJ]`), **`[Ours]`** achieves a **`[70.98×]`** improvement. **This is because** `[Baseline]` relies on caching to store small graphs in limited on-chip memory, which becomes ineffective for large graphs due to poor spatial/temporal locality. In contrast, **`[Ours]`** is architected for high-throughput random access over large graphs residing in HBM. **Even on small graphs like `[WG]`, which `[Baseline]` can cache mostly in fast on-chip memory, `[Ours]` still achieves a `[2.24×]` speedup. This is attributed to** our `[out-of-order execution engine and pipelined sampling unit]`, which eliminates pipeline stalls and redundant memory traffic."
2. **Explaining Pipeline Latency vs. Throughput (`II = 1`) Trade-offs (*DSP-CAM* DAC'25 §IV-C):**
   > "When the block size reaches `[256]`, we insert an additional pipeline register at the `[priority encoder]` output to break the critical path and optimize timing closure. **While this increases single-query search latency by `[1]` cycle (from `[3]` to `[4]` cycles), it preserves a pipeline initiation interval (`II`) of `[1]`, thus improving maximum clock frequency by `[18%]` without harming sustained search throughput.**"

---

### 3.3 Analyzing Results: "Shift in Bottleneck", "Reversal of Trend", and `Takeaway N:` Boxes
1. **Explaining a "Shift in Bottleneck" Across Batch Sizes (*RAGO* ISCA'25 §5.3 & *MicroRec* MLSys'21 §5.4.1):**
   > "At smaller `[decode batch sizes (1, 4, and 16)]`, the latency differences across configurations are relatively minor. **This is because, at these lower batch sizes, the `[decode]` step remains the dominant factor**, contributing `[60%–80%]` of total latency. At higher batch sizes, however, the `[decode]` stage achieves higher `[QPS/Chip]`, reducing its share of overall latency. **This shift in bottleneck exposes the impact of `[retrieval and prefix caching]`, as `[retrieval]` becomes the primary contributor to end-to-end latency.**"
   >
   > "By applying **`[Our Optimizations]`**, **the memory bottleneck caused by `[embedding lookup]` is eliminated.** Since `[Stage A]` now takes less than `[1 microsecond]`, **the bottleneck shifts back to `[DNN computation]`**, yielding a `[3.8×]` end-to-end latency reduction."
2. **Explaining a "Reversal of Relationship" + Interior Sweet Spot (*RAGO* ISCA'25 §5.3):**
   > "At smaller batch sizes (`[4 and 16]`), increasing `[Knob X]` results in a noticeable **increase** in latency. This is due to `[pipeline bubbles while waiting to form larger micro-batches]`. **For batch sizes of `[256]`, the relationship reverses:** as `[Knob X]` increases, latency **decreases** because the abundance of active sequences keeps all stages saturated. **The batch size of `[64]` presents a particularly intriguing case: it reaches its lowest latency at `[Knob X = 4]`. This optimal point represents a balance where** `[throughput gains from batching]` outweigh `[queuing delay]`. **However, beyond this threshold (`[Knob X > 4]`), latency begins to climb again as** `[queuing and memory contention]` dominate."
3. **Closing Every Subsection with a Boxed `Takeaway N:` Summary (*PipeRAG* KDD'24 §4 & *RAGO* ISCA'25 §5):**
   > > **`Takeaway [3]:`** *`[System]` achieves up to `[2.6×]` end-to-end latency speedup and `[3.1×]` higher QPS/Chip over `[SOTA Baseline]` without compromising `[generation quality]`, with gains peaking in `[memory-bound / large-scale]` regimes where `[Mechanism A]` eliminates `[68%]` of `[idle stalls]`.*
