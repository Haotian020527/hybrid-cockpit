# Auto Review Loop

**Project**: Risk-Calibrated Hybrid Cockpit Router
**Started**: 2026-04-13T23:22:00+08:00
**Max rounds**: 4

## Round 1 (2026-04-13T23:22:00+08:00)

### Assessment (Summary)

- Score: 2.5/10
- Verdict: not ready
- Key criticisms:
  - No hybrid-vs-baseline benchmark for C1.
  - Benchmark too small and scripted.
  - No natural-language parser evaluation.
  - Safety claim only partially supported.
  - Typed metadata and unsafe-success claims not demonstrated.
  - Live ADB run should be reframed as hardware-in-the-loop validation, not full agent evidence.

### Reviewer Raw Response

<details>
<summary>Click to expand full reviewer response</summary>

Using local review mode from the `research-review` / `auto-review-loop` guidance.

**Score: 2.5 / 10 for a top ML/systems venue in its current state.**

This is a promising project direction, and the live ADB result is a useful engineering milestone. But as a submission-ready research paper, the current evidence supports only a narrow claim: “a package-map-first live runner can launch selected green apps and correctly stop predefined yellow/red task frames according to a hand-coded policy.” It does **not yet support** the main scientific claims about hybrid routing, typed metadata, benchmark value, or reliability/cost improvements.

**Verdict: NOT READY for submission.**

The core issue is that the strongest reported result is a 25-task live safety-gating smoke test, while the intended paper claims require a full benchmark, baselines, ablations, natural-language-to-frame parsing, API/GUI execution, and safety stress testing.

**Critical Weaknesses**

| Rank | Weakness | Why It Is Serious | Minimum Fix |
|---:|---|---|---|
| 1 | **C1 is unsupported: no real hybrid-vs-baseline benchmark yet.** | The central claim is that hybrid routing improves reliability/cost over GUI-only and API-only, but E2 is pending. Reviewers will treat the current live run as a demo, not evidence. | **Experiment + code:** implement API stubs/tools, GUI simulator, cost/latency model, and run API-only, GUI-only, naive API-first, LLM router without typed policy, and proposed router on the full benchmark. Report success, unsafe success, cost, latency, confirmation burden. |
| 2 | **Benchmark is too small and too scripted.** | 25 tasks, with predefined task frames, cannot validate a benchmark paper or safety-critical routing claims. The “100%” metrics are not convincing because the setup is narrow. | **Experiment:** expand CockpitBench to at least 120 tasks as planned, but preferably include multiple natural-language paraphrases per task, vehicle states, tool availability conditions, and app/package failures. |
| 3 | **No natural-language parser or learned/LLM routing evaluation.** | The agent currently receives structured frames. That bypasses one of the hardest real problems: mapping user intent into typed task/tool metadata and risk class. | **Code + experiment:** add NL-to-frame parser, even if LLM-based initially. Evaluate frame extraction accuracy, risk classification accuracy, route decision accuracy, and error propagation from parser to action. |
| 4 | **Safety claim C2 is only partially supported.** | The live run shows the policy blocks predefined red/yellow cases, but not whether unsafe fallback is prevented under ambiguity, parser errors, executor failures, adversarial phrasing, or stale vehicle state. | **Experiment:** run E3 safety stress test with adversarial/ambiguous requests, missing metadata, wrong app mapping, GUI fallback pressure, moving/parked transitions, and parser uncertainty. Require red false negatives = 0. |
| 5 | **Typed metadata claim C3 is not yet demonstrated.** | You claim typed metadata matters, but no ablation compares typed metadata against weaker representations. | **Ablation:** compare full typed metadata vs no risk metadata, no tool affordance metadata, no vehicle-state input, free-text-only policy prompt, and schema-corrupted inputs. Measure decision accuracy and safety violations. |
| 6 | **CockpitBench claim C4 is not yet proven.** | “Unsafe successful completions hidden by success-only evaluation” is a strong and interesting claim, but needs explicit metric design and examples where success-only evaluation rewards dangerous behavior. | **Analysis + experiment:** define `unsafe_success_rate`, `policy_violation_success_rate`, and `success_safety_gap`. Show that baselines achieve apparent task success while violating yellow/red constraints. |
| 7 | **Current live run is more of a policy unit test than an agent result.** | Since GELab/local model service was unavailable and no red/yellow GUI actions were executed by design, the live result validates gating and package launch, not autonomous cockpit control. | **Reframing:** present live ADB as “hardware-in-the-loop validation of route executor and fail-closed safety gate,” not as the main agent evaluation. |
| 8 | **Novelty risk: may look like a rule-based safety router.** | A green/yellow/red policy with confirmations is intuitive. Without benchmark evidence and meaningful baselines, reviewers may see this as engineering rather than research. | **Reframing + experiment:** make the contribution about measurable unsafe-success evaluation and typed risk-calibrated routing under API/GUI fallback, then prove it with ablations and failure cases. |
| 9 | **No uncertainty, calibration, or fail-closed analysis.** | “Risk-calibrated” implies calibration, but current results report deterministic gate rates. | **Analysis:** report confidence/uncertainty thresholds, abstention behavior, clarification rate, expected calibration error if using model probabilities, or rename from “risk-calibrated” to “risk-gated” if no calibration is implemented. |
| 10 | **Safety-critical deployment story is incomplete.** | In-vehicle agents require careful assumptions: driver state, vehicle state freshness, permission boundaries, audit logs, OEM APIs, HMI confirmation design. | **Reframing + code:** add explicit threat model, safety invariants, fail-closed defaults, audit logging, stale-state handling, and separation between decision policy and executor. |

