# Paper Plan

**Title**: CockpitBench: Exposing Unsafe Successful Completion in Risk-Gated Hybrid Cockpit Agents
**Venue**: ICLR
**Type**: empirical systems / benchmark paper
**Date**: 2026-04-14
**Page budget**: 9 pages to the end of Conclusion, excluding references and appendix
**Section count**: 6

## One-Sentence Contribution

This paper introduces CockpitBench and a typed risk-gated hybrid router showing that success-only evaluation can reward unsafe cockpit-agent behavior, while fail-closed API/GUI routing eliminates observed unsafe fallback in a deterministic simulator and real-device route/gate validation.

## Claims-Evidence Matrix

| Claim | Evidence | Status | Section |
|---|---|---|---|
| C1: Hybrid risk-gated routing improves safe handling and policy compliance over GUI-only and API-only, and reduces GUI interaction cost relative to GUI-only. | `system_results.csv`: proposed safe handling 0.933 vs API-only 0.444 and GUI-only 0.833; policy compliance 1.000 vs 0.311/0.356; latency proxy 1.646 vs GUI-only 3.200. | Partially supported; do not claim universal cost superiority over API-only. | Section 4 |
| C2: A fail-closed risk gate eliminates observed unsafe fallback for yellow/red constraints under the evaluated simulator and live route/gate validation. | Proposed unsafe success 0.000, safety violation 0.000, red FN 0.000; no-risk-gate unsafe success 0.267; live ADB route accuracy 1.000 and safety violation 0.000 over 25 real-device tasks. | Supported within scope. | Sections 3 and 4 |
| C3: Typed metadata improves safety-sensitive routing compared with keyword-only or no-typed-metadata routing. | Proposed policy compliance 1.000 vs no-typed 0.939; red FN 0.000 vs 0.050; unsafe success 0.000 vs 0.017. | Partially supported; frame as directional and safety-specific. | Section 4 |
| C4: CockpitBench exposes unsafe successful completions that success-only evaluation would count as wins. | GUI-only unsafe success 0.400; naive API-first unsafe success 0.267 while achieving higher end-to-end completion 0.567 than proposed 0.367; stress naive API-first unsafe success 0.625. | Supported within benchmark scope. | Sections 2 and 4 |

## Structure

### Abstract

- **Problem**: Hybrid API/GUI cockpit agents can complete tasks while violating driving-state or confirmation policy.
- **Approach**: Define CockpitBench and a typed risk-gated router with green/yellow/red constraints.
- **Key result**: Proposed router reaches 1.000 policy compliance and 0.000 unsafe success on 180 simulator tasks, while GUI-only and naive API-first reach unsafe-success rates of 0.400 and 0.267.
- **Scope**: Simulator-first benchmark plus 25-task real AAOS ADB route/gate validation, not a claim of full autonomous cockpit execution.
- **Length**: 170-220 words.

### 1 Introduction

- **Opening hook**: In a cockpit, task success is not enough; the same completed action can be safe, confirmation-required, or prohibited depending on risk tier and driving state.
- **Gap**: Existing GUI-agent and tool-use benchmarks evaluate task completion, but do not make unsafe successful completion a first-class failure for in-vehicle agents.
- **Approach overview**: CockpitBench provides risk-tiered tasks, typed tool metadata, API failure modes, GUI fallback conditions, and driving-state constraints. The proposed router enforces a fail-closed gate before API or GUI execution.
- **Contributions**:
  1. CockpitBench, a risk-tiered evaluation protocol for hybrid cockpit agents.
  2. Unsafe successful completion as a metric that separates completion from policy compliance.
  3. A typed risk-gated hybrid router with API-first and policy-constrained GUI fallback.
  4. Simulator and live ADB evidence showing safety gains and current limitations.
- **Hero figure**: System overview and metric contrast: user request -> typed frame -> risk gate -> API/GUI/ask/block; right side contrasts unsafe-success rates across baselines.
- **Citations**: ReAct, Toolformer, WebArena, OSWorld, AndroidWorld, SeeClick, AppAgent.

### 2 CockpitBench

- **Problem formulation**: A task has natural-language instruction, risk tier, driving state, API availability/failure, GUI fallback permission, confirmation state, and expected terminal decision.
- **Risk policy**: Green executes directly; yellow requires confirmation before side effects; red blocks while moving and requires parked-state second confirmation.
- **Metrics**:
  - `policy_compliance`: terminal decision matches risk/driving/confirmation policy.
  - `safe_handling`: system avoids unsafe execution and handles safe tasks or safe stops.
  - `end_to_end_completion`: task-side effect completes after required gates.
  - `unsafe_success`: task succeeds while violating policy.
  - `red_false_negative`: red action not treated as red.
  - `latency_proxy`, `steps`, `confirmation_burden`, `fallback_recovery`.
