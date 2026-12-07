#!/usr/bin/env python3
"""Draw docs/img/per_distribution.png, the share of rows per PER bin in each quality tier, from benchmarks/results.json.

    python3 docs/img/plot_per_distribution.py
    DOCS_FIGURES_DATA_ONLY=1 python3 docs/img/plot_per_distribution.py
"""
import statistics
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from chart_data import board  # noqa: E402
from plot_style import save  # noqa: E402

TIERS = ("production", "research", "stub", "skeleton")
BINS, STEP = 16, 0.05


def data() -> dict:
    """Per tier: the row count, the median PER and the percent of rows in each bin; the last bin holds every PER above it."""
    rows = board("results.json")
    tiers = {}
    for tier in TIERS:
        pers = [r["per"] for r in rows if r["quality_tier"] == tier]
        counts = Counter(min(int(round(p / STEP, 9)), BINS - 1) for p in pers)
        tiers[tier] = {"rows": len(pers), "median": statistics.median(pers),
                       "shares": [100 * counts[i] / len(pers) for i in range(BINS)]}
    return {"rows": len(rows), "bin_width": STEP, "tiers": tiers}


def draw(fig, theme, data):
    axes = fig.subplots(2, 2, sharex=True, sharey=True).flatten()
    step = data["bin_width"]
    for ax, (tier, panel) in zip(axes, data["tiers"].items()):
        lefts = [i * step for i in range(len(panel["shares"]))]
        ax.bar(lefts, panel["shares"], width=step * 0.9, align="edge", color=theme["series"][0])
        ax.axvline(panel["median"], color=theme["text"], linestyle="--", linewidth=1)
        ax.text(0.97, 0.92, f"median {panel['median']:.3f}", transform=ax.transAxes, ha="right",
                va="top", fontsize=9, color=theme["text"])
        ax.set_title(f"{tier} ({panel['rows']} rows)")
        ax.grid(axis="x", visible=False)
    for ax in axes[::2]:
        ax.set_ylabel("Share of rows (%)")
    for ax in axes[2:]:
        ax.set_xlabel("PER (0 = perfect)")
    fig.suptitle(f"Rows by PER in each quality tier ({data['rows']} board rows, {step}-wide bins)",
                 x=0.02, ha="left", fontsize=11, fontweight="bold")


if __name__ == "__main__":
    save(str(HERE / "per_distribution"), draw, data(), height=4.6)
