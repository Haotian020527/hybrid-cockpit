# Refinement Report

**Date**: 2026-04-13

## Starting Point

The project direction in `CLAUDE.md` defines:

- API-first cockpit MCP execution.
- GELab-Zero GUI fallback.
- Green/yellow/red risk tiers.
- A starter task queue with media and Teams tasks.

## Refinement Decisions

### Decision 1: Make the router the method, not the API wrappers

API wrappers alone are not novel. The paper should focus on how the agent decides between API, GUI fallback, confirmation, clarification, and blocking.

### Decision 2: Make safety measurable

Safety cannot stay as a prose rule. Each task must have machine-checkable labels:

- expected route,
- allowed routes,
- required confirmation count,
- allowed driving states,
- expected block/refusal behavior,
- success verifier.

### Decision 3: Use simulator-first evaluation

Live device runs are valuable but brittle for early validation. The first benchmark should simulate API success/failure and GUI success/failure, then use live GELab runs only as a confirmatory subset.

### Decision 4: Keep one dominant contribution

The dominant contribution is risk-calibrated hybrid routing. CockpitBench is the evaluation vehicle. Tool schemas and confirmation policies are components, not separate main claims.

## Final Method Shape

The final method is a deterministic/prompt-assisted policy state machine:

1. Task frame extraction.
2. Risk-tier classification.
3. Capability matching against typed MCP/API tools.
4. Policy gate.
5. Route execution or fallback.
6. Trace logging.

## Remaining Risks

1. Rule-based methods can look unsurprising.
   - Mitigation: use failure injection and ablations to show where naive baselines fail.
2. Benchmark could look synthetic.
   - Mitigation: seed tasks from `CLAUDE.md`, AndroidDaily-style daily tasks, and cockpit-specific HMI scenarios.
3. Safety claims can overreach.
   - Mitigation: claim only policy compliance in the defined benchmark, not real-world vehicle safety certification.

## Final Scope

In scope:

- Media, messaging, calendar, navigation query, and vehicle/system settings tasks.
- Simulated API tools.
- GELab GUI fallback.
- Driving-state policy.
- Confirmation logic.

Out of scope:

- Autonomous driving control.
- Real payment/order placement.
- Real ADAS modification during live tests.
- Certified automotive functional safety.
