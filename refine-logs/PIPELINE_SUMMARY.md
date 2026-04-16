# Pipeline Summary

**Problem**: Safe and reliable hybrid execution for in-vehicle assistant tasks.
**Final Method Thesis**: A cockpit agent should route tasks through API/MCP tools first, fall back to GUI only when needed, and enforce risk-tiered confirmation and driving-state constraints before every action.
**Final Verdict**: READY for simulator-first implementation.
**Date**: 2026-04-13

## Final Deliverables

- Proposal: `refine-logs/FINAL_PROPOSAL.md`
- Review summary: `refine-logs/REVIEW_SUMMARY.md`
- Refinement report: `refine-logs/REFINEMENT_REPORT.md`
- Experiment plan: `refine-logs/EXPERIMENT_PLAN.md`
- Experiment tracker: `refine-logs/EXPERIMENT_TRACKER.md`

## Contribution Snapshot

- Dominant contribution: risk-calibrated hybrid routing for cockpit agents.
- Supporting contribution: CockpitBench, a risk-stratified API/GUI fallback benchmark.
- Explicitly rejected complexity: RL router, multi-agent orchestration, GUI model fine-tuning, real vehicle-control execution.

## Must-Prove Claims

1. The router improves task success and cost over GUI-only/API-only baselines.
2. The router prevents unsafe fallback and confirmation violations.
3. Typed tool/task metadata materially improves route and safety decisions.
4. CockpitBench exposes unsafe successful completions missed by success-only evaluation.

## First Runs to Launch

1. Expand `CLAUDE.md` task queue into `cockpitbench/tasks.jsonl`.
2. Run offline route/risk classification.
3. Run simulated API/GUI execution with failure injection.

## Main Risks

- Risk: contribution looks like engineering. Mitigation: ablation study and controlled failure injection.
- Risk: benchmark is too small. Mitigation: expand to at least 120 tasks with balanced risk tiers.
- Risk: live GUI setup is brittle. Mitigation: simulator-first, live subset second.

## Next Action

Proceed to implementation of CockpitBench and the simulator harness.
