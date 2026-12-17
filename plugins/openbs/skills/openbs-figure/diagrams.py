"""Reusable vector glyphs and layered layouts. Geometry is in physical points."""

import itertools

import numpy as np
from arch_primitives import draw_polyline_arrow
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle

INK, LINE, GRAY = "#132d43", "#415a70", "#c3cfda"
BLUE, SKY = "#20599b", "#e5effa"
TEAL, MINT = "#007569", "#ddf3ef"
FIRE, PEACH = "#a23d15", "#ffebd5"
PURPLE, LILAC = "#674985", "#efeafa"
TONES = {
    "cpu": (BLUE, SKY),
    "gpu": (TEAL, MINT),
    "memory": (BLUE, SKY),
    "tensor": (PURPLE, LILAC),
    "queue": (BLUE, SKY),
    "data": (BLUE, SKY),
    "cache": (FIRE, PEACH),
    "model": (TEAL, MINT),
    "op": (TEAL, MINT),
    "route": (FIRE, PEACH),
    "add": (FIRE, PEACH),
    "mul": (PURPLE, LILAC),
    "block": (LINE, "#f3f6f9"),
}

# Each rank is a column. Indices in the edge list run top to bottom, left to right.
# A missing edge list connects adjacent ranks via fan-in, fan-out or parallel links.
GRAPHS = {
    "pipeline": ([["data:Input"], ["cpu:Prepare"], ["gpu:Execute"], ["memory:Store"]], None),
    "ml-pipeline": (
        [["data:Samples"], ["tensor:Embed"], ["model:Encoder"], ["op:Head"], ["block:Scores"]],
        None,
    ),
    "split-join": (
        [["queue:Tasks"], ["gpu:Worker 0", "gpu:Worker 1", "gpu:Worker 2"], ["cpu:Reduce"]],
        None,
    ),
    "dual-tower": (
        [["data:Image", "data:Text"], ["model:Vision", "model:Language"], ["mul:Similarity"]],
        None,
    ),
    "residual-block": (
        [["tensor:Input"], ["op:Norm"], ["model:Layer"], ["add:Add"]],
        [[0, 1], [1, 2], [2, 3], [0, 3]],
    ),
    "attention": (
        [["tensor:Q", "tensor:K", "tensor:V"], ["mul:Q × Kᵀ"], ["op:Softmax"], ["mul:Mix values"]],
        [[0, 3], [1, 3], [3, 4], [4, 5], [2, 5]],
    ),
    "experts": (
        [
            ["tensor:Tokens"],
            ["route:Top k"],
            ["model:Expert 1", "model:Expert 2", "model:Expert N"],
            ["add:Combine"],
        ],
        None,
    ),
    "cache-path": (
        [
            ["cpu:Lookup"],
            ["cache:Cache hit", "memory:Miss fetch"],
            ["cache:Return", "op:Fill"],
            ["cpu:Resume"],
        ],
        None,
    ),
    "reduction": (
        [
            ["gpu:Rank 0", "gpu:Rank 1", "gpu:Rank 2", "gpu:Rank 3"],
            ["add:Sum A", "add:Sum B"],
            ["add:Total"],
        ],
        [[0, 4], [1, 4], [2, 5], [3, 5], [4, 6], [5, 6]],
    ),
    "broadcast": (
        [
            ["cpu:Root"],
            ["route:Switch 1", "route:Switch 2"],
            ["gpu:GPU 0", "gpu:GPU 1", "gpu:GPU 2", "gpu:GPU 3"],
        ],
        [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]],
    ),
    "feedback": (
        [["queue:Requests"], ["route:Policy"], ["gpu:Service"], ["cpu:Monitor"]],
        [[0, 1], [1, 2], [2, 3], [3, 1]],
    ),
    "shared-memory": (
        [["gpu:SM 0", "gpu:SM 1", "gpu:SM 2"], ["cache:Shared L2"], ["memory:Bank 0", "memory:Bank 1"]],
        None,
    ),
    "teaser": (
        [
            ["queue:Requests", "queue:Requests"],
            ["cpu:Serial", "route:Batch"],
            ["gpu:Baseline", "gpu:Proposed"],
        ],
        None,
    ),
    "train-loop": (
        [["data:Batch"], ["model:Forward"], ["op:Loss"], ["op:Backward"], ["cpu:Update"]],
        [[0, 1], [1, 2], [2, 3], [3, 4], [4, 1]],
    ),
    "retrieval": (
        [
            ["data:Query", "data:Corpus"],
            ["model:Embed", "memory:Index"],
            ["route:Retrieve"],
            ["model:Generate"],
        ],
        [[0, 2], [1, 3], [2, 4], [3, 4], [4, 5], [0, 5]],
    ),
    "encoder-decoder": (
        [["tensor:Input"], ["model:Encode"], ["tensor:Latent"], ["model:Decode"], ["tensor:Output"]],
        [[0, 1], [1, 2], [2, 3], [3, 4], [1, 3]],
    ),
    "prefill-decode": (
        [["queue:Prompts"], ["gpu:Prefill"], ["cache:KV pages"], ["gpu:Decode"], ["block:Tokens"]],
        [[0, 1], [1, 2], [2, 3], [3, 4], [3, 2]],
    ),
}
KV = "kv-migration"
TEMPLATES = {
    name: " → ".join(" / ".join(s.split(":")[1] for s in layer) for layer in layers)
    for name, (layers, _) in GRAPHS.items()
}
TEMPLATES[KV] = "Page movement between CPU and GPU memory"
LAYOUTS = ("flow", "vertical", "compact", "stacked")
KV_LAYOUTS = ("states", "route", "residency", "sequence")


