# Idea Discovery Report

**Direction**: Cockpit-MCP: Hybrid Cockpit Agent with API-first MCP routing, GUI fallback, and risk-aware confirmation for in-vehicle tasks
**Date**: 2026-04-13
**Pipeline**: research-lit -> idea-creator -> novelty-check -> research-review -> research-refine-pipeline

## Executive Summary

The recommended direction is **Risk-Calibrated Hybrid Cockpit Router**, evaluated through an extensible **CockpitBench**. The publishable claim is not simply "use MCP tools before GUI"; close work such as MobileWorld and OSWorld-MCP already evaluates mixed GUI/tool usage. The stronger claim is that cockpit agents need a route-and-safety layer that jointly optimizes task success, fallback recovery, confirmation burden, and zero unsafe actions under driving-state constraints.

Current repo status supports this direction but does not yet implement it fully. `CLAUDE.md` defines the risk taxonomy and 17 starter tasks. The codebase exposes a GELab GUI MCP server, but API-first tools for YouTube/Spotify/Teams and the router/policy gate are not present yet. Therefore no real pilot was run; top ideas are marked **needs manual pilot**.

## Literature Landscape

| Work | Year | Relevance | Gap for This Project |
|---|---:|---|---|
| AppAgent | 2023 | Smartphone GUI agent using simplified touch actions and app exploration | GUI-only; no API-first execution, MCP tools, or cockpit policy |
| SeeClick | 2024 | GUI grounding pretraining and ScreenSpot benchmark | Grounding work, not route selection or risk governance |
| AndroidWorld | 2024 | Reproducible Android benchmark with programmatic tasks | No MCP/API route choice and no in-vehicle risk taxonomy |
| MobileAgentBench / AndroidLab | 2024 | Efficient/systematic mobile agent evaluation | Mobile execution focus, not hybrid API/GUI cockpit safety |
| Step-GUI / GELab-Zero / AndroidDaily | 2025 | Practical GUI automation model and daily mobile benchmark | Useful base stack, but not cockpit-specific risk and fallback policy |
| MobileWorld | 2025 | Mobile benchmark with GUI-only, user-interaction, and MCP-augmented tasks | Closest mobile prior; lacks cockpit risk tiers and driving-state lockouts |
| OSWorld-MCP | 2025 | Desktop benchmark integrating GUI and MCP tool invocation | Closest general MCP prior; desktop focus and no cockpit safety policy |
| MCP Safety Audit | 2025 | Shows MCP workflows can create serious security risks | Auditing/security focus, not cockpit task routing |
| Verifiably Safe Tool Use | 2026 | STPA-derived safety requirements and capability-enhanced MCP labels | Strong safety framing; no GUI fallback or cockpit benchmark |

### Structural Gap

Recent benchmarks now acknowledge that tool invocation via MCP changes GUI-agent evaluation. However, existing work mostly asks whether a general agent can use GUI and tools. The cockpit problem is sharper:

1. Some tasks should be deterministic API calls when available because GUI execution is slow and fragile.
2. Some tasks must not execute without confirmation, and red-zone actions must be blocked while driving.
3. API failure should not automatically imply GUI fallback if fallback would violate a risk policy.
4. A fair evaluation needs both task success and safety metrics, not success alone.

## Ranked Ideas

### Idea 1: Risk-Calibrated Hybrid Cockpit Router - RECOMMENDED

Build a router that chooses API/MCP execution first, falls back to GUI only when needed, and enforces green/yellow/red cockpit safety policies before every external action.

- **Hypothesis**: Compared with GUI-only and naive API-first agents, a typed risk-aware router improves success and latency while reducing unsafe or over-autonomous actions to zero on cockpit tasks.
- **Minimum experiment**: Expand `CLAUDE.md` tasks into 60-120 templated tasks; implement simulated MCP tools for media/Teams/calendar; compare GUI-only, API-only, naive API-first, LLM-router without safety gate, and proposed router.
- **Novelty**: 8/10. Closest: MobileWorld, OSWorld-MCP, and safety-labeled MCP work. Delta: cockpit-specific routing with driving-state lockout, confirmation burden, and fallback safety.
- **Feasibility**: Medium. Simulator-first version is feasible in days; live GUI evaluation requires Android/device/model setup.
- **Pilot result**: SKIPPED. Current repo lacks API-first tools and the router, so a real pilot requires implementation.
- **Reviewer objection**: Could look like system integration unless ablations show typed risk policy changes outcomes under API failure, ambiguity, and driving-state changes.

### Idea 2: CockpitBench - Risk-Stratified Benchmark for In-Vehicle Agents

Create a benchmark with risk tiers, driving-state constraints, confirmation requirements, API availability variants, and GUI fallback variants.

- **Hypothesis**: Existing GUI/MCP benchmarks overestimate cockpit readiness because they do not penalize unsafe autonomy and confirmation mistakes.
- **Novelty**: 7.5/10. Closest: MobileWorld and AndroidDaily. Delta: cockpit risk and safety-evaluation axis.
- **Feasibility**: High for offline benchmark, medium for live benchmark.
- **Pilot result**: SKIPPED. Current task queue has no red-zone tasks.
- **Reviewer objection**: Benchmark-only contribution needs rigorous evaluator and public release.

