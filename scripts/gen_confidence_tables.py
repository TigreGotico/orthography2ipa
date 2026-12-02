"""Write the reliability tables of orthography2ipa/confidence/.

For each language of the words benchmark, the tool transcribes each row of
the ``train`` split and records whether the result has the same segments as
the gold ``ipa`` or one of its ``alternates``. A table holds, for each
mapping and each pair of adjacent mappings, the count of words right and
words seen. ``_pooled.json`` holds the counts over all languages.

    python scripts/gen_confidence_tables.py WORDS_DIR

WORDS_DIR holds the ``<lang>.parquet`` files of
TigreGotico/o2i-words-benchmark at REVISION.
"""
import collections
import json
import signal
import sys
from pathlib import Path

import pyarrow.parquet as pq

from orthography2ipa import G2P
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


def write(name: str, data: dict) -> None:
    text = json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True)
    (OUT / f"{name}.json").write_text(text + "\n", encoding="utf-8")


def main() -> None:
    words = Path(sys.argv[1])
    source = f"{DATASET}@{REVISION}, split train"
    OUT.mkdir(exist_ok=True)
    if not (OUT / "_pooled.json").exists():
        # transcribe() reads the pooled rates; the last step writes the real counts.
        write("_pooled", {"source": source, "words": [1, 2], "override": [1, 2]})
    signal.signal(signal.SIGALRM, _timeout)
    rows_in = rows_out = tables = 0
    all_words, overrides = [0, 0], [0, 0]
    for path in sorted(words.glob("*.parquet")):
        rows = pq.read_table(
            path, columns=["lang", "text", "ipa", "alternates"],
            filters=[("split", "=", "train"), ("tier", "in", sorted(TIERS))]).to_pylist()
        if not rows:
            continue
        rows_in += len(rows)
        lang = rows[0]["lang"]
        try:
            g = G2P(lang)
        except Exception:
            continue
        lexicon = g._ir_lexicon()
        total = [0, 0]
        counts = collections.defaultdict(lambda: [0, 0])
        for r in rows:
            try:
                signal.alarm(WORD_TIMEOUT)
                pred = g.transcribe(r["text"])
                override = g._interpreter._override_for(r["text"], lexicon) is not None
                slots = [] if override else g.ipa_lattice(r["text"])
                signal.alarm(0)
            except Exception:
                signal.alarm(0)
                continue
            right = segments(pred) in [segments(x) for x in (r["ipa"], *r["alternates"])]
            rows_out += 1
            for tally in ((overrides,) if override else (total, all_words, *(counts[u] for u in units(slots)))):
                tally[0] += right
                tally[1] += 1
        if total[1]:
            write(lang, {"source": source, "words": total,
                         "units": {u: c for u, c in counts.items() if c[1] >= MIN_SEEN}})
            tables += 1
    write("_pooled", {"source": source, "words": all_words, "override": overrides})
    print(f"rows in {rows_in}, rows scored {rows_out}, tables written {tables}")


if __name__ == "__main__":
    main()
