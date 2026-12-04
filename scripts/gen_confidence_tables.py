"""Write the reliability tables of orthography2ipa/confidence/.

For each language of the words benchmark, the tool transcribes each row of
the ``train`` split and records whether the result has the same segments as
the gold ``ipa`` or one of its ``alternates``. A table holds, for each
mapping and each pair of adjacent mappings, the count of words right and
words seen. ``_pooled.json`` holds the counts over all languages.

    python scripts/gen_confidence_tables.py WORDS_DIR [--langs a,b] [--out DIR]

WORDS_DIR holds the ``<lang>.parquet`` files of
TigreGotico/o2i-words-benchmark at REVISION. A run over all languages also
removes tables of languages that lost their rows and writes ``_pooled.json``.
``--langs`` regenerates only the named languages.
"""
import argparse
import collections
import gc
import json
import signal
from pathlib import Path

import pyarrow.parquet as pq

from orthography2ipa import G2P, registry
from orthography2ipa.phonemes import segments
from orthography2ipa.reliability import units

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "orthography2ipa" / "confidence"
DATASET = "TigreGotico/o2i-words-benchmark"
REVISION = "26ebe0b18ce8a2170971ff75c78c7652680f1447"
#: Gold tiers a table counts. Machine-made gold is not evidence of a right reading.
TIERS = {"expert-human", "lexicon-derived", "crowd-scraped", "llm-corrected"}
#: A unit seen in fewer words is left out.
MIN_SEEN = 5
#: Seconds for one word.
WORD_TIMEOUT = 10


def _timeout(*_):
    raise TimeoutError


def write(out: Path, name: str, data: dict) -> None:
    text = json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True)
    (out / f"{name}.json").write_text(text + "\n", encoding="utf-8")


def release_caches() -> None:
    """Drop the spec cache of the language just written."""
    registry._cache.clear()
    gc.collect()


def main() -> None:
    cli = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    cli.add_argument("words", type=Path)
    cli.add_argument("--langs", help="comma-separated language codes; default all")
    cli.add_argument("--out", type=Path, default=OUT)
    args = cli.parse_args()
    out = args.out
    wanted = set(args.langs.split(",")) if args.langs else None
    source = f"{DATASET}@{REVISION}, split train"
    out.mkdir(exist_ok=True)
    if not (OUT / "_pooled.json").exists():
        # transcribe() reads the pooled rates; the last step writes the real counts.
        write(OUT, "_pooled", {"source": source, "words": [1, 2], "override": [1, 2]})
    signal.signal(signal.SIGALRM, _timeout)
    rows_in = rows_out = 0
    written = set()
    all_words, overrides = [0, 0], [0, 0]
    for path in sorted(args.words.glob("*.parquet")):
        if wanted is not None and path.stem not in wanted:
            continue
        rows = pq.read_table(
            path, columns=["lang", "text", "ipa", "alternates"],
            filters=[("split", "=", "train"), ("tier", "in", sorted(TIERS))]).to_pylist()
        if not rows:
            continue
        rows_in += len(rows)
        lang = rows[0]["lang"]
        try:
            g = G2P(lang)
        except Exception as exc:
            print(f"{lang}: no engine, {len(rows)} rows lost ({type(exc).__name__}: {exc})")
            continue
        g._interpreter  # compile outside the per-word alarm
        lexicon = g._ir_lexicon()
        total = [0, 0]
        counts = collections.defaultdict(lambda: [0, 0])
        failures = collections.Counter()
        for r in rows:
            try:
                signal.alarm(WORD_TIMEOUT)
                pred = g.transcribe(r["text"])
                override = g._interpreter._override_for(r["text"], lexicon) is not None
                slots = [] if override else g.ipa_lattice(r["text"])
                signal.alarm(0)
            except Exception as exc:
                signal.alarm(0)
                failures[type(exc).__name__] += 1
                continue
            right = segments(pred) in [segments(x) for x in (r["ipa"], *r["alternates"])]
            rows_out += 1
            for tally in ((overrides,) if override else (total, all_words, *(counts[u] for u in units(slots)))):
                tally[0] += right
                tally[1] += 1
        if failures:
            print(f"{lang}: {sum(failures.values())} of {len(rows)} rows failed {dict(failures)}", flush=True)
        if total[1]:
            write(out, lang, {"source": source, "words": total,
                              "units": {u: c for u, c in counts.items() if c[1] >= MIN_SEEN}})
            written.add(lang)
        del g, lexicon, counts
        release_caches()
    if wanted is None:
        write(out, "_pooled", {"source": source, "words": all_words, "override": overrides})
        for stale in out.glob("*.json"):
            if stale.stem != "_pooled" and stale.stem not in written:
                stale.unlink()
                print(f"removed stale table {stale.name}")
    print(f"rows in {rows_in}, rows scored {rows_out}, tables written {len(written)}")


if __name__ == "__main__":
    main()