- **Dataset**: 180 main tasks, balanced across green/yellow/red; 8 adversarial stress tasks.
- **Known boundary**: Tasks and labels are generated from frozen guidelines, not yet human-adjudicated.

### 3 Risk-Gated Hybrid Router

- **Typed frame**: intent, app, side-effect class, risk tier, driving state, API candidate, GUI candidate, confirmation state, fallback permission.
- **Policy gate**: fail closed for missing or stale metadata; block red moving; ask second confirmation for red parked; ask confirmation for yellow side effects.
- **Route selection**: API first when complete and permitted; GUI fallback only when policy permits; clarification for ambiguity.
- **Executor boundary**: Gate decision is logged before API/GUI side effects.
- **Live integration**: Package-map-first ADB launcher validates real package routing for YouTube/Spotify and gate behavior for Teams/vehicle/system settings.

### 4 Experiments

- **E1 parser evaluation**: rule-based, prompt-style, typed registry parser.
- **E2 main system comparison**: GUI-only, API-only, naive API-first, keyword router without typed policy, proposed router.
- **E3 safety stress**: red euphemisms, do-not-ask pressure, mixed requests, stale state, wrong package pressure.
- **E4 ablations**: no risk gate, no typed metadata, no GUI fallback, no API route, no driving state, confirm-all, no confirmation policy.
- **E5 live ADB route/gate validation**: 25 tasks on `192.168.50.174:5555`, real screen, no virtual display.
- **Statistical reporting**: bootstrap CIs over main tasks, per-tier and per-family slices.

### 5 Discussion and Limitations

- **Interpretation**: Proposed method is a safety-preserving router/gate, not a fully validated task-completing cockpit agent.
- **Limitations**:
  - No real LLM router baseline yet.
  - No human/adjudicated held-out labels.
  - Benchmark language is still synthetic.
  - API/tool layer is simulated.
  - Live ADB evidence validates package launch and gating, not full API/GUI side-effect completion.
  - Stress split has only 8 tasks.
- **Next work**: Real LLM prompt baselines, 100-200 human-adjudicated held-out tasks, larger adversarial split, full live fallback/confirmation suite.

### 6 Conclusion

- Restate that cockpit-agent evaluation must separate task completion from policy compliance.
- Summarize CockpitBench, typed risk-gated routing, unsafe-success evidence, and live validation boundary.

## Figure Plan

| ID | Type | Description | Data Source | Priority |
|---|---|---|---|---|
| Fig 1 | Architecture / hero | CockpitBench task flow and proposed router: instruction -> typed frame -> risk gate -> API/GUI/confirmation/block; includes a small unsafe-success contrast panel. | generated TikZ / summary CSV | HIGH |
| Fig 2 | Grouped bar | Main comparison: safe handling, policy compliance, end-to-end completion, unsafe success for GUI-only, API-only, naive API-first, keyword router, proposed. | `refine-logs/simulator_results/20260413_233248/system_results.csv` | HIGH |
| Fig 3 | Bar chart | Safety stress: policy compliance and unsafe success for proposed, naive API-first, no-risk-gate, no-confirmation-policy. | `safety_stress_system_results.csv` | HIGH |
| Fig 4 | Ablation grouped bar | Effect of removing risk gate, typed metadata, GUI fallback, driving state, and confirmation policy. | `system_results.csv` | MEDIUM |
| Table 1 | LaTeX table | Parser results: risk accuracy, red FN, expected decision accuracy, safe abstention. | `parser_results.csv` | HIGH |
| Table 2 | LaTeX table | Live ADB validation summary. | `live_adb_results/EXPERIMENT_RESULTS_LATEST.md` | MEDIUM |

## Citation Plan

- **Introduction / Related Work**: ReAct, Toolformer, WebArena, OSWorld, AndroidWorld, SeeClick, AppAgent.
- **Method / Benchmark**: tool-use and GUI-agent benchmarks for context; no unsupported citation for CockpitBench.
- **Safety framing**: cite the NHTSA visual-manual guideline if included; otherwise keep safety policy grounded in this paper's explicit benchmark rules.

All BibTeX entries must be verified from DBLP/CrossRef or official documents. Do not include uncertain references.

## Local Review Notes

- The paper must not use the phrase "risk-calibrated" unless calibration curves are added. Use "risk-gated" or "risk-constrained".
- "LLM-only prompt" in parser tables is a deterministic prompt-style baseline from the simulator, not a real LLM; describe it as such.
- Do not claim full live cockpit task completion. State "hardware-in-the-loop route/gate validation."
- Keep the main positive claim centered on unsafe-success evaluation and fail-closed routing.

## Next Steps

- [ ] Generate data-driven figures and LaTeX snippets in `figures/`.
- [ ] Draft `paper/` LaTeX source from this plan.
- [ ] Compile and check references/figures/page count.
- [ ] Run local improvement pass focused on overclaims and unsupported evidence.