def example(name):
    if name == KV:
        return {
            "source": "CPU · DRAM",
            "destination": "GPU · HBM",
            "object": "KV page",
            "source_slots": ["A", "B", "C", None],
            "destination_slots": ["D", None, "E", None],
            "move": "B",
            "slot": 1,
            "link": "Interconnect",
        }
    layers, edges = GRAPHS[name]
    return {"layers": layers, "edges": edges or connect(layers)}


def connect(layers):
    edges, start = [], 0
    for level, following in itertools.pairwise(layers):
        m, n = len(level), len(following)
        if m != n and min(m, n) != 1:
            raise ValueError("ambiguous routing. Supply explicit edges")
        edges.extend([start + i % m, start + m + i % n] for i in range(max(m, n)))
        start += m
    return edges


def canvas(plt, w, h):
    fig = plt.figure(figsize=(w / 72, h / 72))
    ax = fig.add_axes([0, 0, 1, 1], xlim=(0, w), ylim=(0, h))
    ax.set_axis_off()
    return fig, ax


def box(ax, x, y, w, h, edge=INK, fill="white", lw=0.9, **kwargs):
    return ax.add_patch(Rectangle((x, y), w, h, facecolor=fill, edgecolor=edge, linewidth=lw, **kwargs))


def txt(ax, x, y, text, size=8, color=INK, bold=False, align="center", **kwargs):
    return ax.text(
        x,
        y,
        text,
        ha=align,
        va="center",
        color=color,
        fontsize=size,
        fontweight="bold" if bold else "normal",
        zorder=8,
        **kwargs,
    )


def wire(ax, points, color=LINE, dashed=False):
    draw_polyline_arrow(
        ax, points, color=color, lw=1, ls="--" if dashed else "-", head_w=4.4, head_l=5, zorder=2
    )


def line(ax, x, y, xx, yy, color=LINE, lw=0.8, **kwargs):
    ax.plot([x, xx], [y, yy], color=color, lw=lw, solid_capstyle="butt", **kwargs)


