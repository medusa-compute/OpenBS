#!/usr/bin/env python3
"""Inventory literal LaTeX dependencies and flag possible issues. Read-only, no TeX."""
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path


# Preserve line numbers while skipping comments, escaped characters and code.
SKIP = re.compile(
    r"\\begin\{(verbatim\*?|lstlisting|minted|comment)\}.*?\\end\{\1\}"
    r"|\\verb\*?([^a-zA-Z\s]).*?\2|\\[%\\]|%[^\n]*", re.S
)
COMMAND = re.compile(
    r"\\(?P<name>input|include|subfile|includegraphics|bibliography|addbibresource|"
    r"bibitem|label|(?:auto|eq|page|name|[cC])?ref|"
    r"(?:no|text|par|auto)?[cC]ite(?:t|p|alp|alt|author|year)?)"
    r"\*?\s*(?:\[[^\]]*\]\s*){0,2}\{(?P<value>[^{}]*)\}"
)
ENTRY = re.compile(r"(?im)^[ \t]*@(?!comment\b|string\b|preamble\b)\w+\s*[{(]\s*([^,\s]+)\s*,")
FLOAT = re.compile(r"\\begin\{((?:figure|table)\*?)\}(.*?)\\end\{\1\}", re.S)
PLACEHOLDER = re.compile(r"\b(?:TODO|TBD|FIXME|XXX)\b|\?\?")
SUFFIXES = {"input": ".tex", "include": ".tex", "subfile": ".tex",
            "bibliography": ".bib", "addbibresource": ".bib"}
GRAPHICS = (".pdf", ".png", ".jpg", ".jpeg", ".eps", ".svg")


def local_file(path, root):
    """Do not follow external inputs or read non-regular files."""
    try:
        target = path.resolve()
        if target.is_relative_to(root) and target.is_file():
            return target
    except (OSError, RuntimeError, ValueError):
        pass
    return None


def inspect(main):
    main = main.resolve()
    root = main.parent
    pending = [main]
    seen = set()
    labels, refs, entries, citations = (defaultdict(list) for _ in range(4))
    report = dict(files=[], graphics=[], floats=[], issues=[], labels=labels, references=refs,
                  bibliography=entries, citations=citations)
    graphics_dirs = [root]

    def flag(kind, location):
        report["issues"].append({"kind": kind, **location})

    while pending:
        path = pending.pop()
        if path in seen:
            continue
        seen.add(path)
        name = str(path.relative_to(root))
        try:
            source = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as exc:
            flag("unreadable-file", {"file": name, "error": str(exc)})
            continue
        report["files"].append(name)

        is_bib = path.suffix.lower() == ".bib"
        if not is_bib:
            source = SKIP.sub(lambda m: "\n" * m[0].count("\n"), source)

        def location(match, value):
            return {"file": name, "line": source.count("\n", 0, match.start()) + 1,
                    "search": value}

        if is_bib:
            for match in ENTRY.finditer(source):
                key = match[1]
                entries[key].append(location(match, key))
            continue

        for group in re.findall(r"\\graphicspath\s*\{((?:\s*\{[^{}]*\})+\s*)\}", source):
            graphics_dirs.extend(root / d for d in re.findall(r"\{([^{}]+)\}", group))
        for match in PLACEHOLDER.finditer(source):
            flag("possible-placeholder", location(match, match[0]))
        for match in FLOAT.finditer(source):
            environment, body = match.groups()
            keys = [k.strip() for k in re.findall(r"\\label\s*\{([^{}]+)\}", body)]
            caption = re.search(r"\\caption\b", body)
            anchor = keys[0] if keys else r"\begin{" + environment + "}"
            report["floats"].append(dict(location(match, anchor), environment=environment,
                                         labels=keys, caption_present=bool(caption)))
        for match in COMMAND.finditer(source):
            command, value = match["name"], match["value"].strip()
            if not value or "\\" in value or "#" in value:
                flag("dynamic-argument", location(match, value or match[0]))
                continue
            if command == "includegraphics":
                report["graphics"].append(location(match, value))
            elif command in SUFFIXES:
                names = value.split(",") if command == "bibliography" else [value]
                for item in names:
                    if not item.strip():
                        flag("empty-input", location(match, value))
                        continue
                    candidate = root / item.strip()
                    if not candidate.suffix:
                        candidate = root / (item.strip() + SUFFIXES[command])
                    target = local_file(candidate, root)
                    if target is None:
                        flag("unresolved-input", location(match, item.strip()))
                    elif target.suffix.lower() in {".tex", ".bib", ".ltx"}:
                        pending.append(target)
                    else:
                        flag("unsupported-input", location(match, item.strip()))
            else:
                if command == "label":
                    records = labels
                elif command == "bibitem":
                    records = entries
                elif command.endswith("ref"):
                    records = refs
                else:
                    records = citations
                for key in map(str.strip, value.split(",")):
                    if key and not (command == "nocite" and key == "*"):
                        records[key].append(location(match, key))

    # A separate included preamble may supply the graphics directories.
    for graphic in report["graphics"]:
        value = graphic["search"]
        candidates = [value] if Path(value).suffix else [value + ext for ext in GRAPHICS]
        paths = (directory / item for directory in graphics_dirs for item in candidates)
        for path in paths:
            found = local_file(path, root)
            if found:
                graphic["resolved"] = str(found.relative_to(root))
                break
        else:
            flag("unresolved-graphic", graphic)

    for item in report["floats"]:
        if not item["caption_present"]:
            flag("missing-caption", item)
        if not item["labels"]:
            flag("unlabeled-float", item)
        elif not any(key in refs for key in item["labels"]):
            flag("unreferenced-float", item)

    for definitions, uses, kind in [(labels, refs, "label"), (entries, citations, "bib-key")]:
        for occurrences in definitions.values():
            for duplicate in occurrences[1:]:
                flag("duplicate-" + kind, duplicate)
        for key, occurrences in uses.items():
            if key not in definitions:
                for occurrence in occurrences:
                    flag("unresolved-" + kind, occurrence)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("main", type=Path, help="root .tex file (Python 3.9+)")
    args = parser.parse_args()
    if not args.main.is_file() or args.main.suffix.lower() != ".tex":
        parser.error("provide a readable root .tex file")
    print(json.dumps(inspect(args.main), ensure_ascii=False, indent=2))
