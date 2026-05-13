#!/usr/bin/env python3
"""Validate a council run folder has required files/sections."""
import argparse, json, sys
from pathlib import Path

ADVISOR_FILES = [
    "advisor-contrarian.md",
    "advisor-first-principles.md",
    "advisor-expansionist.md",
    "advisor-outsider.md",
    "advisor-executor.md",
]
REQUIRED_VERDICT_SECTIONS = [
    "Where the Council Agrees",
    "Where the Council Clashes",
    "Blind Spots the Council Caught",
    "The Recommendation",
    "The One Thing to Do First",
]

def nonempty(p: Path) -> bool:
    return p.exists() and bool(p.read_text(encoding="utf-8").strip())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--allow-partial", action="store_true")
    args = ap.parse_args()
    run = Path(args.run_dir)
    errors = []
    warnings = []
    if not run.exists():
        errors.append(f"run_dir does not exist: {run}")
    for name in ["original-question.md", "framed-question.md"]:
        if not nonempty(run / name):
            errors.append(f"missing or empty {name}")
    if not (nonempty(run / "synthesis.md") or nonempty(run / "chairman-verdict.md")):
        errors.append("missing or empty synthesis.md")
    missing_advisors = [name for name in ADVISOR_FILES if not nonempty(run / name)]
    if missing_advisors:
        (warnings if args.allow_partial else errors).append("missing advisor files: " + ", ".join(missing_advisors))
    review_files = sorted(run.glob("review-*.md"))
    nonempty_reviews = [p for p in review_files if nonempty(p)]
    if len(nonempty_reviews) < 5:
        (warnings if args.allow_partial else errors).append(f"expected 5 peer reviews, found {len(nonempty_reviews)}")
    if not nonempty(run / "anonymized.json"):
        errors.append("missing anonymized.json")
    else:
        try:
            json.loads((run / "anonymized.json").read_text(encoding="utf-8"))
        except Exception as e:
            errors.append(f"invalid anonymized.json: {e}")
    verdict_path = run / "synthesis.md" if (run / "synthesis.md").exists() else run / "chairman-verdict.md"
    verdict = verdict_path.read_text(encoding="utf-8") if verdict_path.exists() else ""
    for section in REQUIRED_VERDICT_SECTIONS:
        if section not in verdict:
            errors.append(f"synthesis missing section: {section}")
    reports = list(run.glob("council-report-*.html"))
    transcripts = list(run.glob("council-transcript-*.md"))
    if not reports:
        warnings.append("no council-report-*.html found")
    if not transcripts:
        warnings.append("no council-transcript-*.md found")
    for w in warnings:
        print("WARNING:", w)
    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        sys.exit(1)
    print("Council run valid")

if __name__ == "__main__":
    main()