def glyph(ax, x, y, kind, color=BLUE):
    """A small schematic centered at (x,y), occupying at most 26 × 18 pt."""

    def tile(dx, dy, w, h, fill="white"):
        return box(ax, x + dx, y + dy, w, h, color, fill, 0.8, zorder=5)

    if kind in ("cpu", "gpu"):
        for d in (-6, -2, 2, 6):
            line(ax, x + d, y - 9, x + d, y + 9, color, 1)
        tile(-10, -6.5, 20, 13)
        for dx in (-6, 1) if kind == "cpu" else (-7, -2, 3):
            for dy in (0,) if kind == "cpu" else (-4, 1):
                tile(
                    dx,
                    -3 if kind == "cpu" else dy,
                    5 if kind == "cpu" else 4,
                    6 if kind == "cpu" else 3,
                    color,
                )
    elif kind in ("memory", "tensor"):
        for i in range(3):
            tile(-12 + 2 * i, 0 - i * 3, 18, 7, "white")
        if kind == "tensor":
            for dx in (-2, 4):
                line(ax, x + dx, y - 6, x + dx, y + 1, color, zorder=6)
    elif kind in ("cache", "queue"):
        for i in range(4):
            tile(-12 + 6 * i, -4, 5, 8, color if i < 2 else "white")
    elif kind == "data":
        tile(-8, -5, 16, 10)
        for dy in (-5, 0, 5):
            ax.add_patch(
                Ellipse((x, y + dy), 16, 5, edgecolor=color, facecolor="white", lw=0.8, zorder=6)
            )
    elif kind == "model":
        for a in (-4, 4):
            for b in (-6, 0, 6):
                line(ax, x - 9, y + a, x, y + b, color, 0.65)
                line(ax, x + 9, y + a, x, y + b, color, 0.65)
        for dx, offsets in [(-9, (-4, 4)), (0, (-6, 0, 6)), (9, (-4, 4))]:
            for dy in offsets:
                ax.add_patch(Circle((x + dx, y + dy), 1.5, facecolor=color, zorder=6))
    elif kind == "route":
        ax.add_patch(
            Polygon(
                [(x - 9, y + 7), (x + 9, y + 3), (x + 9, y - 3), (x - 9, y - 7)],
                facecolor="white",
                edgecolor=color,
                lw=1,
            )
        )
        for d in (-3, 3):
            line(ax, x - 13, y + d, x - 9, y + d, color)
        line(ax, x + 9, y, x + 13, y, color)
    elif kind in ("mul", "add"):
        ax.add_patch(Circle((x, y), 7, facecolor="white", edgecolor=color))
        for theta in (0, np.pi / 2):
            dx = 4 * np.exp(1j * (theta + (np.pi / 4 if kind == "mul" else 0)))
            line(ax, x - dx.real, y - dx.imag, x + dx.real, y + dx.imag, color, 1.2)
    else:
        tile(-10, -6, 20, 12)
        for d in (-2, 2):
            line(ax, x - 6, y + d, x + 6, y + d, color, 1, zorder=6)


