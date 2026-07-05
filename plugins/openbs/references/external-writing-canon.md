# External Paper-Writing Canon — Consolidated, Verified Checklists

> **What this file is.** A deduplicated, ready-to-use distillation of the most respected
> *external* community guidance on writing CS/ML research papers, organized by writing stage.
> Every item is concrete and checkable, and is tagged with its source. This complements (does
> not duplicate) Prof. Bingsheng He's own materials (raintreebook Ch. 2.2 quality checklist,
> the 28-point pre-submission list, the 5-figure rule, CameraReadyChecker, XtraGPT) — those
> live elsewhere in this plugin.
>
> **Verification.** Items were extracted from primary/author-authored sources and quoted or
> closely paraphrased. Anything not verifiable against a primary source is explicitly flagged
> `[FLAG]`. Quotation marks indicate verbatim text from the source.

---

## Source key (canonical URLs)

- **SPJ** — Simon Peyton Jones, *How to write a great research paper* (Microsoft Research slide deck).
  https://www.microsoft.com/en-us/research/uploads/prod/2016/07/How-to-write-a-great-research-paper.pdf ·
  https://simon.peytonjones.org/great-research-paper/
- **Whitesides** — George M. Whitesides, *Whitesides' Group: Writing a Paper*, Adv. Mater. 2004, 16(15), 1375–1377, doi 10.1002/adma.200400767
  https://advanced.onlinelibrary.wiley.com/doi/10.1002/adma.200400767 ·
  author companion talk (verbatim source used): https://www.epfl.ch/labs/lsci/wp-content/uploads/2023/01/Whitesides-ACS-Writing-a-Scientific-Paper.pdf
- **Widom** — Jennifer Widom, *Tips for Writing Technical Papers* (Stanford).
  https://cs.stanford.edu/people/widom/paper-writing.html
- **Ernst** — Michael Ernst, *How to write a technical paper* (UW).
  https://homes.cs.washington.edu/~mernst/advice/write-technical-paper.html
- **Levin & Redell** — *An Evaluation of the Ninth SOSP Submissions, or How (and How Not) to Write a Good Systems Paper*, ACM SIGOPS OSR 17(3), 1983.
  reprint: https://pages.cs.wisc.edu/~remzi/Classes/736/Spring2000/Papers/sosp.html · DOI: https://dl.acm.org/doi/10.1145/378267.378283
- **K&M** — Kording & Mensh, *Ten simple rules for structuring papers*, PLOS Comput. Biol. 2016, doi 10.1371/journal.pcbi.1005619.
  https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005619
- **Heilmeier** — The Heilmeier Catechism (DARPA). https://www.darpa.mil/about/heilmeier-catechism
- **NeurIPS-CL** — NeurIPS Paper Checklist. https://neurips.cc/public/guides/PaperChecklist
- **NeurIPS-RG** — NeurIPS 2025 Reviewer Guidelines. https://neurips.cc/Conferences/2025/ReviewerGuidelines
- **OSDI** — OSDI '26 Call for Papers. https://www.usenix.org/conference/osdi26/call-for-papers
- **Beck** — Kent Beck, *How to Get a Paper Accepted at OOPSLA*. https://plg.uwaterloo.ca/~migod/research/beckOOPSLA.html
- **Olson/ABT** — Randy Olson, *Houston, We Have a Narrative* (2015). https://abtnarrative.com/  `[FLAG: template wording attested via secondary sources; Olson's own site had a TLS error]`
- **Story Spine** — Kenn Adams. https://www.aerogrammestudio.com/2013/03/22/the-story-spine-pixars-4th-rule-of-storytelling/
- **Swales/CARS** — John M. Swales, *Genre Analysis* (1990). https://libguides.usc.edu/writingguide/CARS

---

## (a) Before writing / problem framing

