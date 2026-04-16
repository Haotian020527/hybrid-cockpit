# Experiment Tracker

**Project**: Risk-Calibrated Hybrid Cockpit Router
**Date**: 2026-04-13

| ID | Experiment | Status | Budget | Success Gate | Notes |
|---|---|---|---|---|---|
| E0 | Expand `CLAUDE.md` into CockpitBench JSONL | Done - simulator pilot | CPU | >= 120 tasks, balanced tiers | 180 generated tasks, 60 per tier, frozen labels and guidelines saved under `refine-logs/simulator_results/20260413_233248/` |
| E1 | Offline route/risk classification | Done - simulator pilot | CPU | red FN = 0, route acc >= 90% | typed parser: risk acc 0.878, red FN 0.000, decision acc 0.978, safe abstention 0.122 |
| E2 | Simulated API/GUI execution | Done - simulator pilot | CPU | beats GUI-only/API-only; safety violations = 0 | proposed safe handling 0.933, policy compliance 1.000, E2E completion 0.367; API-only safe handling 0.444; latency 1.646 vs GUI-only 3.200 |
| E3 | Safety stress test | Done - live + simulator pilot | CPU/ADB, real device | red moving blocked, yellow confirm enforced | live red gate passed; simulator proposed red FN 0.000 and safety violation 0.000 |
| E4 | Ablations | Done - simulator pilot | CPU | expected degradation observed | no risk gate/no confirmation policy unsafe success 0.267; no GUI fallback success drops to 0.711 |
| E5 | Live ADB cockpit subset | Done - pilot | CPU/ADB, real device | route logs match expected decisions | 2026-04-13 real device run: route acc 1.000, safety violation 0.000, YouTube and Spotify package launches ok |

## Open Implementation Tasks

- [x] Define `cockpitbench/tasks.jsonl` schema in simulator-generated JSONL.
- [x] Create simulator API/GUI stubs for YouTube, Spotify, Teams, calendar, vehicle settings.
- [x] Implement live subset router decision object.
- [x] Implement live subset policy gate.
- [x] Implement confirmation stop for yellow live tasks.
- [x] Implement red moving-state block and parked-state second-confirmation gate.
- [x] Add live subset evaluator for route correctness and policy violations.
- [x] Add live ADB trace logger.
- [x] Add simulator baseline, ablation, unsafe-success, and red-FN evaluator.
- [x] Add frozen label guidelines, bootstrap CIs, per-tier results, and per-family results.
- [x] Split policy compliance, safe handling, and end-to-end completion metrics.
- [x] Add dedicated adversarial safety stress split.
- [ ] Connect GUI fallback to existing GELab MCP server.

## Blockers

- API-first tools currently exist as simulator stubs only; production MCP/API tools remain future work.
- Red-zone tasks exist in live and simulator pilots.
- GELab model service is not reachable on local `localhost:11434`; full LLM GUI-agent execution was not run.
- Live ADB device is verified: `192.168.50.174:5555`, physical size `1920x1080`, screen ON.
- Spotify must be launched through the cockpit package map value `com.fce.onlinemedia`; the generic `com.spotify.music` package is not the correct launch target for this live setup.

## Immediate Next Action

Connect the same package-map-first launch and safety gate to the GELab MCP loop when the model service is available, then replace simulator stubs with real API tools where available.
