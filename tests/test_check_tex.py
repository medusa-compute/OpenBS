"""Exercise the manuscript preflight as a user would, without TeX or network."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECK = (Path(__file__).resolve().parents[1] /
         "plugins/openbs/skills/openbs-check/scripts/check_tex.py")


class PaperCheck(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "paper project"
        self.root.mkdir()

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def scan(self, main):
        self.write("paper.tex", main)
        result = subprocess.run([sys.executable, str(CHECK), str(self.root / "paper.tex")],
                                text=True, capture_output=True, check=True, cwd=self.root.parent)
        return json.loads(result.stdout)

    def test_inputs_bibliography_and_graphics(self):
        self.write("style.tex", r"\graphicspath{{figures/}{assets/}}")
        self.write("body/sections.tex", r"""
\label{sec:a}
\includegraphics[width=.5\textwidth]{示例}
\citep[see][p. 2]{a,b} and \textcite{c}
\input{appendix}
""")
        self.write("appendix.tex", r"\label{app}\Cref{sec:a,app}\nocite{*}")
        self.write("first.bib", "@article{a,\n}\n@inproceedings(b,\n)")
        self.write("second.bib", '@string{abc="ABC"}\n@book{c,\n}')
        self.write("assets/示例.pdf", "")
        report = self.scan(r"\input{style}\include{body/sections}\bibliography{first,second}")
        self.assertEqual(report["issues"], [])
        self.assertEqual(set(report["citations"]), {"a", "b", "c"})
        self.assertEqual(set(report["bibliography"]), {"a", "b", "c"})
        self.assertEqual(report["graphics"][0]["resolved"], "assets/示例.pdf")
        self.assertEqual(len(report["files"]), 6)

    def test_searchable_locations_and_duplicates(self):
        self.write("refs.bib", "@book{twice,\n}\n@article{twice,\n}")
        report = self.scan(r"""\addbibresource{refs.bib}
\label{dup}\label{dup}
\ref{fig:missing} \citet*{twice,absent}
\includegraphics{missing.png}
TODO
""")
        self.assertCountEqual([(i["kind"], i["search"], i["line"]) for i in report["issues"]], [
            ("duplicate-bib-key", "twice", 3), ("duplicate-label", "dup", 2),
            ("unresolved-label", "fig:missing", 3), ("unresolved-bib-key", "absent", 3),
            ("unresolved-graphic", "missing.png", 4), ("possible-placeholder", "TODO", 5)])
        self.assertEqual(report["bibliography"]["twice"][1]["file"], "refs.bib")

    def test_comments_literals_and_escaped_percent(self):
        report = self.scan(r"""% \input{old} TODO
\verb|\cite{old}| \begin{verbatim}
\ref{old} TBD
\end{verbatim}
80\% \cite{live} \\% \cite{old}
\bibitem[Author]{live}
""")
        self.assertEqual(report["issues"], [])
        self.assertEqual(report["citations"]["live"][0]["line"], 5)

    def test_cycles_unavailable_inputs_and_external_symlink(self):
        self.write("nested.tex", r"\input{paper}\input{absent}\input{\partname}")
        self.write("../outside.tex", r"\label{outside}")
        (self.root / "link.tex").symlink_to(self.root.parent / "outside.tex")
        report = self.scan(r"\input{nested}\input{link}\input{../outside}")
        self.assertEqual(set(report["files"]), {"paper.tex", "nested.tex"})
        self.assertEqual(report["labels"], {})
        self.assertCountEqual([i["kind"] for i in report["issues"]],
                              ["unresolved-input"] * 3 + ["dynamic-argument"])

    def test_recheck_after_edit(self):
        main = r"\input{body}\ref{target}"
        self.write("body.tex", r"\label{old}")
        self.assertEqual(self.scan(main)["issues"][0]["kind"], "unresolved-label")
        self.write("body.tex", r"\label{target}")
        self.assertEqual(self.scan(main)["issues"], [])

    def test_orphan_floats_and_cross_file_references(self):
        self.write("results.tex", r"""
\begin{figure*}\caption{Timing}\label{fig:t}\end{figure*}
\begin{table}\caption{Accuracy}\label{tab:a}\end{table}
\begin{figure}
% \caption{old}
\end{figure}
""")
        report = self.scan(r"\input{results} See \autoref{fig:t}. % \ref{tab:a}")
        self.assertEqual(len(report["floats"]), 3)
        self.assertCountEqual([(i["kind"], i["search"]) for i in report["issues"]], [
            ("unreferenced-float", "tab:a"), ("missing-caption", r"\begin{figure}"),
            ("unlabeled-float", r"\begin{figure}")])


if __name__ == "__main__":
    unittest.main()
