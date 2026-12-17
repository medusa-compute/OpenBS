"""Exercise scientific semantics, template coverage and portable figure exports."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

FIGURE = Path(__file__).resolve().parents[1] / "plugins/openbs/skills/openbs-figure"
sys.path.insert(0, str(FIGURE))
try:
    import charts
    import diagrams
    import figure
    import numpy as np
    from PIL import Image
except ModuleNotFoundError as error:
    if error.name not in {"matplotlib", "numpy", "PIL"}:
        raise
    raise unittest.SkipTest("install the figure skill's requirements.txt") from error


class Measurements(unittest.TestCase):
    def test_pivot_and_round_trip(self):
        raw = "method,load,p99,other\nA,2,10,q\nB,1,7,q\nB,2,15,z\nA,1,9,z"
        data = charts.read_csv(raw, "load", ["p99"], "method")
        self.assertEqual(data.series, ["A", "B"])
        self.assertEqual(data.labels, ["2", "1"])
        np.testing.assert_array_equal(data.values, [[10, 15], [9, 7]])
        self.assertEqual(figure.choose_chart(data), "line")
        reread = charts.read_csv(data.csv_text())
        x, values, _ = charts.domain(reread)
        np.testing.assert_array_equal(x, [1, 2])
        np.testing.assert_array_equal(values, [[9, 7], [10, 15]])

    def test_refuse_invalid_data(self):
        for csv in [
            "x,a,a\n1,2,3",
            "x,y\n1,",
            "x,y\n1,NaN",
            "x,y\n1,inf",
            "x,y\n1,2\n1,3",
            "x,y\n1,2,3",
            "x,y",
        ]:
            with self.subTest(csv=csv), self.assertRaises(ValueError):
                charts.read_csv(csv)
        with self.assertRaises(ValueError):
            charts.read_csv("x,y,s\n1,3,A\n2,4,B", "x", ["y"], "s")
        for name in ("geomean", "speedup", "percent-area", "log-y"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                charts.validate(name, charts.read_csv("x,a,b\n1,0,0\n2,1,2"), {})

    def test_summary_statistics(self):
        raw = np.array([[1, 2, 3], [2, 4, 6]])
        mean, low, high, _ = charts.interval("ribbon-sd", raw)
        np.testing.assert_allclose([mean, low, high], [[2, 4], [1, 2], [3, 6]])
        _, low, high, _ = charts.interval("median-iqr", raw)
        np.testing.assert_allclose([low, high], [[1.5, 3], [2.5, 5]])

    def test_speedup_and_totals(self):
        data = charts.read_csv("workload,baseline,new\nA,20,10\nB,5,10")
        for name, expected in [("speedup", [2, 0.5]), ("delta", [-10, 5])]:
            fig = figure.build(name, None, data, {})
            self.addCleanup(figure.plt.close, fig)
            np.testing.assert_allclose([p.get_height() for p in fig.axes[0].patches], expected)
        fig = figure.build("motivation", None, data, {})
        self.addCleanup(figure.plt.close, fig)
        for ax, expected in zip(fig.axes, ([30, 15], [1, 1])):
            totals = np.array([p.get_width() for p in ax.patches]).reshape(2, 2).sum(axis=0)
            np.testing.assert_allclose(totals, expected)


class Figures(unittest.TestCase):
    def setUp(self):
        figure.style()
        self.addCleanup(figure.plt.close, "all")

    def test_all_example_layouts(self):
        self.assertTrue(charts.TEMPLATES.keys().isdisjoint(diagrams.TEMPLATES))
        for name in figure.TEMPLATES:
            plot = name in charts.TEMPLATES
            data = charts.demo(name) if plot else diagrams.example(name)
            for _, layout in figure.choices(name, 1 if plot else 4):
                with self.subTest(name=name, layout=layout):
                    opt = {"title": "Illustrative data", "target": 29} if plot else {}
                    fig = figure.build(name, layout, data, opt)
                    self.assertFalse(figure.audit(fig)["issues"])
                    figure.plt.close(fig)

    def test_overlaps_and_print_scale_are_flagged(self):
        fig, ax = diagrams.canvas(figure.plt, 300, 100)
        patch = diagrams.box(ax, 120, 20, 60, 60)
        text = diagrams.txt(ax, 155, 50, "Too long to fit this box")
        text.frame = patch
        diagrams.txt(ax, 155, 50, "B")
        issues = figure.audit(fig, 2)["issues"]
        for hint in ("overlap", "off-center", "exceeds box", "small text"):
            self.assertTrue(any(hint in issue for issue in issues))

    def test_invalid_diagrams(self):
        spec = diagrams.example("kv-migration")
        for change in [{"move": "unknown"}, {"slot": 0}, {"move": "D"}]:
            with self.assertRaises(ValueError):
                figure.build("kv-migration", "route", {**spec, **change}, {})
        with self.assertRaises(ValueError):
            figure.build("pipeline", "flow", {"layers": [["cpu:A"]], "edges": [[0, 2]]}, {})

    def test_portable_export_and_redraw(self):
        with tempfile.TemporaryDirectory() as work:
            base = Path(work) / "source bundle"
            result = Path(work) / "edited"
            csv = Path(work) / "test.csv"
            csv.write_text("Load,CPU,GPU\n2,9,8\n4,12,10\n", encoding="utf-8")
            subprocess.run(
                [
                    sys.executable,
                    str(FIGURE / "figure.py"),
                    "render",
                    "auto",
                    "--csv",
                    str(csv),
                    "--out",
                    str(base),
                    "--variants",
                    "3",
                    "--strict",
                ],
                cwd=work,
                check=True,
                capture_output=True,
            )
            self.assertTrue((base / "preview.png").is_file())
            svg = ElementTree.parse(base / "line.svg")
            self.assertTrue(svg.findall(".//{*}text"))
            self.assertFalse(svg.findall(".//{*}image"))
            self.assertTrue((base / "line.pdf").read_bytes().startswith(b"%PDF"))
            with Image.open(base / "line.png") as image:
                self.assertAlmostEqual(image.info["dpi"][0], 300, places=1)
            csv.unlink()
            (base / "values.csv").write_text("Load,New,Old\n2,1,8\n4,2,10\n", encoding="utf-8")
            subprocess.run(
                [sys.executable, str(base / "redraw.py"), str(result)],
                cwd=work,
                check=True,
                capture_output=True,
            )
            self.assertIn("New", (result / "line.svg").read_text(encoding="utf-8"))
            self.assertEqual(len(json.loads((result / "checks.json").read_text())), 3)


if __name__ == "__main__":
    unittest.main()
