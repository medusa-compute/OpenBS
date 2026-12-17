# OpenBS

OpenBS is a [Claude Code](https://docs.anthropic.com/en/docs/claude-code) plugin for systems, database and ML research. It combines Prof. Bingsheng He's research practice with methods from [Zhuang Liu Lab at Princeton](https://github.com/orgs/zlab-princeton-internal/repositories).

## Flagship: `/openbs-paper` — the research-paper writing coach

Use these six modes to plan, draft and improve a paper.

| Mode | What it does |
|------|--------------|
| `outline` | Turn your one-sentence contribution into a paper skeleton (story spine, refutable contribution list, section + page budget, planned visuals for the main evidence) |
| `section` | Write/improve one section against explicit criteria, using **verbatim worked examples from Prof. He's real papers** |
| `eval` | Map earlier claims to controls, flag gaps and anomalies, then draft results with source locations and limits. Use published examples for structure |
| `polish` | Line-level clarity pass (active voice, one-term-per-concept, figures that stand alone) |
| `checklist` | A single consolidated pre-submission gate (contribution, structure, figures, evidence, reproducibility, mechanics) |
| `reviewer` | Adversarial "how would Reviewer 2 attack this?" — a 3-minute-skim verdict with the top rejection risks |

The coach combines examples from published papers with the [XtraGPT](https://arxiv.org/abs/2505.11336) criteria and additional guidance for methods, related work and limitations. Select the evidence according to the contribution. A systems paper may need a breakdown of where time went. A benchmark paper may need a leakage audit and a sample of ambiguous cases.

```
/openbs-paper outline "a scheduler that cuts agentic-flow latency under uneven load"
/openbs-paper section abstract path/to/draft.tex
/openbs-paper reviewer path/to/draft.pdf
```

## Skills Included

Start at the stage you need. For a new project, follow **idea → vet → experiment → paper and figures → review and check → submission → release**. Carry a [claim and evidence record](plugins/openbs/references/claim-evidence.md) between stages. Reuse a lab notebook or pass the relevant rows with your next request. The commands do not maintain a shared database.

For example, if a scheduler improves tail latency only at high load, the experiment audit keeps the low-load regression. The plot shows both regimes. The abstract qualifies the benefit, and the release notes keep the same boundary.

| Skill | Description |
|-------|-------------|
| `/openbs-paper` | **Flagship** — write & improve a paper: outline, section-by-section drafting against criteria, polish, pre-submission checklist, and an adversarial reviewer pass |
| `/openbs-experiment` | Learn from one repo (`warmup`), design a pilot (`plan`), prepare or diagnose Slurm and Jobman jobs (`cluster`), or reconcile logs with claims (`audit`) |
| `/openbs-check` | Inspect LaTeX, rendered pages, figures and bibliography. Return searchable issues, coverage gaps and fixes, with optional bilingual reports |
| `/openbs-release` | Prepare a public manuscript (`preprint`), reproduction package (`artifacts`), dissemination drafts (`outreach`) or a complete release review (`all`) |
| `/openbs-figure` | [64 executable templates](plugins/openbs/skills/openbs-figure/rendering.md) for CSV plots, teasers, system overviews and ML pipelines, plus the hardware datapath library and print-size audit |
| `/openbs-idea-vet` | Rapidly **validate & consolidate** a rough early-stage idea: sharpen it into an "Idea Card", then judge **novelty** (by actually searching related work and measuring the delta vs. the nearest prior work) and **technical contribution** (real research vs. engineering), de-risk with the cheapest tests + a timeboxed checkpoint plan, and give a Go / Refine / Strategic-Withdrawal verdict |
| `/openbs-idea` | Research ideation, first-year planning, reading strategies and one-repo practice (`warmup`) |
| `/openbs-review` | Critique contribution and evidence, compare writing against same-type papers (`rate`), or run a paired internal reading (`peer`) |
| `/openbs-submission` | Paper submission guidelines: double-blind compliance, COI declaration, timeline, and integrity rules |
| `/openbs-rebuttal` | Write conference paper rebuttals with structured response strategies |
| `/openbs-camera-ready` | Camera-ready preparation: plagiarism checks, formatting, references, and 18 automated checks |
| `/openbs-thesis` | Guide QE reports, Thesis Proposals, and Final Theses |
| `/openbs-presentation` | Prepare & review **6 categories of academic/research slides** (`weekly` 1-on-1 sync, `pitch` new idea, `talk` 20-min conference talk, `milestone` QE/TP, `defense` PhD defense, `seminar` / faculty job talk, plus `poster`) using Assertion-Evidence headlines, progressive spotlight builds, and **12 single-slide wireframe templates** |
| `/openbs-conference` | Conference attendance prep with the 5-5-5 networking framework |
| `/openbs-collaboration` | Research collaboration, industry partnerships, intern onboarding and handover through release |
| `/openbs-job-search` | Academic job search: applications, statements, job talks, interviews, and negotiation |
| `/openbs-broader-impact` | Write Broader Impact sections for NeurIPS and other venues |
| `/openbs-ai-era` | Use AI/LLMs in research the "augment, don't automate" way — per-phase guidance, recommended prompts, and integrity red-lines |

## Make a figure

Ask `/openbs:openbs-figure` to render a CSV or describe the system, its inputs and the change you want readers to see. For example, `/openbs:openbs-figure overview Compare four layouts showing KV page B moving from CPU DRAM into an empty GPU HBM slot.`

[![Four views of a single KV page moving between CPU and GPU memory](plugins/openbs/skills/openbs-figure/assets/kv-migration.png)](plugins/openbs/skills/openbs-figure/assets/kv-migration.pdf)

The [template picker](plugins/openbs/skills/openbs-figure/rendering.md) covers **46 data views and 18 diagram templates**. Preview [trends and bars](plugins/openbs/skills/openbs-figure/assets/gallery/plots-1.png), [paired comparisons](plugins/openbs/skills/openbs-figure/assets/gallery/plots-2.png), [uncertainty and scaling](plugins/openbs/skills/openbs-figure/assets/gallery/plots-3.png), [diagnostics](plugins/openbs/skills/openbs-figure/assets/gallery/plots-4.png), [architectures](plugins/openbs/skills/openbs-figure/assets/gallery/diagrams-1.png) and [ML pipelines](plugins/openbs/skills/openbs-figure/assets/gallery/diagrams-2.png). The [bottleneck example](plugins/openbs/skills/openbs-figure/assets/motivation.png) shows time and share side by side. All gallery data is illustrative.

To render directly from the repository with Python 3.10+ run

```bash
FIG=plugins/openbs/skills/openbs-figure
python3 -m venv .venv
.venv/bin/python -m pip install -r "$FIG/requirements.txt"
.venv/bin/python "$FIG/figure.py" render kv-migration --variants 4 --strict --out figures/kv
.venv/bin/python "$FIG/figure.py" render auto --csv results.csv --variants 4 --out figures/results
```

The second render expects your CSV with a key column and numeric measurement columns. Each fresh output directory contains a PDF, editable-text SVG and 300 DPI PNG per view, layout checks and a portable Python source bundle. Edit `figure.json` or `values.csv` and run `.venv/bin/python figures/kv/redraw.py figures/kv-v2` for the KV example. Inspect the actual print layout before submitting.

## Choosing a review

| Question | Command | Result |
|---|---|---|
| Can I quickly identify gaps? | `/openbs-paper checklist` | A short readiness check |
| Would a reviewer believe the contribution? | `/openbs-review` | Scientific critique, supporting evidence and rejection risks |
| How does the writing compare? | `/openbs-review rate` | [Eight scores](plugins/openbs/skills/openbs-review/rating.md) including overall, with same-type gaps. Rescore in a fresh context |
| Which passages, references and graphics need fixing? | `/openbs-check` | Detailed findings by location and an explicit record of unchecked items |
| Do other readers understand the intended point? | `/openbs-review peer` | [A session plan or synthesis of actual notes](plugins/openbs/skills/openbs-review/peer.md) |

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

Invoke skills explicitly. The tables use short names. When loaded as a Claude Code plugin, use the namespaced form shown in the command picker, e.g. `/openbs:openbs-paper`.

```text
/openbs:openbs-idea warmup path/to/repo
/openbs:openbs-idea-vet "Can batching reduce tail latency under bursty load?"
/openbs:openbs-experiment plan idea.md
/openbs:openbs-experiment audit results/
/openbs:openbs-paper eval paper.tex results/
/openbs:openbs-figure table results.csv
/openbs:openbs-review rate draft.pdf peers/
/openbs:openbs-check paper.tex draft.pdf
/openbs:openbs-review peer draft.pdf reader-notes.md
/openbs:openbs-submission draft.pdf
/openbs:openbs-rebuttal reviews.txt
/openbs:openbs-release artifacts paper.tex path/to/repo
```

The [LaTeX inventory](plugins/openbs/skills/openbs-check/scripts/check_tex.py) can also run locally with Python 3.9+ and no third-party packages. It reads literal dependencies from the entry file. It cannot verify publication status, scientific support or page layout.

```bash
python3 plugins/openbs/skills/openbs-check/scripts/check_tex.py path/to/paper.tex
python3 -B -m unittest discover -s tests
```

## References

### Zhuang Liu Lab at Princeton

OpenBS adapts the research practices below in its own instructions and examples. The links identify the revisions consulted. Site-specific access rules, budgets and deadlines stay with the source lab. No cluster account or Jobman installation is needed to use the other skills.

| Source | Where the practice appears |
|---|---|
| [warmup-program](https://github.com/zlab-princeton-internal/warmup-program/tree/7d903ea11c4f1bf36b87c663d9227d166ae3f716) | Repo exploration, a controlled modification and a lab note in [experiment](plugins/openbs/skills/openbs-experiment/SKILL.md) and idea |
| [cluster-guide](https://github.com/zlab-princeton-internal/cluster-guide/tree/e46d4560f2e9288d57f1cb09155b25bf8b82f929) | Compute staging, utilization and storage in [cluster execution](plugins/openbs/skills/openbs-experiment/cluster.md) |
| [jobman](https://github.com/zlab-princeton-internal/jobman/tree/785e8f42e18b1993ea3c5992caa8a51d539b05b3) | TPU task dependencies, retries and per-attempt verification in experiment and paper evaluation |
| [wiki](https://github.com/zlab-princeton-internal/wiki/tree/3473a60d0006d0c193d002f2df30886c2298cbc1) | Project ownership, intern onboarding, budget decisions, weekly updates and release handover in collaboration and presentation |
| [writing-guide](https://github.com/zlab-princeton-internal/writing-guide/tree/9216597b3b7d542db455af96fed345bd7e59dcfa) | Reader-first [section criteria](plugins/openbs/references/section-criteria.md), submission metadata and public dissemination |
| [figure-guide](https://github.com/zlab-princeton-internal/figure-guide/tree/26efd48245f8265dc2e8fe7f25e5e66acdbf0ffd) | Teasers, tables, qualitative evidence and [visual audit](plugins/openbs/references/visual-evidence.md) in figure, paper and check |
| [paper-rating](https://github.com/zlab-princeton-internal/paper-rating/tree/9dd2610aa1777772b3865b217de9b70e131e964e) | Independent writing comparison and the reference set in review rate |
| [ai-paper-checking](https://github.com/zlab-princeton-internal/ai-paper-checking/tree/df002c96aae0060fd5bcb0fdebb8c1e746394270) | Source, layout, section and bibliography passes in [check](plugins/openbs/skills/openbs-check/SKILL.md) |
| [peer-review](https://github.com/zlab-princeton-internal/peer-review/tree/d74d17279d3a6a2a65b8d8a9a5ef8edb18338b53) | Paired reading, feedback on the manuscript and review process, and follow-up in review peer and submission |

### Prof. Bingsheng He and Xtra Computing

- [raintreebook](https://github.com/Xtra-Computing/raintreebook) -- A PhD Student's Guide to Navigating the Research Landscape
- [CameraReadyChecker](https://github.com/bingshenghe/CameraReadyChecker) -- Automated camera-ready paper validation tool
- His paper corpus (used for the worked examples), on his [homepage](https://www.comp.nus.edu.sg/~hebs/): *Mars* (PACT 2008), *Relational Joins on Graphics Processors* (SIGMOD 2008), *Relational Query Coprocessing on Graphics Processors* (TODS 2009), *Efficient Gather and Scatter Operations on Graphics Processors* (SC 2007), *Comet* (SoCC 2010), and others.
- His group's AI-for-research tools: [XtraGPT](https://arxiv.org/abs/2505.11336) (ACL 2026) and PaperDebugger (WWW 2026 demo).

> Note: this is the systems/database **Bingsheng He (何丙胜)** at NUS (Xtra Computing Group), not the Nanjing optimization mathematician 何炳生 (ADMM / variational inequalities).

## License

MIT