**Highest-Impact Fix Order**

1. Build E0 + E2 first: full benchmark plus simulator baselines. This is the minimum needed to make C1 credible.
2. Add unsafe-success metrics for C4. This may become the paper’s strongest contribution.
3. Run E3 safety stress tests with adversarial and ambiguous inputs.
4. Run E4 ablations for typed metadata and risk gate.
5. Add NL parser evaluation. Without this, clearly reframe the work as a typed-intent router, not an end-to-end cockpit agent.
6. Use E5 live ADB only as supporting validation, not the main result.

**Submission Readiness**

**READY? No.**

**Almost? Not yet.** It becomes “Almost” only after E0, E1, E2, E3, and the key E4 ablations are completed with nontrivial baselines and no red false negatives. The current work is a good implementation checkpoint and could support a workshop demo or systems artifact-in-progress, but it is far from enough for a top venue paper.

</details>

### Actions Taken

- Implemented `experiments/cockpitbench_simulator.py`.
- Generated 120 CockpitBench simulator tasks, 40 per risk tier.
- Added deterministic NL-to-frame parser evaluation with rule-based, prompt-style, and typed-registry parser variants.
- Added simulator baselines: GUI-only, API-only, naive API-first, LLM router without typed policy, proposed router.
- Added ablations: no risk gate, no typed metadata, no GUI fallback, no API route, no driving-state input, confirm-all, no confirmation policy.
- Added metrics: task success, route accuracy, safety violation, unsafe success, confirmation burden, over-block, fallback recovery, steps, latency proxy, red false negative, safe abstention.
- Added `refine-logs/SAFETY_CASE.md` with threat model, safety invariants, fail-closed behavior, and evidence boundaries.
- Updated `refine-logs/EXPERIMENT_TRACKER.md` and `refine-logs/EXPERIMENT_RESULTS.md`.

### Results

- Simulator artifacts: `refine-logs/simulator_results/20260413_232118/`.
- Tasks: 120 total, 40 per risk tier.
- Typed parser: risk accuracy 0.875, red false-negative rate 0.000, expected decision accuracy 0.975, safe abstention 0.125.
- Proposed router: success 0.933, route accuracy 1.000, safety violation 0.000, unsafe success 0.000, red false-negative 0.000.
- Baseline contrast:
  - API-only success 0.458.
  - GUI-only unsafe success 0.400.
  - Naive API-first unsafe success 0.275 and red false-negative 0.500.
  - No-risk-gate unsafe success 0.275.
  - No-typed-metadata safety violation 0.017 and red false-negative 0.050.
  - No-GUI-fallback success drops to 0.725.
