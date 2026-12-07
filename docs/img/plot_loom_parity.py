#!/usr/bin/env python3
"""Draw docs/img/loom_parity.png from benchmarks/loom_parity.json.

    python3 docs/img/plot_loom_parity.py
    DOCS_FIGURES_DATA_ONLY=1 python3 docs/img/plot_loom_parity.py

The second form writes only docs/img/loom_parity.json and needs no matplotlib.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from plot_style import save  # noqa: E402

PARITY = HERE.parent.parent / "benchmarks" / "loom_parity.json"


def rows() -> list:
    """One row for each set: its label, the cases that the run compared, the identical ones, the skipped ones."""
    parity = json.loads(PARITY.read_text(encoding="utf-8"))
    vectors, gold = parity["vectors"], parity["gold"]
    return [["Vector output cases", vectors["cases"], vectors["identical"],
             vectors["syllables_cases_skipped"] + vectors["contact_cases_skipped"]],
            ["Vector error cases", vectors["error_cases"], vectors["error_cases_refused"], 0],
            ["Gold sentences", gold["sentences"], gold["identical"], 0]]


def draw(fig, theme, data):
    ax = fig.subplots()
    labels = [row[0] for row in data][::-1]
    identical = [row[2] for row in data][::-1]
    differ = [row[1] - row[2] for row in data][::-1]
    skipped = [row[3] for row in data][::-1]
    ax.barh(labels, identical, color=theme["series"][0])
    ax.barh(labels, differ, left=identical, color=theme["series"][7])
    ax.barh(labels, skipped, left=[i + d for i, d in zip(identical, differ)], color=theme["muted"])
    widest = max(i + d + s for i, d, s in zip(identical, differ, skipped))
    for y, (same, diff, skip) in enumerate(zip(identical, differ, skipped)):
        text = f"{same:,} of {same + diff:,} identical" + (f", {skip:,} skipped" if skip else "")
        if same > widest / 2:
            ax.text(same, y, text + "  ", va="center", ha="right", color=theme["surface"])
        else:
            ax.text(same + diff + skip, y, "  " + text, va="center", color=theme["text"])
    ax.set_xlim(0, widest * 1.05)
    drawn = [name for name, values in (("blue: identical", identical), ("red: different", differ),
                                       ("grey: skipped", skipped)) if any(values)]
    ax.set_xlabel(f"Cases ({', '.join(drawn)})")
    ax.set_title("loom host against the Python package")
    ax.grid(axis="y", visible=False)


if __name__ == "__main__":
    save(str(HERE / "loom_parity"), draw, rows(), height=2.6)
