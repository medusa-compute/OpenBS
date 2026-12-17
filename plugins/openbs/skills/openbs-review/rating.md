# Calibrate writing against comparable papers

Use this for a mostly complete draft. Score **communication quality only**. Evaluate how legibly the design and controls are explained. Keep novelty, scientific validity, prestige, citation counts and acceptance predictions out of the score. Send concerns about validity to the ordinary review separately.

## Select and read

1. Fix the paper type and comparison set before scoring. Use supplied peers first. For systems, architecture or DB, choose full papers with a comparable contribution and space budget, e.g. the relevant original papers linked from [OpenBS exemplars](../../references/paper-craft-exemplars.md). The excerpts alone are insufficient.
2. For ML, the [ZLab reference set](https://github.com/zlab-princeton-internal/paper-rating) below is available as a starting point. For the full ZLab comparison use all ten plus the draft. For a focused comparison use matched peers and name the subset. Retrieve public full texts where available. Never upload a draft to obtain a score.
3. Read every included paper independently and in full, including rendered visuals. Record file/version and genre. Identify inaccessible or partial items and exclude them from the ranked comparison. With fragments, give local feedback only. With a full draft but no matched peers, give a standalone assessment and no relative claim.

| Type | Public reference papers |
|---|---|
| Method | [ConvNeXt](https://arxiv.org/abs/2201.03545), [DenseNet](https://arxiv.org/abs/1608.06993), [Transformers without Normalization](https://arxiv.org/abs/2503.10622), [Wanda](https://arxiv.org/abs/2306.11695), [MAE](https://arxiv.org/abs/2111.06377) |
| Empirical study | [Deconstructing Denoising Diffusion](https://arxiv.org/abs/2401.14404), [Dataset Bias](https://arxiv.org/abs/2403.08632), [Massive Activations](https://arxiv.org/abs/2402.17762) |
| Benchmark | [Eyes Wide Shut](https://arxiv.org/abs/2401.06209), [Thinking in Space](https://arxiv.org/abs/2412.14171) |

## Score then compare

Use 0–100 judgments. Anchor around 50 when the reader must reconstruct the point, 75 when clear with a localized obstacle, and 90 when a reader can retell it accurately on the first pass. Explain overall separately as the ease of following the central argument. Use `N/A` for genuinely inapplicable dimensions and explain why. For each judgment give a page, panel or short text anchor and a reason.

| Dimension | Test |
|---|---|
| Title | Does it identify the actual contribution and scope? |
| Abstract | Can a reader recover the question, change, result and conditions? |
| Figure 1 | Can someone explain the central idea or problem from this figure alone? |
| Figures and tables | Are comparisons aligned, legible and interpretable without hunting through prose? |
| Introduction | Does motivation lead directly to a specific contribution? |
| Method | Could a reader reconstruct the procedure, study protocol or benchmark construction? |
| Experiment design | Can the reader tell what each comparison isolates, how it is measured and where it fails? |

Return a descending table with `Paper | Type | Overall | Title | Abstract | Fig. 1 | Visuals | Intro | Method | Experiment design`. For each comparable dimension compute the mean of **same-type references only**, excluding the draft and N/A, show n and the signed draft-minus-mean gap. Treat a small comparison set as descriptive. Close with the two most valuable revisions, each linked to a specific move a peer made. A high score cannot clear a missing control.

Keep scoring separate from editing. If this context contains prior scores or you edited this version, offer a qualitative coaching pass and prepare a clean evaluation request with only the rubric, versions and input paths. A genuine rescore needs a fresh context blind to edits and earlier scores. Never simulate independence.