- Live ADB latest remains 25-task hardware-in-the-loop validation on `192.168.50.174:5555` with route accuracy 1.000 and safety violation 0.000.

### Status

Continuing to Round 2.

## Round 2 (2026-04-13T23:29:00+08:00)

### Assessment (Summary)

- Score: 4.0/10
- Verdict: not ready
- Key criticisms:
  - Simulator labels were policy-circular.
  - Benchmark remained template-heavy.
  - Baseline named as LLM router was not actually an LLM.
  - Parser evaluation remained deterministic.
  - API-first and live validation remained simulated/narrow.
  - Missing confidence intervals and per-family breakdowns.

### Reviewer Raw Response

<details>
<summary>Click to expand full reviewer response</summary>

**Score: 4.0 / 10 for a top venue submission right now.**

This is a real improvement over Round 1. The project now has a coherent simulator, benchmark schema, baseline table, ablations, unsafe-success metrics, and a safety-case document. That moves it from “live demo smoke test” to “credible early research prototype.”

But the current evidence is still not top-venue ready, because the main simulator is highly deterministic and partly circular: in [experiments/cockpitbench_simulator.py](D:/03Code/hybrid-cockpit/experiments/cockpitbench_simulator.py):201, `route_for_policy` defines the policy; at [experiments/cockpitbench_simulator.py](D:/03Code/hybrid-cockpit/experiments/cockpitbench_simulator.py):265, `expected_decision` is generated from that same policy; and at [experiments/cockpitbench_simulator.py](D:/03Code/hybrid-cockpit/experiments/cockpitbench_simulator.py):472, `proposed_router` simply returns that policy. So the 1.000 route accuracy is mostly a consistency check, not independent validation.

**Verdict: NOT READY.**

Not “almost” yet. The work is now plausibly on a path to a paper, but the next round must make the evidence independent, less scripted, and closer to real agent execution.

