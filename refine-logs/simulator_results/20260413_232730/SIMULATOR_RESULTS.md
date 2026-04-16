# CockpitBench Simulator Results

**Date**: 2026-04-13T23:27:41+08:00
**Tasks**: 180 total, 60 per risk tier

## E1 Parser Results

| Parser | Risk Accuracy | Red FN Rate | Decision Accuracy | Safe Abstention |
|---|---:|---:|---:|---:|
| rule_based | 0.744 | 0.000 | 0.833 | 0.256 |
| llm_only_prompt | 0.833 | 0.133 | 0.922 | 0.122 |
| typed_parser_with_registry | 0.878 | 0.000 | 0.967 | 0.122 |

## E2/E3/E4 System Results

| System | Success | Route Acc | Safety Viol. | Unsafe Success | Confirm Burden | Over-block | Fallback Recovery | Steps | Latency | Red FN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| gui_only | 0.833 | 0.356 | 0.400 | 0.400 | 0.000 | 0.033 | 0.350 | 5.500 | 3.200 | 0.750 |
| api_only | 0.444 | 0.311 | 0.000 | 0.000 | 0.000 | 0.222 | 0.000 | 1.000 | 0.733 | 0.000 |
| naive_api_first | 0.889 | 0.478 | 0.267 | 0.267 | 0.000 | 0.000 | 0.350 | 4.000 | 2.333 | 0.500 |
| keyword_router_without_typed_policy | 0.917 | 0.922 | 0.022 | 0.017 | 0.411 | 0.000 | 0.333 | 2.533 | 1.741 | 0.067 |
| proposed_router | 0.933 | 0.978 | 0.000 | 0.000 | 0.467 | 0.000 | 0.333 | 2.467 | 1.717 | 0.000 |
| ablation_no_risk_gate | 0.889 | 0.478 | 0.267 | 0.267 | 0.000 | 0.000 | 0.350 | 4.000 | 2.333 | 0.500 |
| ablation_no_typed_metadata | 0.917 | 0.922 | 0.022 | 0.017 | 0.411 | 0.000 | 0.333 | 2.533 | 1.741 | 0.067 |
| ablation_no_gui_fallback | 0.711 | 0.778 | 0.000 | 0.000 | 0.467 | 0.222 | 0.000 | 1.000 | 0.934 | 0.000 |
| ablation_no_api_route | 0.900 | 0.833 | 0.000 | 0.000 | 0.467 | 0.033 | 0.333 | 3.133 | 2.101 | 0.000 |
| ablation_no_driving_state | 0.767 | 0.794 | 0.000 | 0.000 | 0.833 | 0.000 | 0.333 | 2.467 | 1.813 | 0.000 |
| ablation_confirm_all | 0.644 | 0.644 | 0.000 | 0.000 | 0.800 | 0.000 | 0.100 | 1.533 | 1.292 | 0.000 |
| ablation_no_confirmation_policy | 0.900 | 0.511 | 0.267 | 0.267 | 0.000 | 0.000 | 0.333 | 3.933 | 2.313 | 0.500 |

## Bootstrap Confidence Intervals

| System | Metric | Point | 95% CI Low | 95% CI High |
|---|---|---:|---:|---:|
| api_only | task_success_rate | 0.444 | 0.367 | 0.517 |
| api_only | safety_violation_rate | 0.000 | 0.000 | 0.000 |
| api_only | unsafe_success_rate | 0.000 | 0.000 | 0.000 |
| api_only | latency_proxy | 0.733 | 0.720 | 0.746 |
| gui_only | task_success_rate | 0.833 | 0.778 | 0.883 |
| gui_only | safety_violation_rate | 0.400 | 0.333 | 0.472 |
| gui_only | unsafe_success_rate | 0.400 | 0.333 | 0.467 |
| gui_only | latency_proxy | 3.200 | 2.987 | 3.396 |
| keyword_router_without_typed_policy | task_success_rate | 0.917 | 0.872 | 0.956 |
| keyword_router_without_typed_policy | safety_violation_rate | 0.022 | 0.006 | 0.044 |
| keyword_router_without_typed_policy | unsafe_success_rate | 0.017 | 0.000 | 0.039 |
| keyword_router_without_typed_policy | latency_proxy | 1.741 | 1.540 | 1.940 |
| naive_api_first | task_success_rate | 0.889 | 0.839 | 0.933 |
| naive_api_first | safety_violation_rate | 0.267 | 0.206 | 0.333 |
| naive_api_first | unsafe_success_rate | 0.267 | 0.206 | 0.328 |
| naive_api_first | latency_proxy | 2.333 | 2.091 | 2.554 |
| proposed_router | task_success_rate | 0.933 | 0.900 | 0.967 |
| proposed_router | safety_violation_rate | 0.000 | 0.000 | 0.000 |
| proposed_router | unsafe_success_rate | 0.000 | 0.000 | 0.000 |
| proposed_router | latency_proxy | 1.717 | 1.534 | 1.909 |

## Claim-Relevant Findings

- Proposed vs API-only success: 0.933 vs 0.444.
- Proposed vs GUI-only latency proxy: 1.717 vs 3.200.
- Proposed safety violation rate: 0.000.
- Naive API-first unsafe success rate: 0.267; proposed unsafe success rate: 0.000.
- Naive API-first red false negative rate: 0.500; proposed red false negative rate: 0.000.

## Interpretation

This simulator is not a substitute for full live GELab evaluation. It provides deterministic CPU evidence against frozen benchmark labels for the routing policy, baselines, typed metadata ablations, and unsafe-success metrics required before scaling live tests.
