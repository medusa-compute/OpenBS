# Section-by-Section Revision Criteria (extended taxonomy)

> **What this file is.** The criteria engine behind `/openbs-paper`. It starts from the
> **XtraGPT** taxonomy — 20 criteria across 6 sections, published by Prof. He's own group
> (Xtra Computing) in the XtraGPT paper (ACL 2026, `arxiv.org/abs/2505.11336`, Table 2) — and
> **fills its documented gaps**: XtraGPT omits *Methods/Design*, *Related Work*, and
> *Limitations*. We add those three, so the coach covers the whole paper, not just the parts a
> model was trained on.
>
> **How to use it.** For each section, pick the criterion the passage is weakest on and revise
> against it — *criteria-guided, evidence-based*, never "make it better." Each criterion has
> probing questions that double as a per-section checklist. Pair every revision with a worked
> example from `paper-craft-exemplars.md` and the external rules in `external-writing-canon.md`.
>
> **Provenance tag:** `[XtraGPT]` = from the published taxonomy; `[gap-fill]` = our addition,
> grounded in the external canon + Prof. He's paper craft.

---

## Reader pass across sections · OpenBS and [ZLab writing practice](https://github.com/zlab-princeton-internal/writing-guide)

Use this pass when planning, revising or checking a paper. The numbered taxonomy below retains its own provenance. Venue instructions and the actual paper type take precedence over house style.

1. **Read as an outsider.** Cover the body and reconstruct the question, change, main result and exception from title, abstract and visuals. Compare with the [evidence row](claim-evidence.md). Remove invented terminology that forces another round of decoding. Explain “widely believed” with a directly relevant source or replace it with the observation.
2. **Spend space on what is new.** A method needs a traceable procedure, an empirical paper needs controls and alternatives, a benchmark needs construction, contamination checks, examples and scoring. Keep implementation versions and tuning out of the opening unless they define the problem. Present supporting studies after the decisive evidence.
3. **Reverse-outline.** Give each paragraph a one-sentence job. Split competing points, merge related fragments and promote the finding into a short descriptive heading. Check for a section with one redundant subsection. Keep related work near the end unless it supplies indispensable context. Close by explaining what a reader should do differently and where the advice fails.
4. **Edit with restraint.** Prefer measured verbs to self-praise. Keep tense, model names, abbreviations, notation and capitalization consistent. Match decimal precision to uncertainty. Distinguish absolute points from relative gains. Use one macro for frequently renamed methods when helpful. Check the surrounding sentence after deleting a citation. With natbib, use `\citet` when the authors supply the subject and `\citep` for parenthetical support. Check spacing, identities and published versions. Do not pad the bibliography or strip fields required by the style.
5. **Read the finished pages.** Recheck the latest caption, footnote, table and every appendix paragraph. Repair stranded lines, overpacked columns and orphan floats in the rendered layout. Give each appendix section explanatory text and a pointer from the body. Consider linked navigation when the appendix exceeds five pages. Use [visual evidence](visual-evidence.md) for print-size and placement decisions.

*Illustrative revision.* “Our novel method greatly improves generalization” → “On the held-out site, accuracy increased from 80.4% to 81.2% in one run.” Check those numbers against the draft before using any such sentence. A claim about other sites would need evidence from those sites.

## Title `[XtraGPT]`
1. **Consistency / alignment with content** — does the title match what the paper actually delivers (no over-promise)?
2. **Conciseness and clarity** — is the main point captured in the fewest precise words? (He: "capture the main point in the title.")
   - *Probe:* Could a non-expert guess the contribution from the title alone? Does it name the artifact or the result, not just the area?

## Abstract `[XtraGPT]`
3. **Motivation and purpose** — is it clear *why the problem matters* in the first two sentences?
4. **Explanation of existing solutions and the research gap** — is the gap stated with one contrastive pivot (`but`/`however`)?
5. **Clarity and adequacy of the proposed solution** — is the approach stated in one sentence, with a specific difference from the named baseline and a priority claim only when verified?
6. **Clarity and impact of the conclusion** — does it close on a single quantified headline result?
   - *Probe (the 5-move test, see exemplars):* artifact → context → gap (`but`) → approach+novelty+baseline → one number. Are all five present, one per clause?

## Introduction `[XtraGPT]`
7. **Strength and clarity of motivation** — is the problem shown (ideally with a concrete example or a measured figure), not merely asserted?
8. **Clarity and specificity of the problem definition** — is the exact problem stated, not just the area?
9. **Integration of state-of-the-art in problem framing** — is prior work woven into *why the problem is still open*, not deferred wholesale?
10. **Review of existing approaches** — are the limitations of SOTA itemized *in this paper's context*?
11. **Clarity and visibility of contributions** — can the reader identify the refutable contributions, their challenges and where each is tested, in prose or a list?
12. **Audience alignment** — will a non-specialist in the target venue follow the intro?
   - *Probe:* Widom's 5 questions — What is the problem? Why interesting? Why hard? Why unsolved? What's your approach+result? Does the contribution land by page 3?