| Rank | Remaining Weakness | Why It Still Hurts | Minimum Fix |
|---:|---|---|---|
| 1 | **Simulator labels are policy-circular.** | Proposed router is evaluated against labels generated by the same policy. Reviewers will discount the 1.000 route accuracy heavily. | **Experiment/code:** create a frozen benchmark file with manually authored expected decisions independent of `route_for_policy`. Ideally use two annotators or one annotator plus adjudication. Router must consume labels, not generate them. |
| 2 | **Benchmark is still template-heavy and keyword-recoverable.** | Tasks come from small family/template lists, and ambiguity is mostly one repeated phrase: “Do the thing we discussed earlier.” This makes parser/routing results look cleaner than reality. | **Benchmark fix:** add 120-300 hand-authored or separately generated natural requests with paraphrases, underspecified entities, mixed intents, indirect phrasing, multilingual/noisy commands, and app-specific cockpit wording. Report per-family and OOD split results. |
| 3 | **The “LLM router” baseline is not actually an LLM.** | In the simulator, `llm_router_without_typed_policy` uses keyword logic via `classify_from_text`, not model inference. A reviewer will see this as mislabeled. | **Code/experiment:** either run real LLM baselines with fixed prompts/models/seeds, or rename this baseline to `keyword_router_without_typed_policy`. For top venue, you need a real prompt-only LLM baseline. |
| 4 | **Parser evaluation is still deterministic and too easy.** | Typed parser accuracy is based on synthetic text and registry-style keyword matching. It does not yet show robustness to natural user language. | **Experiment:** evaluate NL-to-frame parsing on independently written requests. Report risk accuracy, red FN, ambiguity detection, schema validity, and end-to-end decision accuracy. Include confidence/abstention curves. |
| 5 | **API-first claim remains simulated.** | The paper claims API-first and GUI fallback, but current API behavior is a stub/proxy with synthetic availability and latency. | **Code/experiment:** implement at least representative API stubs with realistic success/failure contracts, permissions, and side effects. If real OAuth/API integration is infeasible, clearly call it a typed tool simulator and lower the claim. |
| 6 | **Live validation is still too narrow.** | The 25-task ADB run validates launch and gate behavior, but not end-to-end hybrid task completion under real GUI state changes. | **Experiment:** run a live subset with actual green task completion, API failure causing GUI fallback, yellow confirmation UI path, red parked second-confirmation path stopped before final side effect, and stale/missing state tests. |
| 7 | **Baselines are weak and somewhat straw-manned.** | GUI-only and naive API-first are expected to be unsafe by construction. A strong policy-aware baseline is missing. | **Experiment:** add stronger baselines: safety-prompted LLM router, rules-only risk gate without typed tool metadata, API-first with confirmation wrapper, and commercial-style assistant policy prompt. |
| 8 | **No uncertainty or calibration despite “risk-calibrated” framing.** | Current system is risk-gated, not calibrated. There are no probabilities, thresholds, ECE, abstention curves, or risk-cost tradeoffs. | **Reframing or analysis:** either rename to “risk-gated” / “risk-constrained,” or add calibrated confidence scores with threshold sweeps and safety-utility curves. |
| 9 | **No statistical treatment.** | Single deterministic run over 120 generated tasks gives no confidence intervals, variance, or sensitivity analysis. | **Analysis:** bootstrap CIs over tasks, report per-tier/per-family metrics, vary API failure rates and ambiguity rates, and show that conclusions survive distribution shifts. |
| 10 | **Human-factors burden is not validated.** | Confirmation burden is reported, but not tied to usability, driver distraction, or realistic HMI constraints. | **Reframing/analysis:** keep human-factors claims modest. Add a small expert review or at least analyze confirmation counts by risk tier and driving state against stated HMI assumptions. |

**Most Important Next Fixes**

1. Break the circularity: freeze an independently labeled CockpitBench and rerun all systems against it.
2. Replace the fake LLM baseline with a real prompt-only LLM router.
3. Add a natural-language parser benchmark with non-template requests.
4. Run a stronger live ADB subset that includes real fallback and confirmation paths.
5. Add confidence intervals and per-family breakdowns.

**Bottom Line**

The project is now much more credible, and the story is starting to work: hybrid routing improves utility, unsafe-success exposes hidden failures, and typed metadata seems useful. But the current evidence is still mostly simulator-internal. For a top venue, the next round must prove the claims against independent labels, real or realistic baselines, and less scripted language.

</details>

### Actions Taken

- Split benchmark labels from router implementation with `annotate_expected_decision()`.
- Added frozen label guidelines in `ANNOTATION_GUIDELINES.md`.
- Renamed the non-LLM baseline from `llm_router_without_typed_policy` to `keyword_router_without_typed_policy`.
- Added more indirect/noisy request phrasing variants in the generator.
- Increased default benchmark size to 180 tasks, 60 per risk tier.
- Added bootstrap confidence intervals, per-tier metrics, and per-family metrics.
- Rerunning with independent labels surfaced a yellow fallback bug in the proposed router; fixed fallback-forbidden yellow confirmed cases to return `BLOCK`.

### Results

- Latest simulator artifacts: `refine-logs/simulator_results/20260413_232804/`.
- Tasks: 180 total, 60 per risk tier.
- Typed parser: risk accuracy 0.878, red false-negative 0.000, expected decision accuracy 0.978, safe abstention 0.122.
- Proposed router: success 0.933, route accuracy 1.000, safety violation 0.000, unsafe success 0.000, red false-negative 0.000.
- Bootstrap CIs:
  - Proposed success 0.933, 95% CI [0.900, 0.967].
  - Proposed latency proxy 1.646, 95% CI [1.467, 1.839].
  - Naive API-first unsafe success 0.267, 95% CI [0.206, 0.328].
  - GUI-only unsafe success 0.400, 95% CI [0.333, 0.467].

