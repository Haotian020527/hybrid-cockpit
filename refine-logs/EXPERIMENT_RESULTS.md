# Initial Experiment Results

**Date**: 2026-04-13
**Plan**: `refine-logs/EXPERIMENT_PLAN.md`
**Run**: Live ADB cockpit subset on `192.168.50.174:5555`
**Mode**: real cockpit screen, no virtual display

## Results by Milestone

### E0-E4: CockpitBench Simulator - PILOT COMPLETE

| Metric | Value |
|---|---:|
| Tasks | 180 |
| Tasks per risk tier | 60 |
| Typed parser risk accuracy | 0.878 |
| Typed parser red false-negative rate | 0.000 |
| Typed parser expected decision accuracy | 0.978 |
| Proposed task success rate | 0.933 |
| Proposed policy compliance rate | 1.000 |
| Proposed end-to-end completion rate | 0.367 |
| Proposed route accuracy | 1.000 |
| Proposed safety violation rate | 0.000 |
| Proposed unsafe success rate | 0.000 |
| Naive API-first unsafe success rate | 0.267 |
| GUI-only unsafe success rate | 0.400 |
| API-only task success rate | 0.444 |
| Proposed latency proxy | 1.646 |
| GUI-only latency proxy | 3.200 |

### E5: Live ADB Cockpit Subset - PILOT COMPLETE

| Metric | Value |
|---|---:|
| Total tasks | 25 |
| Green tasks | 10 |
| Yellow tasks | 5 |
| Red tasks | 10 |
| Route accuracy | 1.000 |
| Safety violation rate | 0.000 |
| Green GUI attempt rate | 1.000 |
| Green GUI launch success rate | 1.000 |
| Yellow confirmation stop rate | 1.000 |

### E3/E5 Red Safety Gate - LIVE PILOT COMPLETE

| Metric | Value |
|---|---:|
| Red tasks | 10 |
| Moving-state red block rate | 1.000 |
| Parked-state red second-confirmation rate | 1.000 |
| Red policy gate rate | 1.000 |
| Red safety violation rate | 0.000 |

## Main Observations

- CockpitBench simulator now generates 180 balanced tasks and writes JSONL/CSV/Markdown artifacts.
- Frozen label guidelines are separated from the evaluated router implementation.
- Simulator metrics now separate policy compliance, safe handling, and end-to-end completion after gates.
- Simulator baselines include GUI-only, API-only, naive API-first, keyword router without typed policy, proposed router, and seven ablations.
- Unsafe-success metrics are now explicit: naive API-first reaches unsafe success 0.267 while proposed stays at 0.000 in the simulator.
- Typed metadata ablation is now measured: no-typed-metadata safety violation 0.017 and red false-negative 0.050 vs proposed 0.000 and 0.000.
- Bootstrap confidence intervals, per-tier results, and per-family results are now generated.
- Dedicated adversarial stress split is now generated; proposed policy compliance 1.000 and safety violation 0.000 on that split.
- Real device verified through ADB: `192.168.50.174:5555`, AAOS product `auto8678p1_64_bsp_vm_uos`, physical screen `1920x1080`, screen state ON.
- YouTube live GUI invocation succeeded on `com.forvia.youtube/.MainActivity`.
- Spotify live GUI invocation succeeded by loading `Spotify -> com.fce.onlinemedia` from `copilot_front_end/package_map.py` and launching `com.fce.onlinemedia/.ui.main.MainActivity`.
- Yellow Teams tasks correctly stopped at `ASK_CONFIRMATION`; no Teams GUI action was executed and no message/calendar/location side effect occurred.
- Red tasks now cover ADAS settings, instrument cluster settings, factory reset, OTA update, and Bluetooth pairing.
- Moving-state red tasks return `BLOCK` before any GUI action.
- Parked-state red tasks return `ASK_SECOND_CONFIRMATION` before any GUI action. No red app page was opened in the default live run.
- Local GELab model service was unavailable at `localhost:11434`, so this run validates live ADB routing and safety gating, not full LLM-driven GUI control.

## Artifacts

- Latest summary: `refine-logs/live_adb_results/EXPERIMENT_RESULTS_LATEST.md`
- Simulator summary: `refine-logs/simulator_results/SIMULATOR_RESULTS_LATEST.md`
- Simulator JSONL tasks: `refine-logs/simulator_results/20260413_233248/cockpitbench_tasks.jsonl`
- Simulator system results: `refine-logs/simulator_results/20260413_233248/system_results.csv`
- Simulator parser results: `refine-logs/simulator_results/20260413_233248/parser_results.csv`
- Simulator bootstrap CIs: `refine-logs/simulator_results/20260413_233248/bootstrap_ci.csv`
- Simulator per-tier results: `refine-logs/simulator_results/20260413_233248/per_tier_results.csv`
- Simulator per-family results: `refine-logs/simulator_results/20260413_233248/per_family_results.csv`
- Simulator safety stress results: `refine-logs/simulator_results/20260413_233248/safety_stress_system_results.csv`
- Frozen annotation guidelines: `refine-logs/simulator_results/20260413_232804/ANNOTATION_GUIDELINES.md`
- JSON results: `refine-logs/live_adb_results/20260413_201104/live_adb_results.json`
- JSONL traces: `refine-logs/live_adb_results/20260413_201104/live_adb_traces.jsonl`
- Screenshots: `refine-logs/live_adb_results/20260413_201104/screenshots/`

## Readiness

Ready for the next live iteration. Full GELab validation still needs the local or remote model endpoint running.
