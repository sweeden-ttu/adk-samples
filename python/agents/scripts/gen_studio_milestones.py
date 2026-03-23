#!/usr/bin/env python3
# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Generate STUDIO_MILESTONE.md in each python/agents sample directory."""

from __future__ import annotations

import os
from pathlib import Path

BOARD = "https://github.com/users/sweeden-ttu/projects/11"

MILESTONES: dict[str, tuple[str, str, str]] = {
    "M1": (
        "Intake & omnichannel capture",
        "Demonstrate reliable consumer complaint intake across conversational surfaces.",
    ),
    "M2": (
        "Triage & classification",
        "Sort and prioritize intakes; surface urgency and missing facts.",
    ),
    "M3": (
        "Evidence, research & grounding",
        "Support citations, retrieval, and multi-source research for intake records.",
    ),
    "M4": (
        "Consumer education & communications",
        "Produce explainers, briefings, and narratives suitable for public education.",
    ),
    "M5": (
        "Workflow, HITL & ops automation",
        "Model human-in-the-loop and back-office flows tied to case handling.",
    ),
    "M6": (
        "Analytics, trends & observability",
        "Measure volume, trends, and system quality for intake operations.",
    ),
    "M7": (
        "Safety, policy & compliance",
        "Enforce guardrails, audits, and policy-aligned behavior.",
    ),
    "M8": (
        "Ecosystem, scale & benchmarks",
        "Integrate adjacent domains, commerce, and rigorous evaluation harnesses.",
    ),
}

# folder_name -> milestone_id
AGENT_TO_MILESTONE: dict[str, str] = {
    "RAG": "M3",
    "academic-research": "M3",
    "agent-observability-bq": "M6",
    "agent-skills-tutorial": "M1",
    "ai-security-agent": "M7",
    "antom-payment": "M8",
    "auto-insurance-agent": "M2",
    "bidi-demo": "M1",
    "blog-writer": "M4",
    "brand-aligner": "M8",
    "brand-search-optimization": "M8",
    "camel": "M1",
    "currency-agent": "M4",
    "customer-service": "M1",
    "data-engineering": "M6",
    "data-science": "M6",
    "deep-search": "M3",
    "financial-advisor": "M4",
    "fomc-research": "M6",
    "gemini-fullstack": "M1",
    "google-trends-agent": "M6",
    "hierarchical-workflow-automation": "M5",
    "image-scoring": "M7",
    "incident-management": "M5",
    "llm-auditor": "M7",
    "machine-learning-engineering": "M6",
    "marketing-agency": "M4",
    "medical-pre-authorization": "M2",
    "order-processing": "M5",
    "parallel_task_decomposition_execution": "M5",
    "personalized-shopping": "M2",
    "plumber-data-engineering-assistant": "M6",
    "podcast_transcript_agent": "M4",
    "policy-as-code": "M7",
    "product-catalog-ad-generation": "M8",
    "realtime-conversational-agent": "M1",
    "retail-ai-location-strategy": "M8",
    "safety-plugins": "M7",
    "short-movie-agents": "M4",
    "software-bug-assistant": "M5",
    "story_teller": "M4",
    "supply-chain": "M6",
    "swe-benchmark-agent": "M8",
    "tau2-benchmark-agent": "M8",
    "travel-concierge": "M1",
    "workflow-concurrent_research_writer": "M3",
    "workflow-morning_email_debrief": "M5",
    "workflows-HITL_concierge": "M5",
    "workflows-sequential": "M5",
    "youtube-analyst": "M6",
}


def doc(folder: str, mid: str) -> str:
    title, goal = MILESTONES[mid]
    return f"""# Consumer Law Application — studio milestone

**Project board:** {BOARD}

**Sample folder:** `{folder}`

**Milestone:** {mid} — {title}

## Objective

{goal}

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
"""


def main() -> None:
    agents_root = Path(__file__).resolve().parent.parent
    for name, mid in sorted(AGENT_TO_MILESTONE.items()):
        d = agents_root / name
        if not d.is_dir():
            print(f"skip (missing dir): {name}")
            continue
        out = d / "STUDIO_MILESTONE.md"
        out.write_text(doc(name, mid), encoding="utf-8")
        print(f"wrote {out.relative_to(agents_root)}")
    print("done")


if __name__ == "__main__":
    main()
