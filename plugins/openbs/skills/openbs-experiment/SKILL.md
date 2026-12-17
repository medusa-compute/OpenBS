---
name: openbs-experiment
description: Turn a research question into a reproducible pilot, plan GPU or TPU jobs, or audit results before writing. Covers repo warmups, controlled comparisons, compute budgets, Slurm and Jobman recovery.
disable-model-invocation: true
argument-hint: "[warmup|plan|cluster|audit] [repo, Idea Card, job configuration or results]"
allowed-tools: Read, Grep, Glob, Bash
---

# From a question to evidence

Use $ARGUMENTS to choose the requested mode. Infer it from the input if clear. Start where the researcher is. Use the relevant row of [claim and evidence](../../references/claim-evidence.md) and keep any Idea Card or `/openbs-paper eval` IDs. Distinguish proposed work, inspected results and runs you actually performed.

## `warmup` — learn from one repository

Choose one question, one runnable example and the paper passage that motivates it. Map the data path from the entry command through the implementation to the metric. For someone starting out, match the example to available resources. Options in the [warmup program](https://github.com/zlab-princeton-internal/warmup-program) range from OpenEvolve and Terminal-Bench to nano-vLLM and distributed training. Check current prerequisites. A CPU toy, recorded trace or mock API can test the harness cheaply. State which conclusions require real scale.

1. Identify the revision, environment, data and expected output. Establish an unchanged baseline first. If blocked, isolate the smallest failing command, record the error and propose a discriminating test.
2. Predict the effect of **one** change such as input skew, sampling policy or a removed block. Compare using the same measurement. Link the observation back to an assumption in the paper.
3. Return a brief lab note for the next sync (a two-week cycle is a useful starting point). Include repository and paper, setup and commands, expected vs observed, one modification, failures, time and resources actually spent if known, unresolved question and next test. Leave unrun fields open. A negative result is useful. Send a new research hypothesis to `/openbs-idea-vet` before calling it novel.

## `plan` — design the cheapest informative test

Read the claim matrix in [eval-templates.md](../../references/eval-templates.md) Part 1 when planning a paper. Pull the nearest credible baseline from the idea assessment. Name the result that would stop, narrow or expand the study. Distinguish the outcome from the proposed cause.

- Specify the controlled comparison, unit of replication, inputs/split, workload order, warm-up exclusions, measurement window, metric direction, aggregation and uncertainty. Pair seeds or traces where meaningful. Freeze selection criteria before looking at held-out results.
- Design a correctness check and a cheap pilot. Test an expected win and a boundary case. Spend on repetitions or scale after sanity checks pass. For API studies, validate the scorer on hand-checked examples and estimate token and retry cost first.
- Return a run matrix, resource ceiling, stopping rule and a command or config grounded in the actual repo. Mark unresolved flags as placeholders. Include a row for each baseline. Group work by the decision it informs.

## `cluster` — prepare or diagnose a job

Read [cluster execution](cluster.md) for the requested backend. Return a launch plan or a diagnosis grounded in the supplied config, scheduler state and logs. Include the smallest test, resource estimate, persistence and resume plan, verification and teardown checks. Planning alone does not authorize submissions, paid calls or changes to shared resources.

## `audit` — decide what survived

Reconcile expected runs with job IDs, attempts, exit status and actual artifacts. Preserve failed and missing runs. Count a resumed seed once. Validate units, split and baseline parity before aggregating. Recompute at least the headline and inspect every supplied condition for regressions. State the denominator, spread and any exclusions. A changed protocol requires a separate comparison.

Return one row per claim with evidence locations, status and supported wording. For unresolved issues give the smallest test that distinguishes rival explanations. Pass the rows to `/openbs-paper eval` and `/openbs-figure`. For a weekly update, lead with the decision or blocker in `/openbs-presentation weekly`.
