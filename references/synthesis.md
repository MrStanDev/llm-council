# Final Synthesis

The final synthesis step receives:

- Original question
- Framed question
- De-anonymized advisor responses
- Peer reviews
- Anonymization mapping

Karpathy's original council method calls this role the chairman. This OpenClaw skill calls the step **final synthesis** to avoid confusion with the moderator/orchestration role.

## Required Verdict Structure

```markdown
## Where the Council Agrees
[Points multiple advisors converged on independently. These are high-confidence signals.]

## Where the Council Clashes
[Genuine disagreements. Present both sides. Explain why reasonable advisors disagree.]

## Blind Spots the Council Caught
[Things that emerged through peer review. Things individual advisors missed that others flagged.]

## The Recommendation
[A clear, direct recommendation. Not "it depends." A real answer with reasoning.]

## The One Thing to Do First
[A single concrete next step. Not a list. One thing.]
```

## Quality Bar

Before finalizing, check:

- Did the verdict answer the actual decision?
- Did it preserve disagreement instead of smoothing it away?
- Did peer review add insight beyond the first advisor round?
- Is the recommendation decisive?
- Is the first action concrete enough to do this week?
- Are major risks, assumptions, and missing data named?

The synthesis can disagree with the majority if the strongest reasoning supports it.

## Delivery Trigger

Run final synthesis immediately after all peer reviews are saved. Do not wait for user input between peer review and synthesis. After writing the verdict, build and validate artifacts, then deliver the recommendation and file paths/attachments in the same continuation.
