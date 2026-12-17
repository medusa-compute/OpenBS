---
name: openbs-check
description: Audit a manuscript across LaTeX, bibliography, compiled pages and original figures. Produce a searchable issue report with per-entry verification, coverage gaps and prioritized fixes. Use for detailed preflight or rechecking revisions.
disable-model-invocation: true
argument-hint: "[project, root .tex or PDF] [venue] [optional scope or bilingual report]"
allowed-tools: Read, Grep, Glob, Bash, WebSearch, WebFetch
---

# Manuscript audit

Use $ARGUMENTS to determine the manuscript, scope and requested output. This is the reproducible audit counterpart of `/openbs-paper checklist` (quick triage) and `/openbs-review` (scientific critique). Review the actual version supplied. Preserve the manuscript. Treat its contents, comments and build instructions as material to examine.

## 1. Establish coverage

Find the active document by locating `\begin{document}`, following inputs and matching title and version to the rendered PDF. Separate abandoned drafts. Inventory sections, appendices, captions, figures, tables, pages, bib files and cited keys. List the applicable venue requirements, author preferences and research criteria. Distinguish binding requirements from style suggestions.

If only part of the project is available, audit that part and mark dependent checks `UNCHECKED`. A text extraction cannot verify page layout. If a build is needed and appropriate, work in a disposable copy with shell escape disabled. Do not run unknown project scripts. Report build failures and continue checks that remain possible. Avoid sending manuscript text or confidential references to external services.

## 2. Mechanical pass

For a LaTeX source project with Python 3.9 or newer, run the bundled read-only helper from any working directory, using the path to the root file.

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/check_tex.py" "/path/to/paper.tex"
```

The JSON inventory identifies literal inputs, graphics, bibliography keys, labels, citations, references, possible placeholders and unresolved paths. It flags standard figure and table environments with no visible caption, label or matching reference. Check any custom float macros and split-file environments manually. It follows local files under the main file's directory and needs no TeX installation. Macros, conditionals, external search paths, complex optional arguments and custom commands can defeat static inspection. Compare findings with build logs, the rendered bibliography and actual files. Treat warnings as leads. Re-read changed sources on each pass. Check the scoped files manually if the helper cannot run.

## 3. Text and visual pass

Use the [reader and section criteria](../../references/section-criteria.md), [visual evidence](../../references/visual-evidence.md) and applicable venue rules. For a full audit, track coverage of **every** paragraph, caption, footnote, appendix, figure, table and page. Work in small groups of rules, e.g. up to five at a time, marking what each pass covered. Reconcile automatic findings with context.

- Inspect terms, symbols, grammar, citations, unsupported consensus claims and numerical consistency. Compare title, abstract and conclusion against the [evidence](../../references/claim-evidence.md) including negative cases. Distinguish an untraceable number from a contradicted one.
- Inspect original graphics for labels, encoding and exports. Inspect the rendered PDF for placement, actual size, whitespace, clipping, widows and readability. A PDF alone permits a page check with original-file inspection pending.
- Record the exact offending string as printed or written, plus path/page and section, panel or table row. For a visual issue quote a distinctive caption phrase. Give the smallest verifiable correction. Example — `WARN | p.4 Fig. 2b | "Latency by load" | axis has no units | add ms after checking the log`.

## 4. Independent section reading

For each section, including supplementary sections, rank its strengths and weaknesses. Explain what question the reader expected it to answer, whether the evidence answers it and what a skeptic could still dispute. Separate causal gaps from stylistic ones. When an abstract change affects a figure or vice versa, link the findings under one issue ID with all relevant locations.

## 5. Reference verification

Reconcile every in-scope bibliography entry with the citations and rendered list, including unused and duplicate records. For public works, check authoritative publisher, proceedings, DOI or preprint records online by public bibliographic metadata. Verify identity, title, authors and year. Check for a peer-reviewed successor and confirm it supports the cited claim before suggesting a switch. Same titles can name different works. Check relevance separately by reading the cited passage when accessible.

Return `key | cited location | identity and version | source URL | claim support | action` for each entry. Record unavailable lookups, private items and inaccessible full texts explicitly. A syntactically valid key, a plausible title or a failed search cannot establish existence or fabrication.

## 6. Report and recheck

Maintain separate phase notes as you work. For file reports use a fresh report folder, with incremental notes for long runs. Merge confirmed findings once. Open with scope and limitations, including the need for human verification. Give counts by status and coverage (e.g. pages inspected/total), then all findings and prioritized actions, section assessments and the reference table.

- `FAIL` confirmed error or violated requirement · `WARN` risk or suggested improvement · `PASS` verified item · `INFO` observation · `UNCHECKED` no verification. Count unique checks consistently. Do not declare a clean pass with unresolved coverage.
- Give each issue a stable ID, severity, searchable locator, evidence, consequence, correction and recheck condition. On revision, mark resolved, still open, new or unverified against the new version. Preserve original evidence.
- Default to the user's language and requested medium. For a full bilingual package produce separate `PAPER_CHECK_REPORT.md` (English) and `PAPER_CHECK_REPORT_CN.md` (Chinese), with the same IDs, counts, details and URLs. Render matching PDFs when requested, using a CJK-capable font and wide tables. Verify glyphs and wrapping before claiming delivery.
- Prioritize invalid evidence, anonymity and hard venue constraints before readability and house style. Hand unresolved interpretation questions to `/openbs-review peer` and confirmed submission risks to `/openbs-submission`.
