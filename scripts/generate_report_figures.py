from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Patch


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reports" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

mpl.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 10.5,
        "axes.titlesize": 14,
        "axes.labelsize": 10.5,
        "xtick.labelsize": 9.5,
        "ytick.labelsize": 9.5,
        "figure.dpi": 160,
        "savefig.dpi": 220,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#9aa3ad",
        "axes.linewidth": 0.8,
    }
)

COLORS = {
    "blue": "#2f6f9f",
    "teal": "#2a9d8f",
    "gold": "#e9a23b",
    "coral": "#d96c5f",
    "purple": "#7b5ea7",
    "slate": "#4b5563",
    "light": "#edf2f7",
    "mid": "#cbd5e1",
    "ink": "#1f2937",
}


def save(fig, stem):
    fig.savefig(OUT / f"{stem}.pdf", bbox_inches="tight")
    fig.savefig(OUT / f"{stem}.png", bbox_inches="tight")
    plt.close(fig)


def fmt_money(x):
    if x >= 1000:
        return f"${x/1000:.0f}k" if x % 1000 == 0 else f"${x/1000:.1f}k"
    if x >= 100:
        return f"${x:.0f}"
    if x >= 10:
        return f"${x:.0f}"
    return f"${x:.2f}".rstrip("0").rstrip(".")


def figure_search_funnel():
    fig, ax = plt.subplots(figsize=(10.8, 3.0))
    ax.set_xlim(0, 1.03)
    ax.set_ylim(0, 1)
    ax.axis("off")

    stages = [
        ("Accepted main-\nconference papers", "5,352", COLORS["blue"]),
        ("Agent/code\ncandidates", "851", COLORS["teal"]),
        ("Exact Claude Code /\nCodex hits", "62", COLORS["gold"]),
        ("Papers kept for\nreport evidence", "16", COLORS["coral"]),
        ("Strict cost\nevidence papers", "8", COLORS["purple"]),
    ]

    box_w = 0.145
    y = 0.46
    xs = [0.055, 0.255, 0.455, 0.655, 0.855]
    for i, (label, value, color) in enumerate(stages):
        box = FancyBboxPatch(
            (xs[i], y),
            box_w,
            0.34,
            boxstyle="round,pad=0.015,rounding_size=0.025",
            linewidth=0,
            facecolor=color,
            alpha=0.95,
        )
        ax.add_patch(box)
        ax.text(xs[i] + box_w / 2, y + 0.22, value, color="white", fontsize=18, fontweight="bold", ha="center")
        ax.text(xs[i] + box_w / 2, y + 0.095, label, color="white", fontsize=9.4, ha="center", va="center")
        if i < len(stages) - 1:
            start = (xs[i] + box_w + 0.01, y + 0.17)
            end = (xs[i + 1] - 0.01, y + 0.17)
            ax.add_patch(
                FancyArrowPatch(
                    start,
                    end,
                    arrowstyle="-|>",
                    mutation_scale=14,
                    linewidth=1.2,
                    color="#94a3b8",
                )
            )

    ax.text(
        0.5,
        0.22,
        "The report is based on full-text screening of the agent/code candidate set, then manual filtering for actual use.",
        ha="center",
        color=COLORS["slate"],
        fontsize=10,
    )
    ax.set_title("Evidence funnel", loc="left", color=COLORS["ink"], pad=10)
    save(fig, "fig1_evidence_funnel")


def figure_cost_scale():
    data = [
        ("Typical task-level\nstrong-model run", 2, "Task or query"),
        ("Helmsman Codex\nbaseline", 0.93, "Task or query"),
        ("Helmsman Claude Code\nbaseline", 1.70, "Task or query"),
        ("MCPMark Claude Opus\nper task", 9.18, "Task or query"),
        ("Terminal-Bench\nlow/high run", 1, "Benchmark run"),
        ("Terminal-Bench\nhigh run", 100, "Benchmark run"),
        ("QLCoder 176-CVE\nsingle pass implied", 510, "Focused campaign"),
        ("HGM Polyglot\nexperiments", 5000, "Focused campaign"),
        ("CyberGym broad\nevaluation", 40000, "Large campaign"),
        ("DeepScientist\nautonomous research", 100000, "Large campaign"),
    ]
    palette = {
        "Task or query": COLORS["teal"],
        "Benchmark run": COLORS["gold"],
        "Focused campaign": COLORS["blue"],
        "Large campaign": COLORS["coral"],
    }

    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    y = np.arange(len(data))[::-1]
    values = [d[1] for d in data]
    labels = [d[0] for d in data]
    cats = [d[2] for d in data]

    ax.hlines(y, 0.7, values, color="#d7dee8", linewidth=2.4)
    for yi, value, cat in zip(y, values, cats):
        ax.scatter(value, yi, s=115, color=palette[cat], zorder=3, edgecolor="white", linewidth=1.0)
        ax.text(value * 1.12, yi, fmt_money(value), va="center", fontsize=9.4, color=COLORS["ink"], fontweight="bold")

    ax.set_xscale("log")
    ax.set_xlim(0.7, 170000)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.grid(axis="x", which="major", color="#e6edf5", linewidth=0.9)
    ax.set_xlabel("Reported or implied dollar cost, log scale")
    ax.set_title("Observed cost scale: task dollars become campaign budgets", loc="left", color=COLORS["ink"], pad=10)

    handles = [Patch(facecolor=palette[k], label=k) for k in palette]
    ax.legend(handles=handles, ncol=4, frameon=False, loc="lower center", bbox_to_anchor=(0.5, -0.25))
    save(fig, "fig2_cost_scale")


