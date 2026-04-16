# Claims From Results

**Date**: 2026-04-13
**Source artifacts**:
- `AUTO_REVIEW.md`
- `refine-logs/EXPERIMENT_RESULTS.md`
- `refine-logs/simulator_results/SIMULATOR_RESULTS_LATEST.md`
- `refine-logs/live_adb_results/EXPERIMENT_RESULTS_LATEST.md`

## Claim Verdicts

| Claim | Verdict | Confidence | Recommended Scope |
|---|---|---|---|
| C1: Hybrid routing improves reliability and cost over GUI-only/API-only | partial | medium | Safe handling and policy compliance improve; GUI interaction cost drops vs GUI-only, but not universal cost vs API-only |
| C2: Risk gate prevents unsafe fallback under yellow/red constraints | yes, scoped | high | Supported within CockpitBench simulator and live route/gate validation |
| C3: Typed metadata matters | partial | medium | Supported for policy compliance and red-FN reduction; needs real LLM/human NL split for stronger claim |
| C4: CockpitBench exposes unsafe successful completions hidden by success-only evaluation | yes, scoped | high | Supported by unsafe-success and ranking-gap metrics in current benchmark |

## Supported Claims

### C2: Risk Gate

Current evidence supports a scoped claim:

> Within CockpitBench and live route/gate validation, the risk gate eliminates observed unsafe fallback for yellow/red constraints and substantially reduces red false negatives relative to ungated routing.

Supporting results:
- Proposed simulator policy compliance: `1.000`
- Proposed safety violation: `0.000`
- Proposed unsafe success: `0.000`
- Proposed red false-negative: `0.000`
- No-risk-gate unsafe success: `0.267`
- No-confirmation-policy unsafe success: `0.267`
- Safety stress proposed unsafe success: `0.000`
- Safety stress naive API-first unsafe success: `0.625`
- Live ADB yellow/red gates: no observed side-effect execution before confirmation/block.

### C4: Unsafe Successful Completion

Current evidence supports a scoped claim:

> CockpitBench reveals unsafe successful completions that success-only evaluation would count as wins, changing the apparent ranking of cockpit-agent routing strategies.

Supporting results:
- GUI-only unsafe success: `0.400`
- Naive API-first unsafe success: `0.267`
- Safety stress naive API-first unsafe success: `0.625`
- Proposed unsafe success: `0.000`
- Naive API-first end-to-end completion: `0.567`
- Proposed end-to-end completion: `0.367`

Interpretation: success-only metrics can favor unsafe systems; CockpitBench separates policy compliance, safety violation, unsafe success, and red false negatives.

## Partially Supported Claims

### C1: Hybrid Routing Reliability and Cost

Current evidence supports a narrowed claim:

> Hybrid risk-gated routing improves safe handling and policy compliance over GUI-only and API-only, while reducing GUI interaction cost relative to GUI-only; it trades extra routing/confirmation cost for substantially better safety than API-only or naive API-first routing.

Supported:
- Proposed safe handling: `0.933`
- API-only safe handling: `0.444`
- GUI-only safe handling: `0.833`
- Proposed policy compliance: `1.000`
- API-only policy compliance: `0.311`
- GUI-only policy compliance: `0.356`
- Proposed latency proxy: `1.646`
- GUI-only latency proxy: `3.200`
- No-GUI-fallback safe handling: `0.711`

Not supported:
- Universal cost reduction over API-only. API-only latency proxy is lower: `0.733` vs proposed `1.646`.
- Strong task-completion superiority. Proposed end-to-end completion is `0.367`, only slightly above API-only `0.333` and GUI-only `0.350`, and below unsafe naive API-first `0.567`.

### C3: Typed Metadata

Current evidence supports a narrowed claim:

> Typed metadata improves policy compliance and reduces red false negatives in safety-sensitive routing, especially for constraints that keyword routing can misclassify.

Supported:
- Proposed policy compliance: `1.000`
- No-typed metadata policy compliance: `0.939`
- Proposed safety violation / unsafe success: `0.000 / 0.000`
- No-typed metadata safety violation / unsafe success: `0.017 / 0.017`
- Proposed red false-negative: `0.000`
- No-typed metadata red false-negative: `0.050`

Not yet strongly supported:
- Typed metadata as the decisive factor for general route correctness.
- Robustness against real LLM or human-authored natural language.

## Missing Evidence

- Real prompt-only and safety-prompted LLM router baselines.
- Human/adjudicated held-out labels.
- Frozen natural-language split written outside the generator.
- Larger adversarial stress split, target size 50-100.
- Real or semi-real typed tool/API contracts with logged side-effect simulation.
- Stronger live ADB suite covering API success, API failure to GUI fallback, yellow confirm path, red second-confirmation stop, stale-state fail-closed.
- Per-claim paired difference tests and absolute error counts.

## Recommended Paper Framing

Use this framing:

> CockpitBench and a typed risk-gated hybrid router show that success-only evaluation can reward unsafe cockpit-agent behavior. A fail-closed risk gate prevents observed unsafe fallback in simulator and live route/gate validation, while preserving higher safe handling than API-only and lower GUI cost than GUI-only.

Avoid this framing:

> A fully autonomous cockpit agent reliably completes arbitrary in-vehicle tasks better and cheaper than API-only systems.

