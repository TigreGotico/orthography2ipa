#!/usr/bin/env python3
"""Write the source index of the pinned gold datasets into benchmarks/gold_pins.json.

The board reads its word and sentence gold from two Hugging Face datasets at
the revision that ``benchmarks/gold_pins.json`` names. This script reads both
snapshots at that revision and records, for each ``source``, the collection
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
from typing import Dict

PINS_JSON = os.path.join(os.path.dirname(__file__), "..", "benchmarks", "gold_pins.json")


def source_index(collections: Dict[str, dict]) -> Dict[str, dict]:
    """``source`` -> ``{"collection": ..., "langs": [...]}`` over every pinned collection."""
    import pyarrow.parquet as pq
    from huggingface_hub import snapshot_download

    index: Dict[str, dict] = {}
    for collection, pin in collections.items():
        root = snapshot_download(pin["repo"], repo_type="dataset",
                                 revision=pin["revision"], allow_patterns=["data/*.parquet"])
        data = os.path.join(root, "data")
        for name in sorted(os.listdir(data)):
            lang = name[:-len(".parquet")]
            sources = set(pq.read_table(os.path.join(data, name),
                                        columns=["source"]).column("source").to_pylist())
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