def figure_per_task_costs():
    data = [
        ("MCPMark\nGPT-4.1-nano", 0.02, "MCPMark"),
        ("MCPMark\nGPT-5-mini", 0.20, "MCPMark"),
        ("Helmsman\nCodex", 0.93, "Helmsman"),
        ("MCPMark\nGPT-5-medium", 1.00, "MCPMark"),
        ("Helmsman\nClaude Code", 1.70, "Helmsman"),
        ("MCPMark\nClaude Sonnet 4", 1.99, "MCPMark"),
        ("CyberGym\nagent target", 2.00, "CyberGym"),
        ("QLCoder\nper CVE query", 2.90, "QLCoder"),
        ("MCPMark\nClaude Opus 4.1", 9.18, "MCPMark"),
    ]
    palette = {
        "MCPMark": COLORS["blue"],
        "Helmsman": COLORS["teal"],
        "CyberGym": COLORS["gold"],
        "QLCoder": COLORS["coral"],
    }
    data = sorted(data, key=lambda x: x[1])
    labels, values, source = zip(*data)
    y = np.arange(len(data))

    fig, ax = plt.subplots(figsize=(9.4, 5.0))
    bars = ax.barh(y, values, color=[palette[s] for s in source], height=0.58)
    ax.set_xscale("log")
    ax.set_xlim(0.01, 15)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.grid(axis="x", which="major", color="#e6edf5", linewidth=0.9)
    ax.set_xlabel("Average cost per task/query, USD, log scale")
    ax.set_title("Per-task costs cluster near \\$1-\\$3, with premium-model outliers", loc="left", color=COLORS["ink"], pad=10)

    for bar, value in zip(bars, values):
        ax.text(value * 1.12, bar.get_y() + bar.get_height() / 2, fmt_money(value), va="center", fontsize=9.3)

    handles = [Patch(facecolor=palette[k], label=k) for k in palette]
    ax.legend(handles=handles, ncol=4, frameon=False, loc="lower center", bbox_to_anchor=(0.5, -0.25))
    save(fig, "fig3_per_task_costs")


def figure_reporting_matrix():
    rows = [
        "DeepScientist",
        "CyberGym",
        "Terminal-Bench",
        "QLCoder",
        "Helmsman",
        "MCPMark",
        "FeatureBench",
        "DevOps-Gym",
        "RPG / ZeroRepo",
        "Credit-Budgeted",
        "TPT Scaling Laws",
        "HeuriGym",
    ]
    cols = [
        "Total\nUSD",
        "Task/run\nUSD",
        "Tokens",
        "GPU\ncompute",
        "Human\noversight",
        "Credit /\nprice only",
        "No cost\nsignal",
    ]
    # 0 absent, 1 present, 2 partial/contextual, 3 relevant paper but no usable cost signal.
    matrix = np.array(
        [
            [1, 1, 0, 1, 1, 0, 0],
            [1, 1, 0, 1, 0, 0, 0],
            [0, 1, 1, 0, 0, 0, 0],
            [0, 1, 1, 0, 0, 0, 0],
            [0, 1, 1, 0, 0, 0, 0],
            [0, 1, 1, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 3],
            [0, 0, 1, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 2, 0],
            [0, 0, 0, 0, 0, 0, 3],
            [0, 0, 0, 0, 0, 2, 0],
        ]
    )
    colors = ["#eef2f7", COLORS["teal"], COLORS["gold"], COLORS["slate"]]
    cmap = mpl.colors.ListedColormap(colors)
    norm = mpl.colors.BoundaryNorm([-0.5, 0.5, 1.5, 2.5, 3.5], cmap.N)

    fig, ax = plt.subplots(figsize=(10.0, 6.3))
    ax.imshow(matrix, cmap=cmap, norm=norm, aspect="auto")
    ax.set_xticks(np.arange(len(cols)))
    ax.set_xticklabels(cols)
    ax.set_yticks(np.arange(len(rows)))
    ax.set_yticklabels(rows)
    ax.tick_params(axis="both", length=0)
    ax.set_title("What each paper reports: cost accounting is uneven", loc="left", color=COLORS["ink"], pad=12)

    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            val = matrix[i, j]
            if val:
                label = "yes" if val == 1 else "partial" if val == 2 else "none"
                ax.text(j, i, label, ha="center", va="center", fontsize=8.5, color="white" if val in (1, 3) else COLORS["ink"], fontweight="bold")

    ax.set_xticks(np.arange(-0.5, len(cols), 1), minor=True)
    ax.set_yticks(np.arange(-0.5, len(rows), 1), minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="minor", length=0, labelbottom=False, labelleft=False)
    for spine in ax.spines.values():
        spine.set_visible(False)

    handles = [
        Patch(facecolor=colors[1], label="Reported directly"),
        Patch(facecolor=colors[2], label="Partial or price-only"),
        Patch(facecolor=colors[3], label="Relevant, no cost signal"),
        Patch(facecolor=colors[0], label="Not reported"),
    ]
    ax.legend(handles=handles, ncol=4, frameon=False, loc="lower center", bbox_to_anchor=(0.5, -0.17))
    save(fig, "fig4_reporting_matrix")


def main():
    figure_search_funnel()
    figure_cost_scale()
    figure_per_task_costs()
    figure_reporting_matrix()


if __name__ == "__main__":
    main()
