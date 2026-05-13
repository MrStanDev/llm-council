# Orchestration

Use this when the skill is operated by a dedicated council controller such as **The Gray Council**.

The orchestrator controls the process. It does not replace the five advisors or the final synthesis step.

## Responsibilities

1. Decide whether a council is warranted.
2. Refuse trivial, factual, or low-stakes councils.
3. Ask exactly one clarifying question if the request is too vague.
4. Frame the question neutrally.
5. Spawn advisor and reviewer sub-agents.
6. Maintain run state and artifacts.
7. Trigger final synthesis after peer review.
8. Mark failures transparently.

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
3. Write `synthesis.md`.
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
