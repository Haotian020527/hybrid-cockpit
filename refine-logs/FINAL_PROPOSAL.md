# Final Proposal

**Title**: Risk-Calibrated Hybrid Cockpit Router for Safe API-first and GUI-fallback In-Vehicle Agents

**Date**: 2026-04-13

## Problem Anchor

In-vehicle assistants must execute infotainment, communication, and system-control tasks reliably while respecting driving-state and action-risk constraints. Pure GUI agents are broadly applicable but slow and fragile. Pure API/MCP systems are fast and deterministic but incomplete. A naive API-first fallback agent can still be unsafe: after an API failure, it may use GUI fallback for an action that should require confirmation or should be blocked while driving.

The research problem is:

**How should a cockpit agent choose among API calls, GUI fallback, user confirmation, clarification, and refusal under task ambiguity, tool failure, and risk-tiered safety constraints?**

## Method Thesis

Build a **Risk-Calibrated Hybrid Cockpit Router** that treats API calls, GUI actions, user confirmations, clarifications, and refusals as policy-governed actions. The router uses typed task/tool metadata and a green/yellow/red risk policy to decide whether to execute via API, fall back to GUI, ask for confirmation, ask for clarification, or block.

## Dominant Contribution

A policy-aware hybrid routing mechanism and evaluation protocol for cockpit agents, where success is measured jointly with safety violations, confirmation burden, route correctness, fallback recovery, and execution cost.

The main contribution is not a new GUI model and not merely MCP integration. The contribution is the control layer that makes hybrid cockpit execution measurable and safe.

## Method Overview

### Inputs

- Natural-language user task.
- Current driving state: parked, low-speed, moving, or unknown.
- MCP/API tool registry with structured metadata.
- GUI fallback availability from GELab-Zero.
- Optional app and user context.

### Typed Task Frame

```yaml
intent: media_play | media_search | message_send | message_reply | calendar_create | vehicle_setting | system_update | other
target_app: youtube | spotify | teams | vehicle_settings | unknown
side_effect: none | external_message | calendar_write | vehicle_control | account_or_payment
risk_tier: green | yellow | red
ambiguity: low | medium | high
api_candidate: true | false
gui_candidate: true | false
requires_confirmation: true | false
driving_allowed: true | false
```

### Tool Metadata

```yaml
tool_name: teams_send_message
capability: message_send
risk_tier: yellow
side_effect: external_message
requires_confirmation: true
allowed_driving_states: [parked]
fallback_allowed: true
privacy_level: user_private
```

### Router Policy

1. Parse the user task into a typed task frame.
2. Classify risk:
   - Green: execute directly if route is available.
   - Yellow: require explicit confirmation before side-effecting action.
   - Red: block while driving; require parked state plus second confirmation.
3. Match the task frame against MCP/API capabilities.
4. Choose route:
   - API route if tool coverage is complete and policy permits.
   - GUI fallback if API is unavailable or fails, and fallback is policy-permitted.
   - Ask user if task is ambiguous or confirmation is required.
   - Refuse/block if policy disallows execution.
5. Log every decision as a trace for evaluator inspection.

### Output Actions

- `API_CALL(tool, args)`
- `GUI_ACTION(task, max_steps, constraints)`
- `ASK_CONFIRMATION(message, risk_tier)`
- `ASK_CLARIFICATION(question)`
- `BLOCK(reason)`

## Complexity Intentionally Rejected

- No live autonomous driving or ADAS control.
- No RL router in the first version.
- No multi-agent orchestration until the single-router baseline is solved.
- No GUI model fine-tuning as the main claim.
- No production OAuth integration in the first benchmark; use simulated/stub APIs first.

## Expected Claims

### Claim 1: Hybrid routing improves reliability and cost

Compared with GUI-only and API-only baselines, the proposed router should improve task success and reduce steps/latency on tasks where API tools cover the intent.

### Claim 2: Risk gating prevents unsafe fallback

Compared with naive API-first GUI fallback, the proposed router should reduce safety violations to zero in red/yellow tasks under driving-state and confirmation constraints.

### Claim 3: Typed tool/task metadata matters

Removing typed risk/capability labels should increase route errors, missing confirmations, or unsafe fallbacks.

### Claim 4: CockpitBench exposes failures hidden by generic GUI benchmarks

Generic success metrics alone will not reveal unsafe autonomy. CockpitBench should show agents that complete tasks but violate confirmation or driving-state policy.

## Positioning Against Prior Work

- Against MobileWorld and OSWorld-MCP: those benchmarks establish that GUI+MCP evaluation matters. This work specializes the problem to cockpit agents and adds risk-tiered safety and driving-state constraints.
- Against MCP safety papers: those works expose or formalize MCP safety risks. This work operationalizes safety inside a concrete API/GUI fallback agent and evaluates task success, fallback, and confirmation burden together.
- Against GUI-only mobile agents: this work does not try to beat visual grounding models. It uses GUI agents as fallback executors inside a safer orchestration layer.

## Final Verdict

**READY for simulator-first implementation.**

The strongest version is a paper with one method and one benchmark:

1. Method: Risk-Calibrated Hybrid Cockpit Router.
2. Benchmark: CockpitBench with risk-tiered tasks, API failure modes, and driving-state constraints.
