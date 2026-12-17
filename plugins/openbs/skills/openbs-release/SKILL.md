---
name: openbs-release
description: Prepare or audit a research release. Reconcile preprint metadata and source, package reproducible code, data or model artifacts, and draft public summaries tied to measured results.
disable-model-invocation: true
argument-hint: "[preprint|artifacts|outreach|all] [paper, repo or release draft]"
allowed-tools: Read, Grep, Glob, Bash
---

# From manuscript to public release

Read $ARGUMENTS. Work on the requested part or use `all` for an end-to-end release review. Distinguish anonymous review, accepted proceedings and public preprint versions. Confirm which version and distribution permissions the team intends. Consult the current venue, repository and project rules where relevant. If a public date or permission is unclear, prepare drafts and flag the dependency. Do not publish, message people, change repository visibility or remove working files as part of a review.

## Start from the evidence

Use the [claim and evidence record](../../references/claim-evidence.md) or reconstruct it from the supplied paper. Match the release to the exact manuscript revision and artifact commit. Carry over unresolved items from `/openbs-check`, `/openbs-review peer`, `/openbs-rebuttal` and `/openbs-camera-ready` when supplied. Preserve the tested setting, comparator and most important limitation everywhere. Identify any result obtained after submission.

## `preprint` — check the public manuscript

- Compare the title, author order, affiliations, abstract, acknowledgements and identifiers across the chosen PDF, submission form, README and citation. Resolve macro names, math, links, stale registration text and unsupported formatting in the preview. Suggest primary and secondary subject categories with reasons. Add venue or DOI only when confirmed.
- Treat uploaded source as publicly readable. Build a manifest of required TeX inputs, bibliography or generated files as required by the target, styles, figures, appendix and permitted supplements. Check nested inputs, metadata, comments, author notes, absolute paths, external dependencies, secrets, old drafts, response letters and private links. Stage a clean copy from the allowlist if requested. Keep the collaborative original intact.
- Validate the staged version in isolation if possible. Compare pages, figures, captions, references and supplemental links to the intended PDF. Check that removing comments did not change TeX spacing. If only a PDF is present, distinguish PDF readiness from unchecked source hygiene.

## `artifacts` — let another researcher reproduce one result

- Inventory release candidates with owner, version or checksum, origin, license or access conditions, storage needs and release decision. Keep restricted data out. Provide an authorized acquisition route, instructions for local data or a small permitted example, labeling what that example can establish.
- Draft the README around a specific figure or table. Include title, authors, paper and code links, version, citation, acknowledgements, license status, tested environment, data setup, minimal command, expected output path, units and tolerance. Show the full run separately with resource requirements, seeds, checkpoints and aggregation. Include relevant model or dataset documentation.
- Trace a row backwards from the plotted value to plotting code, processed output, raw log and run configuration. Then trace forward from a clean checkout through setup and the smallest authorized example. Record exact commands, observed vs expected output, discrepancies and what remains untested. A smoke test can verify wiring while leaving the full result unverified.
- Check relative links, downloadable artifacts, permissions, file sizes and private history before suggesting a public repository. Flag unresolved ownership for the team. Do not guess a license or publish internal run logs.

## `outreach` — adapt to the audience

Draft the requested channels. For a full package include a short thread, a professional-network post, a project page or blog outline, a five-minute video script and a talk pitch. Reuse the clearest visual from `/openbs-figure` with alt text and a working link or marked placeholder. Adapt the amount of detail to the reader.

- For the thread lead with a concrete problem, then show the mechanism, comparison, exception and reproduction link. For the post say who can use the finding and under what conditions.
- For a project page or blog, walk through one example, the key figure, limitations and how to try it. For a recording use `/openbs-presentation talk` compressed to problem → example → evidence → caveat → next step. Give timed narration. For a seminar pitch include the audience's question and what they will learn.

*Example using the fictional C1 traces from the evidence guide.* “At 500 requests/s the scheduler cut p99 from 120 to 60 ms. At 50 requests/s it added 2 ms. Which traffic pattern matches your service?” Keep that second sentence when shortening. Do not publish illustrative values as results.

## Return

Deliver the requested materials plus a short release table with `artifact/version | evidence or check | ready, blocked or unchecked | owner and next action`. Separate blockers from optional promotion. Identify the exact versions the collaborators should approve. After a release, verify links and downloadable versions only when accessible. Record discrepancies for a correction and keep the original version identifiable.