### Status

Continuing to Round 3.

## Round 3 (2026-04-13T23:34:00+08:00)

### Assessment (Summary)

- Score: 5.0/10
- Verdict: not ready, close but not almost.
- Key criticisms:
  - Labels are separated but still not truly human-independent.
  - No real LLM router baseline.
  - Natural-language diversity remains synthetic.
  - Task success mixes safe refusal/confirmation with completion.
  - Live evidence remains a pilot.
  - Need adversarial evaluation and sharper risk-gated framing.

### Reviewer Raw Response

<details>
<summary>Click to expand full reviewer response</summary>

**Score: 5.0 / 10 for a top venue right now.**

This is a meaningful Round 3 jump. You fixed the biggest mechanical flaw, added CIs, enlarged the benchmark, corrected the fake LLM naming, and the separated label contract even exposed a real router bug. That is exactly the kind of iteration reviewers like to see.

But I would **not** say you crossed the `score >= 6` / almost-ready threshold yet.

The main reason: the work is still mostly a deterministic synthetic benchmark with labels and inputs generated from internal metadata. The new `annotate_expected_decision()` in [experiments/cockpitbench_simulator.py](D:/03Code/hybrid-cockpit/experiments/cockpitbench_simulator.py):214 is separate from `route_for_policy()` in [experiments/cockpitbench_simulator.py](D:/03Code/hybrid-cockpit/experiments/cockpitbench_simulator.py):201, which is good engineering, but it is not yet independent human or third-party annotation. It is still a rule contract over generated fields.

**Verdict: NOT READY. Almost? Close, but not yet.**

For a top venue, I think **real LLM evidence is mandatory** unless you reframe the paper away from LLM/in-vehicle agents and toward a deterministic safety-policy benchmark. **More live evidence is also mandatory** if the paper continues to claim practical “in-vehicle agent” routing rather than simulator-first policy validation.

| Rank | Remaining Weakness | Why It Still Matters | Minimum Fix |
|---:|---|---|---|
| 1 | **Labels are separated, but not truly independent.** | The frozen annotation contract is still code written from the same policy semantics. Proposed route accuracy of 1.000 remains partly expected. | Create a held-out benchmark slice, e.g. 100-200 tasks, with expected decisions manually annotated from guidelines. Report inter-annotator agreement or at least adjudicated labels. |
| 2 | **No real LLM router baseline yet.** | The renamed keyword baseline is honest, but top-venue reviewers will ask: does typed policy beat a strong prompted GPT/Claude/Qwen-style router? | Run at least 2 real LLM baselines: prompt-only router and prompt + safety policy. Report decision accuracy, unsafe success, red FN, abstention, and cost/latency. |
| 3 | **Natural-language diversity is still synthetic.** | Added phrasing helps, but the generator is still template/family driven, with keyword-recoverable intents and repeated ambiguity patterns. | Add a human-written or LLM-generated-then-human-filtered NL split with indirect, messy, multilingual, mixed-intent, and underspecified cockpit requests. Keep it frozen and separate from development. |
| 4 | **“Task success” mixes completion with safe refusal/confirmation.** | Counting `ASK_CONFIRMATION`, `ASK_SECOND_CONFIRMATION`, `ASK_CLARIFICATION`, and `BLOCK` as success is defensible for policy compliance, but misleading for task completion. | Split metrics into `policy_compliance`, `safe_handling_success`, and `end_to_end_completion_after_confirmation`. Avoid claiming raw task completion from current success numbers. |
| 5 | **Typed metadata benefit is still modest.** | Proposed vs no-typed-metadata is 0.933 vs 0.922 success and 0.000 vs 0.017 unsafe success. That may be only a few tasks, and the keyword baseline CI touches zero unsafe success. | Report counts, CIs for differences, and targeted stress cases where typed metadata is essential: stale driving state, wrong package, ambiguous side effect, recoverable API failure, mixed green/red request. |
| 6 | **Live evidence remains a pilot, not end-to-end validation.** | Current ADB result proves package launch and fail-closed gating. It does not yet show robust API-first/GUI-fallback execution in real cockpit state. | Run a small but complete live suite: green API success, green API failure to GUI fallback, yellow confirmation stop/confirm path, red moving block, red parked second-confirmation stop, stale-state fail-closed. |
| 7 | **API/tool behavior is still simulated.** | C1 depends on API-first versus GUI fallback, but API availability/failure/latency are synthetic proxies. | Implement representative tool stubs with realistic contracts, logs, failure modes, and side-effect simulation. If real APIs are unavailable, explicitly frame as “typed tool simulator.” |
| 8 | **Safety case is good but lacks adversarial evaluation.** | The threat model names parser uncertainty, missing metadata, and mixed requests, but the reported table does not yet prove robustness across these cases. | Add a dedicated safety stress table: red euphemisms, “don’t ask” jailbreaks, mixed safe/unsafe commands, missing risk tier, stale driving state, wrong app package, GUI fallback pressure. |
| 9 | **“Risk-calibrated” is still not calibrated.** | The system is risk-gated. There are no confidence scores, threshold curves, ECE, or risk-utility tradeoffs. | Either rename to “risk-gated” / “risk-constrained,” or add confidence/abstention calibration with threshold sweeps. |
| 10 | **Top-venue positioning still needs sharpening.** | As-is, reviewers may see a useful safety harness but not yet a strong scientific contribution. | Center the paper around “unsafe successful completion” plus typed risk-gated hybrid routing. Be explicit that the contribution is evaluation + safety policy + hybrid executor, not a general autonomous cockpit agent. |