- **Write first, don't wait.** Reject "Idea → research → write"; adopt "Idea → *write paper* → do research." "Writing papers is a primary mechanism for *doing* research (not just for *reporting* it)." "Writing the paper is how you develop the idea in the first place." — SPJ
- **The paper is the research; use writing to manage it.** "Writing is/should be an integral part of research, not a separate activity." "*Do NOT do the research, then write the paper! Use the writing to manage the research.*" — Whitesides
- **Write the paper (at least the intro/outline) while doing the research**, not after. — Widom, Ernst, Levin & Redell (all converge)
- **One idea per paper.** "Your paper should have just one 'ping': one clear, sharp idea." "If you have lots of ideas, write lots of papers." You may not know the ping when you start "but you must know when you finish." — SPJ
- **State the single main message; everything must serve it.** "The goal of writing a paper is to change people's behavior." "Everything in your paper that does not support your main point distracts from it." — Ernst
- **Be able to state the new idea in one paragraph.** If you can't, the contribution isn't clear enough. — Levin & Redell
- **Answer "Who cares?" before you start (the Saalfeld Criterion).** "Assume you have all the money you want... Assume your research goes better than you could have expected. Who cares? Don't confuse 'fundamental' and 'useless'." — Whitesides
- **Run the Heilmeier Catechism on the project** (see group (f) for the full verbatim list) — especially "articulate your objectives using absolutely no jargon" and "Who cares? ... what difference will it make?" — Heilmeier
- **Convey a *reusable* idea.** "You want to infect the mind of your reader with your idea, like a virus." — SPJ
- **Don't be intimidated.** "Write a paper, and give a talk, about any idea, no matter how weedy and insignificant it may seem to you." — SPJ

---

## (b) Structure & outline

- **Outline first, and grow the outline into the paper.** "As soon as there is *real* result, make an outline." Progression: "Tentative outline → Outline → Working paper → Submitted manuscript is a continuous process." "First: ideas. Then: organization." — Whitesides
- **Top-down outline expansion.** One sentence for the paper → one per section → one per subsection → one per paragraph. — Ernst
- **Write the abstract early (before the outline even).** "It helps to write the abstract before the paper (despite tradition) and even the outline, since it focusses your attention on the main ideas." — Levin & Redell. *(Contrast: SPJ and Whitesides write the abstract last. Both camps are legitimate; the point is the abstract forces clarity.)*
- **Tell a story — the canonical narrative arc:** Here is a problem → It's an interesting problem → It's an unsolved problem → Here is my idea → My idea works (details, data) → Here's how it compares to others. — SPJ
- **Stick to Context-Content-Conclusion (CCC) at every scale.** Whole paper: intro = context, results = content, discussion = conclusion. Paragraph: first sentence = topic/context, body = novel content, last sentence = conclusion to remember. Deviating from CCC "often leads to papers that are hard to read." — K&M (Rule 3)
- **Optimize logical flow: avoid zig-zag, use parallelism.** Present concepts in a consistent order; don't jump back and forth. — K&M (Rule 4)
- **Give away the punchline; don't bury the lede.** "A technical paper is not a joke or a mystery novel." "The reader should not encounter any surprises, only deeper explanations." — Ernst
- **The contribution must land by ~page 3.** "A clear new important technical contribution should have been articulated by the time the reader finishes page 3." — Widom
- **Every section should tell a story of the *results*, not the *chronology* of discovery.** — Widom
- **Systems-paper reality check (structure of evidence, not fixed section order):** state up front whether the system is *real or hypothetical*; include *initial experience* in the closing sections; *state and restate assumptions*. `[FLAG: the widely-cited "fixed section order (abstract→intro→related→design→eval→conclusion)" is NOT actually prescribed by Levin & Redell — they give evaluative questions, not an ordering.]` — Levin & Redell
- **Whitesides' template** (annotated): Title; Authors; (Abstract — "for abstracting services"); Introduction ("Crucial in understanding 'why?'"); (Experimental Design); Results and Discussion; Conclusions; Experimental Section; (Acknowledgments); References; Supplemental Material. — Whitesides
- **SPJ conference-paper skeleton (with reader attrition):** Title (1000 readers) · Abstract, 4 sentences (100) · Introduction, 1 page (100) · The problem, 1 page (10) · My idea, 2 pages (10) · The details, 5 pages (3) · Related work, 1–2 pages (10) · Conclusions/further work, 0.5 page. — SPJ
- **Ten Simple Rules for structuring papers (verbatim rule titles):** — K&M
  1. Focus your paper on a central contribution, which you communicate in the title
  2. Write for flesh-and-blood human beings who do not know your work
  3. Stick to the context-content-conclusion (C-C-C) scheme
  4. Optimize your logical flow by avoiding zig-zag and using parallelism
  5. Tell a complete story in the abstract
  6. Communicate why the paper matters in the introduction
  7. Deliver the results as a sequence of statements, supported by figures, that connect logically to support the central contribution
  8. Discuss how the gap was filled, the limitations of the interpretation, and the relevance to the field
  9. Allocate time where it matters: Title, abstract, figures, and outlining
  10. Get feedback to reduce, reuse, and recycle the story

