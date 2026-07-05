# Paper-Craft Exemplars — Worked Examples from Prof. Bingsheng He's Papers

> **What this file is.** A library of *concrete, verbatim* writing-craft patterns pulled
> from Prof. Bingsheng He's own early papers. The skills (`openbs-review`, `openbs-idea`,
> `openbs-thesis`, `openbs-presentation`, `openbs-rebuttal`) cite the essentials inline;
> this file is the fuller reference to read when you need more than one example of a move.
>
> **Why his *early* papers.** They are widely treated as models of systems-paper craft, and
> they show a researcher *establishing* a field from scratch — exactly the situation a
> student faces. Every quote below is verbatim (or a clearly marked close paraphrase) from
> the source PDF.
>
> **Source PDFs** (all on his homepage, https://www.comp.nus.edu.sg/~hebs/pub/):
> - Mars: A MapReduce Framework on Graphics Processors — PACT 2008 — `bsmars_pact08.pdf`
> - Relational Joins on Graphics Processors — SIGMOD 2008 — `bsrelational_sigmod08.pdf`
> - Relational Query Coprocessing on Graphics Processors — ACM TODS 2009 — `bingshengrelational_tods09.pdf`
> - Efficient Gather and Scatter Operations on Graphics Processors — SC 2007 — `bsefficient_sc07.pdf`
> - Comet: Batched Stream Processing for Data Intensive Distributed Computing — SoCC 2010 — `bscomet_socc10.pdf`
> - In-Cache Query Co-Processing on Coupled CPU-GPU Architectures — PVLDB 2014 — `p329-he.pdf`
> - GPUQP: Query Co-Processing Using Graphics Processors — SIGMOD 2007 (demo)

---

## 1. The abstract: a 5-move opener

Prof. He's abstracts do exactly five jobs, one per sentence (or clause). The canonical
example is **Mars (PACT 2008)**, labeled move by move:

1. **Artifact / what we did** — "We design and implement Mars, a MapReduce framework, on graphics processors (GPUs)."
2. **Context / background** — "MapReduce is a distributed programming framework originally proposed by Google for the ease of development of web search applications on a large number of commodity CPUs."
3. **Gap / tension (the `but` pivot)** — "Compared with CPUs, GPUs have an order of magnitude higher computation power and memory bandwidth, **but are harder to program** since their architectures are designed as a special-purpose co-processor and their programming interfaces are typically for graphics applications."
4. **Approach + explicit novelty stake + named baseline** — "**As the first attempt to harness GPU's power for MapReduce**, we developed Mars on an NVIDIA G80 GPU... and evaluated it in comparison with **Phoenix, the state-of-the-art MapReduce framework on multi-core CPUs**."
5. **Value + one headline number** — "Mars hides the programming complexity of the GPU behind the simple and familiar MapReduce interface. It is **up to 16 times faster** than its CPU-based counterpart for six common web applications on a quad-core machine."

**The moves to teach:**
- **(a) Lead with the artifact**, not throat-clearing about how important the area is.
- **(b) Carry the gap on ONE contrastive conjunction** — `but` / `However` / `Nevertheless`.
- **(c) Stake novelty explicitly** — "As the first attempt..." / "To the best of our knowledge, the first...".
- **(d) Name the SOTA baseline right in the abstract** (here, Phoenix). Reviewers want to know who you beat.
- **(e) Close on a single quantified result**, not a vague "significant improvement."

**Pre-empt the strawman objection inside the abstract.** The *Relational Joins* (SIGMOD 2008)
abstract closes on "a performance improvement of **2-7X** over their **optimized** CPU-based
counterparts." The word *optimized* answers "you just beat a naive baseline" before a reviewer
can raise it.

**A second opening pattern — define the object first.** When the topic is a *primitive* or a
*new concept*, open by naming and defining it, then let the italicized term recur:
- Gather/Scatter (SC 2007): "*Gather and scatter are two fundamental data-parallel operations, where...*"
- Comet (SoCC 2010): "*Batched stream processing* is a new distributed data processing paradigm that models recurring batch computations on incrementally bulk-appended data streams."

**Two-number rhetoric.** State the headline number the flattering way, then re-state it
honestly. TODS 2009 reports "**2-27x** faster... on in-memory data" (transfer excluded) *and*
concedes that with transfer included, simple operations such as selections are "**2-4x**
[slower]." The flashy number hooks the reader; the honest one keeps their trust.

---

## 2. Introduction: challenges → one-to-one contributions

**Step 1 — Derive challenges from named, concrete constraints, not hand-waving.** *Mars*
(PACT 2008) enumerates exactly three, each tied to a hardware limitation:
> "First, the **synchronization overhead** in the runtime system must be low so that the
> system can scale to hundreds of processors. Second, due to the **lack of dynamic thread
> scheduling** on current GPUs, it is essential to allocate work evenly across threads...
> Third, the **core tasks** of MapReduce, including string processing, file manipulation
> and concurrent reads and writes, are unconventional to GPUs..."

The reader can see *why each is hard* (no atomic operations, no dynamic scheduling, no dynamic
memory allocation). Contrast this with a weak paper's "it is challenging to do X efficiently."

**Step 2 — Map contributions one-to-one, numbered inline in PROSE (not a bullet list).**
Verbatim from *Relational Joins* (SIGMOD 2008):
> "In summary, this paper makes the following three contributions. **First, we identify the
> technical challenges** in performing parallel query processing on GPUs and provide general
> solutions... **Second, we design and implement several representative join algorithms**...
> **To the best of our knowledge, this is the first attempt to develop relational joins on
> graphics processors.** **Third, we discuss the lessons we have learned**... and provide
> insights and suggestions on GPU programming..."

Each item = one deliverable. The novelty flag lives *inside* the contribution list.

> **Q&A note from raintreebook 2.2:** you do NOT have to literally write "Challenge 1, 2, 3."
> "First, Second, Third" is fine — what matters is the visible one-to-one mapping.

**Contributions grow when a conference paper becomes a journal/system paper.** TODS 2009
(the journal extension of the SIGMOD join work):
> "**First, we design and implement the first full-fledged query processor on the GPU.**...
> **Second, we develop cost models for estimating query execution time on the GPU.**...
> **Third, we implement support for... data sizes larger than the device memory, and propose
> coprocessing schemes...**"

That is the classic growth recipe: **a system + a model + a decision layer** on top of the
original algorithms.

**Pre-summarize results in the intro — including where the technique does NOT help.** TODS
2009's intro ends its findings list with a self-effacing item:
> "for TPC-H queries on disk-based data, our GPU-based query processing algorithms have
> **insignificant performance impact**, since the bottleneck is disk I/O."

Reporting the *boundary* of the contribution builds trust and seeds follow-on work. A draft
that only reports best-case wins should be flagged.

**The "one main contribution" rule (raintreebook 2.2).** The whole paper should have exactly
one main message; every other technique exists to support it. If you can't name the single
center of gravity, neither can the reviewer.

---

## 3. The Five-Figure Rule, mapped onto real papers

raintreebook 2.2: "In a top conference, it is expected to have at least five meaningful
figures or tables." The five roles, shown on **Mars (PACT 2008), which has 11 figures**:

| Role | In Mars | What it does |
|------|---------|--------------|
| **1. Motivation / bottleneck** | Prose + industrial anecdote ("www.sina.com.cn deploys tens of high-end Dell servers just to serve hourly updates of web stats") | Shows *why* the work is needed |
| **2. Architecture / overview** | Fig 1 "many-core architecture of GPU"; Fig 2 "work flow of Mars" | The central conceptual diagram |
| **3. Overall comparison vs SOTA** | Fig 5 "speedup of Mars over Phoenix" (1.5–16x) | The money figure |
| **4. Insight of improvement** | Fig 6 time breakdown (IO/Map/Sort/Reduce) | Shows *where* the win comes from |
| **5. Per-technique impact** | Figs 7/8/9 — one per optimization (coalesced 1.2–2.1x; hashing 1.4–4.1x; vector types 1.09–2.15x) | Isolates each contribution |

**The ablation-pair trick (Mars).** Fig 10 (Mars-on-CPU vs Phoenix) isolates the *design*
effect; Fig 11 (GPU-Mars vs CPU-Mars, up to 3.9x) isolates the *hardware* effect. Two figures
that cleanly separate "our idea helped" from "we just ran on a faster chip." When a paper
claims a speedup, always ask: is it the idea or the hardware? A great paper answers this with
a figure.

**The gold-standard motivation figure (Gather/Scatter, SC 2007).** Fig 1 puts a *measured*
bar chart **in the introduction**, showing sequential memory access achieving roughly an
order of magnitude higher effective bandwidth than random access — establishing the problem
*empirically* before proposing anything. This is the model for "show, don't assert, the gap."

**Carrying multiple arguments on one figure with lettered callouts.** *Comet* (SoCC 2010)
Fig 2 annotates a single query-series diagram with circles **A/B/C** to make three points at
once (load imbalance, redundant scans, redundant computation). The *In-Cache CPU-GPU* paper
(PVLDB 2014) Fig 2 uses panels **(a)/(b)/(c)**, each backing one numbered "Observation." Teach
students to make one well-designed figure earn its space rather than spreading thin claims
across many.

**When reviewing:** if a figure role is unfilled, name it and prescribe the fix — e.g. "no
insight figure; add a time-breakdown stacked bar like Mars Fig 6 to show where the speedup
originates."

---

## 4. Design section: goals-first, blocks-up, rationale-before-detail

**Open with explicit goals before any mechanism.** *Mars* opens Section 3 with:
> "Our design is guided by the following two goals. 1) **Ease of programming**... 2)
> **Performance.** The overall performance... should be comparable to or better than that of
> the state-of-the-art CPU counterparts."

Then it presents the **API first** (matching the "hide complexity behind a familiar
interface" thesis), then the workflow, then implementation, then optimizations. **Rationale
precedes detail**: the GPU-specific twist (two calls per operator — a COUNT phase and an EMIT
phase) is justified up front — "This is because the GPU does not support atomic operations."
A **running example** (word count) is shown in both standard-MapReduce and Mars two-phase form.

**Build from reusable primitives, not one-off code.** *Relational Joins* (SIGMOD 2008)
structures the design as **challenges → primitives → algorithms composed from primitives**:
it defines a small set (map, scatter, gather, prefix-scan, split, sort) in API-style
"Primitive / Input / Output / Function" spec boxes, explicitly sells them as reusable
("applicable not only to joins but also other query operators"), then describes each join by
which primitives it uses. It closes with **closed-form complexity analysis** (e.g., a
bitonic-sort optimization "reduces the total number of times fetching the relation from
originally 300 to 120").

**Lead the design with the rationale for its hardest part.** TODS 2009 opens its design with
the sentence that motivates the entire cost-model contribution: "even if the execution time...
on the GPU is much shorter... the overall performance may not be improved" (because of CPU-GPU
transfer cost). Say *why the obvious approach fails* before presenting your fix.

**Separate the idea from its realization.** *Comet* (SoCC 2010) cleanly splits **model (§3)**
from **implementation-in-an-existing-engine (§4, DryadLINQ integration)** — a good template
for "here is the idea; here is how we made it real in a production system."

---

## 5. Experiments: altitude-matched ordering, baseline ladders, candor

**Match experiment ordering to the artifact's altitude.**
- An *algorithms* paper builds **bottom-up**: *Relational Joins* goes primitives (2–27x) →
  joins → comparison with the real DBMS MonetDB → generalization to strings.
- A *systems* paper goes **top-down**: TODS 2009 runs end-to-end TPC-H first, then validates
  the cost model, then microbenchmarks.

**Use a named baseline "ladder" where each rung isolates one mechanism:**
- *Comet* (SoCC 2010): **Original → Logical → Full** (Logical −12.3%, Full −42.3% I/O).
- *Dyna* cloud-cost (IEEE TCC 2015): **Static → DynaNS (no spot) → SpotOnly → Dyna → Oracle → MOHEFT** — isolates the spot-pricing contribution and bounds against an offline optimum.
- *In-Cache CPU-GPU* (PVLDB 2014): **E-CPU → PE → cPDE variants** — slides the CPU/GPU work boundary.

**Insist on honest, non-strawman baselines.** *Relational Joins* states its CPU baseline is
"**optimized**" and parallel ("the parallel CPU-based... are 2-6X faster than the sequential
ones"), adds a MonetDB sanity check, and (in the Mars paper) builds a self-implemented
apples-to-apples CPU-Mars to prove the win is not "GPU is just faster hardware." Flag any
draft whose baseline is weak or unstated.

**Report honest ranges and candid caveats, not just best cases:** joins are "over 7.0X, 6.1X,
2.4X and **1.9X**" (the worst case printed next to the best); Gather/Scatter flags that a GPU
sparse-matrix result used single precision vs CPU double precision ("up to 2X advantage");
Mars notes its lock-free scheme "doubles the map computation in the worst case." Candor about
costs is a credibility multiplier, not a weakness.

---

## 6. Why these papers became high-impact: the problem-selection insight

Approximate citation counts (Semantic Scholar): Mars ~800–1000+, Relational Joins ~400–500,
TODS 2009 ~300–450, Gather/Scatter ~170–210.

When GPUs became programmable (~2007), the tempting overclaim was **"the GPU replaces the
CPU."** Prof. He instead framed the GPU as a **co-processor to the CPU** — the word
*co-processing* is in the title or first sentence of nearly every early paper, and Fig 1 of
the SIGMOD 2008 join paper literally captions the GPU as "a co-processor to the CPU." That
framing was *fertile* because it:
1. Opened a **placement/decision problem** ("which operator runs on CPU, GPU, or both?")
   rather than a winner-take-all benchmark — a richer, longer-lived research surface that
   directly seeded the TODS 2009 cost-model + coprocessing framework.
2. Let him claim **first-mover status on a whole operator class** instead of a crowded
   incremental result.
3. Produced a **reusable primitive abstraction** rather than a one-off hack, so the work
   compounded.
4. Was **candid about limits** (branch penalties, no atomics, power draw), which invites a
   decade of follow-on citations rather than daring people to refute an overclaim.

**The teachable pattern:** the fertile middle ground is often "a new capability just appeared;
instead of overclaiming it *replaces* the old thing, frame it as a new *component* and ask
what new *decision/design* problem that creates."

---

## 7. Research trajectory: pick a durable lens, then ride the hardware S-curve

The through-line across two decades: **"accelerate data systems on emerging hardware; treat
cost/efficiency as a first-class objective."** Topics expired; the lens compounded.

| Phase | Representative work (venue, year) | How it connected |
|-------|-----------------------------------|------------------|
| GPU databases | GPUQP demo (SIGMOD 2007) → Relational Joins (SIGMOD 2008) → TODS 2009; Mars (PACT 2008) | Built reusable primitives, then composed them into a system |
| Cloud / MapReduce cost | Comet (SoCC 2010); "Distributed Systems Meet Economics" (HotCloud 2010); ToF (TCC 2014); Dyna (TCC 2015) | Mars was the bridge; objective switched latency → **money** |
| Graph processing | Medusa demo (VLDB 2013) → Medusa (TPDS 2013) → SIGMOD Record (2014) | Ported the "sequential code, auto-parallel" abstraction to graphs |
| FPGA / heterogeneous | Melia (TPDS 2016); ThunderGP (FPGA 2021); FPGA hash joins (CIDR 2020) | Re-asked joins/MapReduce on each new fabric |
| ML systems → federated learning | ThunderSVM/ThunderGBM (JMLR); FL survey (TKDE 2021); MOON (CVPR 2021); NIID-Bench (ICDE 2022) | GPU-acceleration lens → GBDT → federated GBDT → survey + benchmark |
| LLM / TPU systems | LLM inference & serving systems; TPU auto-optimization (2026 Google Research Award) | Entered LLMs armed with scarce heterogeneous-HW + cost expertise |

**Teachable roadmap lessons:**
1. **The demo → full-paper → journal ladder is real** (GPUQP → Joins → TODS; Medusa demo →
   TPDS → SIGMOD Record). Use a workshop/demo to *claim territory cheaply*, a full paper to
   *deliver the core*, a journal/system paper to *generalize*.
2. **Ride the hardware S-curve** — re-ask the same durable questions (joins, MapReduce, graphs)
   on GPU → coupled CPU-GPU → NVM → FPGA → TPU. The question persists; the substrate rotates.
3. **Build primitives before products** — the reusable layer is what lets later work compound.
4. **Port your best abstraction across domains** — Mars → Medusa → Melia is one idea, three
   papers, three communities.
5. **Own a field with a survey + a benchmark** — for federated learning, the TKDE 2021 survey
   and NIID-Bench became his most-cited works; shared infrastructure others must cite converts
   good timing into durable influence.
6. **Reframe the objective around an under-used first-class metric** — elevating *monetary
   cost* (from 2010 on) stayed relevant across every cloud generation because it matches how
   clouds actually bill.

**Guidance for a mentee:** when evaluating an idea, ask not only "is this topic hot?" but
"what is my durable *lens*, and does this idea let me carry it into a workload where my
specific skills are scarce?"

---

## Accuracy notes for anyone extending this file

- The NUS systems professor is **Bingsheng He / 何丙胜** (Xtra Computing Group). Do **not**
  confuse him with the Nanjing optimization mathematician **何炳生** (ADMM / variational
  inequalities) — different person, different field.
- His demonstrated authority is **databases & systems** (SIGMOD Distinguished PC 2022; AE of
  TKDE, TPDS, ACM Computing Surveys; PC-Chair ICDE 2024; regular PC for SIGMOD/VLDB/CIDR/ICDE/
  SC/PPoPP/HPDC). He publishes at ML venues but is **not** on record as a NeurIPS/ICML/KDD
  Area Chair — don't attribute ML-venue *reviewing authority* to him.
- There is **no** He paper titled "In-Cache Query Co-Processing on Multi-Core CPUs"; the real
  paper is "In-Cache Query Co-Processing on **Coupled CPU-GPU Architectures**" (PVLDB 2014).
- "Graph Processing on GPUs: A Survey" (CSUR 2018) is **not** his; his graph-on-GPU work is
  **Medusa**.