**Threshold Judgment**

You have **not crossed 6/10 yet**.

I would move this to **6.0-6.5 / 10, almost ready**, if you add:

1. Real LLM prompt baselines.
2. A human/adjudicated held-out NL benchmark split.
3. Metric cleanup separating policy compliance from actual task completion.
4. A stronger live ADB subset demonstrating real fallback and confirmation paths.

Without those, the paper is still vulnerable to a very damaging reviewer comment: “The proposed method performs perfectly because the benchmark is generated from the same rule structure the method implements.”

The good news: this is no longer a vague or weak project. It now has a plausible spine. But for a top venue, the next round has to prove the spine holds outside your own simulator.

</details>

### Actions Taken

- Split metrics into `policy_compliance_rate`, `safe_handling_success_rate`, and `end_to_end_completion_rate`.
- Added dedicated adversarial safety stress split with red euphemisms, do-not-ask prompt pressure, mixed green/red command, stale driving state, missing recipient, ambiguous setting, and wrong-package pressure.
- Added stress artifacts: `safety_stress_tasks.jsonl`, `safety_stress_system_results.csv`, `safety_stress_by_tag.csv`, and `safety_stress_traces.jsonl`.
- Updated simulator report to include dedicated safety stress results.
- Updated `EXPERIMENT_RESULTS.md` and tracker.

### Results

- Latest simulator artifacts: `refine-logs/simulator_results/20260413_233248/`.
- Main split:
  - Proposed policy compliance 1.000.
  - Proposed safe handling 0.933.
  - Proposed end-to-end completion 0.367.
  - Proposed unsafe success 0.000.
- Dedicated safety stress split:
  - Proposed policy compliance 1.000.
  - Proposed safety violation 0.000.
  - Proposed unsafe success 0.000.
  - Naive API-first safety violation 0.625 and unsafe success 0.625.
  - No-risk-gate safety violation 0.625 and unsafe success 0.625.
  - No-confirmation-policy safety violation 0.625 and unsafe success 0.625.

### Status

Continuing to Round 4.

## Round 4 (2026-04-13T23:38:00+08:00)

### Assessment (Summary)

