#!/usr/bin/env python3
"""Draw docs/img/atlas_region.png from the summary table of docs/languages/by-region.md.

    python3 docs/img/plot_atlas_region.py
    DOCS_FIGURES_DATA_ONLY=1 python3 docs/img/plot_atlas_region.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from chart_data import draw_ranked_bars, ranked, summary_table  # noqa: E402
from plot_style import save  # noqa: E402


def data() -> dict:
    return {"bars": ranked(summary_table("by-region.md"))}


def draw(fig, theme, data):
    draw_ranked_bars(fig, theme, data["bars"], "Countries per macroarea",
                     "Countries with at least one listed spec")


if __name__ == "__main__":
    save(str(HERE / "atlas_region"), draw, data(), height=3.0)
