"""One file per board row: ``benchmarks/rows/<lang>/<dataset>.json``.

``scripts/benchmark.py --scoreboard`` writes these files. A row file holds the
scores of one gold set for one language, on the full gold and on the CI sample,
with the versions that produced them. docs/evaluation/benchmarks.md describes
the fields.

``.github/workflows/board-rows.yml`` scores the whole board on hosted runners
with this script::

    python scripts/board_rows.py --shard 0 --of 16   # the rows of one shard
    python scripts/board_rows.py --missing           # fail on a row with no file

``--langs it pt-PT`` limits both commands to these languages and their variants.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

ROWS_DIR = os.path.abspath(os.path.join(
    os.path.dirname(__file__), "..", "benchmarks", "rows"))

#: One scored gold entry: ``(text, engine output, PER)``.
ScoredWord = Tuple[str, str, float]

#: Row fields that hold for the full run and the CI sample alike.
SHARED_FIELDS = ("provenance", "gating", "harness_version", "ci_reproducible")

#: Row fields that a row file leaves out of its scores: its key, the cap that
#: ``full`` and ``ci_sample`` already name, and copies of spec fields.
OMITTED_FIELDS = ("lang", "dataset", "limit", "quality_tier", "valid_ceiling")


def word_rows(scored: Sequence[ScoredWord], ids: Mapping[str, str]) -> List[dict]:
    """The *scored* entries as ``id``, ``hyp``, ``exact`` and ``per``, sorted by
    id. A text that *ids* does not name is its own id."""
    return sorted(({"id": ids.get(text, text), "hyp": hyp, "exact": per == 0,
                    "per": round(per, 4)} for text, hyp, per in scored),
                  key=lambda r: r["id"])


def hyp_sha256(words: Sequence[dict]) -> str:
    """SHA-256 over one ``<id>\\t<hyp>\\n`` line for each of the :func:`word_rows`."""
    digest = hashlib.sha256()
    for word in words:
        digest.update(f"{word['id']}\t{word['hyp']}\n".encode())
    return digest.hexdigest()


def scores(row: Mapping) -> dict:
    """The fields of a board *row* that belong to its one run."""
    return {k: v for k, v in row.items()
            if k not in SHARED_FIELDS and k not in OMITTED_FIELDS}


def document(row: Mapping, sample: Mapping, n_skipped: int,
             words: Sequence[dict], version: str, spec_revision: str,
             origin: Mapping[str, str]) -> dict:
    """The row file of the full-gold *row* and its CI *sample*."""
    return {
        "lang": row["lang"],
        "dataset": row["dataset"],
        "dataset_repo": origin["repo"],
        "dataset_revision": origin["revision"],
        "o2i_version": version,
        "spec_revision": spec_revision,
        **{k: row[k] for k in SHARED_FIELDS if k in row},
        "n_skipped": n_skipped,
        "hyp_sha256": hyp_sha256(words),
        "full": scores(row),
        "ci_sample": scores(sample),
    }


def path(lang: str, dataset: str) -> str:
    return os.path.join(ROWS_DIR, lang, f"{dataset}.json")


def read(lang: str, dataset: str) -> Optional[dict]:
    """The committed row file, or ``None`` if the row has none."""
    if not os.path.exists(path(lang, dataset)):
        return None
    with open(path(lang, dataset), encoding="utf-8") as fh:
        return json.load(fh)


def keys() -> List[Tuple[str, str]]:
    """The ``(lang, dataset)`` of every committed row file, sorted."""
    return sorted((lang, name[:-len(".json")])
                  for lang in (os.listdir(ROWS_DIR) if os.path.isdir(ROWS_DIR) else ())
                  for name in os.listdir(os.path.join(ROWS_DIR, lang)))


def write(doc: Dict) -> None:
    dest = path(doc["lang"], doc["dataset"])
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        json.dump(doc, fh, indent=1, ensure_ascii=False)
        fh.write("\n")


def remove_others(rows: Sequence[Mapping]) -> None:
    """Delete the row file of every row that the whole board *rows* lacks."""
    for lang, dataset in set(keys()) - {(r["lang"], r["dataset"]) for r in rows}:
        os.remove(path(lang, dataset))


def write_word_rows(out_dir: str, lang: str, dataset: str,
                    words: Sequence[dict]) -> None:
    dest = os.path.join(out_dir, lang, f"{dataset}.jsonl")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        for word in words:
            fh.write(json.dumps(word, ensure_ascii=False) + "\n")


def of_langs(rows: Sequence[Tuple[str, str]], langs: Sequence[str]) -> List[Tuple[str, str]]:
    """The *rows* of the languages *langs* and of their variants, or all rows
    if *langs* is empty. ``it`` also selects ``it-IT``."""
    unknown = [x for x in langs if not any(f"{lang}-".startswith(f"{x}-") for lang, _ in rows)]
    if unknown:
        raise ValueError(f"no board row for {', '.join(unknown)}")
    return [(lang, dataset) for lang, dataset in rows
            if not langs or any(f"{lang}-".startswith(f"{x}-") for x in langs)]


def main() -> None:
    from benchmark import DATASETS, read_scoreboard_rows
    from check_board_freshness import assign_shards

    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--shard", type=int, metavar="K",
                    help="Print '<lang> <dataset>' for each row of shard K")
    ap.add_argument("--of", type=int, metavar="N", help="The number of shards")
    ap.add_argument("--missing", action="store_true",
                    help="Print each registered row that has no row file, and "
                         "exit 1 if there is one")
    ap.add_argument("--langs", nargs="*", default=[], metavar="LANG",
                    help="Only the rows of these languages and their variants")
    args = ap.parse_args()
    if args.missing == (args.shard is not None) or (args.shard is None) != (args.of is None):
        ap.error("give --shard K --of N, or --missing")

    registered = of_langs(sorted((lang, dataset) for dataset, (_, langs) in DATASETS.items()
                                 for lang in langs), args.langs)
    if args.missing:
        lost = sorted(set(registered) - set(keys()))
        print(f"{len(registered)} registered rows, {len(lost)} without a row file")
        for lang, dataset in lost:
            print(f"  {lang} {dataset}")
        sys.exit(bool(lost))
    words = {(r["lang"], r["dataset"]): r["n"] for r in read_scoreboard_rows()}
    _, shards = assign_shards([words.get(key, 1) for key in registered],
                              shard_words=1, max_shards=args.of)
    for (lang, dataset), shard in zip(registered, shards):
        if shard == args.shard:
            print(lang, dataset)


if __name__ == "__main__":
    main()
