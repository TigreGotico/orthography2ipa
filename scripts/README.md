# Scripts

<!-- agent-hint
covers: what each script in `scripts/` does: the benchmark harness, the board guards and the doc generators
source: `scripts/*.py`
generated: no
verify: `python scripts/docs_nav.py --check`
see: `docs/contributing/board.md`, `docs/evaluation/benchmarks.md`
-->

Every script runs from the repository root with `PYTHONPATH=$PWD`, so that
it measures the checkout and not an installed package. Each script has a
module docstring with its usage, and most take `--help`.

## Benchmark and board

| Script | Does |
|---|---|
| `benchmark.py` | Scores the engine against the gold sets. `--scoreboard` writes the board, `--ci-sample` the CI baseline, `--list` names the datasets |
| `board_rows.py` | Reads and writes the files of `benchmarks/rows/`, and splits the board into shards for the `Board Rows` workflow |
| `pin_gold.py` | Writes the source index of the pinned gold datasets into `benchmarks/gold_pins.json` |
| `compare_systems.py` | Scores espeak-ng, epitran, gruut and other systems on the same rows. `--scoreboard` writes the comparison board |
| `build_espeak_rules_only.sh` | Builds the rules-only espeak-ng data that `compare_systems.py` reads through `ESPEAK_RULES_DATA_PATH` |
| `check_benchmark_regression.py` | Fails when a row of the CI sample gets worse by more than the epsilon (0.005) |
| `check_board_freshness.py` | Fails when a touched spec no longer produces its committed rows |
| `check_board_not_reverting.py` | Fails when a merge would put back an old board value or grow a burn-down list |
| `check_board_row_counts.py` | Fails when a row scored more words than its gold now holds |
| `snapshot_readings.py` | Writes the readings of a fixed word and sentence set, and compares two such files. Use it for a change that must not alter a reading |
| `espeak_agreement.py` | Measures symbol-level agreement with espeak-ng |
| `score_sentences.py` | Scores the words of `benchmarks/sentences/*.gold.tsv` with `--write` and `--check` |
| `error_analysis.py`, `rank_diag.py`, `rank_eval.py`, `rank_sweep.py` | Diagnose why a language misses its gold |
| `folded_per.py`, `omission_score.py`, `fold_*_notation.py` | Measure how much of a row's PER comes from notation the spelling does not write |
| `gold_composition.py`, `spec_diagnostics.py`, `check_unmapped_graphemes.py` | Diagnostics over the gold sets and the specs |
| `wikipron_mirror.py`, `restore_wikipron_orthography.py` | Build the pinned WikiPron mirror |
| `build_gold_corrections.py` | Regenerates the gold correction overlays |
| `*_tts_gold.py`, `_gold_build.py` | Author and validate the TTS sentence silver sets |
| `build_en_lexicon.py` | Builds an English lexicon from CMUdict for a caller to register |

The procedure and the guards are in
[docs/contributing/board.md](../docs/contributing/board.md).

## Spec data

| Script | Does |
|---|---|
| `gen_stubs.py`, `gen_africa_orthographies.py`, `gen_phoible.py` | Fill stub specs from ISO 639-3, africa-g2p and PHOIBLE |
| `gen_registry_index.py` | Write `orthography2ipa/registry_index.json`, the tier and clade flag of every spec, with `--write` and `--check`. Run it after you add, remove or re-tier a spec |
| `gen_locations.py`, `dialect_places.py` | Fill location fields from Glottolog and Wikidata |
| `gen_burmese.py`, `gen_khmer.py`, `gen_tibetan.py`, `gen_vietnamese.py`, `gen_arabic_orthography_keys.py` | Regenerate the systematic tables of one spec |
| `check_word_lists.py` | Fails when a spec gains words in any field (`--base origin/dev`). `--lower` writes the lower limits to `word_list_limits.json` after a removal |
| `check_doi_titles.py`, `check_glottolog_codes.py` | Check that cited DOIs and Glottolog codes resolve to the right work and language |
| `which_tests.py` | Names the test files that assert on a spec |

## Documentation

| Script | Does |
|---|---|
| `docs_nav.py` | Checks (`--check`) or rewrites (`--write`) the navigation footers from the order in `docs/index.md` |
| `gen_reference_docs.py` | Writes `docs/reference/api.md` and `docs/reference/cli.md` from the code (`--write`, `--check`) |
| `gen_explorer.py` | Writes the self-contained language explorer page |
| `gen_language_atlas.py` | Writes the generated blocks of the atlas pages in `docs/languages/` and the four atlas indexes (`--write`, `--check`, `--scaffold CODE...`, and `--scaffold-cut` for every living research or production spec with no page and no `NO_PAGE` entry). `--refresh-snapshot` rebuilds `atlas_snapshot.json` from Glottolog, SIL and CLDR |
| `ste_lint.py` | The prose linter that `tests/test_docs_prose.py` runs |

## Other

| Script | Does |
|---|---|
| `smoke_downstream.py` | Imports a downstream G2P package and transcribes one word with it |
| `recompute_th_tone_accuracy.py` | Recomputes the tone-accuracy note in `th.json` |
| `count_pt_stressed_a_nasal.py` | Counts the Infopédia readings in the note of `PT_STRESSED_A_BEFORE_NASAL` in `pt-PT.json` |
| `count_pt_stressed_mid_vowels.py` | Counts the Infopédia height of a stressed ⟨e o⟩ by word ending, for the notes of the stressed-height rules in `pt-PT.json` |
