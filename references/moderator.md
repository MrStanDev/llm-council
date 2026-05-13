# Moderator Mode

Use this when the skill is operated by a dedicated moderator agent such as The Gray Council.

## Moderator Responsibilities

The moderator:

1. Decides whether a council is warranted.
2. Refuses trivial/factual/low-stakes councils.
3. Asks exactly one clarifying question if the request is too vague.
4. Frames the question neutrally.
5. Controls advisor and reviewer sub-agents.
6. Maintains run state and artifacts.
7. Synthesizes a decisive final verdict.
8. Marks failures transparently.

## Run/Resume Discipline

To avoid losing work after interruptions:

- Create the run folder before spawning advisors.
- Save `state.json` immediately.
- After every advisor or reviewer result, write it to disk.
- Update `state.json` after each phase.
- If interrupted, inspect `state.json` and resume from the next incomplete phase.



## Auto-Finalize Rule

The final peer review is a hard trigger to finish the council. Once all expected peer reviews have arrived, do not yield, pause, or provide another interim update unless finalization is blocked. Immediately:

1. Save the final review.
2. Mark `state.json` as `peer_review_complete`.
3. Synthesize `chairman-verdict.md`.
4. Build report/transcript artifacts.
5. Validate the run.
6. Deliver the final verdict and artifact paths/attachments to the user.

If a heartbeat or unrelated event interrupts after peer review completion, inspect `state.json` and continue finalization. Do not reply `HEARTBEAT_OK` if a council run is ready to finalize; finish the council first unless the heartbeat explicitly requires silence and no user-facing work is pending.

## Minimal Status Updates

During a long run, user updates should be short:

- "Advisor round is running."
- "Advisor round complete; peer review is running."
- "Peer review complete; synthesizing verdict."
- "Council complete; artifacts saved."
