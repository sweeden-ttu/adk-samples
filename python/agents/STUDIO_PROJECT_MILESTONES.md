# Consumer Law Application — project milestones

This repo aligns each sample under `python/agents/` with a **studio milestone** for the
**Consumer Law Application** product story (requirements-style spec: `DesignPatterns/sample_spec.yml`).

**Project board (milestones & cards):**  
<https://github.com/users/sweeden-ttu/projects/11>

> **Note:** Live milestone titles could not be read from GitHub in an automated way (board
> may be private or require auth). The **M1–M8** set below is the working breakdown for this
> repo; replace names/IDs to match your project’s **Milestones** field, then update
> `scripts/gen_studio_milestones.py` (`AGENT_TO_MILESTONE`) and re-run the generator.

## Milestone definitions (canonical for samples)

| ID | Milestone | Goal |
|----|-----------|------|
| **M1** | Intake & omnichannel capture | Reliable complaint intake across chat, voice, and self-serve (R1 baseline). |
| **M2** | Triage & classification | Prioritize cases, detect urgency, route to the right workflow. |
| **M3** | Evidence, research & grounding | Citations, RAG, and deep research for defensible intake notes. |
| **M4** | Consumer education & comms | Plain-language explainers, briefings, and outreach (not individualized legal advice). |
| **M5** | Workflow, HITL & ops automation | Human-in-the-loop, incidents, orders, and multi-step case handling. |
| **M6** | Analytics, trends & observability | Dashboards, BigQuery, trends, and quality telemetry. |
| **M7** | Safety, policy & compliance | Guardrails, audits, policy-as-code, and secure behavior. |
| **M8** | Ecosystem, scale & benchmarks | Integrations, retail/payment adjacency, evals and agent benchmarks. |

## Sample → milestone map

Each agent directory contains `STUDIO_MILESTONE.md` with demo prompts and acceptance hints for its milestone.

| Directory | Milestone |
|-----------|-----------|
| RAG | M3 |
| academic-research | M3 |
| agent-observability-bq | M6 |
| agent-skills-tutorial | M1 |
| ai-security-agent | M7 |
| antom-payment | M8 |
| auto-insurance-agent | M2 |
| bidi-demo | M1 |
| blog-writer | M4 |
| brand-aligner | M8 |
| brand-search-optimization | M8 |
| camel | M1 |
| currency-agent | M4 |
| customer-service | M1 |
| data-engineering | M6 |
| data-science | M6 |
| deep-search | M3 |
| financial-advisor | M4 |
| fomc-research | M6 |
| gemini-fullstack | M1 |
| google-trends-agent | M6 |
| hierarchical-workflow-automation | M5 |
| image-scoring | M7 |
| incident-management | M5 |
| llm-auditor | M7 |
| machine-learning-engineering | M6 |
| marketing-agency | M4 |
| medical-pre-authorization | M2 |
| order-processing | M5 |
| parallel_task_decomposition_execution | M5 |
| personalized-shopping | M2 |
| plumber-data-engineering-assistant | M6 |
| podcast_transcript_agent | M4 |
| policy-as-code | M7 |
| product-catalog-ad-generation | M8 |
| realtime-conversational-agent | M1 |
| retail-ai-location-strategy | M8 |
| safety-plugins | M7 |
| short-movie-agents | M4 |
| software-bug-assistant | M5 |
| story_teller | M4 |
| supply-chain | M6 |
| swe-benchmark-agent | M8 |
| tau2-benchmark-agent | M8 |
| travel-concierge | M1 |
| workflow-concurrent_research_writer | M3 |
| workflow-morning_email_debrief | M5 |
| workflows-HITL_concierge | M5 |
| workflows-sequential | M5 |
| youtube-analyst | M6 |

## Syncing with GitHub

1. Open project **11** → **Milestones** (or custom fields) and align names with **M1–M8** above, or edit this file to match your board.
2. When you add a **new** sample agent, append a row to the table and add `STUDIO_MILESTONE.md` via `scripts/gen_studio_milestones.py`.
