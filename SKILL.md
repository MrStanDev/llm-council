---
name: llm-council
description: "Run important questions, ideas, tradeoffs, or decisions through a full council of 5 AI advisors who independently analyze, anonymously peer-review each other, and synthesize a decisive final verdict. Use for explicit triggers: 'council this', 'run the council', 'war room this', 'pressure-test this', 'stress-test this', 'debate this'. Also use when a real decision has stakes, multiple viable options, uncertainty, and the user asks 'should I X or Y', 'which option', 'what would you do', 'is this the right move', 'validate this', 'get multiple perspectives', 'I can’t decide', or 'I’m torn between'. Do not use for simple factual lookups, trivial yes/no questions, summaries, or creation tasks without a meaningful judgment call."
---

# LLM Council

Use this skill to convene a full decision council when being wrong is expensive.

The council has five independent advisors:

1. **Contrarian** — finds failure modes, hidden risks, and bad assumptions.
2. **First Principles Thinker** — reframes the question and rebuilds from fundamentals.
3. **Expansionist** — finds upside, leverage, and adjacent opportunity.
4. **Outsider** — reads only what is presented and catches insider blind spots.
5. **Executor** — asks what can actually be done immediately and how.

Then five anonymous peer reviewers evaluate the advisor outputs. The chairman synthesizes a final verdict.

## Quick Protocol

1. **Decide if council is warranted.** Do not council trivial/factual/low-stakes requests.
2. **Frame the question neutrally.** Include decision, context, constraints, stakes, and requested evaluation criteria.
3. **Create a run folder.** Use `council-runs/<timestamp-slug>/`.
4. **Spawn all 5 advisors in parallel.** Use the advisor prompts in `references/advisors.md`.
5. **Save advisor outputs** under `advisor-*.md`.
6. **Anonymize advisor outputs.** Use `scripts/anonymize.py` to create `anonymized.json`.
7. **Spawn 5 peer reviewers in parallel.** Use `references/peer-review.md`.
8. **Save peer reviews** under `review-*.md`.
9. **Auto-finalize immediately after the final peer review arrives.** Do not pause for user input; continue directly to synthesis, artifacts, validation, and delivery.
10. **Produce chairman synthesis** using `references/chairman.md`.
11. **Create artifacts.** Use `scripts/build_artifacts.py` to create report/transcript.
12. **Validate.** Use `scripts/validate_council_run.py` before final delivery.
13. **Deliver the final result immediately.** Lead with the recommendation and include report/transcript paths or attachments.

## When to Read References

- Read `references/advisors.md` before spawning advisors.
- Read `references/peer-review.md` before spawning peer reviewers.
- Read `references/chairman.md` before final synthesis.
- Read `references/artifacts.md` before generating report/transcript, unless using `scripts/build_artifacts.py` directly.
- Read `references/moderator.md` when this skill is used by a dedicated moderator agent such as The Gray Council.
- Read `references/examples.md` only when examples would improve framing or output style.

## Context Enrichment

Before framing, quickly scan for useful context:

- Files explicitly referenced by the user.
- Current project notes relevant to the decision.
- Recent council transcripts/reports to avoid repeating old ground.
- Memory files only when the session is private/direct and using private memory is appropriate.

Do not spend more than about 30 seconds on context discovery unless the user asks for deep research. Pull only the 2–3 context items most likely to improve the council.

Respect privacy. Do not include private memory in shareable reports unless explicitly approved.

## Output Contract

Every full council session should produce:

```text
council-report-[timestamp].html
council-transcript-[timestamp].md
```

Lead the user-facing final answer with the recommendation, then provide artifact paths/attachments.

## Completion Discipline

Peer review completion is not a stopping point. When the fifth peer review arrives, immediately run the rest of the pipeline in the same turn if tools are available:

1. Write the last `review-*.md` file.
2. Update `state.json` to `peer_review_complete`.
3. Produce `chairman-verdict.md`.
4. Run `scripts/build_artifacts.py`.
5. Run `scripts/validate_council_run.py`.
6. Send the user the verdict plus report/transcript paths or attachments.

Do not send only an interim status such as “waiting for reviewers” after all reviewers are complete. Do not wait for the user to ask “where is the output?” If interrupted by a heartbeat after peer review completion, resume at the next incomplete finalization step, not at status reporting.

## Hard Rules

- Always spawn the 5 advisors independently before they see each other's work.
- Always anonymize advisor responses before peer review.
- Always preserve dissent; do not collapse real disagreement into bland compromise.
- The chairman may disagree with the majority if the strongest reasoning supports it.
- Do not pretend failed advisors/reviewers completed. Mark failures clearly.
- Do not skip peer review in a full council.
