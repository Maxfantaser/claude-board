#!/usr/bin/env python3
"""Lint your board checklists and print a blank report to fill in.

Checklist line format (board/standards/*.md):
    - [S-14] (auto) Analytics loads only after consent ...
    - [S-15] (manual) Every form has a consent line ...

Usage:
    python3 scripts/checklist.py lint   board/standards/*.md
    python3 scripts/checklist.py list   board/standards/site.md [--auto | --manual]
    python3 scripts/checklist.py report board/standards/site.md > report.md

lint exits with 1 if it finds a problem:
  - a line that looks like an item but does not match the format (typo in the ID or the tag),
  - the same ID twice (in one file or across files),
  - IDs in one file with different prefixes,
  - a gap in the numbering (warning only: a deleted item is fine, reusing its number is not).
No dependencies, Python 3.8+.
"""
import re
import sys
from pathlib import Path

ITEM = re.compile(r"^\s*- \[([A-Z]{1,3})-(\d{2,3})\] \((auto|manual)\) (\S.*)$")
LOOKS_LIKE_ITEM = re.compile(r"^\s*[-*]\s*\[\s*[A-Za-z]{1,3}\s*-?\s*\d+")


def parse(path):
    items, problems = [], []
    for n, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        m = ITEM.match(line)
        if m:
            prefix, num, kind, text = m.groups()
            items.append({"id": f"{prefix}-{num}", "prefix": prefix, "num": int(num),
                          "auto": kind == "auto", "text": text.strip(), "line": n})
        elif LOOKS_LIKE_ITEM.match(line):
            problems.append(f"{path}:{n}: looks like an item but does not match "
                            f"'- [X-01] (auto|manual) text': {line.strip()[:80]}")
    return items, problems


def lint(paths):
    errors, warnings, seen, total = [], [], {}, 0
    for p in paths:
        items, problems = parse(p)
        errors += problems
        total += len(items)
        if not items:
            warnings.append(f"{p}: no checklist items found")
            continue
        prefixes = {i["prefix"] for i in items}
        if len(prefixes) > 1:
            errors.append(f"{p}: mixed ID prefixes {sorted(prefixes)}")
        for i in items:
            if i["id"] in seen:
                errors.append(f"{p}:{i['line']}: duplicate ID {i['id']} (first at {seen[i['id']]})")
            else:
                seen[i["id"]] = f"{p}:{i['line']}"
        nums = sorted({i["num"] for i in items})
        missing = sorted(set(range(nums[0], nums[-1] + 1)) - set(nums))
        if missing:
            warnings.append(f"{p}: numbering gaps {missing} (fine if deleted; never reuse those numbers)")
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("error:", e)
    print(f"{total} items in {len(paths)} file(s), {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


def list_items(path, only=None):
    items, _ = parse(path)
    for i in items:
        if only == "auto" and not i["auto"] or only == "manual" and i["auto"]:
            continue
        print(f"{i['id']}\t{'auto' if i['auto'] else 'manual'}\t{i['text']}")
    return 0


def report(path):
    items, _ = parse(path)
    print(f"# Checklist report: {Path(path).name}\n")
    print("Result per item: PASS / FAIL / N/A. A FAIL needs a finding with location and fix.\n")
    print("| ID | Type | Item | Result | Evidence |")
    print("|----|------|------|--------|----------|")
    for i in items:
        text = i["text"].replace("|", "\\|")
        if len(text) > 90:
            text = text[:87] + "..."
        print(f"| {i['id']} | {'auto' if i['auto'] else 'manual'} | {text} |  |  |")
    print("\nVERDICT: APPROVED only if no item is FAIL.")
    return 0


def main(argv):
    if len(argv) < 2 or argv[0] not in {"lint", "list", "report"}:
        print(__doc__.strip())
        return 2
    cmd, rest = argv[0], argv[1:]
    flags = {a for a in rest if a.startswith("--")}
    paths = [a for a in rest if not a.startswith("--")]
    missing = [p for p in paths if not Path(p).is_file()]
    if missing or not paths:
        print("no such file: " + ", ".join(missing or ["(none given)"]), file=sys.stderr)
        return 2
    if cmd == "lint":
        return lint(paths)
    if cmd == "list":
        only = "auto" if "--auto" in flags else "manual" if "--manual" in flags else None
        return list_items(paths[0], only)
    return report(paths[0])


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