---

## (c) Per-section

### Abstract

- **SPJ / Kent Beck 4-sentence abstract:** (1) State the problem; (2) Say why it's an interesting problem; (3) Say what your solution achieves; (4) Say what follows from your solution. — SPJ (credited to Beck). Beck's own literal wording: (1) "states the problem"; (2) "why the problem is a problem"; (3) "my startling sentence"; (4) "the implication of my startling sentence." — Beck
- **Abstract = a complete story in CCC form.** Sentence-by-sentence template: [broad-field context] → [narrow down to the specific gap/open question] → ["Here we…" method] → [results — "the meat"] → [conclusion interpreting results + broader significance]. "The context must communicate to the reader what gap the paper will fill." — K&M (Rule 5)
- **Content:** state the problem, your approach and solution, and your main contributions; minimal background. Don't repeat abstract text verbatim later. — Widom
- **Not a table of contents.** The abstract must communicate the main *ideas*, not be a "prose table of contents." — Levin & Redell
- **Role in Whitesides' template:** primarily "for abstracting services" (discoverability/indexing). — Whitesides
- **When to write it:** SPJ & Whitesides — last; Levin & Redell — first. (Pick one; both force clarity.)

### Introduction

- **One page. Do two things only:** (1) Describe the problem; (2) State your contributions. "…and that is all. ONE PAGE!" — SPJ
- **Use an example to introduce the problem** — concrete example before the general case. — SPJ
- **Widom's 5-point intro (it's the most important section; referees often decide by its end):** (1) What is the problem? (2) Why is it interesting/important? (3) Why is it hard (why do naive approaches fail)? (4) Why hasn't it been solved before (what's wrong with prior work)? (5) What are the key components of your approach and results? End with a bulleted "Summary of Contributions" pointing to sections. — Widom
- **Communicate why the paper matters in the introduction.** — K&M (Rule 6)
- **Contributions:** write the list *first*; it drives the whole paper. Bulleted list — "Do not leave the reader to guess what your contributions are!" Make each contribution *refutable* (e.g., "We prove the type system is sound (Section 4)," not "It is really cool"). — SPJ
- **Forward-reference, don't do a "rest of this paper" paragraph.** Instead of "Section 2… Section 3…," forward-reference each important part from the narrative. Each intro claim must have identified supporting evidence, forward-referenced. — SPJ
- **Whitesides' first paragraph:** (1) What you did (principal result); (2) Why (motivation); (3) Who cares (importance). Then problem statement, prior work, approach, principal results. — Whitesides
- **Swales CARS model (Create A Research Space) — the 3-move intro:** — Swales
  - **Move 1 — Establish a territory:** claim centrality/importance; make topic generalizations; review prior research.
  - **Move 2 — Establish a niche:** counter-claim, OR indicate a gap, OR raise a question, OR continue a tradition.
  - **Move 3 — Occupy the niche:** outline purposes / announce present research; announce principal findings; indicate article structure. `[FLAG: what teaching materials call the "5-move intro" is a simplification/expansion of this same 3-move Swales scheme.]`

### Related work

