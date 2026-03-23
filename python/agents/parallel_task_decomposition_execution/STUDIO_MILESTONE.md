# Consumer Law Application — studio milestone

**Project board:** https://github.com/users/sweeden-ttu/projects/11

**Sample folder:** `parallel_task_decomposition_execution`

**Milestone:** M5 — Workflow, HITL & ops automation

## Objective

Model human-in-the-loop and back-office flows tied to case handling.

Re-frame demos and prompts in this sample as supporting **Consumer Law Application**
intake and case-readiness workflows (see `python/agents/STUDIO_PROJECT_MILESTONES.md`).

## Example demo prompts

- *Intake framing:* “A consumer reports a delayed refund after returning a defective item;
  help staff document entities, timeline, and next steps.”
- *Non-legal guardrail:* Provide **general** process guidance only; escalate individualized
  legal questions to a qualified professional.

## Done when

- A demo run produces outputs that clearly advance the milestone goal above for a
  complaint-intake scenario (adjust tools/APIs as needed for your environment).

## Regenerate

From `python/agents/`: `python3 scripts/gen_studio_milestones.py`
