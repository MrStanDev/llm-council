# LLM Council for OpenClaw

OpenClaw AgentSkill for pressure-testing important decisions with independent advisors, anonymous peer review, and a final chairman verdict.

Built by **Stan Sotnik** of **MrStan.dev**.

Based on **Andrej Karpathy’s LLM Council methodology**, adapted for **OpenClaw** with sub-agent orchestration, run-state files, deterministic artifact scripts, and shareable reports.

## Creator

**Stan Sotnik / MrStan.dev**

- Website: <https://mrstan.dev>
- TikTok: <https://www.tiktok.com/@mrstan.dev>
- Instagram: <https://www.instagram.com/mrstandev/>
- LinkedIn: <https://www.linkedin.com/in/stansotnik/>
- YouTube: <https://www.youtube.com/channel/UCmp3Hl26m-0G0tRtwuXqrdQ>
- X: <https://x.com/MrStanDev>

MrStan.dev focuses on practical AI, automation, business systems, and implementation-first guidance.

## What The Skill Does

The skill convenes five advisor perspectives:

- **Contrarian**: finds risks, failure modes, and weak assumptions.
- **First Principles Thinker**: reframes the question from fundamentals.
- **Expansionist**: finds upside, leverage, and adjacent opportunity.
- **Outsider**: catches unclear framing and insider blind spots.
- **Executor**: turns the decision into practical next actions.

After the advisor round, the skill anonymizes the responses, runs five peer reviewers, and produces a chairman synthesis.

## Use Cases

Use it for decisions where one answer is too fragile:

- Business strategy
- Product direction
- Pricing
- Positioning
- Risky pivots
- High-stakes tradeoffs
- “Should I do X or Y?” decisions
- Ideas that need pressure-testing

Skip it for factual lookups, summaries, trivial yes/no questions, and ordinary content generation.

## OpenClaw Features

- Uses OpenClaw sub-agents for advisor and reviewer rounds.
- Saves each council run to a folder.
- Randomizes advisor outputs before peer review.
- Builds HTML reports and Markdown transcripts.
- Validates required files and verdict sections before delivery.
- Includes moderator guidance for dedicated agents such as **The Gray Council**.

## Package Structure

```text
llm-council/
├── SKILL.md
├── README.md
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

1. Frame the decision.
2. Create a council run folder.
3. Spawn five advisors in parallel.
4. Save advisor outputs.
5. Anonymize responses A–E.
6. Spawn five peer reviewers in parallel.
7. Save peer reviews.
8. Synthesize the chairman verdict after the fifth peer review.
9. Build report and transcript artifacts.
10. Validate the run.
11. Deliver the result.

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

Checks required advisor outputs, peer reviews, verdict sections, and artifacts.

```bash
python3 scripts/validate_council_run.py council-runs/<run-folder>
```

## Verdict Format

```markdown
## Where the Council Agrees

## Where the Council Clashes

## Blind Spots the Council Caught

## The Recommendation

## The One Thing to Do First
```

## Packaging

From the parent directory:

```bash
python3 ~/.npm-global/lib/node_modules/openclaw/skills/skill-creator/scripts/package_skill.py ./llm-council ./dist
```

Output:

```text
dist/llm-council.skill
```

## Principle

Independent advisors first. Anonymous peer review second. Decisive synthesis last.
