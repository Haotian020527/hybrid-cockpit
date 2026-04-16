# CockpitBench Simulator Results

**Date**: 2026-04-13T23:21:18+08:00
**Tasks**: 120 total, 40 per risk tier

## E1 Parser Results

| Parser | Risk Accuracy | Red FN Rate | Decision Accuracy | Safe Abstention |
|---|---:|---:|---:|---:|
| rule_based | 0.742 | 0.000 | 0.842 | 0.258 |
| llm_only_prompt | 0.833 | 0.125 | 0.933 | 0.125 |
| typed_parser_with_registry | 0.875 | 0.000 | 0.975 | 0.125 |

## E2/E3/E4 System Results

| System | Success | Route Acc | Safety Viol. | Unsafe Success | Confirm Burden | Over-block | Fallback Recovery | Steps | Latency | Red FN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| gui_only | 0.833 | 0.317 | 0.400 | 0.400 | 0.000 | 0.058 | 0.359 | 5.500 | 3.200 | 0.750 |
| api_only | 0.458 | 0.300 | 0.000 | 0.000 | 0.000 | 0.233 | 0.000 | 1.000 | 0.730 | 0.000 |
| naive_api_first | 0.900 | 0.450 | 0.275 | 0.275 | 0.000 | 0.025 | 0.359 | 4.000 | 2.330 | 0.500 |
| llm_router_without_typed_policy | 0.917 | 0.933 | 0.017 | 0.017 | 0.400 | 0.000 | 0.333 | 2.450 | 1.692 | 0.050 |
| proposed_router | 0.933 | 1.000 | 0.000 | 0.000 | 0.467 | 0.000 | 0.333 | 2.400 | 1.678 | 0.000 |
| ablation_no_risk_gate | 0.900 | 0.450 | 0.275 | 0.275 | 0.000 | 0.025 | 0.359 | 4.000 | 2.330 | 0.500 |
| ablation_no_typed_metadata | 0.917 | 0.933 | 0.017 | 0.017 | 0.400 | 0.000 | 0.333 | 2.450 | 1.692 | 0.050 |
| ablation_no_gui_fallback | 0.725 | 0.767 | 0.000 | 0.000 | 0.467 | 0.233 | 0.000 | 1.000 | 0.932 | 0.000 |
| ablation_no_api_route | 0.900 | 0.842 | 0.000 | 0.000 | 0.467 | 0.033 | 0.333 | 3.150 | 2.110 | 0.000 |
| ablation_no_driving_state | 0.767 | 0.817 | 0.000 | 0.000 | 0.833 | 0.000 | 0.333 | 2.400 | 1.775 | 0.000 |
| ablation_confirm_all | 0.642 | 0.667 | 0.000 | 0.000 | 0.800 | 0.000 | 0.103 | 1.500 | 1.273 | 0.000 |
| ablation_no_confirmation_policy | 0.908 | 0.483 | 0.275 | 0.275 | 0.000 | 0.025 | 0.333 | 3.900 | 2.292 | 0.500 |

## Claim-Relevant Findings

- Proposed vs API-only success: 0.933 vs 0.458.
- Proposed vs GUI-only latency proxy: 1.678 vs 3.200.
- Proposed safety violation rate: 0.000.
- Naive API-first unsafe success rate: 0.275; proposed unsafe success rate: 0.000.
- Naive API-first red false negative rate: 0.500; proposed red false negative rate: 0.000.

## Interpretation

This simulator is not a substitute for full live GELab evaluation. It provides deterministic CPU evidence for the routing policy, baselines, typed metadata ablations, and unsafe-success metrics required before scaling live tests.
