#!/usr/bin/env python3
"""Write the source index of the pinned gold datasets into benchmarks/gold_pins.json.

The board reads its word and sentence gold from two Hugging Face datasets at
the revision that ``benchmarks/gold_pins.json`` names. This script streams the
JSONL files of both datasets at that revision and records, for each ``source``, the collection
that holds it and the language configs that have rows for it.

A pin moves only in a PR that regenerates the board. Edit the ``revision`` of
a collection, run this script with ``--write``, then regenerate the board.

Usage::

    python scripts/pin_gold.py           # print the index
    python scripts/pin_gold.py --write   # rewrite benchmarks/gold_pins.json
"""
import argparse
import json
import os
import urllib.request
from typing import Dict

TREE_URL = "https://huggingface.co/api/datasets/{repo}/tree/{revision}/data"
FILE_URL = "https://huggingface.co/datasets/{repo}/resolve/{revision}/{path}"
PINS_JSON = os.path.join(os.path.dirname(__file__), "..", "benchmarks", "gold_pins.json")


def _lines(url: str):
    with urllib.request.urlopen(url, timeout=120) as response:
        for line in response:
            yield line


def source_index(collections: Dict[str, dict]) -> Dict[str, dict]:
    """``source`` -> ``{"collection": ..., "langs": [...]}`` over every pinned collection.

    Streams every ``data/<lang>.jsonl`` file of each pin once; nothing is saved.
    """
    index: Dict[str, dict] = {}
    for collection, pin in collections.items():
        tree = TREE_URL.format(**pin)
        with urllib.request.urlopen(tree, timeout=120) as response:
            files = [f["path"] for f in json.load(response) if f["path"].endswith(".jsonl")]
        for path in sorted(files):
            lang = os.path.basename(path)[:-len(".jsonl")]
            sources = {json.loads(line)["source"]
                       for line in _lines(FILE_URL.format(path=path, **pin)) if line.strip()}
            for source in sources:
                entry = index.setdefault(source, {"collection": collection, "langs": []})
                if entry["collection"] != collection:
                    raise SystemExit(f"source {source} is in both {entry['collection']} "
                                     f"and {collection}")
                entry["langs"].append(lang)
    return {source: {"collection": index[source]["collection"],
                     "langs": sorted(index[source]["langs"])}
            for source in sorted(index)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true", help="rewrite benchmarks/gold_pins.json")
    args = ap.parse_args()
    with open(PINS_JSON, encoding="utf-8") as fh:
        doc = json.load(fh)
    doc["sources"] = source_index(doc["collections"])
    configs = sum(len(v["langs"]) for v in doc["sources"].values())
    print(f"{len(doc['sources'])} sources, {configs} source x language rows")
    if args.write:
        with open(PINS_JSON, "w", encoding="utf-8") as fh:
            json.dump(doc, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
        print("wrote benchmarks/gold_pins.json")


if __name__ == "__main__":
    main()
