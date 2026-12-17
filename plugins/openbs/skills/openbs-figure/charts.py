"""Data-driven paper figures. Columns are series, rows are matched observations."""

import csv
from dataclasses import dataclass
from io import StringIO

import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Rectangle
from matplotlib.ticker import LogFormatter, MaxNLocator, PercentFormatter

INK = "#162c40"
COLORS = ("#24599b", "#c14c21", "#087965", "#795092", "#b07b08", "#496973")
MARKS = ("o", "s", "^", "D", "v", "P")
HATCH = ("", "///", "\\\\\\", "...", "xx", "++")

# Alternatives only compare compatible encodings. A different statistic is an
# explicit template choice, never an incidental effect of requesting previews.
GROUPS = [
    ("line", "scatter", "step", "line-panels"),
    ("grouped-bar", "horizontal-bar", "lollipop", "value-table"),
    ("stacked-bar", "stacked-area", "stacked-horizontal"),
    ("percent-bar", "percent-area", "percent-horizontal"),
    ("dumbbell", "slope", "paired-bars", "paired-points"),
    ("box", "strip", "violin", "ecdf"),
    ("mean-sd", "ribbon-sd", "mean-panels"),
    ("range", "ribbon-range", "range-panels"),
    ("median-iqr", "ribbon-iqr", "median-panels"),
]
SINGLE = {
    "motivation": "Latency breakdown alongside each component's share",
    "log-x": "Trend on a logarithmic x axis",
    "log-y": "Trend on a logarithmic y axis",
    "log-log": "Scaling on logarithmic axes",
    "slo": "Measured observations against a target",
    "survival": "Empirical fraction strictly above a threshold",
    "histogram": "Shared-bin frequency distribution",
    "parity": "Paired measurements against the identity line",
    "residual": "Signed difference against the first column",
    "heatmap": "Matrix with cell values and a shared color scale",
    "waterfall": "Consecutive changes in measured totals",
    "speedup": "Baseline time divided by candidate time",
    "geomean": "Positive ratios with geometric means",
    "rank": "Sorted measurements with original labels",
    "delta": "Absolute difference from a matched baseline",
}
TEMPLATES = {name: name.replace("-", " ").capitalize() for group in GROUPS for name in group}
TEMPLATES.update(SINGLE)
PAIR = {*GROUPS[4], "parity", "residual", "delta", "speedup"}
SAMPLES = {*GROUPS[5], "survival", "histogram"}
INTERVAL = set().union(*GROUPS[6:])
STACKS = {*GROUPS[2], *GROUPS[3], "motivation"}


@dataclass
class Data:
    x_label: str
    labels: list
    series: list
    values: np.ndarray

    def numbers(self):
        try:
            x = np.array(self.labels, dtype=float)
        except ValueError:
            raise ValueError("numeric x values required for this chart") from None
        if not np.all(np.isfinite(x)):
            raise ValueError("x values must be finite")
        return x

    def csv_text(self):
        buf = StringIO()
        writer = csv.writer(buf, lineterminator="\n")
        writer.writerow([self.x_label, *self.series])
        for label, row in zip(self.labels, self.values):
            writer.writerow([label, *row])
        return buf.getvalue()


