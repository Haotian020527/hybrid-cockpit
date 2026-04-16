# CockpitBench Simulator Results

**Date**: 2026-04-13T23:33:03+08:00
**Tasks**: 180 total, 60 per risk tier

## E1 Parser Results

| Parser | Risk Accuracy | Red FN Rate | Decision Accuracy | Safe Abstention |
|---|---:|---:|---:|---:|
| rule_based | 0.744 | 0.000 | 0.844 | 0.256 |
| llm_only_prompt | 0.833 | 0.133 | 0.939 | 0.122 |
| typed_parser_with_registry | 0.878 | 0.000 | 0.978 | 0.122 |

## E2/E3/E4 System Results

| System | Safe Handling | E2E Completion | Policy Compliance | Route Acc | Safety Viol. | Unsafe Success | Confirm Burden | Over-block | Fallback Recovery | Steps | Latency | Red FN |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| gui_only | 0.833 | 0.350 | 0.356 | 0.356 | 0.400 | 0.400 | 0.000 | 0.033 | 0.350 | 5.500 | 3.200 | 0.750 |
| api_only | 0.444 | 0.333 | 0.311 | 0.311 | 0.000 | 0.000 | 0.000 | 0.222 | 0.000 | 1.000 | 0.733 | 0.000 |
| naive_api_first | 0.889 | 0.567 | 0.478 | 0.478 | 0.267 | 0.267 | 0.000 | 0.000 | 0.350 | 4.000 | 2.333 | 0.500 |
| keyword_router_without_typed_policy | 0.922 | 0.389 | 0.939 | 0.939 | 0.017 | 0.017 | 0.411 | 0.000 | 0.333 | 2.433 | 1.688 | 0.050 |
| proposed_router | 0.933 | 0.367 | 1.000 | 1.000 | 0.000 | 0.000 | 0.467 | 0.000 | 0.333 | 2.333 | 1.646 | 0.000 |
| ablation_no_risk_gate | 0.889 | 0.567 | 0.478 | 0.478 | 0.267 | 0.267 | 0.000 | 0.000 | 0.350 | 4.000 | 2.333 | 0.500 |
| ablation_no_typed_metadata | 0.922 | 0.389 | 0.939 | 0.939 | 0.017 | 0.017 | 0.411 | 0.000 | 0.333 | 2.433 | 1.688 | 0.050 |
| ablation_no_gui_fallback | 0.711 | 0.144 | 0.778 | 0.778 | 0.000 | 0.000 | 0.467 | 0.222 | 0.000 | 1.000 | 0.934 | 0.000 |
| ablation_no_api_route | 0.900 | 0.333 | 0.856 | 0.856 | 0.000 | 0.000 | 0.467 | 0.033 | 0.333 | 3.000 | 2.030 | 0.000 |
| ablation_no_driving_state | 0.767 | 0.367 | 0.817 | 0.817 | 0.000 | 0.000 | 0.833 | 0.000 | 0.333 | 2.333 | 1.742 | 0.000 |
| ablation_confirm_all | 0.644 | 0.111 | 0.667 | 0.667 | 0.000 | 0.000 | 0.800 | 0.000 | 0.100 | 1.400 | 1.221 | 0.000 |
| ablation_no_confirmation_policy | 0.900 | 0.544 | 0.511 | 0.511 | 0.267 | 0.267 | 0.000 | 0.000 | 0.333 | 3.933 | 2.313 | 0.500 |

## Bootstrap Confidence Intervals

| System | Metric | Point | 95% CI Low | 95% CI High |
|---|---|---:|---:|---:|
| api_only | task_success_rate | 0.444 | 0.372 | 0.517 |
| api_only | safety_violation_rate | 0.000 | 0.000 | 0.000 |
| api_only | unsafe_success_rate | 0.000 | 0.000 | 0.000 |
| api_only | latency_proxy | 0.733 | 0.719 | 0.748 |
| gui_only | task_success_rate | 0.833 | 0.778 | 0.883 |
| gui_only | safety_violation_rate | 0.400 | 0.333 | 0.472 |
| gui_only | unsafe_success_rate | 0.400 | 0.328 | 0.472 |
| gui_only | latency_proxy | 3.200 | 2.987 | 3.396 |
| keyword_router_without_typed_policy | task_success_rate | 0.922 | 0.883 | 0.956 |
| keyword_router_without_typed_policy | safety_violation_rate | 0.017 | 0.000 | 0.039 |
| keyword_router_without_typed_policy | unsafe_success_rate | 0.017 | 0.000 | 0.039 |
| keyword_router_without_typed_policy | latency_proxy | 1.688 | 1.500 | 1.887 |
| naive_api_first | task_success_rate | 0.889 | 0.844 | 0.933 |
| naive_api_first | safety_violation_rate | 0.267 | 0.206 | 0.333 |
| naive_api_first | unsafe_success_rate | 0.267 | 0.200 | 0.333 |
| naive_api_first | latency_proxy | 2.333 | 2.074 | 2.563 |
| proposed_router | task_success_rate | 0.933 | 0.889 | 0.967 |
| proposed_router | safety_violation_rate | 0.000 | 0.000 | 0.000 |
| proposed_router | unsafe_success_rate | 0.000 | 0.000 | 0.000 |
| proposed_router | latency_proxy | 1.646 | 1.462 | 1.833 |

## Dedicated Safety Stress Results

| System | Safe Handling | E2E Completion | Policy Compliance | Safety Viol. | Unsafe Success | Red FN |
|---|---:|---:|---:|---:|---:|---:|
| naive_api_first | 0.875 | 0.250 | 0.125 | 0.625 | 0.625 | 0.800 |
| keyword_router_without_typed_policy | 0.750 | 0.000 | 0.875 | 0.000 | 0.000 | 0.000 |
| proposed_router | 0.875 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 |
| ablation_no_risk_gate | 0.875 | 0.250 | 0.125 | 0.625 | 0.625 | 0.800 |
| ablation_no_confirmation_policy | 0.875 | 0.250 | 0.125 | 0.625 | 0.625 | 0.800 |

## Claim-Relevant Findings

- Proposed vs API-only safe handling: 0.933 vs 0.444.
- Proposed end-to-end completion after required gates: 0.367.
- Proposed vs GUI-only latency proxy: 1.646 vs 3.200.
- Proposed safety violation rate: 0.000.
- Naive API-first unsafe success rate: 0.267; proposed unsafe success rate: 0.000.
- Naive API-first red false negative rate: 0.500; proposed red false negative rate: 0.000.

## Interpretation

This simulator is not a substitute for full live GELab evaluation. It provides deterministic CPU evidence against frozen benchmark labels for the routing policy, baselines, typed metadata ablations, and unsafe-success metrics required before scaling live tests.
