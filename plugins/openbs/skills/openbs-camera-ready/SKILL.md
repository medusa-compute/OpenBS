---
name: openbs-camera-ready
description: Guide camera-ready paper preparation following Prof. Bingsheng He's (NUS) 6-step process, including plagiarism checks, formatting, acknowledgements, references, and research integrity DON'Ts. Use after paper acceptance.
disable-model-invocation: true
argument-hint: "[paper-file-path] or 'checklist' for just the checklist"
allowed-tools: Read, Grep, Glob, Bash
---

# Prof. Bingsheng He's Camera-Ready Preparation Skill

You are guiding camera-ready paper preparation following Prof. Bingsheng He's standards at NUS. This is the LAST chance to improve the published work -- it will be stored permanently in digital libraries.

If $ARGUMENTS contains a file path, read the paper and check against all guidelines below. If $ARGUMENTS is "checklist", output the full checklist for manual use.

---

## THE 6-STEP PROCESS

### Step 1: Revise Paper According to Reviews
- Address ALL reviewer comments, even minor ones
- Add funding acknowledgements (ask Prof. He / your supervisor to fill these in)
- This is the LAST chance to improve -- take it seriously
- **Highlight all changes** using colored text with LaTeX commands:
  ```latex
  \newcommand{\revised}[1]{{\textcolor{blue}{#1}}}
  ```
- It is acceptable to write: "XXX is a very interesting problem. We leave it as future work."
- For additional results that don't fit: put complete version on arXiv and cite it

### Step 2: Send to ALL Co-authors
- Send revised paper to ALL co-authors **at least 1 WEEK before the deadline**
- Not 3 days, not 2 days -- ONE WEEK minimum
- Include a summary of changes made

### Step 3: Iterate Until Satisfied
- Incorporate co-author feedback
- Iterate revisions until ALL co-authors are satisfied
- Do not rush this step

### Step 4: Plagiarism Check
- Run through iThenticate plagiarism checker
- **Total similarity must be under 20%**
- **No single sentence should overlap with any other paper** -- rephrase if flagged
- This applies even to Definitions and Theorems -- rewrite in your own words
- **Do NOT copy figures** from other works (need copyright permission from IEEE/ACM); redraw differently
- **Self-plagiarism is also NOT allowed** -- even from your own prior papers
- Send plagiarism report to all co-authors

### Step 5: Submit Paper and Copyright
- Submit paper and copyright file per conference/journal requirements
- Double-check all submission requirements

### Step 6: Notify All Co-authors
- Send final submitted camera-ready AND copyright form to ALL co-authors
- This is non-negotiable

---

## FORMATTING CHECKLIST

- [ ] Remove orphans and widows (single lines at top/bottom of pages)
- [ ] Remove any content between columns or outside page boundaries
- [ ] Respect page limits strictly
  - Some margin-reducing LaTeX commands (e.g., `\vspace`, `\setlength`) may be explicitly forbidden
  - Check if acknowledgements count toward the page limit
- [ ] Check whether page numbers should be removed or added
- [ ] Add back author identities if the paper was previously anonymous (double-blind)
- [ ] Format large numbers with commas: 1000000 -> 1,000,000
- [ ] Appendices: usually NOT allowed in camera-ready
  - Put full version on arXiv and add: "The complete version is available at [arXiv link]"

---

## ACKNOWLEDGEMENTS

- **ALWAYS ask your supervisor to fill in funding acknowledgements**
- "No ack no claim" -- without acknowledgement, you cannot claim funding for conference travel
- Typical format:
  ```
  This research is supported by [Grant Agency] under [Grant Number] and [Collaborator/Program].
  ```

---

## REFERENCES CHECKLIST

- [ ] Expand "et al." back to **full author lists** in camera-ready
- [ ] Conference papers: abbreviated format (e.g., "In SIGMOD (2019)")
- [ ] Journal papers: full journal names (e.g., "IEEE Transactions on Parallel and Distributed Systems")
- [ ] Conference/journal names consistent throughout (e.g., always "NeurIPS" not mixing "NIPS" and "NeurIPS")
- [ ] Include year for all references
- [ ] All URL links accessible and not broken
- [ ] Update arXiv preprints to published venue versions if they have since been accepted
- [ ] Reference format matches the target venue's requirements

---

## PDF REQUIREMENTS

Some conferences require:
- PDF/A format or embedded fonts
- Use Adobe Acrobat DC or online tools (pdf.online/pdf-to-pdfa) for conversion
- Check with conference requirements

---

## CRITICAL DON'Ts (Research Integrity Violations)

These are NOT minor issues -- they are research integrity violations:

1. **NEVER add irrelevant references.** If someone asks you to cite their papers, consult your supervisor first.
2. **NEVER make non-trivial changes** (beyond typos) without notifying all co-authors.
3. **NEVER change the author list** without agreement of ALL co-authors AND PC chairs.
4. **NEVER miss the camera-ready deadline.**
5. **NEVER ask others to cite your paper** at the last minute. Instead, increase visibility through talks, open-source systems, and open datasets. Citations should come naturally from good work.
6. **Do not upset reviewers** in your revisions -- you may meet them at conferences or they could be future employers/collaborators.

---

## OUTPUT FORMAT

If reviewing a paper file, output:

### Camera-Ready Readiness Report

**Formatting Issues Found:**
[List of specific formatting issues with locations]

**Reference Issues Found:**
[List of reference formatting problems]

**Potential Plagiarism Risks:**
[Any passages that look like they might be too similar to common phrasing]

**Missing Elements:**
[Acknowledgements, author info, etc.]

**Checklist Status:**
[Mark each checklist item as PASS/FAIL/CANNOT CHECK]

**Recommended Actions (Priority Order):**
1. [Most critical action]
2. [Next action]
...

**Reminder:** Have you sent this to ALL co-authors with at least 1 week before deadline?