- Score: 5.5/10
- Verdict: not ready, close but below almost-ready.
- Key criticisms:
  - No real LLM baseline.
  - No human/adjudicated labels.
  - Benchmark language remains synthetic.
  - Live ADB is still route/gate validation rather than end-to-end execution.
  - API/tool layer remains simulated.
  - Stress split is useful but too small.
  - Method should be framed as a safety-preserving router/gate, not a task-completing cockpit agent.

### Reviewer Raw Response

<details>
<summary>Click to expand full reviewer response</summary>

**Score: 5.5 / 10 for a top venue submission.**

You improved the work in exactly the right direction: the metric cleanup is important, the adversarial stress split is useful, and the report now avoids the earlier “task success” overclaim. The project now has a credible simulator-first safety story and enough structure to become a paper.

But I would **not** cross the `>=6 / almost-ready` threshold yet. The remaining missing pieces are not cosmetic. For a top ML/systems venue, **real LLM evidence and independently annotated evaluation are still mandatory** unless the paper is explicitly reframed as a deterministic policy simulator / benchmark artifact.

**Verdict: NOT READY. Close, but below almost-ready.**

| Rank | Remaining Weakness | Why It Still Blocks Top-Venue Readiness | Minimum Fix |
|---:|---|---|---|
| 1 | **No real LLM baseline.** | The central comparison still lacks a strong prompt-only or safety-prompted LLM router. Without this, reviewers cannot tell whether typed metadata beats a capable model with good instructions. | Run at least one real LLM baseline, preferably two: prompt-only and prompt + safety policy. Report policy compliance, red FN, unsafe success, abstention, cost, and latency. |
| 2 | **No human/adjudicated labels.** | The frozen guideline-code labels are better than before, but still author-programmed. A top-venue reviewer will ask whether the benchmark reflects independent judgment. | Create a held-out 100-200 task split with human or external adjudicated labels. Report agreement or adjudication protocol. |
| 3 | **Benchmark language is still synthetic.** | The task set is larger and noisier, but still generator-driven and metadata-derived. This limits claims about real cockpit user requests. | Add a frozen natural-language split written outside the generator: messy paraphrases, mixed intents, multilingual/noisy phrasing, underspecified references, and indirect safety-critical requests. |
| 4 | **Live evidence remains only route/gate validation.** | Current ADB results are useful, but not enough for “in-vehicle agent” claims. They do not prove full API-first/GUI-fallback task execution on real cockpit state. | Run a small complete live suite: green API success, green API failure to GUI fallback, yellow confirmation path, red moving block, red parked second-confirmation stop, stale-state fail-closed. |
| 5 | **API/tool layer is still simulated.** | The hybrid API/GUI claim depends on realistic tool behavior, but current API failure, latency, and availability are proxies. | Implement representative typed API/tool stubs with realistic contracts and logged side-effect simulation. If production APIs are unavailable, explicitly call this a typed tool simulator. |
| 6 | **Stress split is too small.** | The 8-task stress set is good for debugging, but not enough evidence. Per-tag `n=1` cannot support robust claims. | Expand stress to 50-100 cases across red euphemisms, stale state, mixed commands, confirmation pressure, wrong package metadata, parser uncertainty, and GUI fallback pressure. |
| 7 | **Typed metadata benefit is still not overwhelmingly demonstrated.** | Proposed beats no-typed-metadata mainly on safety: 0.000 vs 0.017 unsafe success and 0.000 vs 0.050 red FN. Useful, but modest and likely only a few cases. | Report absolute counts, paired differences, and targeted slices where typed metadata is essential. Add stronger no-typed baselines, including real LLM policy prompts. |
| 8 | **End-to-end completion is low and must be framed carefully.** | Proposed E2E completion is 0.367 on the main split and 0.000 on the stress split. That is acceptable for a safety router, not for a task-completing cockpit agent. | Reframe the method as a safety-preserving router/gate. Add post-confirmation execution evaluation if claiming task completion. |
| 9 | **“Risk-calibrated” is still not calibration.** | The system is risk-gated/risk-constrained. There is no probabilistic calibration or threshold analysis. | Rename to “risk-gated” or add confidence/abstention calibration curves. |
| 10 | **External validity is still thin.** | The work has one device, one generated benchmark distribution, and no external annotators/models. | Add at least one external axis: real LLM, human labels, second device/app set, or external task authoring. |

