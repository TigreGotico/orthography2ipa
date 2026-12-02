"""Measure how well G2P.word_confidence separates right words from wrong ones.

For each language of the words benchmark, the tool transcribes the ``dev``
split (fit tiers only; the tables of ``orthography2ipa/confidence/`` are fitted
on ``train``, so dev is held out) and scores each word with the reliability
score and with the lattice margin times coverage. A word is right when its
segments equal those of the gold ``ipa`` or an alternate.

    python scripts/eval_confidence.py WORDS_DIR [--langs a,b] [--out FILE]

The result file holds, for each score: the pooled AUROC, the AUROC per
language, the share of words kept and the exact rate of the kept words at
fixed cut-offs, and the largest share of words that a cut-off keeps while the
kept words stay at or above 0.90 and 0.75 precision.
"""
import argparse
import bisect
import gc
import json
import signal
from pathlib import Path

import pyarrow.parquet as pq

from orthography2ipa import G2P, registry
from orthography2ipa.phonemes import segments
from gen_confidence_tables import DATASET, REVISION, TIERS, WORD_TIMEOUT

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "benchmarks" / "confidence_reliability.json"
CUTOFFS = (0.3, 0.5, 0.7, 0.9)
PRECISIONS = (0.9, 0.75)


def _timeout(*_):
    raise TimeoutError


def auroc(scores, right):
    """Chance that a random right word outscores a random wrong one; ties count half."""
    pos = sorted(s for s, r in zip(scores, right) if r)
    neg = sorted(s for s, r in zip(scores, right) if not r)
    if not pos or not neg:
        return None
    total = 0.0
    for s in pos:
        total += bisect.bisect_left(neg, s) + 0.5 * (bisect.bisect_right(neg, s) - bisect.bisect_left(neg, s))
    return total / (len(pos) * len(neg))


def at_cutoffs(scores, right):
    out = {}
    for cut in CUTOFFS:
        kept = [r for s, r in zip(scores, right) if s >= cut]
        out[str(cut)] = {"kept": len(kept) / len(scores), "exact": sum(kept) / len(kept) if kept else None}
    return out


def at_precision(scores, right):
    """The largest share of words kept by a cut-off whose kept words reach each precision."""
    order = sorted(range(len(scores)), key=lambda i: -scores[i])
    out = {str(p): {"kept": 0.0, "cutoff": None} for p in PRECISIONS}
    hits = 0
    i = 0
    while i < len(order):
        j = i
        while j < len(order) and scores[order[j]] == scores[order[i]]:
            hits += right[order[j]]
            j += 1
        for p in PRECISIONS:
            if hits / j >= p:
                out[str(p)] = {"kept": j / len(order), "cutoff": scores[order[i]]}
        i = j
    return out


def main() -> None:
    cli = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    cli.add_argument("words", type=Path)
    cli.add_argument("--langs")
    cli.add_argument("--out", type=Path, default=OUT)
    args = cli.parse_args()
    wanted = set(args.langs.split(",")) if args.langs else None
    signal.signal(signal.SIGALRM, _timeout)
    scores = {"new": [], "old": []}
    right_all = []
    per_lang = {}
    rows_in = failed = 0
    for path in sorted(args.words.glob("*.parquet")):
        if wanted is not None and path.stem not in wanted:
            continue
        rows = pq.read_table(
            path, columns=["lang", "text", "ipa", "alternates"],
            filters=[("split", "=", "dev"), ("tier", "in", sorted(TIERS))]).to_pylist()
        if not rows:
            continue
        rows_in += len(rows)
        lang = rows[0]["lang"]
        try:
            g = G2P(lang)
        except Exception as exc:
            print(f"{lang}: no engine, {len(rows)} rows lost ({type(exc).__name__})", flush=True)
            failed += len(rows)
            continue
        g._interpreter  # compile outside the per-word alarm
        new, old, right = [], [], []
        for r in rows:
            try:
                signal.alarm(WORD_TIMEOUT)
                pred = g.transcribe(r["text"])
                b = g.confidence_breakdown(r["text"])
                signal.alarm(0)
            except Exception:
                signal.alarm(0)
                failed += 1
                continue
            new.append(b.value)
            old.append(b.lattice * b.coverage)
            right.append(segments(pred) in [segments(x) for x in (r["ipa"], *r["alternates"])])
        if right:
            per_lang[lang] = {"words": len(right), "exact": sum(right) / len(right),
                              "auroc_new": auroc(new, right), "auroc_old": auroc(old, right)}
            scores["new"] += new
            scores["old"] += old
            right_all += right
        del g
        registry._cache.clear()
        gc.collect()
    result = {
        "source": f"{DATASET}@{REVISION}, split dev (held out: the tables are fitted on train)",
        "tiers": sorted(TIERS),
        "rows_in": rows_in, "rows_scored": len(right_all), "rows_failed": failed,
        "exact": sum(right_all) / len(right_all),
        "scores": {name: {"auroc": auroc(vals, right_all),
                          "cutoffs": at_cutoffs(vals, right_all),
                          "precision": at_precision(vals, right_all)}
                   for name, vals in scores.items()},
        "languages": dict(sorted(per_lang.items())),
    }
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"rows in {rows_in}, rows scored {len(right_all)}, failed {failed}")
    print(f"{'score':6} {'AUROC':>6}  " + "  ".join(f"kept/exact@{c}" for c in CUTOFFS))
    for name, s in result["scores"].items():
        cells = "  ".join(f"{s['cutoffs'][str(c)]['kept']:.3f}/{(s['cutoffs'][str(c)]['exact'] or 0):.3f}".rjust(len(f"kept/exact@{c}")) for c in CUTOFFS)
        print(f"{name:6} {s['auroc']:.3f}  {cells}")
        print("       " + ", ".join(f"share at precision >= {p}: {v['kept']:.3f}" for p, v in s["precision"].items()))


if __name__ == "__main__":
    main()
