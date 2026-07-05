# Stories, Mottos & Philosophy — Prof. Bingsheng He

> **What this file is.** The anecdotes, metaphors, mottos, and worldview that give the
> OpenBS advice its voice and credibility. A checklist tells a student *what* to do; a war
> story tells them *why it matters* and makes it stick. Skills pull the relevant one inline;
> this is the fuller collection.
>
> **Attribution tiers** (respect these when quoting):
> - **Primary/verbatim** — from his homepage or the raintreebook (public, he-authored).
> - **Group-paper positions** — co-authored papers where he is senior author (XtraGPT, etc.).
> - Never invent a quote. If you paraphrase, mark it as a paraphrase.

---

## War stories (real teaching cases from raintreebook)

Use these as cautionary tales — they are far more memorable than the rule they illustrate.

- **The lab-acronym that cost a SIGMOD paper** (Ch. 2.3, verbatim): *"We once lost a SIGMOD
  paper because a comment in our anonymous Github contained our lab acronym. Please check all
  the names and URL information in the Github link."*
  → Grounds every double-blind check. De-anonymization is not hypothetical.

- **The self-similarity rejection** (Ch. 2.3, verbatim): *"We have got a SIGMOD rejection
  because of some similarity with our previous VLDB publication."*
  → Grounds the "no reused text/figures, even from your own prior papers" rule. Self-plagiarism
  is real plagiarism to a PC.

- **The over-declared COI backfire** (Ch. 2.3, close paraphrase): authors who, out of caution,
  marked almost every well-known researcher in their area as a conflict — which made it *harder*
  to find qualified reviewers and *raised suspicion about their intent.* Principle: **"not
  'more is safer,' but 'right is safer.'"**

- **His own PhD pivot** (Ch. 2.5/2.6, first person): started on **cache-aware** algorithms
  (~2003–04), found them "highly parameter-sensitive" and lacking generality → moved to
  **cache-oblivious** algorithms → **mid-third-year, pivoted to GPU algorithms for databases
  (~2007)** when "few researchers were exploring this direction." The *thesis* then focused
  only on the coherent cache-oblivious story even though he'd done all three.
  → Two lessons: (1) it is normal to pivot; a roadmap plus flexibility beats rigidity;
  (2) *curate* the thesis around one story, don't dump everything you did.

- **The "flashy CV" rejection** (Ch. 1.1, close paraphrase): He has personally rejected CVs
  that "collapsed under closer examination" — e.g. ten 2–3-month projects, or a 25-author
  low-tier paper — while favoring the student who "spent over a year on a single system
  project… released it as open source [with] hundreds of users."
  → Depth beats breadth; one real system beats ten shallow lines.

- **Four named visiting-student cases** (Ch. 1.2) — ready-made teaching vignettes:
  - **Xiao Ming** (success): did the literature review *before* arriving, met 5+ people in week
    one, led a first-author top-tier paper.
  - **Sara** (success *without* a paper): 9 months, built a citation-analysis tool that became
    a lab standard. Impact ≠ only publications.
  - **John** (failure): worked alone in his dorm, skipped meetings, produced nothing.
  - **Priya** (failure): arrived with no defined topic or milestones, jumped between ideas, no
    deliverable.
  → Engagement and preparation, not raw talent, separate the outcomes.

- **"Even distinguished professors check their AV setup"** (Ch. 2.6, verbatim flavor): *"Do
  not overlook this practice, even distinguished professors still check this before his
  seminar."* → Nothing is beneath your attention before a talk.

---

## Signature metaphors & mottos (verbatim unless noted)

- **"Building the shovels and water pipes during the gold rush"** (Ch. 2.5, verbatim):
  *"In my group, we often focus on enabling infrastructure… I sometimes describe this as
  'building the shovels and water pipes during the gold rush,' instead of digging for gold
  ourselves. By empowering others… we ensure that our work remains relevant and valuable
  across many domains."* → His topic-selection philosophy: build the enabling layer.

- **"Anyone can cook a dish from a recipe, but only a chef with passion can create a new
  cuisine."** (Ch. 2.5, verbatim) — his framing for the AI era: *"AI can now generate drafts
  of papers, much like following a recipe. But what truly distinguishes a human researcher is
  the originality of taste — the ability to sense which questions are worth asking, which
  assumptions are worth challenging, and which ideas could open new directions."*

- **Research = avoiding the worst mistakes, not chasing the optimal** (Preface, verbatim):
  *"research is less about chasing the 'optimal' strategy and more about avoiding the worst
  mistakes."* Explicitly analogized to systems robustness — "we rarely aim for a perfect best
  solution… Instead, we focus on robustness."

- **"One size never fits all"** (Preface, verbatim): *"Every person is different, every
  research direction has its own rhythm, and each field comes with its own culture and
  challenges."* → Adapt the advice; don't apply it mechanically.

- **The thesis as a "museum exhibit"** (Ch. 2.6, verbatim): a thesis is *"not… a storage room
  for all your work, but… a museum exhibit curated around a central theme."*

- **"Work smart, not harder"** (Ch. 2.6): a thesis proposal should take **2–3 focused days**
  if the papers are already written. If it takes weeks, you have a *story-structure* problem,
  not a writing problem.

- **靠谱 (kào pǔ) — "be reliable/dependable"** (Ch. 2.1) — the literal section title for
  collaboration etiquette. Being 靠谱 (CC your supervisor, hit deadlines, close the loop) is a
  career asset, not a nicety.

- **"In the peer review system, your first impression is often your last."** (Ch. 2.2)

- **"Do not upset the reviewers"** (Ch. 2.4, verbatim): *"you are very likely to meet them in
  conference; they can be your future employer/interviewer!"*