- **Related work comes LATER, not right after the intro.** SPJ marks "related work after intro" with a red "NO!" Reasons: (1) the reader knows nothing yet, so compressed tradeoffs are "absolutely incomprehensible" ("I feel stupid"); (2) "describing alternative approaches gets between the reader and your idea" ("I feel tired"). — SPJ. Ernst agrees: placing it first "makes your work look derivative" — usually best at the end, *unless* your work is a small variation on one prior piece. — Ernst
- **Placement nuance:** near the beginning if short or needed defensively; near the end if it needs the technical context first. — Widom
- **Compare and contrast — don't list.** Don't give one sentence per paper; explain how your work *differs* and what common themes exist. — Ernst. Comparisons must be explicit, not "differs somewhat." — Levin & Redell
- **Be honest and generous — "credit is not like money."** "Giving credit to others does not diminish the credit you get from your paper." Reject the fallacy "to make my work look good, I have to make other people's work look bad." Be generous to the competition; acknowledge your own weaknesses. "Failing to give credit to others can kill your paper." — SPJ. "Be generous in acknowledging prior work… it was done by your referees!" — Whitesides
- **Cite only work you've actually read.** — Levin & Redell

### Method / body

- **Put readers first: convey the intuition, not the details first.** "Explain it as if you were speaking to someone using a whiteboard." "Conveying the intuition is primary, not secondary." Introduce the problem and your idea "using EXAMPLES and only then present the general case." — SPJ
- **Don't recapitulate your journey of discovery.** "This route may be soaked with your blood, but that is not interesting to the reader. Instead, choose the most direct route to the idea." — SPJ
- **State the point first, then support it; write mini-introductions for each section.** Present problem/goal and input/output before the technical approach. — Ernst
- **Use a running example; use a Preliminaries section for notation/terminology.** — Widom
- **Name every concept descriptively.** "Never use terms like 'approach 1', 'approach 2', or 'our approach'." Name a technique by *what* it does, not *how*. If you can't name it well, you probably don't understand it. Avoid acronyms. — Ernst
- **Justify design choices; state the alternatives considered and why.** Avoid "revisionist history" (arguments fashioned after the fact). — Levin & Redell

### Evaluation / results

