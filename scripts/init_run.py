#!/usr/bin/env python3
"""Initialize a council run folder with state and question files."""
import argparse, json, re
from datetime import datetime
from pathlib import Path

def slugify(s):
    return re.sub(r"[^a-zA-Z0-9_-]+", "-", s.lower()).strip("-")[:60] or "council"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("question")
    ap.add_argument("--base", default="council-runs")
    ap.add_argument("--slug", default=None)
    args = ap.parse_args()
    ts = datetime.now().strftime("%Y-%m-%d-%H%M")
    run = Path(args.base) / f"{ts}-{args.slug or slugify(args.question)}"
    run.mkdir(parents=True, exist_ok=True)
    (run / "original-question.md").write_text(args.question.strip() + "\n", encoding="utf-8")
    (run / "state.json").write_text(json.dumps({"timestamp": ts, "phase": "initialized", "runDir": str(run)}, indent=2), encoding="utf-8")
    print(run)

if __name__ == "__main__":
    main()