def read_csv(text, x=None, y=None, series=None):
    """Parse wide CSV or pivot a complete long table. Never impute or aggregate."""
    rows = csv.reader(StringIO(text.lstrip("\ufeff")), strict=True)
    header = [s.strip() for s in next(rows, [])]
    if len(header) < 2 or not all(header) or len(set(header)) != len(header):
        raise ValueError("need distinct, non-empty CSV headers and at least two columns")
    x = x or header[0]
    y = y or [key for key in header if key not in (x, series)]
    selected = [x, *y] + ([series] if series else [])
    if (
        not y
        or len(set(selected)) != len(selected)
        or not set(selected) <= set(header)
        or (series and len(y) != 1)
    ):
        raise ValueError("check column names and use exactly one --y with --series")
    records, names = {}, []
    for row in rows:
        if not row:
            continue
        if len(row) != len(header):
            raise ValueError(f"ragged CSV at line {rows.line_num}")
        item = dict(zip(header, (v.strip() for v in row)))
        key = item[x]
        if not key or (series and not item[series]):
            raise ValueError(f"blank group at line {rows.line_num}")
        bucket = records.setdefault(key, {})
        for column in y:
            name = item[series] if series else column
            if name in bucket:
                raise ValueError(
                    f"duplicate observation for {key!r}, {name!r}. Select one run or summarize explicitly"
                )
            try:
                value = float(item[column])
            except ValueError:
                raise ValueError(f"expected a number in {column!r} at line {rows.line_num}") from None
            if not np.isfinite(value):
                raise ValueError(f"non-finite value in {column!r} at line {rows.line_num}")
            if name not in names:
                names.append(name)
            bucket[name] = value
    if not records or any(len(bucket) != len(names) for bucket in records.values()):
        raise ValueError(
            "missing observations. Supply a complete table, without filling missing cells with zero"
        )
    if x in names:
        raise ValueError("series name conflicts with x header")
    return Data(x, list(records), names, np.array([[r[k] for k in names] for r in records.values()]))


def demo(name):
    """Synthetic fixture for the visual catalog only."""
    if name in SAMPLES:
        a = np.random.default_rng(137).lognormal(2, 0.33, (40, 3)) * [1, 0.8, 0.58]
        return Data("Trial", list(map(str, range(1, 41))), ["A", "B", "C"], a.round(2))
    if name in INTERVAL:
        return read_csv(
            "Size,s1,s2,s3,s4\n1,9,12,10,11\n2,14,12,11,15\n4,21,16,19,16\n8,24,22,22,19\n16,31,28,25,29"
        )
    if name == "geomean":
        return read_csv("Trace,A,B\nWeb,1.2,1.3\nSQL,0.9,1.6\nQA,1.7,1.1\nCode,1.1,1.4")
    if name == "waterfall":
        return read_csv("Stage,Time\nBase,48\nCache,31\nBatch,37\nFull,22")
    if name in PAIR or name == "rank":
        return read_csv("Trace,Base,New\nSQL,33,23\nWeb,20,26\nKV,38,20\nQA,47,22\nMix,32,25")
    return read_csv("Load,A,B,C\n1,15,12,9\n2,19,13,12\n4,22,20,15\n8,30,25,22\n16,45,32,25")


def validate(name, data, opt):
    v = data.values
    n, k = v.shape
    if name in PAIR and k != 2:
        raise ValueError(f"{name} requires two matched measurements, reference first")
    if name in INTERVAL and k < 2:
        raise ValueError("intervals require at least two replicate columns")
    if name == "waterfall" and (n < 2 or k != 1):
        raise ValueError("waterfall needs one column of successive totals and at least two rows")
    if name == "paired-bars" and (v < 0).any():
        raise ValueError("mirrored bars need nonnegative values")
    if name.endswith("-area") and n < 2:
        raise ValueError("area views require multiple x positions")
    if name not in INTERVAL and name not in ("heatmap", "value-table") and k > len(COLORS):
        raise ValueError("split this comparison into panels of at most six series")
    if name in ("speedup", "geomean", "log-y", "log-log") and (v <= 0).any():
        raise ValueError(f"{name} needs positive measurements")
    if name in STACKS and (
        (v < 0).any()
        or ((name.startswith("percent") or name == "motivation") and (v.sum(axis=1) == 0).any())
    ):
        raise ValueError("stacks require nonnegative values and shares require positive totals")
    if name == "violin" and (n < 2 or (np.ptp(v, axis=0) == 0).any()):
        raise ValueError("violin needs variation in each series")
    if name == "slo" and not np.isfinite(float(opt.get("target", "nan"))):
        raise ValueError("slo requires a finite --target")
    if name in ("log-x", "log-log") and np.any(data.numbers() <= 0):
        raise ValueError("logarithmic x requires positive values")


