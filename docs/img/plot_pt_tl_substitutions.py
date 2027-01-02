#!/usr/bin/env python3
"""Draw docs/img/pt_tl_substitutions.png from benchmarks/gold_defects.json.

    python3 docs/img/plot_pt_tl_substitutions.py
    DOCS_FIGURES_DATA_ONLY=1 python3 docs/img/plot_pt_tl_substitutions.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from chart_data import board, draw_ranked_bars  # noqa: E402
from plot_style import save  # noqa: E402


def data() -> dict:
    subs = board("gold_defects.json")["pt_tl"]
    return {"equal_length_words": subs["equal_length_words"],
            "character_differences": subs["character_differences"],
            "bars": [[f"{s['lisboa']} to {s['dili']}", s["count"]] for s in subs["substitutions"]]}


def draw(fig, theme, data):
    # constrained layout under-measures the IPA glyphs of the labels and clips them at the left edge
    fig.get_layout_engine().set(w_pad=0.15)
    draw_ranked_bars(fig, theme, data["bars"], "Lisbon to Dili substitutions in the Portal gold",
                     f"Changes over {data['equal_length_words']:,} shared words of equal length "
                     f"({data['character_differences']:,} changes in all)")


if __name__ == "__main__":
    save(str(HERE / "pt_tl_substitutions"), draw, data(), height=2.8)