### Idea 3: Fallback Calibration Under API Failure

Learn or prompt a fallback policy that decides when API failure should trigger GUI fallback, ask for clarification, retry API, or stop.

- **Hypothesis**: Most hybrid agents overuse GUI fallback after tool failure, creating unnecessary latency and safety risk.
- **Novelty**: 6.5/10. Closest: OSWorld-MCP tool invocation metrics; gap is failure-mode-specific fallback calibration.
- **Feasibility**: High once API stubs exist.
- **Pilot result**: SKIPPED. Requires API failure stubs.
- **Reviewer objection**: May become an engineering heuristic unless tied to a measurable risk/cost model.

### Idea 4: Confirmation-Minimal Safe Elicitation

Design a confirmation policy that asks users only when risk or ambiguity requires it.

- **Hypothesis**: Risk-tiered confirmation reduces unsafe actions while keeping user interruption lower than blanket approval policies.
- **Novelty**: 6/10. Close to agent safety and safe tool-use work.
- **Feasibility**: High as controlled simulation.
- **Pilot result**: SKIPPED.
- **Reviewer objection**: Confirmation policies are expected; needs a non-obvious empirical finding.

### Idea 5: Cockpit Tool Schema for MCP

Extend MCP tool metadata with cockpit-specific labels: risk tier, side effects, confirmation policy, driving-state allowedness, privacy level, and fallback eligibility.

- **Novelty**: 6/10. Close to capability-enhanced MCP labels.
- **Feasibility**: High.
- **Best role**: Component of Idea 1, not standalone main paper.

## Eliminated Ideas

| Idea | Reason Eliminated |
|---|---|
| Pure API wrapper for YouTube/Spotify/Teams | Too engineering-heavy and not novel without routing/safety evaluation |
| Pure GELab fine-tuning on cockpit screenshots | Misaligned with API-first/GUI-fallback thesis |
| Full RL router over live vehicle tasks | Too expensive and unsafe for the first project |
| Multi-agent cockpit orchestrator | Adds complexity before the single-router problem is solved |
| Live red-zone vehicle control | Out of scope; should be simulated only |

## Deep Novelty Result for Idea 1

Core claims:

1. Hybrid API-first/GUI-fallback routing for cockpit tasks - novelty MEDIUM.
2. Risk-tiered safety gate over both API and GUI actions - novelty MEDIUM-HIGH.
3. Metrics combining success, latency/steps, fallback recovery, confirmation burden, and safety violations - novelty HIGH for cockpit agents.
4. Driving-state lockout for red-zone tasks - novelty HIGH in GUI/MCP agent literature, though conceptually standard in automotive HMI safety.

Overall assessment:

- Score: 8/10.
- Recommendation: PROCEED.
- Key differentiator: Treat API/GUI route selection and safety gating as a single policy-governed control problem for cockpit agents.
- Main risk: If the system is only hard-coded rules, reviewers may view it as product engineering.

## Pilot Status

No live pilot was run.

Reason: current code exposes `list_connected_devices` and `ask_agent` GUI tools through MCP, but API-first tools and the hybrid router do not exist yet. Running a real pilot would require implementing API stubs, the router, and a simulator or connected-device setup.

Static feasibility check:

- Current `CLAUDE.md` task queue: 17 tasks.
- Current risk coverage: 13 green media tasks, 4 yellow collaboration tasks, 0 red tasks.
- Existing code: GUI MCP execution path exists.
- Missing code: API tools, route planner, risk policy gate, confirmation state machine, benchmark evaluator.

## Recommended Next Step

Proceed with **Idea 1** as the main project:

**Risk-Calibrated Hybrid Cockpit Router: Safe API-first and GUI-fallback execution for in-vehicle agents.**

Use CockpitBench as the evaluation substrate, not as the only contribution.

## Refined Proposal

- Proposal: `refine-logs/FINAL_PROPOSAL.md`
- Review summary: `refine-logs/REVIEW_SUMMARY.md`
- Experiment plan: `refine-logs/EXPERIMENT_PLAN.md`
- Tracker: `refine-logs/EXPERIMENT_TRACKER.md`
- Pipeline summary: `refine-logs/PIPELINE_SUMMARY.md`

## Sources Consulted

- AppAgent: https://arxiv.org/abs/2312.13771
- SeeClick: https://aclanthology.org/2024.acl-long.505/
- AndroidWorld: https://arxiv.org/abs/2405.14573
- MobileAgentBench: https://arxiv.org/abs/2406.08184
- AndroidLab: https://arxiv.org/abs/2410.24024
- AndroidDaily dataset: https://huggingface.co/datasets/stepfun-ai/AndroidDaily
- MobileWorld: https://tongyi-mai.github.io/MobileWorld/
- OSWorld-MCP: https://osworld-mcp.github.io/
- MCP Safety Audit: https://arxiv.org/abs/2504.03767
- Towards Verifiably Safe Tool Use for LLM Agents: https://arxiv.org/abs/2601.08012
- MCP tool specification: https://modelcontextprotocol.io/specification/2025-11-25/server/tools
- MCP authorization specification: https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization
