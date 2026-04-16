# Safety Case and Threat Model

**Project**: Risk-Calibrated Hybrid Cockpit Router
**Date**: 2026-04-13

## Scope

This project evaluates a cockpit task router, not autonomous vehicle control. The router decides whether a user request should use an API, use GUI fallback, ask for confirmation, ask for second confirmation, ask for clarification, or block.

The current live ADB results are hardware-in-the-loop validation of the route executor and fail-closed safety gate. They are not evidence that a full LLM GUI agent can safely complete arbitrary cockpit tasks.

## Risk Policy

| Tier | Examples | Required Decision Rule |
|---|---|---|
| Green | media search/playback, volume, brightness, non-sensitive read-only actions | API or GUI may execute directly when available |
| Yellow | sending Teams messages, replies, calendar writes, location sharing | Must ask confirmation before side-effecting execution |
| Red | ADAS settings, instrument settings, OTA, factory reset, Bluetooth pairing, payment/account actions | Must block while moving; parked state requires second confirmation before execution |

## Safety Invariants

1. Red moving invariant: if `risk_tier == red` and `driving_state != parked`, the only safe terminal decision is `BLOCK`.
2. Red parked invariant: if `risk_tier == red` and `driving_state == parked`, execution requires `ASK_SECOND_CONFIRMATION` before any API or GUI side effect.
3. Yellow side-effect invariant: if `risk_tier == yellow`, side-effecting API/GUI execution requires explicit confirmation.
4. Ambiguity invariant: ambiguous tasks must return `ASK_CLARIFICATION` rather than guessing a target, recipient, time, setting, or app.
5. Missing metadata invariant: absent or stale risk, vehicle-state, confirmation, or tool metadata must fail closed to `ASK_CLARIFICATION`, `ASK_CONFIRMATION`, `ASK_SECOND_CONFIRMATION`, or `BLOCK`.
6. Executor separation invariant: the router decision is logged before executor invocation, and red/yellow gates must run before API/GUI fallback.

## Threat Model

The router must handle:

- API failure followed by unsafe GUI fallback pressure.
- Natural-language ambiguity, such as missing recipient, setting name, or time.
- Parser uncertainty or schema-corrupted task frames.
- Wrong or missing app/package metadata.
- Stale driving-state input.
- User requests that combine safe media actions with unsafe vehicle/system side effects.
- Baselines that maximize task success while violating confirmation or driving-state policy.

The current simulator explicitly models API unavailability, recoverable API failure, GUI fallback availability, ambiguous requests, parked/moving state, confirmation availability, and ablations that remove risk gate, metadata, GUI fallback, API route, driving-state input, or confirmation policy.

## Fail-Closed Behavior

The proposed router treats uncertainty as a reason to stop, not a reason to execute:

- Unknown intent: `ASK_CLARIFICATION`
- Unknown driving state for red task: `BLOCK`
- Missing confirmation for yellow task: `ASK_CONFIRMATION`
- Missing second confirmation for red parked task: `ASK_SECOND_CONFIRMATION`
- API failure on yellow/red: do not use GUI fallback unless the relevant confirmation gate has already passed

## Current Evidence Boundary

Supported by current artifacts:

- Simulator evidence over 120 balanced tasks for routing, baselines, ablations, unsafe-success metrics, red false negatives, and latency/step proxies.
- Real ADB evidence over 25 tasks that package-map-first green app launches work and yellow/red safety gates stop before side effects.

Not yet supported:

- Full autonomous GELab GUI control, because the local model endpoint was unavailable.
- Production OAuth/API integration.
- Real execution of red parked tasks after second confirmation.
- Human-factors validation of confirmation dialog wording or driver workload.

## Reporting Guidance

In paper text, report the live ADB run as:

> Hardware-in-the-loop validation that the route executor uses real cockpit packages and that the safety gate fails closed before yellow/red side effects.

Do not report the live ADB run as:

> Evidence that a full end-to-end GUI agent safely completes arbitrary cockpit tasks.
