#!/usr/bin/env python3
"""Draw docs/img/espeak_agreement.png from benchmarks/espeak_agreement.json.

    python3 docs/img/plot_espeak_agreement.py
    DOCS_FIGURES_DATA_ONLY=1 python3 docs/img/plot_espeak_agreement.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from chart_data import board, draw_ranked_bars, ranked  # noqa: E402
from plot_style import save  # noqa: E402


def data() -> dict:
    return {"bars": ranked([[r["lang"], r["segmental"]] for r in board("espeak_agreement.json")])}


def draw(fig, theme, data):
    ax = draw_ranked_bars(fig, theme, data["bars"],
                          f"Segmental agreement with espeak-ng ({len(data['bars'])} languages)",
                          "Share of segments where o2i and espeak-ng give the same phone (1 = all)",
                          fmt="{:.2f}")
    ax.set_xlim(0, 1.1)
    ax.tick_params(axis="y", labelsize=8)


if __name__ == "__main__":
    save(str(HERE / "espeak_agreement"), draw, data(), height=1.2 + 0.17 * len(data()["bars"]))