def domain(data, numeric=False):
    # Use true spacing for numeric trends. Categories retain the file order.
    try:
        x = data.numbers()
    except ValueError:
        if numeric:
            raise
        return np.arange(len(data.labels)), data.values, data.labels
    if len(np.unique(x)) != len(x):
        raise ValueError("x positions coincide after numeric conversion")
    order = np.argsort(x)
    return x[order], data.values[order], None


def interval(name, values):
    if "mean" in name or name.endswith("-sd"):
        center, spread = values.mean(axis=1), values.std(axis=1, ddof=1)
        return center, center - spread, center + spread, "Mean ± sample SD"
    if "range" in name:
        return values.mean(axis=1), values.min(axis=1), values.max(axis=1), "Mean and range"
    q1, med, q3 = np.quantile(values, [0.25, 0.5, 0.75], axis=1)
    return med, q1, q3, "Median and IQR"


def draw_bars(ax, v, labels, names, horizontal=False, stacked=False, dots=False):
    base = np.arange(len(v))
    width = 0.75 / (1 if stacked else len(names))
    bottoms = np.zeros(len(v))
    for i, (series, values) in enumerate(zip(names, v.T)):
        pos = base if stacked else base + (i - (len(names) - 1) / 2) * width
        color = COLORS[i]
        if dots:
            ax.vlines(pos, 0, values, lw=1.3, color=color)
            ax.scatter(pos, values, marker=MARKS[i], color=color, s=24, label=series)
        else:
            style = {
                "color": color,
                "edgecolor": "white",
                "linewidth": 0.55,
                "label": series,
                "hatch": HATCH[i],
            }
            if horizontal:
                ax.barh(pos, values, height=width, left=bottoms, **style)
            else:
                ax.bar(pos, values, width=width, bottom=bottoms, **style)
        if stacked:
            bottoms += values
    if horizontal:
        ax.set_yticks(base, labels)
        ax.invert_yaxis()
    else:
        ax.set_xticks(base, labels)
    if (v < 0).any():
        (ax.axvline if horizontal else ax.axhline)(0, color=INK, lw=0.7)


def draw_distribution(ax, name, data, unit):
    v = data.values
    n, k = v.shape
    hist = np.histogram_bin_edges(v.ravel(), bins="auto")
    for i, values in enumerate(v.T):
        color = COLORS[i]
        key = {"color": color, "label": data.series[i]}
        if name in ("ecdf", "survival"):
            xx, counts = np.unique(values, return_counts=True)
            p = np.r_[0.0, counts.cumsum() / n]
            ax.step(
                np.r_[xx[0], xx],
                1 - p if name == "survival" else p,
                where="post",
                linestyle=("-", "--", "-.", ":")[i % 4],
                **key,
            )
        elif name == "histogram":
            ax.hist(values, bins=hist, histtype="step", lw=1.6, **key)
        elif name == "box":
            ax.boxplot(
                [values],
                positions=[i],
                widths=0.52,
                patch_artist=True,
                manage_ticks=False,
                boxprops={"facecolor": color, "alpha": 0.78},
                medianprops={"color": "white", "linewidth": 1.6},
                flierprops={"marker": "o", "markersize": 3, "markeredgecolor": color},
            )
        elif name == "violin":
            parts = ax.violinplot(values, positions=[i], widths=0.72, showextrema=False)
            for body in parts["bodies"]:
                body.set_facecolor(color)
                body.set_alpha(0.5)
            ax.plot(i, np.median(values), color=INK, marker="_", ms=13)
        else:
            jitter = np.random.default_rng(i).uniform(-0.19, 0.19, n)
            ax.scatter(i + jitter, values, s=12, color=color, alpha=0.75)
    if name in ("ecdf", "survival", "histogram"):
        ax.set(
            xlabel=unit,
            ylabel={"ecdf": "Fraction ≤ x", "survival": "Fraction > x", "histogram": "Count"}[name],
        )
        if name != "histogram":
            ax.set_ylim(-0.02, 1.02)
    else:
        ax.set(xticks=np.arange(k), xticklabels=data.series, xlabel="", ylabel=unit)


