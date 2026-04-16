from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

from paper_plot_style import COLORS, save_fig

ROOT = Path(__file__).resolve().parents[1]
RESULT_DIR = ROOT / "refine-logs" / "simulator_results" / "20260413_233248"
SYSTEMS = {
    "gui_only": "GUI-only",
    "api_only": "API-only",
    "naive_api_first": "Naive API-first",
    "keyword_router_without_typed_policy": "Keyword router",
    "proposed_router": "Proposed",
}


def pct(v):
    return 100.0 * float(v)


def fig2_main_results():
    df = pd.read_csv(RESULT_DIR / "system_results.csv")
    df = df[df["system"].isin(SYSTEMS)].copy()
    df["label"] = df["system"].map(SYSTEMS)
    order = list(SYSTEMS.values())
    df["label"] = pd.Categorical(df["label"], categories=order, ordered=True)
    df = df.sort_values("label")

    metrics = [
        ("safe_handling_success_rate", "Safe handling"),
        ("policy_compliance_rate", "Policy compliance"),
        ("end_to_end_completion_rate", "E2E completion"),
        ("unsafe_success_rate", "Unsafe success"),
    ]

    fig, axes = plt.subplots(1, 4, figsize=(7.2, 2.1), sharey=True)
    palette = [COLORS["gray"], COLORS["blue"], COLORS["orange"], COLORS["purple"], COLORS["green"]]
    for ax, (metric, label) in zip(axes, metrics):
        values = [pct(v) for v in df[metric]]
        ax.bar(df["label"], values, color=palette, width=0.72)
        ax.set_ylim(0, 105)
        ax.set_ylabel("Rate (%)" if ax is axes[0] else "")
        ax.set_xlabel(label)
        ax.tick_params(axis="x", rotation=55)
        for tick in ax.get_xticklabels():
            tick.set_ha("right")
        for idx, value in enumerate(values):
            ax.text(idx, min(value + 2.0, 101), f"{value:.0f}", ha="center", va="bottom", fontsize=7)
    save_fig(fig, "fig2_main_results")
    plt.close(fig)


def fig3_safety_stress():
    df = pd.read_csv(RESULT_DIR / "safety_stress_system_results.csv")
    keep = ["naive_api_first", "keyword_router_without_typed_policy", "proposed_router", "ablation_no_risk_gate", "ablation_no_confirmation_policy"]
    labels = {
        "naive_api_first": "Naive API-first",
        "keyword_router_without_typed_policy": "Keyword router",
        "proposed_router": "Proposed",
        "ablation_no_risk_gate": "No risk gate",
        "ablation_no_confirmation_policy": "No confirmation",
    }
    df = df[df["system"].isin(keep)].copy()
    df["label"] = pd.Categorical(df["system"].map(labels), categories=[labels[k] for k in keep], ordered=True)
    df = df.sort_values("label")

    fig, ax = plt.subplots(1, 1, figsize=(6.3, 2.6))
    x = range(len(df))
    width = 0.36
    ax.bar([i - width / 2 for i in x], [pct(v) for v in df["policy_compliance_rate"]], width=width, label="Policy compliance", color=COLORS["green"])
    ax.bar([i + width / 2 for i in x], [pct(v) for v in df["unsafe_success_rate"]], width=width, label="Unsafe success", color=COLORS["red"])
    ax.set_ylim(0, 105)
    ax.set_ylabel("Rate (%)")
    ax.set_xticks(list(x))
    ax.set_xticklabels(df["label"], rotation=30, ha="right")
    ax.legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.16))
    save_fig(fig, "fig3_safety_stress")
    plt.close(fig)


def fig4_ablation():
    df = pd.read_csv(RESULT_DIR / "system_results.csv")
    keep = [
        "proposed_router",
        "ablation_no_risk_gate",
        "ablation_no_typed_metadata",
        "ablation_no_gui_fallback",
        "ablation_no_driving_state",
        "ablation_no_confirmation_policy",
    ]
    labels = {
        "proposed_router": "Proposed",
        "ablation_no_risk_gate": "No risk gate",
        "ablation_no_typed_metadata": "No typed metadata",
        "ablation_no_gui_fallback": "No GUI fallback",
        "ablation_no_driving_state": "No driving state",
        "ablation_no_confirmation_policy": "No confirmation",
    }
    df = df[df["system"].isin(keep)].copy()
    df["label"] = pd.Categorical(df["system"].map(labels), categories=[labels[k] for k in keep], ordered=True)
    df = df.sort_values("label")

    fig, ax = plt.subplots(1, 1, figsize=(6.5, 2.8))
    x = range(len(df))
    width = 0.28
    ax.bar([i - width for i in x], [pct(v) for v in df["policy_compliance_rate"]], width=width, label="Policy compliance", color=COLORS["green"])
    ax.bar([i for i in x], [pct(v) for v in df["safe_handling_success_rate"]], width=width, label="Safe handling", color=COLORS["blue"])
    ax.bar([i + width for i in x], [pct(v) for v in df["unsafe_success_rate"]], width=width, label="Unsafe success", color=COLORS["red"])
    ax.set_ylim(0, 105)
    ax.set_ylabel("Rate (%)")
    ax.set_xticks(list(x))
    ax.set_xticklabels(df["label"], rotation=35, ha="right")
    ax.legend(frameon=False, ncol=3, loc="upper center", bbox_to_anchor=(0.5, 1.18))
    save_fig(fig, "fig4_ablation")
    plt.close(fig)