def graph(plt, spec, layout, opt):
    layers = spec.get("layers")
    if not isinstance(layers, list) or not layers or not all(isinstance(l, list) and l for l in layers):
        raise ValueError("layers must be a nonempty list of nonempty lists")
    edges = spec.get("edges")
    if edges is None:
        edges = connect(layers)
    vertical, compact = layout in ("vertical", "stacked"), layout in ("compact", "stacked")
    count = sum(map(len, layers))
    if not isinstance(edges, list) or not all(
        isinstance(e, list)
        and len(e) == 2
        and e[0] != e[1]
        and all(type(i) is int and 0 <= i < count for i in e)
        for e in edges
    ):
        raise ValueError("each edge needs two distinct valid zero-based node indices")
    ranks = [i for i, layer in enumerate(layers) for _ in layer]
    # A bypass must leave and enter along an exposed side of both ranks.
    # Choose the side before sizing the canvas so each rail gets real clearance.
    positions = [i for layer in layers for i in range(len(layer))]
    rails = {}
    tracks = [0, 0]
    for a, b in edges:
        if ranks[b] - ranks[a] == 1:
            continue
        if all(positions[v] == 0 for v in (a, b)):
            side = 0
        elif all(positions[v] == len(layers[ranks[v]]) - 1 for v in (a, b)):
            side = 1
        else:
            raise ValueError("bypass crosses another node. Reorder the rank or split the diagram")
        tracks[side] += 1
        rails[a, b] = (side, tracks[side])
    title = opt.get("title")
    pad, gap = 6, 20 if compact else 26
    cols, rows = len(layers), max(map(len, layers))
    if vertical:
        rows, cols = cols, rows
    margins = [10 + t * 10 if t else 0 for t in tracks]
    margin = sum(margins)
    w = opt.get("width", min(7, max(3.35, cols * 1.6))) * 72
    bw = min(140, (w - pad * 2 - gap * (cols - 1) - margin * vertical) / cols)
    if bw < 36:
        raise ValueError("increase --width or use fewer layers")
    bh = 28 if compact else 43
    h = 2 * pad + rows * bh + gap * (rows - 1) + margin * (not vertical) + (20 if title else 0)
    fig, ax = canvas(plt, w, h)
    if title:
        txt(ax, w / 2, h - 9, title, 10, bold=True)
    nodes = []
    for i, layer in enumerate(layers):
        for j, item in enumerate(layer):
            if not isinstance(item, str) or ":" not in item:
                raise ValueError("each node is a kind:label string")
            kind, label = item.split(":", 1)
            if kind not in TONES or not label.strip():
                raise ValueError(f"unknown kind or empty label in {item!r}")
            cx = (
                margins[0] * vertical
                + (w - margin * vertical) / 2
                + ((j - (len(layer) - 1) / 2) if vertical else (i - (cols - 1) / 2)) * (bw + gap)
            )
            cy = (
                margins[1] * (not vertical)
                + pad
                + bh / 2
                + ((rows - 1 - i) if vertical else ((rows + len(layer) - 2) / 2 - j)) * (bh + gap)
            )
            color, fill = TONES[kind]
            patch = box(ax, cx - bw / 2, cy - bh / 2, bw, bh, color, fill)
            if not compact:
                glyph(ax, cx, cy + 7, kind, color)
            else:
                box(ax, cx - bw / 2, cy - bh / 2, 2.3, bh, color, color, 0.2)
            t = txt(ax, cx, cy if compact else cy - 11, label, 8.5)
            t.frame = patch
            nodes.append((cx, cy))
    for a, b in edges:
        x, y = nodes[a]
        X, Y = nodes[b]
        if ranks[b] - ranks[a] != 1:
            side, track = rails[a, b]
            if vertical:
                sign = 1 if side else -1
                lane = w - 10 * track if side else 10 * track
                pts = [(x + sign * bw / 2, y), (lane, y), (lane, Y), (X + sign * (bw / 2 + 1), Y)]
            else:
                sign = -1 if side else 1
                lane = 10 * track if side else h - (20 if title else 0) - 10 * track
                pts = [(x, y + sign * bh / 2), (x, lane), (X, lane), (X, Y + sign * (bh / 2 + 1))]
            wire(ax, pts, FIRE)
        else:
            if vertical:
                start, end = (x, y - bh / 2), (X, Y + bh / 2 + 1)
                elbows = [(x, (y + Y) / 2), (X, (y + Y) / 2)] if x != X else []
            else:
                start, end = (x + bw / 2, y), (X - bw / 2 - 1, Y)
                elbows = [((x + X) / 2, y), ((x + X) / 2, Y)] if y != Y else []
            wire(ax, [start, *([] if compact else elbows), end])
    return fig


