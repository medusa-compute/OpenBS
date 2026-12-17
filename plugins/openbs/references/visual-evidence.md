# Figures and tables as evidence

Use for `/openbs-figure` design, a paper skim and the visual pass of `/openbs-check`. Preserve domain conventions and the required template. Inspect a rendered page at final size for placement and the original figure for detail. Label whichever inspection is unavailable.

## Start with the inference

Write the question a reader should answer from this visual. Map it to the [claim and evidence](claim-evidence.md) row. Hide the prose. Read off the comparator, population or workload, direction, magnitude and important exception. Reveal the caption and then the paper. If the three readings differ, identify the first misleading cue and fix that layer. A diagram may show a mechanism without establishing any measured gain.

Choose a form by the decision the reader must make.

| Task | Design | Check |
|---|---|---|
| `teaser` | Try matched before/after panels, a single input walkthrough or a measured bottleneck beside a proposed change. Compare layouts using the same evidence. | Which version lets a new reader point to the change? Keep the detailed pipeline for the method. |
| Procedure | Show the shortest real code or pseudocode that disambiguates the operation. For hardware, zoom from the overview to the relevant signal. | Trace one input all the way through. Retain dependencies needed to understand the result. |
| `table` | Use columns for matched settings with units and direction in headers, align decimals, group comparable baselines and separate protocols. Prefer light horizontal rules. | Distinguish missing, failed and zero. Define spread, n, ties and highlighting. Do not bold a winner across unmatched budgets. |
| Trend or distribution | Use common scales for matched panels, round meaningful ticks, a restrained grid and distinguishable markers or patterns. Use a zero baseline for bars, label log scales and normalization, explain uncertainty. | Decode in grayscale. A zoom or clipped outlier needs context. Show the boundary where the result changes. |
| Benchmark or generation | Show actual inputs and outputs at equal scale, with selection rule, paired successes and failures and links to quantitative strata. | Would a different seed, subgroup or example reverse the impression? Distinguish illustrations from observed samples. |

**Worked table edit** (fictional). Replace “Ours 81.2, prior 80.4” under “Score” with columns for `Method | Training budget | Test accuracy (%) ↑ | Seeds`. If the new model used double the budget and one seed, show those fields and withhold a causal claim. A caption can say “On split A the two runs differ by 0.8 percentage points. Training budgets differ, so this comparison cannot isolate augmentation.” Never fill missing cells with invented values.

## Production and placement

- Keep editable plotting code and its input provenance beside the export. For plots and line art use true vector output, crop margins and inspect for clipped glyphs. Wrapping a screenshot in a PDF preserves pixels. Use adequate resolution for inherently raster samples. Keep a preview for review.
- For ML diagrams start with regular sans-serif labels, e.g. Helvetica, thin dark outlines, short arrows and sparse emphasis. Retain the systems symbol vocabulary and line hierarchy on datapaths. Compare the smallest tick, legend and heatmap text to the caption at **actual placed width**. Printed points = source points × placed width / exported width. A 12 pt label in a 16 inch export becomes 5.25 pt at 7 inches. Measure after cropping.
- Let one main comparison occupy a row when it needs the space. Match panel scales, visual centers and caption baselines. Keep results near their first discussion (aim within half a page). Check split boxes, large blank areas, stranded floats and long stretches of unsupported prose in the appendix too. Avoid unrelated filler.
- Write a self-contained caption giving task, encoding, settings, takeaway and boundary. Distinguish it visually using the template. Reference and interpret every figure and table in the text. Recheck captions after final edits.

## Audit output

Inventory each item including supplement. Return `ID/page + searchable caption | linked claim | what the visual alone implies | discrepancy | source or layout fix | recheck`. Distinguish missing evidence, misleading encoding and style preferences. If only the source is available, limit findings to its contents and specify the print-size checks still needed.