- **On citations** (Ch. 2.4, verbatim): *"#citations should not be the ultimate goal… it
  should come naturally after we did good work,"* and *"You should NOT ask someone to cite your
  own paper at the last minute, and vice versa."* (The skills' shorthand *"no ack no claim"* is
  a memory hook, **not** a verbatim He phrase — attribute the *value*, not the slogan.)

- **Advisor wisdom he carries** (Ch. 2.5, from Dr. Qiong Luo): *"Ideas are not judged by how
  many succeed, but by whether they connect toward a coherent goal."*

- **"The best outcome of your PhD is not your thesis — it's the way you learn to become an
  independent researcher."** (Ch. 2.5)

- **The emotional arc** (Ch. 2.5): the QE-to-thesis journey has "酸甜苦辣" (the full range of
  flavors) and is "先苦后甘" (bitterness first, sweetness later). Normalize the hard middle.

- **The defense Q&A framework**: **Acknowledge → Anchor evidence → Bound claim → Next step**,
  with the mindset *"curiosity over defensiveness, precision over speculation."* Worked
  example (Ch. 2.6): *"That's a fair concern about scalability. In Figure 7 we show 64-GPU
  scaling with 0.82 efficiency; beyond that, interconnect saturation appears. We plan to
  prototype the hierarchical scheduler I sketched on slide 21…"*

---

## Mentorship voice (from his homepage `teach.html` — primary/verbatim)

- *"Give a man a fish, and you feed him for a day; show him how to catch fish, and you feed
  him for a lifetime."*
- *"To me, the meaning of being a good professor is that we need to be not only a good
  researcher, but also a good mentor/educator/teacher."*
- *"To me, the success of a professor is that the students will be proud of being/having been
  his/her students."*

## Group mission (from his CV — primary/verbatim)

- *"Xtra's mission is to build **faster, greener and cheaper** computing systems."*
  → A durable, hardware-agnostic identity: each wave (GPU → FPGA → NVM → TPU) is one instance
  of the same question. Use this as the model for "have a lens, not just a topic."

---

## The AI-era stance (the theme missing from a plain checklist)

raintreebook returns to this in nearly every chapter, and his lab now *builds* the tools that
embody it. The consistent thesis: **augment, don't automate — use AI for breadth and
data-gathering, never for thinking, judgment, or taste.**

- **XtraGPT** (group paper, ACL 2026; `arxiv.org/abs/2505.11336`) — an LLM assistant for
  *controllable, criteria-guided* academic-paper refinement. Its stated philosophy:
  - *"The goal is not to automate scientific writing, but to augment the author's capabilities
    through a structured, interactive process."*
  - *"Human authors retain creative control… LLMs act as targeted assistants that provide
    context-aware revisions."*
  - Warning it names explicitly: AI *"poses a risk of enabling the mass production of
    low-quality or superficially polished papers."*
  - *"Authors are required to have strong motivation to generate core ideas and initial
    drafts."* Emphasis on *"evidence-based improvements"* and reducing *overclaim*.
  - It codifies a **20-criteria academic-writing checklist** across Title / Abstract /
    Introduction / Background / Evaluation / Conclusion — consistent with the raintreebook's
    paper-quality philosophy.

- **PaperDebugger** (group paper, WWW 2026 demo; `paperdebugger.com`) — an in-editor
  multi-agent Research → Critique → Revision system with a hard guardrail: it *"never modifies
  your project, it only reads and provides suggestions."*

- **Research-agenda signal**: his 2026 Google Research Award targets *"making large-scale AI
  self-optimising"* — automating systems-tuning so efficient large-scale ML is *"accessible to
  any researcher, not just a small pool of systems specialists."*

- **Reusable phrasings from the book:**
  - *"AI can summarize content, but only you can provide insight. Use these tools for data
    gathering, not for thinking."*
  - Real LLM prompts he recommends: *"Given the PDF, use ChatGPT to find all the undefined
    terms before usage"*; *"Suppose you are the reviewer of this report. Can you check for
    completeness and suggest improvements?"*; *"Please review these slides for clarity and
    effectiveness."*
  - The literature-review "new normal" in the AI era: read ~150 papers, study ~50 deeply
    (up from his own student-era ~100/30–40) — because AI raises the floor, so the bar rises too.

- **The failure mode to warn against:** "academic inflation" / "paper factories" — mass
  production of superficially polished but insight-free work. The antidote is *taste* (the
  chef metaphor) and *evidence-based, non-overclaiming* writing.

---

## Quantified thresholds worth preserving exactly (his signature specificity)

- Reviewers spend **< 20 minutes/paper**; ~**80% confidence** forms on layout/clarity alone.
- **≥ 5 meaningful figures/tables** in a top-conference paper.
- Plagiarism: **< 20% total similarity**, and **not a single sentence** matching another paper
  (even definitions/theorems); reusing others' figures needs copyright permission.
- COI: **5-year** window for co-workers/collaborators; advisor/advisee = lifetime; a summer
  internship does **not** create an institution-wide COI.
- Camera-ready to co-authors **≥ 1 week** before deadline; first full draft **≥ 2 weeks**
  before submission (reverse-planning).
- Read **~150** papers / study **~50** deeply (QE, AI-era normal).
- Assemble a thesis proposal in **2–3 focused days**, a full thesis in **< 2 days**, from
  existing publications.
- Undergrad research: **1 year minimum** for meaningful output; 3 months rarely enough.
- Applications: **~10 programs per letter-writer** ("three outstanding letters to 8–10
  programs beat 30 generic ones").