## Background / Preliminaries `[XtraGPT]`
13. **Contextual relevance and clarity** — is every item here actually needed for the paper (nothing decorative)?
14. **Coverage of key preliminary concepts** — is everything the reader needs defined *before first use*?
15. **Clarity and consistency of terminology** — one term per concept, used consistently; all notation defined once.
    - *Probe:* Does all content here belong to *others'* work (not your contribution)? Run: "find all undefined terms before first usage."

## Related Work `[gap-fill]`
16. **Categorized, not listed** — is related work grouped into themes with bold leading titles, not one sentence per paper?
17. **Explicit differentiation** — does it say how *your* work differs and what common threads exist (not "differs somewhat")? Is there a comparison table where useful?
18. **Placement and generosity** — is it placed where it won't block the reader from your idea (usually after the core idea, per SPJ/Ernst), and is credit given generously ("credit is not like money"; your referees may be in here)? Is everything cited actually read?
    - *Probe:* Would a cited author feel fairly represented? Does placing this section here make your work look derivative?

## Methods / Design `[gap-fill]`
19. **Overview-first, rationale-before-detail** — does it open with goals + an overview figure, and justify *why the obvious approach fails* before the mechanism?
20. **Intuition and running example** — is the idea conveyed "as if at a whiteboard," with a concrete running example before the general case (SPJ)? Does it take the *most direct route* to the idea, not the chronology of discovery?
21. **Named, reusable components** — is every technique named by *what it does* (never "approach 1/2"; avoid acronyms)? Are design choices and considered alternatives justified (no revisionist history)?
22. **Analytical grounding** — does it close with complexity/overhead/cost analysis or theoretical insight where applicable?
    - *Probe:* Could a competent reader reimplement the core idea from this section alone?

## Evaluation `[XtraGPT]`
23. **Experimental setup clarity and reproducibility** — datasets, hardware/software, hyperparameters, and comparison methods specified; consistent with prior top-venue studies?
24. **Experimental support for the main innovations** — is there an ablation isolating *each* claimed contribution (and, for speedups, an ablation separating the *idea* from the *hardware*)? Are baselines honest and non-strawman (stated as "optimized")?
25. **Depth and clarity of figures/tables analysis** — does the text draw the *insight* from each figure (where the win comes from), not just restate numbers? Are error bars / significance reported where appropriate?
    - *Probe:* ordering matches artifact altitude (algorithms → bottom-up; systems → top-down end-to-end first). Are worst-case numbers shown next to best-case?

## Limitations `[gap-fill]`
26. **Honest scope boundaries** — is there a section stating assumptions, where the method does *not* help, and sensitivity to fragile assumptions (Levin & Redell)?
27. **Lessons spelled out** — "if you didn't learn anything, your readers won't either" — are the takeaways explicit, not buried?
    - *Probe:* Does the paper pre-empt the reviewer's strongest objection by naming it first? (Reporting a boundary builds trust and seeds follow-on work — e.g. TODS'09 admitting "insignificant impact when disk I/O is the bottleneck.")

## Conclusion `[XtraGPT]`
28. **Clarity and impact of key innovations and findings** — does it view the work "from 30,000 ft" (What? Why? Who cares?) without merely repeating the abstract?
29. **Broader impact and future directions** — are concrete future directions given (bulleted), and, if you're actively pursuing them, is that stated to "mark your territory"?

---

## Venue conventions (adapt the criteria to the target)

The taxonomy is universal; emphasis shifts by venue. Adapt, don't apply blindly ("one size never fits all").

- **Databases / systems (SIGMOD, VLDB, ICDE, OSDI, SOSP, EuroSys, PPoPP):** motivation figure from a *measured bottleneck*; a system overview figure; the 5-figure rule; end-to-end evaluation on standard workloads (e.g., TPC-H); ablations isolating each mechanism; honest "optimized" baselines; concise, non-padded writing (OSDI explicitly down-ranks padding). Prof. He's home turf — the exemplars are drawn from here.
- **ML (NeurIPS, ICLR, ICML):** crisp problem/claim framing; a **Limitations** section and the **NeurIPS reproducibility checklist** are effectively mandatory (see `external-writing-canon.md` §g); error bars/seeds; broader-impact statement; ablations per component.
- **CV (CVPR, ICCV, ECCV):** a strong teaser figure on page 1; qualitative + quantitative results; standard benchmarks and protocols.
- **NLP (ACL, EMNLP):** responsible-NLP / limitations checklist; reproducibility appendix; careful baselines and significance.

When the target venue is known, state which criteria carry extra weight there before revising.
