# OpenBS

Best Skills from Prof. Bingsheng He's daily research experience — packaged as a [Claude Code](https://docs.anthropic.com/en/docs/claude-code) plugin.

## Flagship: `/openbs-paper` — the research-paper writing coach

The centerpiece skill. It **coaches you to write and improve** a CS/ML paper (not just critique a finished one), with six modes:

| Mode | What it does |
|------|--------------|
| `outline` | Turn your one-sentence contribution into a paper skeleton (story spine, refutable contribution list, section + page budget, the 5 planned figures) |
| `section` | Write/improve one section against explicit criteria, using **verbatim worked examples from Prof. He's real papers** |
| `eval` | **Claim-driven Evaluation planner, result auditor & verbatim drafter** — maps every earlier claim/theorem to an isolated experiment, audits your numbers/plots for gaps or anomalies, and drafts the Evaluation section using **verbatim sentence templates from top systems, architecture, and database papers** |
| `polish` | Line-level clarity pass (active voice, one-term-per-concept, figures that stand alone) |
| `checklist` | A single consolidated pre-submission gate (contribution, structure, figures, evidence, reproducibility, mechanics) |
| `reviewer` | Adversarial "how would Reviewer 2 attack this?" — a 3-minute-skim verdict with the top rejection risks |

Why it's better than existing open-source paper-writing skills: it is the only one that is **example-grounded** (real before→after from his papers), **criteria-driven** (an extended [XtraGPT](https://arxiv.org/abs/2505.11336) taxonomy — his own group's — with the Methods / Related Work / Limitations gaps filled in), **venue-aware** (DB/systems vs. ML conventions), **reviewer-eyed**, and **lightweight** (one skill + reference files, no external APIs) — all at once.

```
/openbs-paper outline "a scheduler that cuts agentic-flow latency under uneven load"
/openbs-paper section abstract path/to/draft.tex
/openbs-paper reviewer path/to/draft.pdf
```

## Skills Included

The core research workflow chains three skills: **`/openbs-idea` (find an idea) → `/openbs-idea-vet` (validate & consolidate it) → `/openbs-paper` (write it up).**

| Skill | Description |
|-------|-------------|
| `/openbs-paper` | **Flagship** — write & improve a paper: outline, section-by-section drafting against criteria, polish, pre-submission checklist, and an adversarial reviewer pass |
| `/openbs-figure` | Design & generate publication-grade **architecture overviews, hardware microarchitecture datapaths, 2.5D/3D memory schematics (HBM/HBF/Hybrid Bonding/DIMM), and evaluation plots** for OSDI/SOSP/SIGMOD/ISCA/MICRO/ASPLOS (strict 3-tier typography, canonical MUX/ALU/Shift-Reg/FIFO/Thread symbols, bit-width slashes, and pre-drawing alignment) |
| `/openbs-idea-vet` | Rapidly **validate & consolidate** a rough early-stage idea: sharpen it into an "Idea Card", then judge **novelty** (by actually searching related work and measuring the delta vs. the nearest prior work) and **technical contribution** (real research vs. engineering), de-risk with the cheapest tests + a timeboxed checkpoint plan, and give a Go / Refine / Strategic-Withdrawal verdict |
| `/openbs-idea` | Research ideation, PhD Year 1 survival guide, reading strategies, and building good habits |
| `/openbs-review` | Review paper drafts using Prof. He's quality checklist, 5-figure rule, and 28-point pre-submission checklist |
| `/openbs-submission` | Paper submission guidelines: double-blind compliance, COI declaration, timeline, and integrity rules |
| `/openbs-rebuttal` | Write conference paper rebuttals with structured response strategies |
| `/openbs-camera-ready` | Camera-ready preparation: plagiarism checks, formatting, references, and 18 automated checks |
| `/openbs-thesis` | Guide QE reports, Thesis Proposals, and Final Theses |
| `/openbs-presentation` | Prepare & review **6 categories of academic/research slides** (`weekly` 1-on-1 sync, `pitch` new idea, `talk` 20-min conference talk, `milestone` QE/TP, `defense` PhD defense, `seminar` / faculty job talk, plus `poster`) using Assertion-Evidence headlines, progressive spotlight builds, and **12 single-slide wireframe templates** |
| `/openbs-conference` | Conference attendance prep with the 5-5-5 networking framework |
| `/openbs-collaboration` | Research collaboration, industry partnerships, and intern management |
| `/openbs-job-search` | Academic job search: applications, statements, job talks, interviews, and negotiation |
| `/openbs-broader-impact` | Write Broader Impact sections for NeurIPS and other venues |
| `/openbs-ai-era` | Use AI/LLMs in research the "augment, don't automate" way — per-phase guidance, recommended prompts, and integrity red-lines |

## Depth: worked examples from real papers

