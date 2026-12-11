#!/usr/bin/env python3
"""Score the writing study and test it the way study/PROTOCOL.md says.

Usage: python3 study/analyze.py <dev|test>

Two outcomes, each compared pair by pair on the same paragraphs:
- Kept meaning: the reply has a rewrite and Haiku judges that it kept the meaning (exact McNemar).
- Reading grade: the Flesch-Kincaid grade of the rewrite, lower is plainer (exact sign test).
Holm's correction runs across every test in the run.
"""
import json
import math
import re
import statistics
import sys
from pathlib import Path

RESULTS = Path(__file__).resolve().parent / "results"
ARMS = {"plugin": ("plugin.json", "with"), "none": ("plugin.json", "without"), "one-line": ("one-line.json", "with")}
COMPARISONS = [("plugin", "none"), ("plugin", "one-line")]
GRADERS = ["has-rewrite", "no-banned-words", "no-tacked-which-or-so", "no-passive-with-by", "keeps-meaning"]


def wilson(passed, n, z=1.96):
    if n == 0:
        return 0.0, 0.0
    p = passed / n
    middle = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return max(0.0, middle - half), min(1.0, middle + half)


def mcnemar(b, c):
    n = b + c
    if n == 0:
        return 1.0
    tail = sum(math.comb(n, k) for k in range(min(b, c) + 1)) / 2**n
    return min(1.0, 2 * tail)


def holm(pvalues):
    order = sorted(range(len(pvalues)), key=lambda i: pvalues[i])
    adjusted, running = [0.0] * len(pvalues), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (len(pvalues) - rank) * pvalues[i]))
        adjusted[i] = running
    return adjusted


def readable_text(reply):
    found = re.search(r"<rewrite>([\s\S]*?)</rewrite>", reply)
    text = found.group(1) if found else ""
    text = re.sub(r"`[^`]*`", "code", text)
    return re.sub(r"[*_#>]|^\s*[-\d.]+\s", " ", text, flags=re.M)


def syllables(word):
    word = word.lower().rstrip("e") or word.lower()
    return max(1, len(re.findall(r"[aeiouy]+", word)))


def grade(reply):
    text = readable_text(reply)
    words = re.findall(r"[A-Za-z]+(?:'[a-z]+)?", text)
    sentences = [s for s in re.split(r"[.!?]+\s|\n\s*\n|\n\s*(?=[-\d])", text) if re.search(r"[A-Za-z]", s)]
    if not words or not sentences:
        return None
    return 0.39 * len(words) / len(sentences) + 11.8 * sum(map(syllables, words)) / len(words) - 15.59


def load(folder):
    rows = {}
    for arm, (file, side) in ARMS.items():
        path = folder / file
        if not path.exists():
            continue
        for case in json.loads(path.read_text())["cases"]:
            run = case["arms"][side][0]
            if run["error"]:
                sys.exit(f"{folder.name} {arm} {case['name']}: {run['error']}")
            graders = {g["name"]: g["passed"] for g in run["graders"]}
            key = f"{arm}/{case['name']}"
            rows[key] = {
                "arm": arm,
                "case": case["name"],
                "passed": graders.get("has-rewrite", False) and graders.get("keeps-meaning", False),
                "graders": graders,
                "grade": grade(next((g.get("evidence") or "" for g in run["graders"] if g["name"] == "keeps-meaning"), "")),
                "cost": run["costUsd"] + run.get("judgeCostUsd", 0),
            }
    return rows


def compare(model, outcome, kind, better):
    tests = []
    for a, b in COMPARISONS:
        if a in outcome and b in outcome:
            cases = [c for c in sorted(set(outcome[a]) & set(outcome[b])) if None not in (outcome[a][c], outcome[b][c])]
            wins = sum(better(outcome[a][c], outcome[b][c]) for c in cases)
            losses = sum(better(outcome[b][c], outcome[a][c]) for c in cases)
            tests.append((model, kind, f"{a} vs {b}", wins, losses, mcnemar(wins, losses)))
    return tests


def main(split):
    folders = sorted(p for p in RESULTS.glob(f"*-{split}") if (p / "plugin.json").exists())
    lines, tests, per_grader = [], [], []
    lines.append("| Model | Arm | Kept meaning | 95% interval | Median reading grade | Cost |")
    lines.append("|---|---|---|---|---|---|")
    for folder in folders:
        model = folder.name.removesuffix(f"-{split}")
        rows = load(folder)
        kept, grades = {}, {}
        for arm in ARMS:
            arm_rows = [r for r in rows.values() if r["arm"] == arm]
            if not arm_rows:
                continue
            kept[arm] = {r["case"]: r["passed"] for r in arm_rows}
            grades[arm] = {r["case"]: r["grade"] for r in arm_rows}
            passed, n = sum(kept[arm].values()), len(arm_rows)
            low, high = wilson(passed, n)
            measured = [g for g in grades[arm].values() if g is not None]
            median = f"{statistics.median(measured):.1f}" if measured else "none"
            cost = sum(r["cost"] for r in arm_rows)
            lines.append(f"| {model} | {arm} | {passed}/{n} | {low:.0%}–{high:.0%} | {median} | ${cost:.2f} |")
            rates = [sum(r["graders"].get(g, False) for r in arm_rows) for g in GRADERS]
            per_grader.append(f"| {model} | {arm} | " + " | ".join(f"{x}/{n}" for x in rates) + " |")
        tests += compare(model, kept, "kept meaning", lambda x, y: x and not y)
        tests += compare(model, grades, "reading grade", lambda x, y: x < y)
    adjusted = holm([t[5] for t in tests])
    lines += ["", "| Model | Outcome | Comparison | Plugin better | Other better | p | Holm p |", "|---|---|---|---|---|---|---|"]
    for (model, kind, pair, wins, losses, p), q in zip(tests, adjusted):
        lines.append(f"| {model} | {kind} | {pair} | {wins} | {losses} | {p:.3g} | {q:.3g} |")
    lines += ["", "| Model | Arm | " + " | ".join(GRADERS) + " |", "|---|---|" + "---|" * len(GRADERS)] + per_grader
    originals = [grade(f"<rewrite>{p['text']}</rewrite>") for p in json.loads((RESULTS.parent / "paragraphs.json").read_text()) if p["split"] == split]
    lines += ["", f"The original paragraphs have a median reading grade of {statistics.median(originals):.1f}."]
    report = "\n".join(lines) + "\n"
    (RESULTS / f"{split}-summary.md").write_text(report)
    print(report)


main(sys.argv[1])
