# Render research figures

Use the bundled [figure.py](figure.py) with Python 3.10+ and [requirements.txt](requirements.txt). In Claude Code set `FIG` to the skill directory shown in the invocation. From the OpenBS repo root the equivalent setup is

```bash
FIG=plugins/openbs/skills/openbs-figure
python3 -m venv .venv
.venv/bin/python -m pip install -r "$FIG/requirements.txt"
.venv/bin/python "$FIG/figure.py" list
```

Reuse an existing compatible interpreter if available. All commands below use `python` from that environment. Give each render a fresh directory. Example data and built-in diagrams are illustrative. For an actual paper, replace them with the author's data or a checked description of the system.

## From a CSV

Use UTF-8 CSV with unique headings. The first column identifies the x value, workload or trial. Other selected columns contain measurements in the same unit. Select explicitly when the file contains metadata. For a long table, `--series` pivots methods into columns without averaging. Require a complete, finite rectangular comparison. Preserve the original logs and document any exclusions or aggregation before plotting.

```bash
# Wide columns: Load,CPU,GPU
python "$FIG/figure.py" render auto --csv results.csv --x Load --y CPU GPU \
  --ylabel 'p99 latency (ms)' --variants 4 --strict --out figures/load

# Long columns: load,method,p99
python "$FIG/figure.py" render line --csv traces.csv --x load --series method --y p99 \
  --ylabel 'p99 latency (ms)' --width 3.35 --out figures/trace

# Components must be non-overlapping parts of the same measured total.
python "$FIG/figure.py" render motivation --csv phases.csv --x Workload --y Queue Transfer Compute \
  --ylabel 'Latency (ms)' --out figures/motivation
```

`auto` selects a trend for numeric x values and grouped bars for categorical labels, switching to horizontal bars for long labels. Override this for numeric IDs, nominal data and specialized statistics. Trends sort numeric x and preserve real spacing. A line suggests continuity. Use scatter for isolated observations. Never sum component percentiles to infer end-to-end p99.

## Template picker

Each row below is a compatible group. `--variants N` starts with the named view and adds peers from the row, up to its length. Choose views whose assumptions match the data. The four plot sheets below illustrate all 46 data views using synthetic observations.

| Purpose | Templates | Input semantics |
|---|---|---|
| Trend | `line`, `scatter`, `step`, `line-panels` | Series are methods. Steps hold the previous measurement until the next x. |
| Category comparison | `grouped-bar`, `horizontal-bar`, `lollipop`, `value-table` | One row per category. |
| Breakdown | `stacked-bar`, `stacked-area`, `stacked-horizontal` | Nonnegative additive components. |
| Composition | `percent-bar`, `percent-area`, `percent-horizontal` | Divide by the positive row total. |
| Paired comparison | `dumbbell`, `slope`, `paired-bars`, `paired-points` | Two matched series. Mirrored bars require nonnegative measurements. |
| Distribution | `box`, `strip`, `violin`, `ecdf` | One row per trial. Density needs variation. |
| Sample SD | `mean-sd`, `ribbon-sd`, `mean-panels` | Columns are replicates of the **same** method, n ≥ 2. Uses n − 1. |
| Extrema | `range`, `ribbon-range`, `range-panels` | Mean and min–max across replicates. |
| Quartiles | `median-iqr`, `ribbon-iqr`, `median-panels` | Median and 25th–75th percentiles across replicates. |

The following specialized views have a single layout to preserve the chosen analysis.

- `motivation` pairs the absolute breakdown with shares. `slo` adds a measured-unit threshold via `--target 100`. Report unobserved crossings as estimates if interpolated separately.
- `log-x`, `log-y` and `log-log` require positive values on logged axes. `survival` plots the fraction strictly above x. `histogram` uses common bins.
- `speedup` divides positive baseline time by candidate time. `delta` and `residual` subtract the first column from the second. `parity` compares the same units to the identity line. Use `--y baseline candidate` to pin the order.
- `geomean` appends a geometric mean of positive input ratios. `rank` sorts on the last column. `heatmap` uses one color range across cells. `waterfall` takes **one column of successive totals** and computes adjacent differences.

Browse [trends and bars](assets/gallery/plots-1.png), [pairs and distributions](assets/gallery/plots-2.png), [uncertainty and scaling](assets/gallery/plots-3.png) and [diagnostics and ratios](assets/gallery/plots-4.png). For a labeled mock-up run `render line --demo --out demo`. `example line` prints synthetic CSV for schema inspection.

## From a system description

Choose an example from [architectures](assets/gallery/diagrams-1.png) or [pipelines and teasers](assets/gallery/diagrams-2.png). Read its JSON with `example NAME`, replace the nodes and connections with the actual design and save a project-local spec. Each template supports four views. A command without `--spec` renders the built-in illustration.

```bash
python "$FIG/figure.py" example dual-tower
python "$FIG/figure.py" render dual-tower --spec towers.json --variants 4 --out figures/towers
python "$FIG/figure.py" render kv-migration --layout route --out figures/move
```

For a [Chinese RAG example](assets/rag-zh.png), edit the [sample JSON](assets/rag-zh.json) or run

```bash
python "$FIG/figure.py" render retrieval --spec "$FIG/assets/rag-zh.json" --variants 3 --out figures/rag
```

For layered diagrams use `flow`, `vertical`, `compact` or `stacked`. Supply ranks of `kind:label` strings. Indices start at zero, counting each rank in order. An explicit list of directed edges overrides adjacent fan-in, fan-out or matched pairs. Keep bypass endpoints at exposed rank boundaries. Verify route semantics, especially crossings. With long labels, increase width, abbreviate consistently or change orientation.

```json
{
  "layers": [
    ["data:Query", "data:Document"],
    ["model:Encoder A", "model:Encoder B"],
    ["mul:Similarity"]
  ],
  "edges": [[0, 2], [1, 3], [2, 4], [3, 4]]
}
```

The [glyph library](diagrams.py) supports `cpu gpu memory tensor queue data cache model op route add mul block`. For gate-level precision use [arch_primitives.py](arch_primitives.py) and the datapath rules in [SKILL.md](SKILL.md). A high-level graph does not encode clock cycles or bus widths.

The [KV example](assets/kv-migration.png) has `states`, `route`, `residency` and `sequence` views. It models one page moving between named banks with unique page IDs, `null` free slots and a zero-based destination `slot`. It assumes the old copy is released. If the actual mechanism replicates or evicts pages, adapt the state transition in the source before drawing.

## Verify and revise

- Open `preview.png` for multiple views, then check the chosen PNG and PDF at the intended width. Inspect arrow paths, uncertainty, legend/data occlusion and the actual paper placement. Numerical checks cannot establish these.
- Read `checks.json` for rendered text overlap, out-of-frame text, label fit and horizontal centering in tagged boxes, font tiers and smallest print size. `--width` controls canvas inches, `--placed-width` models downstream scaling and `--min-font` defaults to 7.5 pt. `--strict` returns status 1 on warnings and keeps the output for diagnosis. Invalid input returns 2.
- Keep the PDF, editable-text SVG and PNG together with `figure.json`, normalized `values.csv` for charts, `source/` and `redraw.py`. Edit the JSON, CSV or Python and run `python figures/load/redraw.py figures/load-v2`. This works independently of OpenBS with the dependencies in `source/requirements.txt`. The package includes selected measurements. Review them before sharing.
- For Chinese text install a suitable CJK font if unavailable. Inspect the PDF for missing glyphs. To regenerate all synthetic contact sheets use `python "$FIG/figure.py" gallery --out gallery`.
