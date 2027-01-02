# Benchmarks

<!-- agent-hint
covers: what each committed board file in `benchmarks/` holds and which script writes it
source: `scripts/benchmark.py`, `scripts/compare_systems.py`, `scripts/espeak_agreement.py`
generated: no
verify: `PYTHONPATH=$PWD python -m pytest tests/test_thin_row_marker.py`
see: `docs/contributing/board.md`, `docs/evaluation/benchmarks.md`
-->

This directory holds the committed board files. Scripts write the
board files, so never edit one by hand. The procedure is in
[docs/contributing/board.md](../docs/contributing/board.md).

| File | Holds | Written by |
|---|---|---|
| `results.json` | Every board row on the full gold set: PER, `n`, confidence interval, `provenance`, `gating` | `scripts/benchmark.py --scoreboard` |
| `results_ci_sample.json` | The same rows at a uniform sample of at most 1000 gold entries, the baseline of the CI regression gate | `scripts/benchmark.py --ci-sample` |
| `rows/<lang>/<dataset>.json` | One file per board row: the scores of the full run and of the CI sample, the gold revision, the engine version and a hash of the engine output ([fields](../docs/evaluation/benchmarks.md#the-row-files)) | `scripts/benchmark.py --scoreboard` |
| `results_summary.json` | The file to copy board numbers from, with the headline row of each language ([fields](../docs/evaluation/benchmarks.md#the-results-summary)) | `scripts/benchmark.py --scoreboard` |
| `gold_pins.json` | The revision of every gold source, and the languages of each pinned one | `scripts/pin_gold.py --write` writes the language index |
| `comparison.json` | The same gold rows scored by espeak-ng, epitran, gruut and other systems | `scripts/compare_systems.py --scoreboard` |
| `lexicon_results.json` | Rules-only PER against PER with a lexicon | `scripts/benchmark.py --lexicon-report` |
| `espeak_agreement.json` | Symbol-level agreement with espeak-ng | `scripts/espeak_agreement.py` |
| `sentences/<code>.tsv` | 300 sentences for each of six varieties, with [source and licence](sentences/SOURCES.md) | By hand |
| `sentence_folds.json` | The notation folds of the [sentence score](sentences/SOURCES.md#score) | By hand |
| `results_sentences.json` | The readings of the words of `sentences/<code>.gold.tsv`, [scored](sentences/SOURCES.md#score) | `scripts/score_sentences.py --write` |
| `snapshot/<code>.txt` | The words that `scripts/snapshot_readings.py` reads: about 2,000 from the packaged lexicon and 2,000 outside it for the six varieties, 100 for each of 20 other languages. The words outside the lexicon are headwords of [WikiPron](https://github.com/CUNY-CL/wikipron) (Wiktionary, CC BY-SA) and [ipa-dict](https://github.com/open-dict-data/ipa-dict) (MIT), taken at equal steps of the sorted list | By hand |
| `latency.py` | A script that times `G2P.transcribe` per utterance | Run it: `python benchmarks/latency.py` |

`docs/evaluation/generated/scoreboard.md`, `docs/evaluation/generated/comparison.md`, `docs/evaluation/generated/lexicon_scoreboard.md` and
`docs/evaluation/generated/espeak_agreement.md` are the rendered pages of these files. A
whole-board `--scoreboard` run also writes `results_environment.json`, the
versions of the plugin and scorer packages it used.

After a board regeneration, run `PYTHONPATH=$PWD python scripts/gen_doc_charts.py --write` to redraw the charts of the evaluation pages.

How a score is computed and how far it can be trusted is in
[docs/evaluation/benchmarks.md](../docs/evaluation/benchmarks.md).
