# OpenBS

Best Skills from Prof. Bingsheng He's daily research experience — packaged as a [Claude Code](https://docs.anthropic.com/en/docs/claude-code) plugin.

## Skills Included

| Skill | Description |
|-------|-------------|
| `/openbs-idea` | Research ideation, PhD Year 1 survival guide, reading strategies, and building good habits |
| `/openbs-review` | Review paper drafts using Prof. He's quality checklist, 5-figure rule, and 28-point pre-submission checklist |
| `/openbs-rebuttal` | Write conference paper rebuttals with structured response strategies |
| `/openbs-camera-ready` | Camera-ready preparation: plagiarism checks, formatting, references, and integrity guidelines |
| `/openbs-thesis` | Guide QE reports, Thesis Proposals, and Final Theses |
| `/openbs-presentation` | Prepare conference talks, seminars, thesis defenses, and posters |
| `/openbs-conference` | Conference attendance prep with the 5-5-5 networking framework |
| `/openbs-collaboration` | Research collaboration, industry partnerships, and intern management |
| `/openbs-job-search` | Academic job search: applications, statements, job talks, interviews, and negotiation |
| `/openbs-broader-impact` | Write Broader Impact sections for NeurIPS and other venues |

## Installation

### From GitHub (recommended)

1. Add the marketplace:

```
/plugin marketplace add medusa-compute/OpenBS
```

2. Install the plugin:

```
/plugin install openbs@openbs
```

### Local development

Clone the repo and load the plugin directly:

```bash
git clone https://github.com/medusa-compute/OpenBS.git
claude --plugin-dir ./OpenBS/plugins/openbs
```

## Usage

Once installed, invoke any skill with its slash command:

```
/openbs-review path/to/paper.pdf
/openbs-idea topic:idea machine-learning
/openbs-rebuttal path/to/reviews.txt
/openbs-presentation talk "GPU-accelerated graph processing"
/openbs-thesis qe "distributed systems"
```

Skills also activate automatically when Claude detects relevant context in your conversation.

## License

MIT
