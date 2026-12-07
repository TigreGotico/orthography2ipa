#!/usr/bin/env python3
"""Draw or check the figures of the evaluation and atlas docs.

Each figure has one script ``docs/img/plot_<name>.py``. The script reads its
values from the committed board files (``benchmarks/``) or from the summary
table of an atlas index (``docs/languages/``), and writes
``docs/img/<name>.json`` and ``docs/img/<name>.png`` (one PNG on a white
background).

``--write`` runs the 8 plot scripts, and needs matplotlib.
``--check`` computes the values of each figure again and exits 1 when a
committed ``docs/img/<name>.json`` differs. It reads no PNG and imports no
matplotlib, because the PNG bytes change between matplotlib versions.

Usage::

    PYTHONPATH=$PWD python scripts/gen_doc_charts.py --write
    PYTHONPATH=$PWD python scripts/gen_doc_charts.py --check
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import subprocess
import sys
from typing import Optional, Sequence

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_DIR = os.path.join(REPO_ROOT, "docs", "img")
FIGURES = ("per_distribution", "o2i_vs_espeak", "coverage", "espeak_agreement",
           "pt_tl_substitutions", "atlas_family", "atlas_region", "atlas_script")


def plot_script(name: str) -> str:
    return os.path.join(IMG_DIR, f"plot_{name}.py")


def figure_data(name: str):
    """The values that ``plot_<name>.py`` plots, as they read back from JSON."""
    spec = importlib.util.spec_from_file_location(f"plot_{name}", plot_script(name))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return json.loads(json.dumps(module.data(), ensure_ascii=False))


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="run the plot scripts")
    mode.add_argument("--check", action="store_true",
                      help="exit 1 when a committed figure JSON differs from the data")
    args = ap.parse_args(argv)

    if args.write:
        for name in FIGURES:
            subprocess.run([sys.executable, plot_script(name)], check=True)
        print(f"wrote {len(FIGURES)} figures in docs/img/")
        return 0
    stale = []
    for name in FIGURES:
        path = os.path.join(IMG_DIR, f"{name}.json")
        if not os.path.exists(path):
            stale.append(name)
            continue
        with open(path, encoding="utf-8") as fh:
            if json.load(fh) != figure_data(name):
                stale.append(name)
    if not stale:
        print(f"{len(FIGURES)} figures up to date")
        return 0
    print("stale: " + ", ".join(f"docs/img/{name}.json" for name in stale)
          + "\nRun: PYTHONPATH=$PWD python scripts/gen_doc_charts.py --write")
    return 1


if __name__ == "__main__":
    sys.exit(main())