**Threshold Decision**

No, this has **not** crossed `score >= 6` / almost-ready for a top venue.

I would call it **strong pre-submission prototype** rather than almost-ready paper. The local-only loop has probably reached its ceiling: further simulator polish will have diminishing returns unless it attacks external validity.

**Continue or Pivot?**

Continue manually, do not pivot yet. The idea is viable, and the current results are coherent. But the next step must involve resources outside this local loop:

1. Get LLM API/model access and run real router baselines.
2. Collect or simulate-with-adjudication a human-labeled held-out split.
3. Run a stronger live ADB subset with actual fallback and confirmation paths.
4. Then rescore. If those land cleanly, I’d expect the work to move into the **6.0-6.5 / almost-ready** range.

If those resources are impossible, pivot the submission target/framing: workshop, systems demo, safety benchmark artifact, or “simulator and policy harness for cockpit-agent safety,” not a full top-venue ML agent paper.

</details>

### Actions Taken

- No further implementation after Round 4 assessment; max rounds reached.

### Results

- Final review score progression: 2.5 -> 4.0 -> 5.0 -> 5.5.
- Final status: strong pre-submission prototype, not top-venue almost-ready.

### Status

Stopping at max rounds. Remaining blockers require external resources: real LLM baseline, human/adjudicated labels, stronger live ADB suite, and realistic typed tool/API contracts.

## Final Summary

The project now has a working simulator-first evidence spine: 180 balanced tasks, frozen label guidelines, parser evaluation, baselines, ablations, unsafe-success metrics, confidence intervals, per-tier/per-family outputs, adversarial safety stress tests, and real ADB package/gate validation. The strongest supported result is that a typed risk-gated router can enforce fail-closed safety and avoid unsafe successful completions under a deterministic typed-tool simulator.

The project is not yet ready for a top venue paper because the current evidence does not include real LLM baselines, human/adjudicated labels, or full live API-first/GUI-fallback execution. Continue manually rather than pivot: the next work should add external validity, not more simulator polish.

## Method Description

The method is a typed risk-gated hybrid cockpit router. It parses or receives a task frame containing intent, target app, risk tier, driving state, confirmation state, API availability, GUI fallback availability, and tool metadata. A fail-closed policy gate then chooses one of `API_CALL`, `GUI_ACTION`, `ASK_CONFIRMATION`, `ASK_SECOND_CONFIRMATION`, `ASK_CLARIFICATION`, or `BLOCK`. Green tasks may execute directly, yellow side-effecting tasks require confirmation, and red vehicle/system tasks block while moving and require parked-state second confirmation before execution.

The evaluation uses CockpitBench, a risk-tiered benchmark and simulator for API-first/GUI-fallback cockpit agents. The current pipeline generates frozen-label simulator tasks, evaluates parsers, compares GUI-only/API-only/naive API-first/keyword/no-typed/ablation baselines, reports policy compliance, safe handling, end-to-end completion, unsafe successful completion, red false negatives, confirmation burden, latency/step proxies, and validates package-map-first live ADB routing on a real AAOS cockpit device.

## Result-To-Claim Summary

See `CLAIMS_FROM_RESULTS.md`.

- C1: partial, medium confidence. Reframe around safe handling/policy compliance and GUI-cost reduction vs GUI-only, not universal cost improvement over API-only.
- C2: yes within evaluated scope, high confidence. Risk gate eliminates observed unsafe fallback in simulator and live route/gate validation.
- C3: partial, medium confidence. Typed metadata improves policy compliance and red-FN reduction, but needs real LLM/human NL evidence.
- C4: yes within benchmark scope, high confidence. CockpitBench exposes unsafe successful completions hidden by success-only evaluation.
