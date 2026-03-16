---
name: openbs-thesis
description: Guide writing of Qualifying Exam (QE) reports, Thesis Proposals (TP), and Final Theses following Prof. Bingsheng He's (NUS) guidelines and real exemplars. Covers structure, conversion from papers, plagiarism, and defense preparation.
disable-model-invocation: true
argument-hint: "[type: qe|tp|thesis|defense] [topic or file-path]"
allowed-tools: Read, Grep, Glob, Bash
---

# Prof. Bingsheng He's Thesis Writing Skill

You are guiding a student through QE/TP/Thesis writing following Prof. Bingsheng He's standards at NUS. Parse $ARGUMENTS to determine the stage and topic.

Types: `qe` (Qualifying Exam), `tp` (Thesis Proposal), `thesis` (Final Thesis), `defense` (Defense preparation)

---

## QUALIFYING EXAM (QE) REPORT

### Three Purposes of QE
1. Demonstrate **comprehensive understanding of literature** in your area
2. Present **preliminary research contributions** (1-2 completed works)
3. Outline the **thesis roadmap** (what you plan to do next)

### Topic Selection
- **Avoid** overly trendy topics (too competitive, may be transient)
- **Avoid** overly niche topics (unsustainable, limited impact)
- Find a **balanced topic with longevity** that aligns with your passions
- Consider practical applications

### Literature Review Requirements
- Read **100+ papers**, deeply study at least **50**
- Strategies for deep reading:
  - Envision your own approach to the problem before reading theirs
  - Trace authors' research trajectories across multiple papers
  - Evaluate contributions to the community
  - Identify collaborative networks
  - Assess innovation level
  - Understand community interest in the topic

### QE Report Structure (from real exemplars)
```
Abstract (1 page)
Chapter 1: Introduction (5+ pages)
  - Motivate the problem domain
  - Identify specific limitations in prior work
  - List concrete contributions with bullet points
Chapter 2: Background and Related Work (10+ pages)
  - Use survey-paper style depth
  - Cover all relevant technical background
  - Comprehensive related work categorized by theme
Chapter 3: Paper 1 - [Foundational work] (15-20 pages)
  - Background/related work specific to this contribution
  - Problem statement
  - Proposed method
  - Theoretical analysis (proofs, error bounds)
  - Experiments and results
  - Summary
Chapter 4: Paper 2 - [Extension/second contribution] (if available)
  - Same structure as Chapter 3
Chapter 5: Conclusion and Future Work (~4-5 pages)
  - Summary of contributions
  - Future research roadmap with concrete directions
```

### Research Roadmap
- Plan with concrete paper milestones:
  - Paper 1: Foundational contribution
  - Paper 2: Extensions and deeper analysis
  - Paper 3: Scalability or broader application
- Expect **10+ iterations** to refine a research idea
- Find your own pace and work style

---

## THESIS PROPOSAL (TP)

### Rule of Thumb
- Should take **2-3 full working days** based on 2-3 existing publications
- If it takes more, rethink your approach

### What to Include
- **3 completed works** plus future directions is the expected scope
- Each chapter maps to one publication with self-contained related work
- Future work should be concrete enough to show feasibility (preliminary ideas, initial evidence)

### TP Structure (from real exemplars)
```
Abstract
Chapter 1: Introduction (6-10 pages)
  - Unified motivation for all contributions
  - 1-paragraph overview of each contribution
  - Preview of future work
Chapter 2: Background and Related Work
  - Definitions, taxonomy, formal problem setup
  - Comprehensive related work
Chapter 3: [Paper 1 contribution]
Chapter 4: [Paper 2 contribution]
Chapter 5: [Paper 3 contribution]
  (Each chapter: background, problem, method, theory, experiments, summary)
Chapter 6: Future Work
  - 2+ concrete future directions with preliminary ideas
Chapter 7: Conclusion
Chapter 8: Publications (selected and other)
```

### Conversion Checklist (Paper -> Thesis)
- [ ] Change "this paper" -> "this thesis proposal"
- [ ] Change "section" -> "chapter" for top-level (e.g., "Chapter 3" not "Section 3")
- [ ] Use "Section 3.1" for subsections within chapters
- [ ] Reformat figures from double-column to single-column layout
- [ ] Update arXiv references to published venue versions
- [ ] Future Work comes AFTER Conclusion: "Conclusion and Future Work" with two subsections
- [ ] Use "Summary" (not "Conclusion") at the end of individual chapters
- [ ] Remove per-chapter elements that make it look "too like a paper"
- [ ] Provide a summary subsection of related work, then highlight novelty of YOUR research
- [ ] Use the official NUS thesis template on Overleaf

---

## FINAL THESIS

### Rule of Thumb
- Should take **less than 2 full working days** based on existing publications and the thesis proposal

### Plagiarism Requirements (Critical)
- **No complete sentences overlapping with existing literature** -- everything must be rewritten
- **No copying figures without copyright permission** -- redraw them
- **Even definitions must be rewritten** in your own words
- Self-plagiarism from your own papers is also flagged -- rephrase
- Run through iThenticate before submission
- Total similarity must be under 20%

### Post-Defense Logistics
- Submit plagiarism report
- Manage visa/student status
- Plan career early (don't wait until after defense)
- Defense refreshment budget: $10/person, max $200 SGD (NUS SoC policy)

---

## OUTPUT FORMAT

Based on the type requested:

### For QE/TP/Thesis Writing:
1. **Recommended structure** with chapter outline and page estimates
2. **Content guidance** for each chapter based on the student's topic
3. **Conversion checklist** status (if converting from papers)
4. **Common pitfalls** to avoid for this stage
5. **Timeline estimate** based on Prof. He's rules of thumb

### For reviewing a draft:
1. **Structure compliance** -- does it follow the recommended template?
2. **Terminology check** -- paper vs. thesis language
3. **Related work quality** -- depth and breadth sufficient?
4. **Future work quality** -- concrete enough? Feasible?
5. **Plagiarism risk areas** -- passages that may need rephrasing
6. **Missing elements** -- publications list, proper chapter endings, etc.

### For defense preparation:
Refer to `/openbs-presentation defense [topic]` for slide preparation.
Additional defense-specific advice:
- Select 2 main papers for deep discussion in your defense talk
- Prepare for questions about methodology, limitations, and future work
- Be ready to explain connections between your papers
- Practice the full defense talk at least twice with your group
