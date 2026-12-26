#!/usr/bin/env python3
"""Draw docs/img/atlas_script.png from the summary table of docs/languages/by-script.md.

    python3 docs/img/plot_atlas_script.py
    DOCS_FIGURES_DATA_ONLY=1 python3 docs/img/plot_atlas_script.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from chart_data import draw_ranked_bars, summary_table, top_with_other  # noqa: E402
from plot_style import save  # noqa: E402


def data() -> dict:
    return {"bars": top_with_other(summary_table("by-script.md"), 14)}


def draw(fig, theme, data):
    total = sum(n for _, n in data["bars"])
    draw_ranked_bars(fig, theme, data["bars"], f"Specs per script ({total:,} specs)", "Specs")


if __name__ == "__main__":
    save(str(HERE / "atlas_script"), draw, data(), height=4.4)
