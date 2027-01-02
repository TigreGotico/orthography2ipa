#!/usr/bin/env python3
"""Draw docs/img/coverage.png, the board rows per gold dataset, from benchmarks/results.json.

    python3 docs/img/plot_coverage.py
    DOCS_FIGURES_DATA_ONLY=1 python3 docs/img/plot_coverage.py
"""
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from chart_data import board, draw_ranked_bars, ranked  # noqa: E402
from plot_style import save  # noqa: E402


def data() -> dict:
    return {"bars": ranked([list(kv) for kv in Counter(r["dataset"] for r in board("results.json")).items()])}


def draw(fig, theme, data):
    rows = sum(n for _, n in data["bars"])
    ax = draw_ranked_bars(fig, theme, data["bars"],
                          f"Board rows per gold dataset ({rows} rows, {len(data['bars'])} datasets)",
                          "Board rows (one row is one language scored on one dataset)")
    ax.tick_params(axis="y", labelsize=8)


if __name__ == "__main__":
    save(str(HERE / "coverage"), draw, data(), height=1.2 + 0.17 * len(data()["bars"]))
