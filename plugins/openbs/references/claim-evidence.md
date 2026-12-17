# Following a claim from an idea to a public result

Keep the author's existing IDs, notebook or table. Add only the information needed for the current decision. An ID like C1 is an internal cross-reference and can stay out of the manuscript. For work already in progress, start with the actual claim and trace it back. Leave unknowns explicit.

| Claim and scope | Test and competing explanation | Observations and provenance | Decision and destinations |
|---|---|---|---|
| ID, exact sentence or hypothesis, population and conditions | Comparator, controlled change, outcome with units and direction, diagnostic, disconfirming result | Run IDs or other evidence, revision, inputs, repeats and uncertainty, artifact path and row, exception | Status, defensible wording, next discriminating test, places that use the result |

Before a run, write a prediction and what would change the decision. A planned test leaves a `GAP`. A failed run is evidence about the setup. Count it against a scientific claim only when the failure itself is the defined outcome and controls are valid. For analysis or proofs, use assumptions, derivation/lemma, counterexample and applicable domain in place of run fields. An experiment can expose a violated assumption but cannot establish a theorem.

- **PASS** — the inspected evidence supports this exact, scoped statement. Record the source and whether it was independently reproduced or only checked against reported data.
- **GAP** — evidence is missing, incomparable or cannot be traced. Specify what to collect.
- **OVERCLAIM** — the statement exceeds the evidence. Quote it, narrow it and keep the original disposition visible.
- **ANOMALY** — an observation needs investigation. Retain it, name competing explanations and propose a control. A surprising point can coexist with an overclaim. Separate observation from explanation.

## Choose evidence by the question

| Contribution | Reader's question | Decisive comparison | Diagnostic and boundary |
|---|---|---|---|
| Systems / hardware | Did the user benefit? | Matched hardware, workload, quality and end-to-end budget | Breakdown including transfers, load, crossover where overhead dominates |
| ML method | Did this change help? | Matched training and selection budget, same splits, paired seeds, component removed | Learning curves, compute, failure examples selected with a stated rule |
| Empirical study | How stable is the observation? | Vary the suspected cause while controlling plausible confounders | Stratify by source, repeat under a different measurement, seek counterexamples |
| Dataset / benchmark | What new distinction can the test measure? | Document sampling, leakage checks and scoring, compare an incumbent test under matched conditions | Show examples, annotation disagreement, subgroup coverage, rank uncertainty |

Give the central contribution the bulk of the evidence. Move secondary studies later. Keep the exception that changes the interpretation beside the main result.

## Two worked handoffs (illustrative numbers only)

**C1 · Serving.** A draft says “our scheduler halves latency.” In the example, the matched high-load trace at 500 requests/s gives baseline → candidate p99 of 120 → 60 ms, while at 50 requests/s it gives 10 → 12 ms. The proposed mechanism is shorter queues.

- `OVERCLAIM` for the original sentence. “On the two measured traces, p99 fell by 50% at 500 requests/s and rose by 20% at 50 requests/s.” Keep both points on the plot and identify the baseline. Two traces do not determine the crossover.
- `GAP` for the mechanism until a queue-time breakdown or controlled intervention distinguishes it from changed batch size. Show the plot in the weekly update with that decision request. A public summary should retain “at 500 requests/s” and the low-load cost.

**C2 · Classification.** A log reports 81.2% versus 80.4% accuracy on one seed. The new model also used twice the training budget. The descriptive difference is 0.8 percentage points. The attribution to augmentation is a `GAP`. Match compute, checkpoint selection and splits, then pair seeds. A drop on rare classes belongs in the result even if the aggregate rises.

## When evidence changes

Trace in both directions. Recompute from the cited row or derivation, then follow that number into the caption, discussion, title/abstract, submission form, rebuttal and public materials that actually exist. List each stale occurrence by a short searchable quote. Preserve the original submitted version and distinguish subsequent evidence. If the next action would change the claim, reopen its test before polishing the prose.
