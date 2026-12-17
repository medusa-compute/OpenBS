#!/usr/bin/env python3
"""Render editable OpenBS research figures from CSV or a diagram specification."""

import argparse
import csv
import itertools
import json
import shutil
import sys
import tempfile
import warnings
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import charts
import diagrams
import numpy as np
from matplotlib import font_manager
from matplotlib import pyplot as plt
from matplotlib.text import Text
from PIL import Image, ImageDraw, ImageFont

TEMPLATES = {**charts.TEMPLATES, **diagrams.TEMPLATES}
HERE = Path(__file__).resolve().parent


def style(cjk=False):
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    family = ["DejaVu Sans"] + [
        s
        for s in ("Heiti SC", "Microsoft YaHei", "Noto Sans CJK SC", "PingFang SC", "Hiragino Sans GB")
        if cjk and s in fonts
    ][:1]
    mpl.rcParams.update(
        {
            "font.family": family,
            "font.size": 8.5,
            "text.color": charts.INK,
            "axes.labelcolor": charts.INK,
            "axes.labelsize": 9,
            "axes.edgecolor": "#415a70",
            "axes.linewidth": 0.75,
            "xtick.color": charts.INK,
            "ytick.color": charts.INK,
            "xtick.labelsize": 8,
            "ytick.labelsize": 8,
            "legend.fontsize": 8,
            "lines.linewidth": 1.55,
            "lines.markersize": 4.5,
            "hatch.linewidth": 0.55,
            "pdf.fonttype": 42,
            "svg.fonttype": "none",
            "text.usetex": False,
            "text.parse_math": False,
            "savefig.facecolor": "white",
            "savefig.bbox": None,
            "figure.dpi": 144,
            "figure.facecolor": "white",
            "axes.formatter.useoffset": False,
        }
    )