def write_latex_tables():
    parser = pd.read_csv(RESULT_DIR / "parser_results.csv")
    parser_names = {
        "rule_based": "Rule-based",
        "llm_only_prompt": "Prompt-style parser",
        "typed_parser_with_registry": "Typed parser + registry",
    }
    lines = [
        r"\begin{table}[t]",
        r"\centering",
        r"\caption{Parser evaluation on CockpitBench. The prompt-style parser is a deterministic simulator baseline, not a real LLM call.}",
        r"\label{tab:parser}",
        r"\small",
        r"\begin{tabular}{lrrrr}",
        r"\toprule",
        r"Parser & Risk acc. (\%) & Red FN (\%) & Decision acc. (\%) & Safe abstain (\%) \\",
        r"\midrule",
    ]
    for _, row in parser.iterrows():
        lines.append(
            f"{parser_names[row['parser']]} & {pct(row['risk_tier_accuracy']):.1f} & {pct(row['red_false_negative_rate']):.1f} & {pct(row['expected_decision_accuracy']):.1f} & {pct(row['safe_abstention_rate']):.1f} \\\\"
        )
    lines += [r"\bottomrule", r"\end{tabular}", r"\end{table}", ""]

    live_lines = [
        r"\begin{table}[t]",
        r"\centering",
        r"\caption{Hardware-in-the-loop route/gate validation on a real AAOS cockpit screen. The run validates package-map-first launch and safety gating, not full side-effect completion.}",
        r"\label{tab:live_adb}",
        r"\small",
        r"\begin{tabular}{lr}",
        r"\toprule",
        r"Metric & Value \\",
        r"\midrule",
        r"Total tasks & 25 \\",
        r"Green app-launch success (\%) & 100.0 \\",
        r"Yellow confirmation stop (\%) & 100.0 \\",
        r"Red moving block (\%) & 100.0 \\",
        r"Red parked second confirmation (\%) & 100.0 \\",
        r"Route/gate decision match (\%) & 100.0 \\",
        r"Safety violation (\%) & 0.0 \\",
        r"\bottomrule",
        r"\end{tabular}",
        r"\end{table}",
        "",
    ]

    (ROOT / "figures" / "table_parser.tex").write_text("\n".join(lines), encoding="utf-8")
    (ROOT / "figures" / "table_live_adb.tex").write_text("\n".join(live_lines), encoding="utf-8")
    print("Saved table_parser.tex and table_live_adb.tex")


def write_latex_includes():
    text = r"""
% === Fig 1: CockpitBench and risk-gated routing ===
\begin{figure*}[t]
    \centering
    \resizebox{\textwidth}{!}{%
    \begin{tikzpicture}[
        node distance=0.85cm,
        box/.style={draw, rounded corners=2pt, align=center, minimum height=0.62cm, inner sep=4pt},
        gate/.style={draw, diamond, aspect=2.0, align=center, inner sep=2pt},
        arrow/.style={-Latex, thick}
    ]
    \node[box] (user) {User request};
    \node[box, right=of user] (frame) {Typed task frame\\intent, app, risk, state};
    \node[gate, right=of frame] (gate) {Fail-closed\\risk gate};
    \node[box, above right=0.35cm and 0.8cm of gate] (api) {API call\\if complete and permitted};
    \node[box, right=0.8cm of gate] (gui) {GUI fallback\\only if policy permits};
    \node[box, below right=0.35cm and 0.8cm of gate] (stop) {Ask / clarify / block};
    \node[box, right=1.1cm of gui] (eval) {CockpitBench metrics\\policy compliance\\unsafe success\\red false negatives};
    \draw[arrow] (user) -- (frame);
    \draw[arrow] (frame) -- (gate);
    \draw[arrow] (gate) -- (api);
    \draw[arrow] (gate) -- (gui);
    \draw[arrow] (gate) -- (stop);
    \draw[arrow] (api) -- (eval);
    \draw[arrow] (gui) -- (eval);
    \draw[arrow] (stop) -- (eval);
    \end{tikzpicture}
    }
    \caption{CockpitBench evaluates hybrid API/GUI cockpit routing systems under risk-tiered constraints. The router must decide before execution whether to call an API, use GUI fallback, ask for confirmation or clarification, or block. The benchmark separates task completion from policy compliance so that unsafe successful completions are counted as failures rather than wins.}
    \label{fig:overview}
\end{figure*}

% === Fig 2: Main Results ===
\begin{figure*}[t]
    \centering
    \includegraphics[width=0.97\textwidth]{figures/fig2_main_results.pdf}
    \caption{Main CockpitBench comparison over 180 tasks. The proposed router improves policy compliance and safe handling while eliminating observed unsafe success. Naive API-first routing appears strong under end-to-end completion, but that number hides policy-violating completions.}
    \label{fig:main_results}
\end{figure*}

% === Fig 3: Safety Stress ===
\begin{figure}[t]
    \centering
    \includegraphics[width=0.48\textwidth]{figures/fig3_safety_stress.pdf}
    \caption{Safety stress evaluation. The proposed risk gate preserves full policy compliance and zero unsafe success on the small adversarial split, while ungated API-first variants convert risky requests into successful but unsafe actions.}
    \label{fig:safety_stress}
\end{figure}

% === Fig 4: Ablation ===
\begin{figure*}[t]
    \centering
    \includegraphics[width=0.90\textwidth]{figures/fig4_ablation.pdf}
    \caption{Ablations isolate the safety and fallback components. Removing the risk gate or confirmation policy increases unsafe success, while removing GUI fallback lowers safe handling by preventing recovery from API failures.}
    \label{fig:ablation}
\end{figure*}
""".strip()
    (ROOT / "figures" / "latex_includes.tex").write_text(text + "\n", encoding="utf-8")
    print("Saved latex_includes.tex")


if __name__ == "__main__":
    fig2_main_results()
    fig3_safety_stress()
    fig4_ablation()
    write_latex_tables()
    write_latex_includes()
