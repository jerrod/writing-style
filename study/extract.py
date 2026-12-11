import json, random, re, sys
from collections import defaultdict
from pathlib import Path

raw = Path(sys.argv[1])
out = Path(sys.argv[2])
SEED = 20261211
PER_REPO_CAP = 8
TOTAL = 24

def blocks(text):
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    for block in re.split(r"\n\s*\n", text):
        lines = [l.strip() for l in block.strip().splitlines()]
        if not lines or not lines[0]:
            continue
        if any(re.match(r"(#|[-*+] |\d+[.)] |\||>|<|!\[|\[!\[)", l) for l in lines):
            continue
        yield " ".join(lines)

def eligible(p):
    words = p.split()
    if not 40 <= len(words) <= 120:
        return False
    if len(re.findall(r"[.!?](\s|$)", p)) < 2:
        return False
    alpha = sum(1 for w in words if re.search(r"[A-Za-z]", w))
    return alpha / len(words) >= 0.8

by_repo = defaultdict(list)
seen = set()
for f in sorted(raw.rglob("*")):
    if not f.is_file():
        continue
    repo = f.relative_to(raw).parts[0]
    for p in blocks(f.read_text(errors="replace")):
        if eligible(p) and p not in seen:
            seen.add(p)
            by_repo[repo].append({"repo": repo, "path": str(f.relative_to(raw / repo)), "text": p})

rng = random.Random(SEED)
pool = []
for repo in sorted(by_repo):
    items = by_repo[repo]
    rng.shuffle(items)
    pool += items[:PER_REPO_CAP]
rng.shuffle(pool)
chosen = pool[:TOTAL]
for i, item in enumerate(chosen):
    item["id"] = f"p{i+1:02d}"
    item["split"] = "dev" if i < 8 else "test"
out.write_text(json.dumps(chosen, indent=2))
print({r: len(v) for r, v in sorted(by_repo.items())})
print("pool", len(pool), "chosen", len(chosen))