def audit(fig, placed_width=None, min_font=7.5):
    """Check actual Agg text extents in print units, ignoring off-axis ticks."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    scale = (placed_width or fig.get_figwidth()) / fig.get_figwidth()
    px = fig.dpi / 72
    boxes, issues, sizes = [], [], set()
    hidden = set()
    for ax in fig.axes:
        for axis in (ax.xaxis, ax.yaxis):
            low, high = sorted(axis.get_view_interval())
            tol = (high - low) * 1e-10
            for tick in axis.get_major_ticks() + axis.get_minor_ticks():
                if not axis.get_visible() or not low - tol <= tick.get_loc() <= high + tol:
                    hidden.update((tick.label1, tick.label2))
    for artist in fig.findobj(Text):
        s = artist.get_text()
        if artist in hidden or not artist.get_visible() or not s.strip():
            continue
        rect = artist.get_window_extent(renderer)
        if not rect.width or not rect.height:
            continue
        pt = round(artist.get_fontsize() * scale, 2)
        sizes.add(pt)
        if pt < min_font:
            issues.append(f"small text ({pt:g} pt): {s}")
        if not (fig.bbox.contains(*rect.p0) and fig.bbox.contains(*rect.p1)):
            issues.append(f"text outside canvas: {s}")
        frame = getattr(artist, "frame", None)
        if frame is not None:
            bound = frame.get_window_extent(renderer)
            if (
                rect.x0 < bound.x0 + px
                or rect.x1 > bound.x1 - px
                or rect.y0 < bound.y0
                or rect.y1 > bound.y1
            ):
                issues.append(f"label exceeds box: {s}")
            if abs((rect.x0 + rect.x1) - (bound.x0 + bound.x1)) > 2 * px:
                issues.append(f"off-center label: {s}")
        boxes.append((s, rect))
    for (a, u), (b, v) in itertools.combinations(boxes, 2):
        if (
            min(u.x1, v.x1) - max(u.x0, v.x0) > 0.4 * px
            and min(u.y1, v.y1) - max(u.y0, v.y0) > 0.4 * px
        ):
            issues.append(f"text overlap: {a} | {b}")
    if len(sizes) > 3:
        issues.append("more than three print font sizes")
    return {
        "width_inches": round(fig.get_figwidth(), 3),
        "height_inches": round(fig.get_figheight(), 3),
        "font_sizes_pt": sorted(sizes),
        "labels": len(boxes),
        "issues": list(dict.fromkeys(issues)),
    }


def choices(name, variants, layout=None):
    if name in diagrams.TEMPLATES:
        layouts = diagrams.KV_LAYOUTS if name == diagrams.KV else diagrams.LAYOUTS
        if layout:
            if variants > 1 or layout not in layouts:
                raise ValueError(f"choose a single --layout from {layouts} or request --variants")
            return [(name, layout)]
        return [(name, s) for s in layouts[:variants]]
    if layout:
        raise ValueError("--layout applies to diagrams only")
    group = next((group for group in charts.GROUPS if name in group), [name])
    if variants > len(group):
        raise ValueError(f"{name} has {len(group)} compatible view(s). Lower --variants")
    return [(n, None) for n in [name, *[g for g in group if g != name]][:variants]]


def choose_chart(data):
    try:
        data.numbers()
        return "line"
    except ValueError:
        return "horizontal-bar" if max(map(len, data.labels)) > 10 else "grouped-bar"


def build(name, layout, data, options):
    if name == diagrams.KV:
        return diagrams.migration(plt, data, layout, options)
    if name in diagrams.TEMPLATES:
        return diagrams.graph(plt, data, layout, options)
    return charts.chart(plt, name, data, options)


def export(fig, stem, options, dpi):
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        # Freeze constrained geometry before switching to PDF and SVG backends.
        fig.canvas.draw()
        fig.set_layout_engine("none")
        check = audit(fig, options.get("placed_width"), options.get("min_font", 7.5))
        for extension in ("svg", "pdf", "png"):
            fig.savefig(stem.with_suffix("." + extension), dpi=dpi)
        check["issues"] += list(dict.fromkeys(str(w.message) for w in caught))
    return check


def contact_sheet(views, out, columns=2, size=(900, 420)):
    gap, header = 12, 40
    w, h = size
    tall_middle = len(views) == 3 and views[1][0] == "vertical"
    if len(views) == 3 and not tall_middle:
        columns = 3
        w, h = 670, 390
    cols = min(columns, len(views))
    rows = (len(views) + cols - 1) // cols
    sheet_width = (w + 600 + 3 * gap) if tall_middle else cols * (w + gap) + gap
    sheet = Image.new("RGB", (sheet_width, rows * (h + gap) + gap), "#eaf0f5")
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.truetype(font_manager.findfont("DejaVu Sans:weight=bold"), 18)
    for i, (label, path) in enumerate(views):
        x = (i % cols) * (w + gap) + gap
        y = (i // cols) * (h + gap) + gap
        cw, ch = (600, 2 * h + gap) if tall_middle and i == 1 else (w, h)
        draw.rectangle([x, y, x + cw, y + ch], fill="white")
        draw.text((x + 14, y + 10), f"{i + 1:02d}    {label}", fill=charts.INK, font=font)
        with Image.open(path) as original:
            im = original.convert("RGB")
            im.thumbnail((cw - 24, ch - header - 16), Image.Resampling.LANCZOS)
            sheet.paste(im, (x + (cw - im.width) // 2, y + header + (ch - header - im.height) // 2))
    sheet.save(out)


def bundle(directory, config, data):
    """A local, portable redraw command plus the selected inputs and renderer."""
    if isinstance(data, charts.Data):
        (directory / "values.csv").write_text(data.csv_text(), encoding="utf-8")
    else:
        config["diagram"] = data
    write_json(directory / "figure.json", config)
    engine = directory / "source"
    engine.mkdir()
    for file in ("figure.py", "charts.py", "diagrams.py", "arch_primitives.py", "requirements.txt"):
        shutil.copyfile(HERE / file, engine / file)
    (directory / "redraw.py").write_text(
        '"""Edit figure.json or values.csv, then run python redraw.py [new-directory]."""\n'
        "import sys\nfrom pathlib import Path\n"
        "base = Path(__file__).resolve().parent\n"
        'sys.path.insert(0, str(base / "source"))\n'
        "from figure import redraw\n"
        'redraw(base, Path(sys.argv[1]) if len(sys.argv) > 1 else base / "redrawn")\n',
        encoding="utf-8",
    )


def write_json(path, obj):
    path.write_text(
        json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )


def redraw(base, dest):
    config = json.loads((base / "figure.json").read_text(encoding="utf-8"))
    data = config.get("diagram")
    if data is None:
        data = charts.read_csv((base / "values.csv").read_text(encoding="utf-8"))
    render(config, data, dest)


def render(config, data, dest):
    style(any(ord(c) >= 0x3000 for c in str(data) + str(config)))
    name, opt = config["template"], config["options"]
    views = choices(name, config["variants"], config.get("layout"))
    if dest.exists():
        raise ValueError(f"output already exists: {dest}. Choose a fresh directory")
    report = {}
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        root = Path(tmp) / "bundle"
        root.mkdir()
        images = []
        for view, layout in views:
            stem = root / (layout or view)
            fig = build(view, layout, data, opt)
            try:
                report[stem.name] = export(fig, stem, opt, config["dpi"])
            finally:
                plt.close(fig)
            images.append((stem.name, stem.with_suffix(".png")))
        if len(images) > 1:
            contact_sheet(images, root / "preview.png")
        bundle(root, config, data)
        write_json(root / "checks.json", report)
        root.rename(dest)
    problems = [(k, issue) for k, v in report.items() for issue in v["issues"]]
    print(f"{dest} · {len(views)} view(s) · {len(problems)} layout warning(s)")
    for key, issue in problems[:10]:
        print(f"  {key}: {issue}")
    return problems


def gallery(dest):
    """Review all layouts' default examples in compact, labeled contact sheets."""
    style()
    dest.mkdir(parents=True, exist_ok=False)
    checks = {}
    with tempfile.TemporaryDirectory() as tmp:
        for family, catalog in (("plots", charts.TEMPLATES), ("diagrams", diagrams.TEMPLATES)):
            images = []
            for name in catalog:
                data = charts.demo(name) if family == "plots" else diagrams.example(name)
                fig = build(*choices(name, 1)[0], data, {"target": 29})
                checks[name] = audit(fig)
                path = Path(tmp) / (name + ".png")
                fig.savefig(path, dpi=135)
                plt.close(fig)
                images.append((name, path))
            for start in range(0, len(images), 12):
                contact_sheet(
                    images[start : start + 12], dest / f"{family}-{start // 12 + 1}.png", 3, (560, 285)
                )
    write_json(dest / "checks.json", checks)
    issues = {k: v["issues"] for k, v in checks.items() if v["issues"]}
    print(f"{len(checks)} examples (synthetic data). Layout warnings: {issues}")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    cmds = parser.add_subparsers(dest="command", required=True)
    cmds.add_parser("list", help="list templates and compatible alternatives")
    example = cmds.add_parser("example", help="print a JSON diagram or illustrative CSV")
    example.add_argument("template", choices=TEMPLATES)
    gallery_cmd = cmds.add_parser("gallery", help="make a visual index from synthetic examples")
    gallery_cmd.add_argument("--out", type=Path, required=True)
    draw = cmds.add_parser("render", help="export PNG, SVG, PDF and portable source together")
    draw.add_argument("template", choices=["auto", *TEMPLATES])
    draw.add_argument("--out", type=Path, required=True, help="fresh output directory")
    source = draw.add_mutually_exclusive_group()
    source.add_argument("--csv", type=Path, help="wide table, or long with --series")
    source.add_argument("--spec", type=Path, help="diagram JSON")
    source.add_argument("--demo", action="store_true", help="label synthetic plot data")
    draw.add_argument("--x", help="x or group column, defaults to first")
    draw.add_argument("--y", nargs="+", help="numeric columns, baseline first")
    draw.add_argument("--series", help="long table series column")
    draw.add_argument("--ylabel", help="measurement with unit")
    draw.add_argument("--title")
    draw.add_argument("--target", type=float, help="SLO threshold in measurement units")
    draw.add_argument("--width", type=float, help="export width (inches)")
    draw.add_argument("--placed-width", type=float, help="width in the paper (inches)")
    draw.add_argument("--min-font", type=float, help="smallest printed font (pt), default 7.5")
    draw.add_argument("--variants", type=int, default=1, choices=range(1, 5))
    draw.add_argument("--layout", help="select one named diagram view")
    draw.add_argument("--dpi", type=int, default=300)
    draw.add_argument("--strict", action="store_true", help="exit 1 after export on layout warnings")
    args = parser.parse_args()
    try:
        if args.command == "list":
            for key, description in TEMPLATES.items():
                if key in diagrams.TEMPLATES:
                    modes = diagrams.KV_LAYOUTS if key == diagrams.KV else diagrams.LAYOUTS
                else:
                    modes = next((g for g in charts.GROUPS if key in g), ())
                print(f"{key:22} {description}   {' '.join(modes)}")
            return 0
        if args.command == "gallery":
            return int(bool(gallery(args.out)))
        key = args.template
        diagram = key in diagrams.TEMPLATES
        if args.command == "example":
            if diagram:
                print(json.dumps(diagrams.example(key), ensure_ascii=False, indent=2))
            else:
                print(charts.demo(key).csv_text(), end="")
            return 0
        opt = {
            k: v
            for k, v in vars(args).items()
            if v is not None and k in ("title", "target", "width", "placed_width", "min_font", "ylabel")
        }
        if not 72 <= args.dpi <= 1200 or any(
            not np.isfinite(opt[k]) or opt[k] <= 0
            for k in ("width", "placed_width", "min_font")
            if k in opt
        ):
            raise ValueError("use positive, finite print sizes and 72–1200 dpi")
        if args.width and not 2.5 <= args.width <= 20:
            raise ValueError("use a canvas between 2.5 and 20 inches wide")
        if (args.y or args.x or args.series) and not args.csv:
            raise ValueError("column selection requires --csv")
        if args.target is not None and key != "slo":
            raise ValueError("--target belongs to the slo template")
        if diagram:
            if args.csv or args.demo or args.ylabel:
                raise ValueError("diagrams take --spec or use the built-in example")
            data = (
                json.loads(args.spec.read_text(encoding="utf-8"))
                if args.spec
                else diagrams.example(key)
            )
            if not isinstance(data, dict):
                raise ValueError("diagram specification must be a JSON object")
            if key == diagrams.KV and opt.get("width", 7) < 5.5:
                raise ValueError("kv-migration needs at least 5.5 inches for paired memory banks")
        elif args.csv:
            data = charts.read_csv(
                args.csv.read_text(encoding="utf-8-sig"), args.x, args.y, args.series
            )
            if key == "auto":
                key = choose_chart(data)
        elif args.demo and key != "auto":
            data = charts.demo(key)
            opt["title"] = "Illustrative data" + (" · " + args.title if args.title else "")
            if key == "slo":
                opt.setdefault("target", 29)
        else:
            raise ValueError("provide --csv for measurements, or --demo for a synthetic example")
        config = {
            "template": key,
            "variants": args.variants,
            "layout": args.layout,
            "options": opt,
            "dpi": args.dpi,
            "illustrative": bool(args.demo or (diagram and not args.spec)),
        }
        problems = render(config, data, args.out)
        return int(args.strict and bool(problems))
    except (ValueError, OSError, KeyError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