`/openbs-paper` and the other craft skills (`/openbs-review`, `/openbs-idea`, `/openbs-thesis`, `/openbs-presentation`, `/openbs-rebuttal`) are grounded in **verbatim worked examples from Prof. He's own papers** — e.g. the 5-move *Mars* abstract, the "First/Second/Third" one-to-one contributions form, the ablation-pair figure trick, and honest baseline ladders — rather than abstract rules alone. The full library lives in [`plugins/openbs/references/`](plugins/openbs/references):

- [`paper-craft-exemplars.md`](plugins/openbs/references/paper-craft-exemplars.md) — writing craft (abstracts, intros, the 5-figure rule, design, experiments, trajectory) drawn from his SIGMOD/PACT/TODS/SC papers, with source URLs.
- [`intro-motivation-results-templates.md`](plugins/openbs/references/intro-motivation-results-templates.md) — **Verbatim Phrasebook for Introduction, Motivation & Results** across four major CS paper archetypes: **Microarchitecture & FPGA Co-Design** (`MICRO`, `ISCA`, `HPCA`, `DAC`), **Heterogeneous Systems & RAG/LLM Serving** (`ISCA`, `OSDI`, `PVLDB`, `MLSys`, `KDD`), **Data Systems on Emerging Hardware** (`SIGMOD`, `TODS`, `SoCC`, `PACT`), and **Algorithmic & Theoretical Database Systems** (`SIGMOD`, `PVLDB`, `TODS`).
- [`eval-templates.md`](plugins/openbs/references/eval-templates.md) — **Claim-to-Experiment planning matrix, automatic result-audit rules, and verbatim sentence templates** for experimental setup, anti-strawman baseline defense, theorem-to-practice calibration, and 4-step result attribution.
- [`slide-design-and-templates.md`](plugins/openbs/references/slide-design-and-templates.md) — **Academic & Research Slide Design Canon**: 5 core design principles (Assertion-Evidence, Slide-2 Executive Summary, Progressive Spotlight Dimming, Toy Walkthroughs, Callout-Welded Plots), hard visual/typography specs (`>= 14pt`), complete slide-by-slide outlines for **6 slide categories**, and **12 copy-pasteable single-slide wireframe blueprints**.
- [`section-criteria.md`](plugins/openbs/references/section-criteria.md) — the per-section revision criteria: the [XtraGPT](https://arxiv.org/abs/2505.11336) 20-criteria taxonomy (from his own group) **extended** with the Methods / Related Work / Limitations criteria it omits, plus venue conventions.
- [`external-writing-canon.md`](plugins/openbs/references/external-writing-canon.md) — a deduplicated, source-tagged distillation of the community canon: Simon Peyton Jones, Whitesides, Widom, Ernst, Levin & Redell, Kording & Mensh, the Heilmeier Catechism, the NeurIPS author checklist, Swales/CARS, and ABT.
- [`stories-and-philosophy.md`](plugins/openbs/references/stories-and-philosophy.md) — the war stories, metaphors, mottos, mentorship voice, and AI-era stance behind the advice.

## Installation

### From GitHub (recommended)

1. Add the marketplace:

```
/plugin marketplace add medusa-compute/OpenBS
```

2. Install the plugin:

```
/plugin install openbs@openbs
```

### Local development

Clone the repo and load the plugin directly:

```bash
git clone https://github.com/medusa-compute/OpenBS.git
claude --plugin-dir ./OpenBS/plugins/openbs
```

## Usage

Once installed, invoke any skill with its slash command:

```
/openbs-review path/to/paper.pdf
/openbs-idea topic:idea machine-learning
/openbs-rebuttal path/to/reviews.txt
/openbs-presentation talk "GPU-accelerated graph processing"
/openbs-thesis qe "distributed systems"
```

These skills are invoked explicitly via their slash commands (they are marked manual-only, so Claude does not auto-trigger them).

## References

Content is based on Prof. Bingsheng He's resources:

- [raintreebook](https://github.com/Xtra-Computing/raintreebook) -- A PhD Student's Guide to Navigating the Research Landscape
- [CameraReadyChecker](https://github.com/bingshenghe/CameraReadyChecker) -- Automated camera-ready paper validation tool
- His paper corpus (used for the worked examples), on his [homepage](https://www.comp.nus.edu.sg/~hebs/): *Mars* (PACT 2008), *Relational Joins on Graphics Processors* (SIGMOD 2008), *Relational Query Coprocessing on Graphics Processors* (TODS 2009), *Efficient Gather and Scatter Operations on Graphics Processors* (SC 2007), *Comet* (SoCC 2010), and others.
- His group's AI-for-research tools: [XtraGPT](https://arxiv.org/abs/2505.11336) (ACL 2026) and PaperDebugger (WWW 2026 demo).

> Note: this is the systems/database **Bingsheng He (何丙胜)** at NUS (Xtra Computing Group), not the Nanjing optimization mathematician 何炳生 (ADMM / variational inequalities).

## License

MIT
