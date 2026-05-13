#!/usr/bin/env python3
"""Randomize advisor outputs as Response A-E and save anonymized.json."""
import argparse, json, random, string
from pathlib import Path

ADVISORS = [
    ("contrarian", "advisor-contrarian.md"),
    ("first-principles", "advisor-first-principles.md"),
    ("expansionist", "advisor-expansionist.md"),
    ("outsider", "advisor-outsider.md"),
    ("executor", "advisor-executor.md"),
]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir", help="Council run directory")
    ap.add_argument("--seed", type=int, default=None, help="Optional deterministic seed")
    args = ap.parse_args()
    run = Path(args.run_dir)
    items = []
    missing = []
    for role, filename in ADVISORS:
        p = run / filename
        if p.exists() and p.read_text(encoding="utf-8").strip():
            items.append({"role": role, "file": filename, "text": p.read_text(encoding="utf-8").strip()})
        else:
            missing.append({"role": role, "file": filename})
    rng = random.Random(args.seed)
    rng.shuffle(items)
    responses = []
    mapping = {}
    for letter, item in zip(string.ascii_uppercase, items):
        responses.append({"letter": letter, "text": item["text"]})
        mapping[letter] = {"role": item["role"], "file": item["file"]}
    out = {"responses": responses, "mapping": mapping, "missing": missing}
    (run / "anonymized.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(run / "anonymized.json")
    if missing:
        print(f"WARNING: missing {len(missing)} advisor output(s)")

if __name__ == "__main__":
    main()