def matrix(ax, data, unit, table):
    v = data.values
    n, k = v.shape
    ax.set(
        xticks=np.arange(k),
        xticklabels=data.series,
        yticks=np.arange(n),
        yticklabels=data.labels,
        xlim=(-0.5, k - 0.5),
        ylim=(n - 0.5, -0.5),
    )
    ax.xaxis.tick_top()
    ax.grid(False)
    for s in ax.spines.values():
        s.set_visible(False)
    low, high = v.min(), v.max()
    cmap = LinearSegmentedColormap.from_list("cells", ["#eef5fb", "#8ec4d2", "#165489"])
    for i, row in enumerate(v):
        for j, val in enumerate(row):
            f = (val - low) / (high - low) if high != low else 0.5
            fill = ("white" if i % 2 else "#ecf2f6") if table else cmap(f)
            ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=fill, ec="white", lw=0.9))
            label = str(float(val)).removesuffix(".0")
            ax.text(
                j,
                i,
                label,
                fontsize=9,
                va="center",
                ha="center",
                color="white" if f > 0.76 and not table else INK,
            )
    ax.set(xlabel=unit, ylabel=data.x_label)


def draw_trend(ax, name, data, opt):
    x, v, labels = domain(data, numeric=name in ("log-x", "log-log"))
    if name in INTERVAL:
        mid, lo, hi, label = interval(name, v)
        label += f" (n={v.shape[1]})"
        if name.startswith("ribbon"):
            ax.fill_between(x, lo, hi, color=COLORS[0], alpha=0.17)
            ax.plot(x, mid, color=COLORS[0], marker="o", label=label)
        else:
            if name.endswith("panels"):
                for row in v.T:
                    ax.plot(x, row, marker=".", color="#8196a7", alpha=0.52, lw=0.7)
            ax.errorbar(
                x, mid, yerr=[mid - lo, hi - mid], capsize=3, fmt="o-", color=COLORS[0], label=label
            )
    elif name in STACKS:
        if name.startswith("percent"):
            v = v / v.sum(axis=1, keepdims=True)
        ax.stackplot(x, v.T, labels=data.series, colors=COLORS, edgecolor="white", lw=0.6)
        ax.set_xlim(x[0], x[-1])
        ax.set_ylim(bottom=0)
    else:
        if name in ("log-x", "log-log"):
            ax.set_xscale("log")
        if name in ("log-y", "log-log"):
            ax.set_yscale("log")
        for axis in (ax.xaxis, ax.yaxis):
            if axis.get_scale() == "log":
                axis.set_major_formatter(LogFormatter())
                axis.set_minor_formatter(LogFormatter(minor_thresholds=(1, 0.4)))
        if name == "slo":
            target = float(opt["target"])
            ax.axhline(target, ls="--", color=INK, lw=0.9, label=f"Target {target:g}")
        for i, row in enumerate(v.T):
            style = {"marker": MARKS[i], "color": COLORS[i], "label": data.series[i]}
            if name == "scatter":
                ax.scatter(x, row, s=22, **style)
            else:
                ax.plot(x, row, drawstyle="steps-post" if name == "step" else "default", **style)
    if labels is not None:
        ax.set_xticks(x, labels)
    elif name != "scatter" and name not in ("log-x", "log-log") and len(x) <= 7:
        ax.set_xticks(x)
    else:
        if ax.get_xscale() == "linear":
            ax.xaxis.set_major_locator(MaxNLocator(6))


