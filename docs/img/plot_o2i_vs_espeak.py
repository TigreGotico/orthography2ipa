#!/usr/bin/env python3
"""Draw docs/img/o2i_vs_espeak.png from benchmarks/comparison.json.

Only rows with gold-tier references that neither engine wrote, and only the
lexicon-free o2i and the rules-only espeak-ng columns (compare_systems.fair_pairs).

    python3 docs/img/plot_o2i_vs_espeak.py
    DOCS_FIGURES_DATA_ONLY=1 python3 docs/img/plot_o2i_vs_espeak.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from chart_data import board  # noqa: E402
from compare_systems import fair_pairs  # noqa: E402
from plot_style import save  # noqa: E402


def data() -> dict:
    pairs = sorted([o, e] for o, e in fair_pairs(board("comparison.json")))
    return {"o2i_lower": sum(1 for o, e in pairs if o < e), "pairs": pairs}


def draw(fig, theme, data):
    ax = fig.subplots()
    o2i = [o for o, _ in data["pairs"]]
    espeak = [e for _, e in data["pairs"]]
    top = 0.1 * (int(max(o2i + espeak) / 0.1) + 1)
    ax.plot([0, top], [0, top], linestyle="--", linewidth=1, color=theme["muted"])
    ax.scatter(o2i, espeak, s=28, color=theme["series"][0], alpha=0.8, zorder=3)
    ax.set_xlim(0, top)
    ax.set_ylim(0, top)
    ax.set_aspect("equal")
    ax.text(top * 0.97, top * 0.03, "dots above the dashed line: o2i lower", ha="right",
            va="bottom", color=theme["text"], fontsize=9)
    ax.set_title(f"o2i lower on {data['o2i_lower']} of {len(data['pairs'])} gold-tier rows")
    ax.set_xlabel("o2i PER, lexicon-free (0 = perfect)")
    ax.set_ylabel("espeak-ng PER, rules only (0 = perfect)")


if __name__ == "__main__":
    save(str(HERE / "o2i_vs_espeak"), draw, data(), width=5.2, height=5.2)
