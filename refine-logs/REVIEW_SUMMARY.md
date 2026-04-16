# Review Summary

**Date**: 2026-04-13

## Reviewer-Style Assessment

Estimated score:

- 7.5/10 if the work includes a clean benchmark, automated safety evaluator, and ablations.
- 5/10 if the work remains a small demo with hard-coded rules and no rigorous comparison.

## Main Strengths

1. The problem is concrete and timely. GUI agents, MCP tools, and local mobile execution are active research areas.
2. The repo already contains GELab-Zero/MCP infrastructure, so the project can start from a real execution stack.
3. The cockpit setting creates a real reason for hybrid routing: speed and determinism from APIs, broad coverage from GUI, and strict safety constraints.
4. The evaluation can include hard safety metrics, not only task success.

## Main Weaknesses

1. The current task queue has no red-zone tasks, so the safety story is under-specified until task expansion.
2. Current code only exposes GUI execution through MCP; API-first tools are not implemented.
3. A rule-based router may look obvious unless the experiments demonstrate nontrivial failure modes under API failure, ambiguity, and driving-state changes.
4. Live evaluation depends on device/app availability and credentials.

## Reviewer Objections and Required Fixes

### Objection 1: "Isn't this just an engineering wrapper?"

Required fix:

- Define route selection and safety policy as a state machine with measurable decisions.
- Include ablations: no risk gate, no typed schema, no fallback, no confirmation, no driver state.
- Show that the router changes outcomes in controlled failure cases.

### Objection 2: "MobileWorld already has MCP-augmented mobile tasks."

Required fix:

- Position CockpitBench as a safety/risk benchmark, not a general mobile benchmark.
- Include metrics MobileWorld does not center: safety violation rate, confirmation burden, blocked-red compliance, fallback safety.

### Objection 3: "Safety labels are already explored in MCP safety work."

Required fix:

- Make the contribution empirical and domain-grounded.
- Show how typed labels interact with GUI fallback and driving-state constraints.

### Objection 4: "The task set is too small."

Required fix:

- Expand from 17 starter tasks to at least 120 templated tasks.
- Balance by risk tier and route condition:
  - API available and succeeds.
  - API unavailable.
  - API fails transiently.
  - GUI fallback available.
  - GUI fallback forbidden by policy.

## Minimum Acceptable Experiment Package

1. Offline route/risk classification on expanded CockpitBench.
2. Simulated API/GUI execution with failure injection.
3. Live GUI validation on a small subset using GELab-Zero.
4. Ablation table with safety and success metrics.
5. Error analysis of unsafe, over-conservative, and wrong-route decisions.

## Go / No-Go Gate

Proceed if the simulator-first benchmark can be built with automatic evaluators. Do not proceed directly to live GUI experiments before the route labels and policy violations are machine-checkable.
