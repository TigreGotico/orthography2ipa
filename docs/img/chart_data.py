"""Readers for the evaluation figures: the committed board files and the atlas index tables."""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "scripts"))


def board(name: str):
    """A committed file of benchmarks/, parsed."""
    return json.loads((REPO / "benchmarks" / name).read_text(encoding="utf-8"))


def summary_table(page: str) -> list:
    """The ``| [name](#anchor) | count |`` rows of an atlas index in docs/languages/."""
    text = (REPO / "docs" / "languages" / page).read_text(encoding="utf-8")
    rows = [ln for ln in text.split("\n\n## ")[0].splitlines() if ln.startswith("| [")]
    return [[r.split("](")[0][3:], int(r.rstrip(" |").rsplit("| ", 1)[1])] for r in rows]


def ranked(items: list) -> list:
    return sorted(items, key=lambda kv: (-kv[1], kv[0]))


def top_with_other(items: list, keep: int) -> list:
    """The *keep* largest items, then one "Other (n)" item with the sum of the rest."""
    items = ranked(items)
    rest = sum(n for _, n in items[keep:])
    return items[:keep] + ([[f"Other ({len(items) - keep})", rest]] if rest else [])


def draw_ranked_bars(fig, theme, bars, title, xlabel, fmt="{:,}"):
    """Horizontal bars, largest on top, each with its value at the end."""
    ax = fig.subplots()
    names = [name for name, _ in bars][::-1]
    values = [value for _, value in bars][::-1]
    ax.barh(names, values, color=theme["series"][0], height=0.7)
    peak = max(values)
    for y, value in enumerate(values):
        ax.text(value + peak * 0.01, y, fmt.format(value), va="center", color=theme["text"], fontsize=9)
    ax.set_xlim(0, peak * 1.12)
    ax.set_ylim(-0.6, len(values) - 0.4)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.grid(axis="y", visible=False)
    return ax