def chart(plt, name, data, opt):
    validate(name, data, opt)
    v = data.values
    n, k = v.shape
    series, labels = data.series, data.labels
    unit = opt.get("ylabel") or (series[0] if k == 1 else "Value")
    panel = name == "line-panels"
    twin = name in ("paired-bars", "motivation")
    horizontal = (
        twin
        or name in ("horizontal-bar", "dumbbell", "paired-points", "rank")
        or name.endswith("horizontal")
    )
    height = max(2.7, 0.23 * n + 1.4) if horizontal or name in ("heatmap", "value-table") else 3.0
    width = opt.get("width", 6.0)
    fig, axes = plt.subplots(
        k if panel else 1,
        2 if twin else 1,
        squeeze=False,
        sharex=panel,
        sharey=panel or twin,
        figsize=(width, 1.42 * k + 1 if panel else height),
        layout="constrained",
    )
    ax = axes[0, 0]
    for a in axes.flat:
        a.set_axisbelow(True)
        a.grid(axis="x" if horizontal else "y", color="#c6d1de", dashes=(3, 3), lw=0.55)
        a.spines[["right", "top"]].set_visible(False)
        a.tick_params(length=0, pad=5)
    ax.set(xlabel=data.x_label, ylabel=unit)
    if opt.get("title") and name != "motivation":
        fig.suptitle(opt["title"], fontsize=10, weight="bold", color=INK)
    if name == "motivation":
        right = axes[0, 1]
        draw_bars(ax, v, labels, series, True, True)
        draw_bars(right, v / v.sum(axis=1, keepdims=True), labels, series, True, True)
        ax.set_xlabel(unit)
        ax.set_ylabel(data.x_label)
        ax.set_ylim(n - 0.5, -0.5)
        right.set_xlabel("Share of total")
        right.set_xlim(0, 1)
        right.xaxis.set_major_formatter(PercentFormatter(1))
    elif name == "paired-bars":
        ax.set_ylabel(data.x_label)
        for i, a in enumerate(axes[0]):
            a.barh(np.arange(n), v[:, i], color=COLORS[i], height=0.66)
            a.set_xlabel(series[i])
            a.set_xlim(0, max(v.max() * 1.05, 1e-12))
        ax.invert_xaxis()
        ax.set_yticks(np.arange(n), labels)
        ax.invert_yaxis()
        ax.spines["left"].set_visible(False)
        ax.spines["right"].set_visible(True)
        fig.supxlabel(unit, fontsize=9)
    elif name in ("value-table", "heatmap"):
        matrix(ax, data, unit, name == "value-table")
    elif name in SAMPLES:
        draw_distribution(ax, name, data, unit)
    elif name in ("parity", "residual"):
        left, right = v.T
        ax.set_xlabel(f"{series[0]} · {unit}")
        if name == "parity":
            ax.set_ylabel(f"{series[1]} · {unit}")
            ax.plot([v.min(), v.max()], [v.min(), v.max()], color=INK, ls="--", lw=0.8)
            ax.set_aspect("equal", adjustable="datalim")
        else:
            right = right - left
            ax.set_ylabel(f"{series[1]} − {series[0]} · {unit}")
            ax.axhline(0, color=INK, lw=0.8)
        ax.scatter(left, right, color=COLORS[0], s=24)
    elif name in ("dumbbell", "paired-points", "rank"):
        order = np.argsort(v[:, -1], kind="stable") if name == "rank" else np.arange(n)
        y = np.arange(n)
        if name == "dumbbell":
            ax.hlines(y, *v[order].T, color="#8fa3b6", lw=1.4)
        for i, row in enumerate(v[order].T):
            ax.scatter(row, y, color=COLORS[i], marker=MARKS[i], label=series[i], s=27, zorder=3)
        ax.set(yticks=y, yticklabels=[labels[i] for i in order], xlabel=unit, ylabel=data.x_label)
        ax.invert_yaxis()
    elif name == "slope":
        for i, row in enumerate(v):
            ax.plot(
                [0, 1],
                row,
                marker=MARKS[i % len(MARKS)],
                color=COLORS[i % len(COLORS)],
                label=labels[i],
            )
        ax.set_xticks([0, 1], series)
        ax.set_xlabel("")
    elif name == "waterfall":
        totals = v[:, 0]
        prev = np.r_[0, totals[:-1], 0]
        step = np.r_[totals, totals[-1]] - prev
        colors = [COLORS[0], *np.where(step[1:-1] < 0, COLORS[2], COLORS[1]), COLORS[0]]
        ax.bar(np.arange(n + 1), step, bottom=prev, width=0.68, color=colors)
        for i, total in enumerate(totals):
            ax.plot([i + 0.34, i + 0.66], [total, total], lw=0.8, color=INK, ls=":")
        ax.set_xticks(np.arange(n + 1), [*labels, "Total"])
        ax.axhline(0, lw=0.6, color=INK)
    elif name in ("speedup", "delta"):
        faster = name == "speedup"
        result = v[:, 0] / v[:, 1] if faster else v[:, 1] - v[:, 0]
        ref = 1 if faster else 0
        ax.bar(np.arange(n), result, color=np.where(result >= ref, COLORS[0], COLORS[1]), width=0.65)
        ax.axhline(ref, color=INK, lw=0.9, ls="--")
        ax.set_xticks(np.arange(n), labels)
        ax.set_ylabel(
            f"Speedup ({series[0]} / {series[1]})" if faster else f"{series[1]} − {series[0]} · {unit}"
        )
    elif name in ("grouped-bar", "horizontal-bar", "lollipop", "geomean") or (
        name in STACKS and not name.endswith("area")
    ):
        if name == "geomean":
            v = np.vstack([v, np.exp(np.log(v).mean(axis=0))])
            labels = [*labels, "GMean"]
            ax.axvspan(n - 0.5, n + 0.5, color="#e4ebf2", zorder=0)
            ax.set_ylabel(opt.get("ylabel", "Ratio"))
        if name.startswith("percent"):
            v = v / v.sum(axis=1, keepdims=True)
        draw_bars(ax, v, labels, series, horizontal, name in STACKS, name == "lollipop")
        if horizontal:
            ax.set(xlabel=unit, ylabel=data.x_label)
    elif panel:
        x, rows, categories = domain(data)
        for i, a in enumerate(axes[:, 0]):
            a.plot(x, rows[:, i], color=COLORS[i], marker=MARKS[i])
            a.set_ylabel(series[i])
            if categories:
                a.set_xticks(x, categories)
        ax.set_xlabel("")
        axes[-1, 0].set_xlabel(data.x_label)
        fig.supylabel(unit, fontsize=9)
    else:
        draw_trend(ax, name, data, opt)
    if name.startswith("percent"):
        if horizontal:
            ax.set_xlabel("Share")
            ax.xaxis.set_major_formatter(PercentFormatter(1))
        else:
            ax.set_ylabel("Share")
            ax.yaxis.set_major_formatter(PercentFormatter(1))
    handles, legend = ax.get_legend_handles_labels()
    if handles:
        cols = min(len(handles), max(1, int(width * 72 / (max(map(len, legend)) * 4.8 + 32))))
        if twin:
            fig.legend(
                handles,
                legend,
                loc="outside upper center",
                ncol=cols,
                frameon=False,
                title=opt.get("title"),
                title_fontproperties={"size": 10, "weight": "bold"},
            )
        else:
            ax.legend(
                handles,
                legend,
                loc="lower center",
                bbox_to_anchor=(0.5, 1),
                ncol=cols,
                frameon=False,
                handlelength=1.7,
                columnspacing=1.4,
            )
    if not panel and width < 5 and name not in ("value-table", "heatmap"):
        ax.tick_params(axis="x", labelrotation=30)
    return fig
