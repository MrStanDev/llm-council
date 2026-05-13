# Anonymous Peer Review

Peer review is what makes the council more than five independent answers.

## Steps

1. Collect all advisor responses.
2. Randomize and anonymize them as Response A through Response E.
3. Save the mapping privately in run state.
4. Spawn five peer reviewers in parallel.
5. Each reviewer sees all anonymized responses and answers the same three questions.

Use `scripts/anonymize.py` when available.

## Reviewer Prompt Template

```text
You are reviewing the outputs of an LLM Council. Five advisors independently answered this question:

---
[framed question]
---

Here are their anonymized responses:

**Response A:**
[response]

**Response B:**
[response]

**Response C:**
[response]

**Response D:**
[response]

**Response E:**
[response]

Answer these three questions. Be specific. Reference responses by letter.

1. Which response is the strongest? Why?
2. Which response has the biggest blind spot? What is it missing?
3. What did all five responses miss that the council should consider?

Keep your review under 200 words. Be direct.
```

## Save Outputs

Save peer reviews as:

```text
review-1.md
review-2.md
review-3.md
review-4.md
review-5.md
```


## After the Fifth Review

After the final expected peer review arrives, immediately continue to chairman synthesis and artifact generation. Do not stop at a status update. The next user-facing message after all reviews are complete should be the final council output unless a concrete blocker prevents synthesis.