def migration(plt, spec, layout, opt):
    """One explicit single-owner page move. Every view derives from the same states."""
    before = [spec[k] for k in ("source_slots", "destination_slots")]
    left, right = spec["source"], spec["destination"]
    obj, key, slot = spec["object"], spec["move"], spec["slot"]
    if not all(isinstance(row, list) and 1 <= len(row) <= 8 for row in before):
        raise ValueError("each memory needs one to eight slots")
    pages = [v for row in before for v in row if v is not None]
    if (
        not all(isinstance(p, str) and p.strip() for p in pages)
        or len(pages) != len(set(pages))
        or key not in before[0]
    ):
        raise ValueError("use unique page names and move one resident source page")
    if type(slot) is not int or slot not in range(len(before[1])) or before[1][slot] is not None:
        raise ValueError("choose an unoccupied zero-based destination slot")
    after = [row.copy() for row in before]
    after[0][before[0].index(key)] = None
    after[1][slot] = key
    move = f"{obj} {key}"
    w = opt.get("width", 7) * 72
    title = opt.get("title")
    h = {"states": 148, "route": 157, "residency": 74 + len(pages) * 22, "sequence": 177}[layout]
    fig, ax = canvas(plt, w, h + (18 if title else 0))
    if title:
        txt(ax, w / 2, h + 8, title, 10, bold=True)

    def group(x, y, width, slots, bank):
        accent, light = [(BLUE, SKY), (TEAL, MINT)][bank]
        sw = width / len(slots)
        for i, p in enumerate(slots):
            hot = p == key
            color = FIRE if hot else accent if p else GRAY
            frame = box(
                ax,
                x + sw * i + 1.5,
                y - 12,
                sw - 3,
                24,
                color,
                PEACH if hot else light if p else "white",
                1.2 if hot else 0.85,
                linestyle="-" if p else (0, (2.8, 1.8)),
            )
            if p:
                label = txt(ax, x + sw * (i + 0.5), y, p, 9, color, hot)
                label.frame = frame

    def heading(x, y, name, idx):
        color = [BLUE, TEAL][idx]
        glyph(ax, x + 11, y, ["cpu", "gpu"][idx], color)
        txt(ax, x + 29, y, name, 9, color, True, "left")

    def legend():
        for i, (word, color, face) in enumerate([(move, FIRE, PEACH), ("Free slot", GRAY, "white")]):
            x = w / 2 - 75 + 86 * i
            box(ax, x, 4, 12, 9, color, face, linestyle="--" if i else "-")
            txt(ax, x + 17, 8.5, word, 8, INK, False, "left")

    if layout == "states":
        start = 104
        width = (w - start - 74) / 2
        # After-state starts after the connector, independent of the label column.
        end = w - width - 5
        mid = (start + width + end) / 2
        for x, word in [(start, "(a) Before migration"), (end, "(b) After migration")]:
            txt(ax, x + width / 2, 137, word, 10, INK, True)
            line(ax, x, 123, x + width, 123, GRAY)
        for i, label in enumerate((left, right)):
            y = 98 - i * 49
            heading(3, y, label, i)
            group(start, y, width, before[i], i)
            group(end, y, width, after[i], i)
        wire(ax, [(start + width + 6, 73), (end - 6, 73)], FIRE)
        txt(ax, mid, 86, move, 8, FIRE, True)
        legend()
    elif layout == "route":
        bank = (w - 126) / 2
        for i, (name, x) in enumerate(((left, 5), (right, w - bank - 5))):
            heading(x + 2, 144, name, i)
            line(ax, x, 130, x + bank, 130, GRAY)
            for j, (state, label) in enumerate(((before, "Before"), (after, "After"))):
                y = 101 - j * 54
                txt(ax, x, y, label, 8, LINE, False, "left")
                group(x + 36, y, bank - 36, state[i], i)
        # Route across the gap between snapshots, never over an unrelated cell.
        start = 41 + (bank - 36) * (before[0].index(key) + 0.5) / len(before[0])
        end = w - bank + 31 + (bank - 36) * (slot + 0.5) / len(before[1])
        wire(ax, [(start, 88), (start, 74), (end, 74), (end, 61)], FIRE)
        ax.add_patch(Circle((start, 88), 1.7, color=FIRE))
        txt(ax, w / 2, 90, move, 9, FIRE, True)
        txt(ax, w / 2, 59, spec["link"], 8, LINE)
        legend()
    elif layout == "residency":
        for x, word in [(0.1, obj), (0.39, "Before migration"), (0.8, "After migration")]:
            txt(ax, x * w, h - 13, word, 10, INK, True)
        line(ax, 5, h - 27, w - 5, h - 27, INK)
        for i, p in enumerate(pages):
            y = h - 40 - i * 22
            if p == key:
                box(ax, 5, y - 10, w - 10, 20, "none", PEACH)
            txt(ax, 0.1 * w, y, p, 9, FIRE if p == key else INK, p == key)
            for state, x in ((before, 0.39), (after, 0.8)):
                bank = int(p in state[1])
                place = state[bank].index(p)
                txt(ax, w * x, y, f"{[left, right][bank]}  ·  slot {place}", 9, [BLUE, TEAL][bank])
            if p == key:
                wire(ax, [(0.54 * w, y), (0.65 * w, y)], FIRE)
        line(ax, 5, 28, w - 5, 28, GRAY)
        txt(ax, w / 2, 12, f"Only {move} changes location. Slot indices start at 0.", 8, LINE)
    else:
        x1, x2 = 0.24 * w, 0.76 * w
        for i, (x, title) in enumerate(((x1, left), (x2, right))):
            heading(x - 44, 165, title, i)
            line(ax, x, 119, x, 59, [BLUE, TEAL][i], 1.15, ls="--")
            group(x - 0.19 * w, 133, 0.38 * w, before[i], i)
            group(x - 0.19 * w, 45, 0.38 * w, after[i], i)
        wire(ax, [(x1, 89), (x2, 89)], FIRE)
        txt(ax, w / 2, 103, f"Transfer {move}", 9, FIRE, True)
        txt(ax, w / 2, 76, spec["link"], 8, LINE)
        txt(ax, w / 2, 133, "Before", 8)
        txt(ax, w / 2, 45, "After", 8)
        legend()
    return fig
