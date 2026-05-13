---
name: llm-council
description: "Run important questions, ideas, tradeoffs, or decisions through a full council of 5 AI advisors who independently analyze, anonymously peer-review each other, and synthesize a decisive final verdict. Based on Andrej Karpathy's LLM Council methodology. Use for explicit triggers: 'council this', 'run the council', 'war room this', 'pressure-test this', 'stress-test this', 'debate this'. Also use when a real decision has stakes, multiple viable options, uncertainty, and the user asks 'should I X or Y', 'which option', 'what would you do', 'is this the right move', 'validate this', 'get multiple perspectives', 'I can’t decide', or 'I’m torn between'. Do not use for simple factual lookups, trivial yes/no questions, summaries, or creation tasks without a meaningful judgment call."
---

# LLM Council

One AI gives one answer. That answer may be strong, weak, biased, or incomplete. The council gives you multiple independent perspectives before anyone sees anyone else's work.

This skill adapts **Andrej Karpathy's LLM Council methodology** for **OpenClaw**. Karpathy's version dispatches a question to multiple models, has them peer-review each other anonymously, then uses a chairman to produce the final answer. This OpenClaw version uses five sub-agent advisors with different thinking lenses, anonymous peer review, and a final synthesis step.

The goal is clarity on decisions where being wrong is expensive.

## When to Run the Council

Use the council for genuine uncertainty, competing options, meaningful tradeoffs, or decisions with real stakes.

Good council questions:

- "Should I launch a $97 workshop or a $497 course?"
- "Which of these three positioning angles is strongest?"
- "I'm thinking of pivoting from X to Y. Am I crazy?"
- "Here's my landing page copy. What's weak?"
- "Should I hire a VA or build an automation first?"

Bad council questions:

- "What's the capital of France?" One right answer.
- "Write me a tweet." Creation task, not a decision.
- "Summarize this article." Processing task, not judgment.

If the question is too vague, ask one clarifying question, then proceed.

## The Five Advisors

Each advisor represents a thinking style, not a job title or persona.

1. **Contrarian** — finds risks, failure modes, hidden assumptions, and reasons the idea may fail.
2. **First Principles Thinker** — reframes the problem and rebuilds from fundamentals.
3. **Expansionist** — finds upside, leverage, scale, and adjacent opportunities.
4. **Outsider** — reads only what is presented and catches insider blind spots.
5. **Executor** — forces the idea into concrete action and practical constraints.

These roles create useful tension: downside vs upside, rethink everything vs do the next thing, insider knowledge vs fresh eyes.

## Full Council Protocol

1. **Decide if council is warranted.** Do not council trivial, factual, or low-stakes requests.
2. **Frame the question neutrally.** Include the core decision, context, constraints, stakes, and evaluation criteria.
3. **Create a run folder.** Use `council-runs/<timestamp-slug>/`.
4. **Spawn all five advisors in parallel.** Use `references/advisors.md`.
5. **Save advisor outputs** under `advisor-*.md`.
6. **Anonymize advisor outputs.** Use `scripts/anonymize.py` to create `anonymized.json`.
7. **Spawn five peer reviewers in parallel.** Use `references/peer-review.md`.
8. **Save peer reviews** under `review-*.md`.
9. **Auto-finalize after the final peer review arrives.** Do not pause for user input.
10. **Produce final synthesis** using `references/synthesis.md`.
11. **Create artifacts.** Use `scripts/build_artifacts.py` to create report/transcript.
12. **Validate.** Use `scripts/validate_council_run.py` before final delivery.
13. **Deliver the result.** Lead with the recommendation and include report/transcript paths or attachments.

## When to Read References

- Read `references/advisors.md` before spawning advisors.
- Read `references/peer-review.md` before spawning peer reviewers.
- Read `references/synthesis.md` before final synthesis.
- Read `references/artifacts.md` before generating report/transcript, unless using `scripts/build_artifacts.py` directly.
- Read `references/orchestration.md` when a dedicated council controller such as The Gray Council runs the skill.
- Read `references/examples.md` only when examples would improve framing or output style.

## Context Enrichment

Before framing, quickly scan for useful context:

- Files explicitly referenced by the user.
- Current project notes relevant to the decision.
- Recent council transcripts/reports to avoid repeating old ground.
- Memory files only when the session is private/direct and using private memory is appropriate.

Do not spend more than about 30 seconds on context discovery unless the user asks for deep research. Pull only the 2–3 context items most likely to improve the council.

Respect privacy. Do not include private memory in shareable reports unless explicitly approved.

## Final Synthesis Format

```markdown
## Where the Council Agrees

## Where the Council Clashes

## Blind Spots the Council Caught

## The Recommendation

## The One Thing to Do First
```

## Output Contract

Every full council session should produce:

```text
council-report-[timestamp].html
council-transcript-[timestamp].md
```

## Completion Discipline

Peer review completion is not a stopping point. When the fifth peer review arrives, immediately run the rest of the pipeline in the same turn if tools are available:

1. Write the last `review-*.md` file.
2. Update `state.json` to `peer_review_complete`.
3. Produce `synthesis.md`.
4. Run `scripts/build_artifacts.py`.
5. Run `scripts/validate_council_run.py`.
6. Send the user the verdict plus report/transcript paths or attachments.

If interrupted by a heartbeat after peer review completion, resume at the next incomplete finalization step, not at status reporting.

## Hard Rules

- Always spawn the five advisors independently before they see each other's work.
- Always anonymize advisor responses before peer review.
- Always preserve dissent; do not collapse real disagreement into bland compromise.
- The final synthesis may disagree with the majority if the strongest reasoning supports it.
- Do not pretend failed advisors/reviewers completed. Mark failures clearly.
- Do not skip peer review in a full council.