- **Deliver results as a logical sequence supporting the central contribution.** — K&M (Rule 7)
- **Provide real evidence, not hypotheticals.** Design-only, unimplemented papers are "suspect." If implemented, show how it was used and what usage revealed. — Levin & Redell
- **Decide what to measure and what to show:** running time, sensitivity to parameters, scalability; absolute vs. naive vs. prior work vs. your own variants. — Widom
- **Report error bars / statistical significance appropriately.** — NeurIPS-CL (#7)
- **Put the most important results first; "leave out the history of your struggles."** "Shorter is always better… Short, short, short. Short. Clear." — Whitesides

### Conclusion / discussion

- **Discuss how the gap was filled, the limitations of your interpretation, and the relevance to the field.** — K&M (Rule 8)
- **Conclusions ≠ abstract.** "It should put the work in context, and look at it from 30,000 ft: What? Why? Who cares?… Plusses and Minuses; Comparisons with other results/methods; Significance." — Whitesides
- **Keep it short; don't repeat the abstract/intro; reference the quantitative results.** Future work in bullets; if actively pursuing it, say so to "mark your territory." — Widom
- **Spell out the lessons.** "If you didn't learn anything, it is a reasonable bet that your readers won't either." Include real initial experience, not just hypothetical future work. — Levin & Redell

---

## (d) Figures & tables

- **Figures must stand alone.** Include all needed info; write multi-sentence captions saying what the figure shows and what conclusion to draw. Never a caption like "Code example." — Ernst
- **Put figures at the top of the page.** — Ernst, Widom
- **Every table/figure/graph/algorithm on the same page as its first reference (or the next page); not buried in body text.** — Widom
- **Call everything a "figure" and number sequentially** (don't split into "table"/"graph"/"picture"). — Ernst
- **Use vector graphics, not bitmaps** (or very high-res if unavoidable). — Ernst
- **Use in-figure labels/legends** rather than sending readers to hunt in the text. — Ernst
- **Text should add insight, not regurgitate what the figure/table states more precisely.** — Ernst
- **Source-code figures: use real code (never foo/bar); highlight/bold the important parts.** — Ernst
- **Allocate time to figures — they're where readers look.** "Allocate time where it matters: Title, abstract, figures, and outlining." — K&M (Rule 9)
- **"'A picture is worth a thousand words' dramatically understates the opportunity."** Good pictures are crucial. — Whitesides

---

## (e) Language & clarity

- **Use the active voice.** "The passive voice is 'respectable' but it DEADENS your paper. Avoid it at all costs." ("We ran 34 tests," not "34 tests were run.") — SPJ. "Passive voice has no place in technical writing." — Ernst
- **Write for humans who don't know your work.** Explain jargon; don't require domain expertise. — K&M (Rule 2); NeurIPS-RG (clarity)
- **One term per concept, used consistently — "avoid elegant variation."** Don't swap synonyms; don't conflate technique/idea/method/approach. — Ernst
- **Don't use "clearly," "obviously," "trivially."** — Ernst
- **Avoid non-referential "this/that/it"** — identify the referent explicitly. — Widom
- **"that" for defining clauses, "which" for non-defining clauses.** — Widom
- **Never "for various reasons"** — state the actual reasons. **Avoid "etc."** unless the rest is completely obvious. — Widom
- **Define every variable before use, and only once.** — Widom
- **Numbers/measurements:** don't over-state precision; distinguish relative vs. absolute ("X percentage points higher," not "X% higher"); say "3 times as fast as" (not "3 times faster than"); prefer fractions to percentages. — Ernst
- **Italics are for definitions or quotes, NOT for emphasis.** — Widom
- **"Grammar and Logic are Inseparable… If it is difficult to read, the reader stops reading. It's all in Strunk and White."** — Whitesides
- **State list sizes and number them:** "There are four reasons… First… Second…" — Ernst
- **Multi-level revision pass:** each section (serves the main point?), each paragraph (single supporting point?), each sentence (single clear point?), each word (does it strengthen the point?). Repeat. — Ernst
- **Give strong visual structure** — sections, bullets, italics, laid-out code, pictures. — SPJ

---

## (f) Pre-submission / reviewer-eye

### The Heilmeier Catechism (verbatim, 8 questions) — Heilmeier
1. "What are you trying to do? Articulate your objectives using absolutely no jargon."
2. "How is it done today, and what are the limits of current practice?"
3. "What is new in your approach and why do you think it will be successful?"
4. "Who cares? If you are successful, what difference will it make?"
5. "What are the risks?"
6. "How much will it cost?"
7. "How long will it take?"
8. "What are the mid-term and final 'exams' to check for success?"
`[FLAG: the canonical DARPA list has 8 items — the "mid-term and final exams" is one combined question.]`

### Self-apply reviewer scoring dimensions — NeurIPS-RG
- **Quality:** "Is the submission technically sound? Are claims well supported (e.g., by theoretical analysis or experimental results)?"
- **Clarity:** "Is the submission clearly written? Is it well organized?"
- **Significance:** "Are the results impactful for the community? Are others (researchers or practitioners) likely to use the ideas or build on them?"
- **Originality:** "Does the work provide new insights, deepen understanding, or highlight important properties of existing methods?"
- Reviewers also complete: Summary, Strengths & Weaknesses, Questions, Limitations, Overall (6-pt), Confidence (5-pt), Ethical concerns. — NeurIPS-RG
- **Systems venues (OSDI):** judged on relevance to computer systems, potential impact on future research/practice, significance of contribution, community interest, and concise presentation ("reviewers will be encouraged to down-rank overly padded papers"). — OSDI

### Levin & Redell reviewer questions to self-apply (common rejection triggers) — Levin & Redell
- Can you state the new idea concisely (a paragraph)? What exactly is the problem? Why don't prior techniques work?
- Is the work significantly different from related work, with explicit comparisons? Have you actually read everything you cite?
- Is it implemented (real vs. hypothetical stated up front)? What did usage show?
- What have you (and the reader) learned? Are lessons spelled out; assumptions stated and restated?
- Are the results "delicately poised on a tall tower of fragile assumptions"? How sensitive to those assumptions?
- Presentation defects that sink papers: excessive forward references; sections marked "to be included in the final draft"; grammar/spelling errors; abstract that is a table of contents; describing all features "at the same level of depth" instead of concentrating on the novel ones; formal models that add no new insight; confusing effort with contribution.

### Feedback / process — SPJ, Ernst
- **Get many "friendly guinea pigs" to read it.** "Each reader can only read your paper for the first time once! So use them carefully." Tell them what you want ("I got lost here" > "typo"). — SPJ. Get feedback *sequentially*: one reader → revise → next reader. "When readers misunderstand the paper, that is always at least partly the author's fault." — Ernst
- **Send a draft to the competition:** "could you help me ensure that I describe your work fairly?" They're likely your referees anyway. — SPJ
- **Treat every review "like gold dust."** Read each criticism as a positive suggestion. "DO NOT respond 'you stupid person, I meant X'. Fix the paper so that X is apparent even to the stupidest reader." — SPJ
- **Get feedback to reduce, reuse, and recycle the story.** — K&M (Rule 10)
- **Submit only if "you are proud for the world to associate your name with the work, in its current form."** — Ernst
- **Mechanics:** always run a spell-checker ("no excuses"); keep to length/margin/font limits (no 6pt fonts, no narrowed margins); print the paper before submitting; don't name files after the conference/year — name them after content. — Widom, Ernst, SPJ

### Storytelling self-test templates
- **ABT (And, But, Therefore):** fill in `____ and ____, BUT ____, THEREFORE ____.` AND = setup/agreement; BUT = the conflict/problem; THEREFORE = consequence/resolution. Every good paper narrative should reduce to one ABT sentence. — Olson/ABT `[FLAG: template form attested via secondary sources; Olson's own site returned a TLS error.]`
- **Story Spine (Pixar/Kenn Adams):** "Once upon a time… Every day… But, one day… Because of that… Because of that… Because of that… Until finally… And, ever since then…" — Story Spine

---

## (g) Reproducibility & ethics — NeurIPS Paper Checklist (author self-checklist, verbatim/near-verbatim)

Source: NeurIPS-CL. Answer each with Yes / No / NA and justify.
1. **Claims** — "Do the main claims made in the abstract and introduction accurately reflect the paper's contributions and scope?"
2. **Limitations** — Include a separate Limitations section discussing assumptions, robustness, scope, and performance factors.
3. **Theory, Assumptions and Proofs** — "did you state the full set of assumptions of all theoretical results, and did you include complete proofs?"
4. **Experimental Result Reproducibility** — "what steps did you take to make your results reproducible or verifiable?"
5. **Open Access to Data and Code** — "did you include the code, data, and instructions needed to reproduce the main experimental results?"
6. **Experimental Setting/Details** — "did you specify all the training details (e.g., data splits, hyperparameters)?"
7. **Experiment Statistical Significance** — "Does the paper report error bars suitably and correctly defined or other appropriate information about statistical significance?"
8. **Experiments Compute Resource** — "does the paper provide sufficient information on computer resources needed?"
9. **Code of Ethics** — "Have you read the NeurIPS Code of Ethics and ensured that your research conforms to it?"
10. **Broader Impacts** — "Did you discuss potential negative societal impacts of your work?"
11. **Safeguards** — "Do you have safeguards in place for responsible release of models with high risk for misuse?"
12. **Licenses** — "If you are using existing assets, did you cite the creators and respect the license and terms of use?"
13. **Assets** — "If you are releasing new assets, did you document them and provide these details alongside the assets?"
14. **Crowdsourcing and Research with Human Subjects** — "Did you include the full text of instructions given to participants and compensation details?"
15. **IRB Approvals** — "Did you describe potential participant risks and obtain Institutional Review Board approvals, if applicable?"
16. **Declaration of LLM usage** — "Does the paper describe the usage of LLMs if it is an important, original, or non-standard component?"

---

## Corrections to common misattributions (worth teaching)

- **The "4-sentence abstract"** (state problem / why interesting / what solution achieves / what follows) is **SPJ's rendering**, which credits **Kent Beck**; Beck's literal words are "problem / why the problem is a problem / startling sentence / implication of the startling sentence." Both are legitimate; cite accordingly.
- **Levin & Redell do NOT prescribe a fixed section order.** They give evaluative *questions*. The "canonical systems-paper section ordering" often attributed to them is a later community synthesis.
- **The Heilmeier Catechism has 8 questions, not 9.**
- **Kording & Mensh Rule 9** ends "Title, abstract, figures, and **outlining**" (not "and references"); **Rule 7** is "…a sequence of statements, supported by figures, that connect logically…" (not "build on one another").
- **Swales' CARS is 3 moves**; the "5-move intro" taught in some courses is an expansion of the same scheme.
