#!/usr/bin/env python3
"""Build council transcript markdown and self-contained HTML report from a run folder."""
import argparse, json, re
from datetime import datetime
from html import escape
from pathlib import Path

ADVISORS = [
    ("The Contrarian", "advisor-contrarian.md"),
    ("The First Principles Thinker", "advisor-first-principles.md"),
    ("The Expansionist", "advisor-expansionist.md"),
    ("The Outsider", "advisor-outsider.md"),
    ("The Executor", "advisor-executor.md"),
]

def read(p: Path, default=""):
    return p.read_text(encoding="utf-8").strip() if p.exists() else default

def slugify(text):
    return re.sub(r"[^a-zA-Z0-9_-]+", "-", text.strip()).strip("-").lower()[:80] or "council"

def md_section(title, body):
    return f"## {title}\n\n{body.strip() if body.strip() else '[missing]'}\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run_dir")
    ap.add_argument("--timestamp", default=None, help="Timestamp for filenames, default current local time YYYY-MM-DD-HHMM")
    ap.add_argument("--title", default="LLM Council Report")
    args = ap.parse_args()
    run = Path(args.run_dir)
    run.mkdir(parents=True, exist_ok=True)
    ts = args.timestamp or datetime.now().strftime("%Y-%m-%d-%H%M")
    original = read(run / "original-question.md")
    framed = read(run / "framed-question.md")
    verdict = read(run / "synthesis.md") or read(run / "chairman-verdict.md")
    anon = {}
    if (run / "anonymized.json").exists():
        anon = json.loads(read(run / "anonymized.json"))
    advisor_md = []
    for title, filename in ADVISORS:
        advisor_md.append(md_section(title, read(run / filename)))
    reviews = []
    for i in range(1, 6):
        reviews.append(md_section(f"Reviewer {i}", read(run / f"review-{i}.md")))
    mapping = anon.get("mapping", {})
    mapping_md = "\n".join(f"- Response {k} = {v.get('role','unknown')} ({v.get('file','')})" for k, v in mapping.items()) or "[missing]"
    transcript = f"""# LLM Council Transcript — {args.title}

**Timestamp:** {ts}  

# Original Question

{original or '[missing]'}

# Framed Question

{framed or '[missing]'}

# Advisor Responses

{chr(10).join(advisor_md)}
---

# Peer Reviews

## Anonymization Mapping

{mapping_md}

{chr(10).join(reviews)}
---

# Council Verdict

{verdict or '[missing]'}
"""
    transcript_path = run / f"council-transcript-{ts}.md"
    transcript_path.write_text(transcript, encoding="utf-8")

    def card(title, body):
        return f"<section class='card'><h2>{escape(title)}</h2><pre>{escape(body or '[missing]')}</pre></section>"
    advisor_cards = "".join(f"<details><summary>{escape(t)}</summary><pre>{escape(read(run / f) or '[missing]')}</pre></details>" for t, f in ADVISORS)
    review_cards = "".join(f"<details><summary>Reviewer {i}</summary><pre>{escape(read(run / f'review-{i}.md') or '[missing]')}</pre></details>" for i in range(1,6))
    html = f"""<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>{escape(args.title)}</title><style>
body{{margin:0;background:#f7f8fb;color:#172033;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Arial,sans-serif;line-height:1.55}}main{{max-width:1060px;margin:auto;padding:36px 20px 60px}}.card{{background:white;border:1px solid #dfe5ef;border-radius:16px;padding:22px;margin:18px 0;box-shadow:0 8px 24px rgba(23,32,51,.04)}}h1{{margin-bottom:4px}}h2{{border-bottom:1px solid #dfe5ef;padding-bottom:8px}}pre{{white-space:pre-wrap;font-family:inherit;background:#fbfcff;border:1px solid #dfe5ef;border-radius:12px;padding:16px}}details{{background:white;border:1px solid #dfe5ef;border-radius:12px;padding:12px 16px;margin:10px 0}}summary{{cursor:pointer;font-weight:700}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}}.pill{{background:#fff;border:1px solid #dfe5ef;border-radius:14px;padding:14px}}.tag{{display:inline-block;border-radius:999px;background:#e0ecff;color:#1d4ed8;padding:3px 9px;font-size:12px;font-weight:700}}
</style></head><body><main><h1>{escape(args.title)}</h1><p>Generated {escape(ts)}</p>{card('Question', framed or original)}<section class='card'><h2>Final Synthesis</h2><pre>{escape(verdict or '[missing]')}</pre></section><section class='card'><h2>Agreement / Disagreement Visual</h2><div class='grid'><div class='pill'><b>Contrarian</b><br><span class='tag'>risk</span></div><div class='pill'><b>First Principles</b><br><span class='tag'>reframe</span></div><div class='pill'><b>Expansionist</b><br><span class='tag'>upside</span></div><div class='pill'><b>Outsider</b><br><span class='tag'>fresh eyes</span></div><div class='pill'><b>Executor</b><br><span class='tag'>next action</span></div></div></section><section class='card'><h2>Advisor Responses</h2>{advisor_cards}</section><section class='card'><h2>Peer Reviews</h2><pre>{escape(mapping_md)}</pre>{review_cards}</section><footer>Full transcript: {escape(transcript_path.name)}</footer></main></body></html>"""
    report_path = run / f"council-report-{ts}.html"
    report_path.write_text(html, encoding="utf-8")
    print(transcript_path)
    print(report_path)

if __name__ == "__main__":
    main()
