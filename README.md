# LLM Council for OpenClaw

An OpenClaw AgentSkill for running important questions, ideas, tradeoffs, and decisions through a structured council of AI advisors.

This skill is based on Andrej Karpathy's LLM Council methodology: multiple independent model/advisor responses, anonymous peer review, and a final chairman synthesis. This version adapts that pattern for **OpenClaw**, using OpenClaw sub-agents, run-state files, deterministic artifact scripts, and shareable council reports.

## What It Does

The skill convenes five independent advisor perspectives:

- **Contrarian** — finds risks, failure modes, and bad assumptions.
- **First Principles Thinker** — reframes the question from fundamentals.
- **Expansionist** — finds upside, leverage, and adjacent opportunity.
- **Outsider** — catches unclear framing and insider blind spots.
- **Executor** — turns the decision into practical next actions.

Then it runs anonymous peer review across the advisor outputs and produces a final council verdict.

## When To Use It

Use this for decisions where multiple perspectives materially improve judgment:

- Business strategy
- Product direction
- Pricing decisions
- Positioning choices
- Risky pivots
- High-stakes tradeoffs
- “Should I do X or Y?” decisions
- Ideas that need pressure-testing

Do **not** use it for simple factual lookups, summaries, trivial yes/no questions, or ordinary content generation.

## OpenClaw Features

This package is OpenClaw-native:

- Uses `sessions_spawn`-style sub-agent orchestration.
- Supports full advisor and peer-review workflow.
- Saves council state to run folders.
- Generates HTML reports and Markdown transcripts.
- Includes validation scripts so incomplete runs are caught.
- Includes moderator guidance for dedicated agents like **The Gray Council**.

## Package Structure

```text
llm-council/
├── SKILL.md
├── references/
│   ├── advisors.md
│   ├── artifacts.md
│   ├── chairman.md
│   ├── examples.md
│   ├── moderator.md
│   └── peer-review.md
└── scripts/
    ├── anonymize.py
    ├── build_artifacts.py
    ├── init_run.py
    └── validate_council_run.py
```

## Workflow

1. Frame the user’s decision neutrally.
2. Create a council run folder.
3. Spawn five advisors independently.
4. Save advisor outputs.
5. Anonymize responses A–E.
6. Spawn five peer reviewers.
7. Save peer reviews.
8. Immediately synthesize the final verdict after the fifth peer review.
9. Build report/transcript artifacts.
10. Validate the run.
11. Deliver the final result.

## Scripts

### `scripts/init_run.py`

Creates a council run folder and initial state file.

```bash
python3 scripts/init_run.py "Should I launch this product?" --base council-runs
```

### `scripts/anonymize.py`

Randomizes advisor outputs into `Response A` through `Response E`.

```bash
python3 scripts/anonymize.py council-runs/<run-folder>
```

### `scripts/build_artifacts.py`

Builds:

- `council-report-[timestamp].html`
- `council-transcript-[timestamp].md`

```bash
python3 scripts/build_artifacts.py council-runs/<run-folder> --title "My Council Report"
```

### `scripts/validate_council_run.py`

Checks that required advisor outputs, peer reviews, verdict sections, and artifacts exist.

```bash
python3 scripts/validate_council_run.py council-runs/<run-folder>
```

## Final Verdict Format

The chairman synthesis always uses this structure:

```markdown
## Where the Council Agrees

## Where the Council Clashes

## Blind Spots the Council Caught

## The Recommendation

## The One Thing to Do First
```

## Packaging

From the parent directory, package with OpenClaw’s skill packaging script:

```bash
python3 ~/.npm-global/lib/node_modules/openclaw/skills/skill-creator/scripts/package_skill.py ./llm-council ./dist
```

The packaged file will be:

```text
dist/llm-council.skill
```

## Notes

This skill is designed for OpenClaw, but the council pattern can be adapted to other agent runtimes that support parallel sub-agents or independent model calls.

The core principle is simple: independent advisors first, anonymous peer review second, decisive synthesis last.
