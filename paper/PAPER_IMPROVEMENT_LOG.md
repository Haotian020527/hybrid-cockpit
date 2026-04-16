# Paper Improvement Log

**Date**: 2026-04-14
**Mode**: GPT-5.4 xhigh reviewer loop via secondary Codex agent
**Reviewer agent**: `019d87e1-b7ca-7360-ae45-efd38ab6ffb7`
**Venue target**: ICLR-style anonymous submission draft

## Score Progression

| Round | Score | Verdict | Key Changes |
|---|---:|---|---|
| Round 0 | 6.0 | Baseline compiled draft | Existing paper-writing draft with simulator-first framing and local format checks. |
| Round 1 | 6.0 | Almost, with text-level fixes required | Reviewer identified two critical scope/label-explanation issues and five major presentation issues. |
| Round 2 | 6.6 | Almost; no critical issues | Applied all critical/major text-level fixes, then cleaned remaining wording inconsistencies. |

The score is for writing and presentation quality under the current evidence boundary. It does not remove the research-readiness blockers already documented in `AUTO_REVIEW.md`: no real LLM router baseline, no human/adjudicated labels, synthetic benchmark language, simulated API/tool layer, small stress split, and limited live side-effect execution.

## Round 1 Review and Fixes

<details>
<summary>GPT-5.4 xhigh Review (Round 1)</summary>

**Overall score:** 6.0 / 10.

**Summary:** The draft is weak-accept quality as a simulator-first safety/benchmark paper, not as a full autonomous cockpit-agent paper. The story is coherent, but the title, contribution framing, label explanation, metrics, tables, and figure captions still allowed readers to overread the evidence.

**Strengths:** claim-evidence alignment is improved; unsafe successful completion is a clear contribution; limitations are explicit; metrics separate policy compliance, safe handling, end-to-end completion, unsafe success, and red false negatives; live ADB evidence is mostly scoped as route/gate validation.

**Critical weaknesses:** the title and contribution framing still overstated "agents" relative to routing/gating evidence; label independence was underexplained in the main text.

**Major weaknesses:** central metrics needed compact formal definitions; bootstrap CIs needed task-sample scope; parser/live tables needed percentage units and route/gate terminology; typed metadata claim needed softer wording and counts; figure captions needed simulator scope.

**Missing references:** add an authoritative driver-distraction/HMI reference, preferably NHTSA visual-manual driver-distraction guidance.

**Verdict:** Almost, after text-level fixes.

</details>

### Fixes Implemented

1. Changed the title to `CockpitBench: Exposing Unsafe Successful Completion in Risk-Gated Hybrid Cockpit Routing`.
2. Reframed abstract and introduction around in-vehicle routing / pre-execution API-GUI decisions rather than full cockpit-agent execution.
3. Rewrote the contribution paragraph to say the method is a typed risk-gated routing layer for pre-execution API/GUI decisions.
4. Added a frozen annotation contract paragraph explaining that labels are generated once from written guidelines and are not read by the router at evaluation time.
5. Added formal metric definitions for policy compliance, unsafe success, safe handling, end-to-end completion, and red false negatives.
6. Added executor-boundary wording to the router section: route selection is logged and gated before API/GUI side effects.
7. Scoped bootstrap confidence intervals to variation over the current CockpitBench task sample only.
8. Added percentage units to parser/live tables and changed live `Route accuracy` to `Route/gate decision match`.
9. Softened the typed metadata claim and added absolute counts for no-typed unsafe success and red false negatives.
10. Updated main, stress, and ablation figure captions to say simulator comparison/stress/ablation.
11. Added an NHTSA driver-distraction guideline citation while explicitly stating that the paper does not claim compliance.
12. Recompiled successfully and saved `main_round1.pdf`.

## Round 2 Review and Fixes

<details>
<summary>GPT-5.4 xhigh Review (Round 2)</summary>

**Overall score:** 6.6 / 10.

**Summary:** The draft is now above weak-accept draft quality for a simulator-first benchmark and safety-routing paper. The Round 1 fixes materially improved claim-evidence alignment. There are no remaining critical writing issues, but some wording still over-associated live validation with unsafe-success elimination or sounded like an internal project report.

**Strengths:** claim scope is clear; frozen annotation limitation is handled; metrics are self-contained; live ADB evidence is responsibly framed; table units, captions, and typed-metadata caveats are cleaner.

**Critical weaknesses:** none.

**Major weaknesses:** one discussion sentence blended simulator unsafe-success evidence with live route/gate validation; several remaining "agent" phrases weakened the routing scope; live text still said "route accuracy" while the table used "route/gate decision match"; "top-venue-ready" and "next version" sounded like internal review notes; the experiment section used date-stamped run language instead of fixed-split language.

**Minor weaknesses:** "confirmed green media task" was odd; safe stop could be defined more explicitly; artifact paths are local but acceptable in appendix; NHTSA URL would aid verification, but including the long URL in BibTeX caused overfull hboxes, so the docket is cited in the PDF and the official URL is reported separately.

**Verdict:** Almost. After wording fixes, the writing/presentation is ready for a submission draft, with remaining limitations framed as evidence limitations rather than text defects.

</details>

### Fixes Implemented

1. Split simulator and live evidence in the conclusion: zero unsafe success is claimed for the simulator, while live evidence is no observed route/gate safety violation.
2. Replaced remaining technical uses of "hybrid cockpit agents" with "hybrid cockpit routing systems" or "cockpit routing."
3. Changed live text from `route accuracy` to `route/gate decision match`.
4. Removed internal review phrasing such as `top-venue-ready` and `next version`.
5. Replaced date-stamped run wording with `fixed 180-task CockpitBench main split`.
6. Changed `confirmed green media task` to `green media task`.
7. Added a sentence defining safe stop as confirmation, clarification, or blocking before an unsafe side effect.
8. Recompiled successfully and saved `main_round2.pdf`.

## Final Checks

| Check | Result |
|---|---|
| `latexmk -pdf` | PASS |
| PDF exists | PASS: `paper/main.pdf` |
| Total pages | 9 |
| Undefined citations | 0 |
| Undefined references | 0 |
| Overfull hboxes | 0 |
| Type 3 fonts | 0 |
| `[VERIFY]`, `TODO`, `FIXME` markers | 0 |

## PDFs

- `main_round0_original.pdf`: baseline compiled draft before formal reviewer loop.
- `main_round1.pdf`: after Round 1 fixes.
- `main_round2.pdf`: final version after Round 2 fixes.
- `main.pdf`: current final PDF, same content as `main_round2.pdf`.

