# Paper Writing Pipeline Report

**Input**: `CLAIMS_FROM_RESULTS.md`, `AUTO_REVIEW.md`, simulator results, live ADB results
**Venue**: ICLR-style draft
**Date**: 2026-04-14

## Pipeline Summary

| Phase | Status | Output |
|---|---|---|
| 1. Paper Plan | Done | `PAPER_PLAN.md` |
| 2. Figures | Done | `figures/fig2_main_results.pdf`, `figures/fig3_safety_stress.pdf`, `figures/fig4_ablation.pdf`, tables |
| 3. LaTeX Writing | Done | `paper/main.tex`, `paper/sections/*.tex`, `paper/references.bib` |
| 4. Compilation | Done | `paper/main.pdf` |
| 5. Improvement | Done via GPT-5.4 reviewer loop | `paper/PAPER_IMPROVEMENT_LOG.md`, `paper/PAPER_IMPROVEMENT_STATE.json`, `main_round0_original.pdf`, `main_round1.pdf`, `main_round2.pdf` |

## Deliverables

- `paper/main.pdf`: final compiled draft.
- `paper/main_round0_original.pdf`: first compiled draft.
- `paper/main_round1.pdf`: after Round 1 reviewer fixes for scope, label contract, metrics, CI wording, table units, and citation coverage.
- `paper/main_round2.pdf`: final checked version after Round 2 wording and claim-scope fixes.
- `paper/PAPER_IMPROVEMENT_LOG.md`: formal auto-improvement log with reviewer feedback, fixes, and checks.
- `paper/PAPER_IMPROVEMENT_STATE.json`: machine-readable improvement-loop state.
- `PAPER_PLAN.md`: claims-evidence plan.
- `figures/`: reproducible plotting scripts, generated figures, and LaTeX snippets.

## Final Checks

- Reviewer score progression: 6.0 -> 6.0 -> 6.6.
- PDF pages: 9 total.
- Undefined citations: 0.
- Undefined references: 0.
- Overfull hboxes: 0.
- Type 3 fonts: 0.
- Unresolved `TODO`, `FIXME`, or `[VERIFY]` markers: 0.

## Remaining Evidence Issues

- Add real LLM prompt-only and safety-prompted router baselines.
- Add human/adjudicated labels for a held-out natural-language split.
- Expand the adversarial stress split beyond 8 tasks.
- Replace simulated API/tool behavior with realistic typed contracts and logged side-effect simulation.
- Run a live suite that covers green API success, API failure to GUI fallback, yellow confirmation, red parked second-confirmation stop, and stale-state fail-closed behavior.
