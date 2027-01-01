# Benchmarks

<!-- agent-hint
covers: how far a PER from this project can be trusted, how the harness computes it and how to reproduce it
source: `scripts/benchmark.py`, `benchmarks/results.json`
generated: no
verify: `PYTHONPATH=$PWD python scripts/benchmark.py --list`
see: `docs/evaluation/datasets.md`, `docs/evaluation/generated/scoreboard.md`
-->

A benchmark number from this project is the phoneme error rate (PER) of the engine against one gold dataset for one language. This page says how far such a number can be trusted, how the harness computes it, and how to reproduce and diagnose it. A provenance tier says where a gold transcription came from. It does not say whether the transcription is right about the language, and this page is where that difference is defined.

[Benchmark gold datasets](datasets.md) catalogues every gold dataset with its source, licence, tier and caveats, and lists the candidates this project examined and refused. The measured numbers are on the [scoreboard](generated/scoreboard.md) and in [`benchmarks/results.json`](../../benchmarks/results.json). The cross-system view is [comparison.md](generated/comparison.md). [Gold defects](gold_defects.md) records individual gold rows with a measured defect.

To score one row yourself, run [`scripts/benchmark.py`](../../scripts/benchmark.py) from a checkout:

```bash
PYTHONPATH=$PWD python scripts/benchmark.py --list
PYTHONPATH=$PWD python scripts/benchmark.py --dataset wikipron --lang fi
PYTHONPATH=$PWD python scripts/benchmark.py --dataset portuguese_unified --lang pt-PT
```

`--list` prints every registered dataset with the languages it covers. The other two commands download the gold file on the first run and read it from the cache after that. They print `n`, `covered`, PER, WER and the `Oracle@3` and `Oracle@5` figures of the row. `--no-topk` skips the oracle, and `--limit N` scores only the first `N` gold pairs.

## Gold cache

The harness keeps downloaded gold files in one directory for the whole machine, so all worktrees of the repository share it. The directory is `$O2I_BENCH_CACHE` when that variable is set. Otherwise it is `$XDG_CACHE_HOME/orthography2ipa/benchmark`, and `~/.cache/orthography2ipa/benchmark` when `XDG_CACHE_HOME` is not set. A leading `~` and a relative path in `O2I_BENCH_CACHE` are expanded to an absolute path. Each download goes to a temporary file in that directory and is renamed into place, so two runs that write at the same time never leave a partial file.

To reuse an existing cache, move the old `.benchmark_cache/` directory of a checkout to the new location, or point `O2I_BENCH_CACHE` at it. Gold files carry no absolute paths, so a moved directory works as is. The `lexicon_keys/` subdirectory names each file with a fingerprint that includes the espeak source path and the installed versions. A checkout with other values misses and extracts again; it never reads a stale file. The IR parity tools accept `--cache DIR` and `--gold-cache DIR` to read another directory.

## Provenance and reliability (read this before trusting any number)

Reliable gold for grapheme-to-phoneme conversion barely exists. Most languages here have no large, human-verified word list in IPA. From most to least trusted, the datasets here are curated by phoneticians, collected from native speakers, or extracted from dictionaries. Below those come Wiktionary scrapes, such as [WikiPron](https://github.com/CUNY-CL/wikipron), and the output of a phonemizer reused as a reference. That is the state of the field, and it changes how every number on the [scoreboard](generated/scoreboard.md) must be read.

The value of a gold set is its error model. A gold that humans or a published lexicon produced has one. A disagreement with it points at a decision that a source can confirm or refute.

A gold made by a rule system such as [espeak-ng](https://github.com/espeak-ng/espeak-ng) or [epitran](https://github.com/dmort27/epitran) measures agreement with a competitor. That agreement is informative, because a disagreement with a deterministic rule system can be traced to a rule and judged against a source. It can never certify this engine. A gold written by a large language model has no error model at all. It has no lexicon and no rules, so a disagreement with it cannot be attributed to anything.

A low PER against a gold that a tool generated means "agrees with that tool". It does not mean "correct". A good score there says that this engine reproduces the decisions of that tool, right or wrong. The [summary table](datasets.md#summary) marks each such dataset with the `machine-generated`, `espeak-derived`, `epitran-derived` or `lupo-derived` tier.

Scoring a system against a gold that its own generator produced is close to a tautology. A low PER for that system only shows that the tool reproduces itself. Use an independent gold for a fair comparison, as the [HiTZ Basque section](datasets.md#hitz-basque-wikipedia-ipa-corpus-hitz_basque_ipa) shows.

The same trap makes a comparison with espeak-ng or epitran partly circular on a gold of its own lineage. On espeak-derived gold, a table of espeak-ng against this engine measures how similarly two systems move away from the truth. It does not show which one is closer. The [comparison](generated/comparison.md) page marks such a cell `same-source` and never ranks it. If the epitran-derived rows counted as truth, epitran would be both rival and referee.

Read an absolute PER as a direction, not a precise measurement. The published scoreboard scores the whole gold set of every language. The `N` column is the number of gold words covered, and PER is the figure for the whole set. PER is still bound by the notation and provenance of the gold. Compare numbers as a ranking, and do not read them to three decimals.

A row with a small `N` is an anecdote, and the [dataset catalogue](datasets.md) names the datasets whose rows are small. Always read the bootstrap `95% CI` of a row on the scoreboard. A wide interval means the row is noisy. `n too small` means the row has fewer than 20 scored words, so it has no interval and cannot gate. In both cases the row gives a hint, never a conclusion. The scoreboard marks such a row with `†` after `N`, as [Confidence intervals](#confidence-intervals) describes.

Even the `expert-human` tier is not the truth. It is bound by the transcription conventions of the team that annotated it: broad or narrow choices, stress and tie-bar notation, and the target dialect. In this repository it is also often small and not yet peer-validated outside the team. The tiers rank how the IPA was produced. They do not guarantee that it is correct.

### Reliability tiers

Each row carries one tier, shown in the `provenance` column of [`docs/evaluation/generated/scoreboard.md`](generated/scoreboard.md) and the `provenance` field of [`benchmarks/results.json`](../../benchmarks/results.json). The function `provenance_for(dataset, lang)` in `scripts/benchmark.py` resolves it. `tests/test_provenance.py` requires every registered dataset to carry a tier, so a dataset cannot be added without a classification.

Most datasets come from one source, so one entry in `PROVENANCE` describes the whole dataset. Some datasets are collections of files from independent sources, and one tier for the whole collection would be false. The main example is [ipa-dict](https://github.com/open-dict-data/ipa-dict), and [its table](datasets.md#ipa-dict-pronunciation-dictionaries-ipadict) gives the tier of each file.

Such a dataset has a tier per language in `PROVENANCE_BY_LANG`, and `provenance_for` prefers it over the dataset-wide value. The row then carries the tier of the file it was scored against. The dataset-wide value is only a fallback, set to the most pessimistic tier of that dataset. An unclassified file therefore falls to "distrust it" and never inherits a tier it did not earn. The test file `tests/test_ipadict_datasets.py` requires every wired ipa-dict language to carry its own tier.

| Tier | Meaning | Caveat |
|---|---|---|
| `expert-human` | IPA curated by phoneticians, trained annotators or native speakers. | Bound by the notation of the team. Often small and not peer-validated here. |
| `lexicon-derived` | Human lexicographers, through the notation of a published dictionary. | Dictionary conventions are not surface phonetics. A mechanical transform, such as ARPABET to IPA, can add its own errors. |
| `crowd-scraped` | Community edits on Wiktionary, through [WikiPron](https://github.com/CUNY-CL/wikipron) or [Wiktextract](https://github.com/tatuylonen/wiktextract). | Quality is uneven per language. Some entries are the output of an editor's rule or a Wiktionary module. |
| `lexicon-unverified` | A published lexicon from an institution whose source does not document how the transcriptions were made: by hand, by rule or both. | The method is unknown, so a divergence can be an error of the lexicon. It gates like its neighbours and never certifies `production`. |
| `machine-generated` | The output of a tool that this project does not compete with. | A low PER means agreement with that tool, not correctness. |
| `espeak-derived` | The output of [espeak-ng](https://github.com/espeak-ng/espeak-ng), directly or through a wrapper such as [phonemizer](https://github.com/bootphon/phonemizer) or [G2P+](https://github.com/codebyzeb/g2p-plus). | Never gates. This project scores itself against espeak-ng, so a divergence can mean that this engine is right. |
| `epitran-derived` | The output of [epitran](https://github.com/dmort27/epitran). | Never gates, for the same reason as `espeak-derived`. Still diagnostic, because epitran is a rule system. |
| `lupo-derived` | The output of LUPo, the rule-based generator of the [Portal da Língua Portuguesa](http://www.portaldalinguaportuguesa.org/) Dicionário Fonético ([Ashby et al. 2012](https://www.isca-archive.org/interspeech_2012/ashby12_interspeech.html)). | Never gates, for the same reason as `espeak-derived`. Still diagnostic, because LUPo is a rule system. See [`portal_lupo`](datasets.md#portal-da-língua-portuguesa-dicionário-fonético-portal_lupo). |
| `llm-corrected` | Silver. The label that [`scripts/correct_silver_ipa.py`](../contributing/silver_correction.md) wrote for a row of an LLM-generated set: two blind model passes, and a third pass that decides where they differ with the engine output in view. | Never gates. The label is still a language model's, with no error model. A row is never evidence for a phonetic value. |
| `llm-generated` | IPA written by a large language model. | Never gates. There is no error model, so the row certifies nothing and diagnoses nothing. |

The order of the tiers in `RELIABILITY_TIERS` is the order of the table, and gating follows that order. `NON_QUALIFYING_TIERS` is every tier after `GATING_CUTOFF_TIER` (`machine-generated`): `espeak-derived`, `epitran-derived`, `lupo-derived`, `llm-corrected` and `llm-generated`. `can_gate_promotion()` refuses those five.

`machine-generated` sits below the human tiers but still gates. A tool that this project does not compete with has an error model that a disagreement can be traced to. The competitor tiers are refused because they are circular, not because a machine made them. Judge a divergence from a competitor tier against a cited source, never against the row.

A relabel of a competitor row as `machine-generated`, meant to show distrust, therefore gives the row a gating vote, because `machine-generated` comes earlier in the order. Do not write a per-language override that makes that move. A competitor row keeps its tier even when its label is imperfect.

[quality_tiers.md](../specs/quality_tiers.md) says how a gating row can qualify or block a language. The tier of each dataset is in the [summary table](datasets.md#summary) of the dataset catalogue.

### Provenance discipline

Because reliable gold is scarce, the harness prefers human and community provenance. It admits a gold that a tool generated only explicitly, per dataset, with the reason recorded next to the registration. Each such row carries the tier that its own generator earns, so the caveat travels with every number it produces. Adding another tool-generated source needs the same explicit decision. It is never the default. A gold whose provenance cannot be established gets the most pessimistic tier its evidence permits, or it is rejected.

Never use the scoreboard to move a spec toward an `llm-generated` or `llm-corrected` gold, because that would copy model output into the spec. A disagreement with such a row is a reason to check real sources, never a licence to tune the spec toward the row.

A row with a `machine-generated`, `espeak-derived`, `epitran-derived` or `lupo-derived` tier needs one more check. Before you treat it as a gap to close, count how often the gold writes the phoneme that the spec emits. A segment that the gold writes in a fair share of the words where it belongs is a real target. A segment that the gold never writes, however often the orthography asks for it, is a ceiling set by the tool that made the gold. No tuning of the spec closes it. The [German `ipa_childes` row](datasets.md#german-de-de-the-epitran-row-measures-a-ceiling-not-a-defect) and the [Guaraní `vox_communis` row](datasets.md#coverage-hole-in-guaraní-gn) show this failure at two scales.

## Pinned gold

The board reads its gold from two Hugging Face datasets, [o2i-words-benchmark](https://huggingface.co/datasets/TigreGotico/o2i-words-benchmark) and [o2i-sentences-benchmark](https://huggingface.co/datasets/TigreGotico/o2i-sentences-benchmark). `benchmarks/gold_pins.json` names each dataset at a full commit sha, and lists the languages that each `source` has at that commit. A live upstream file can change between two fetches. A pinned commit cannot, so two runs of the same tree score the same words.

Each dataset row holds one text with its readings: `ipa` and the `alternates`. A text that occurs in several rows of one source scores once, against every reading of every row. A run with a cap takes the words in the order of their lowest row id. The id is a hash, so the capped sample does not follow the alphabet.

Six sources stay out of the two datasets, and the board reads them with their own loaders in `scripts/benchmark.py`: `mirandese_g2p`, `clup_dialect`, `ipa_babylm`, `alphacep_ru_book`, `coruss_ru` and `clips_it`. Four of them state no licence upstream: `mirandese_g2p`, `ipa_babylm`, `alphacep_ru_book` and `coruss_ru`. `clup_dialect` is under CC BY-NC-ND 2.5 PT, which permits no changed copy. The `upstream` part of `benchmarks/gold_pins.json` pins each source. The revision is a commit sha of its Hugging Face dataset. `coruss_ru` is a file on a web server with no revisions, so its pin is the SHA-256 of the file, and the loader refuses a file with another hash.

Some tests read the WikiPron files directly, through `load_wikipron` and `load_wikipron_nor`. These loaders read the commit in `_WIKIPRON_REVISION` of `scripts/benchmark.py`. The tests assert counts of these files, so change the commit and the counts in the same pull request.

To move a pin, change the `revision` of the collection in `benchmarks/gold_pins.json`, run `python scripts/pin_gold.py --write` to rewrite the source index, and regenerate the board in the same pull request. `tests/test_gold_pins.py` checks that each revision is a full 40-character sha or a SHA-256.

The other loaders in `scripts/benchmark.py` read the upstream sources. They build the datasets and feed the fold and correction tools, and the board does not call them.

## Corrections overlays

Some upstream gold sets carry a defect that is visible from outside and that can be repaired without a guess. An overlay ships that repair. It is a small committed file with one row per corrected gold entry. Each row records the spelling, the reading that upstream shipped and the reading that replaces it, with the reason and the authority for the correction. The upstream file is never edited. `scripts/build_gold_corrections.py` writes the overlays into `orthography2ipa/data/gold/corrections/`. The corrected sets are separate sources in the pinned gold.

A correction may come only from the orthography of the word or from a fetched citation. It may never come from what orthography2ipa outputs. A gold repaired with the answers of this project is circular. Its board row looks excellent and measures nothing, because the engine is scored against a copy of itself.

The derivation script names no orthography2ipa module. `tests/test_gold_corrections.py` checks this by parsing the source for all four ways of naming one: `import`, `from ... import`, `sys.modules[...]`, and `importlib.import_module` or `__import__`. That test checks what the source says. It is not a sandbox. The build imports `scripts/benchmark.py` for the base gold loader, which puts the engine in `sys.modules` anyway. What keeps the derivation honest is its shape: each correction is computed from `(spelling, reading)` pairs and the spelling alone, with nothing else in scope.

An overlay is a separate dataset, never a rewrite. A corrected gold has its own registry key, such as `vox_communis_corrected` beside `vox_communis` and `ipadict_corrected` beside `ipadict`, so both rows stay on the board. The difference between the two rows is the measurement of the upstream defect, and nobody can read it if only one number is published. A correction is keyed on the spelling and the original reading together. When upstream revises a row, the correction lapses and does not overwrite a row that nobody inspected.

An overlay can never gate a promotion. A corrected gold keeps the tier of its base, because the repair of one defect leaves the untouched majority of the rows as they were. An automated process applied the repair, not a phonetician who read each row, so the row never gates, whatever its tier is. Every overlaid dataset is in `CORRECTED_DATASETS` in `scripts/benchmark.py`, and `row_gates()`, the regression gate and the promotion check all refuse a row on one of them. An overlay makes a gold easier to read, not more authoritative.

Anything that the rule above cannot reach stays in the gold and is counted in the build report. That covers a spelling whose reading does not show the defect the overlay repairs, and a spelling whose correct value cannot be determined at all. A skipped row is a negative result to report, not a gap to fill with a plausible guess.

Each overlay is described with its dataset: [`portuguese_unified_corrected`](datasets.md#stress-overlay-portuguese_unified_corrected), [`vox_communis_corrected`](datasets.md#voxcommunis-with-the-vietnamese-tone-merge-repaired-vox_communis_corrected) and [`ipadict_corrected`](datasets.md#ipa-dict-with-the-pt-br-hyphenated-word-stress-repaired-ipadict_corrected).

## How a score is computed

PER is the Levenshtein edit distance between the hypothesis and the reference IPA, divided by the length of the reference. Both are counted in Unicode code points after NFC normalization. A row reports the mean of the per-word PERs over the words it covers. WER is the share of covered words with any error. A word for which the engine writes nothing is not covered and adds nothing to either figure.

### Segment PER

`scripts/benchmark.py --dataset D --lang L --segment-per` also prints the segment PER of the shared PER board. It counts phone segments, not code points:

1. Apply NFD. Write ʧ ʤ ʦ ʣ as t͡ʃ d͡ʒ t͡s d͡z.
2. Remove stress marks, syllable dots, joiners and spaces.
3. Make one segment from each base symbol, with its combining marks and its modifier letters (ʰ ʲ ʷ ˠ ˤ ː ˑ). A tie bar joins the next base symbol into the same segment.
4. Score each word against its closest gold variant. A word with an empty transcription counts as the deletion of its gold. The PER is the sum of the edits over the sum of the gold segments (micro), not the mean of the word PERs.

The segment PER applies no notation fold, and it reads the raw transcriptions of the engine and the gold. The board columns use the code-point PER.

### Per-source notation folds

`scripts/source_notation_per.py` scores the pt-BR `portuguese_unified` rows with per-source notation folds. It prints the code-point PER and the segment PER, each unfolded and folded. A fold applies only to a gold reading from a source whose own rows show no contrast for it, and it changes the hypothesis into the notation of that source. The Michaelis rows have three folds. The file `benchmarks/fold_labels.json` names each fold, its source and its count, and the script reads the fold names from it:

| Fold | Change | Michaelis usage |
| :--- | :--- | :--- |
| `michaelis_ã` | [ɐ̃] → [ã] | No ⟨ã⟩ word writes [ɐ̃]. |
| `michaelis_no_palatal` | [t͡ʃ d͡ʒ] → [t d] before [i ĩ ɪ j] | Almost no ⟨ti di⟩ word writes a palatal. |
| `michaelis_final_r` | In a verb, the final rhotic of the gold does not count when the hypothesis has none. | Almost every -ar, -er, -ir word writes the final r. |

`michaelis_final_r` is not a notation fold. It accepts an optional deletion that Callou, Moraes & Leite (1998: 66) give as much more frequent in verbs than in other words, so it applies only to a reading from a row with the POS `VERB`. The board columns stay unfolded. `scripts/source_notation_per.py --write` writes `benchmarks/notation_folds.json`, and the scoreboard shows those rows in a section of their own, which never gates.


Gold rows are grouped by word. A hypothesis is scored against every gold variant of its word, and the lowest PER counts. A sentence-level gold entry, such as a `4catac` row, is transcribed with `G2P.transcribe`, so the word-final rules of each word still apply. A single-word entry goes through `G2P.transcribe_word`.

Before the comparison, `normalize()` in `scripts/benchmark.py` applies the same folds to both sides. Some folds apply in every mode, because they remove notation, not phonology:

| Fold | Why |
|---|---|
| Whitespace removed | Some gold sets separate phonemes with spaces. |
| Punctuation removed, including `.` and the phrase bars `\|` and `‖` | A sentence gold carries breaks and commas that the engine never writes. |
| Tie bars U+0361, U+035C and the undertie U+203F removed | `t͡s` and `ts` are the same phoneme string. |
| ASCII `g` read as IPA `ɡ` (U+0261) | The two are a Unicode confusable, not a contrast. |
| Consonant length `ː` written as a doubled letter | `[lː]` and `[ll]` are two notations for one string. |
| The reconstruction asterisk `*` removed | It marks an unattested form, not a sound. |
| A superscript `ᵏ` or `ᵑ` before a click letter read as `k` or `ŋ` | Both notations write the same click accompaniment. |

By default the harness also strips stress marks and narrow-transcription marks. Gold sets differ in transcription depth, and the engine is not scored on notation conventions. The stress marks are `ˈ`, `ˌ` and the ASCII apostrophe that some expert gold sets use for primary stress. The pitch-accent digits `¹` and `²` are stripped only for a language whose spec declares a pitch accent. Yi gold writes lexical tone with the same superscripts, and those count.

The narrow marks (`_NARROW_MARKS`) start with six combining diacritics of articulation: raised (U+031D), lowered (U+031E), dental (U+032A), apical (U+033A), laminal (U+033B) and linguolabial (U+033C). Three more are advanced tongue root (U+0318), retracted tongue root (U+0319) and non-syllabic (U+032F). The set also holds the middle-dot syllable separator and the parentheses of optional segments. The [IPA chart](https://www.internationalphoneticassociation.org/content/full-ipa-chart) defines each diacritic, and the Unicode [Combining Diacritical Marks](https://unicode.org/charts/PDF/U0300.pdf) chart gives the code points. The advanced (U+031F) and retracted (U+0320) diacritics are not in the set, so they still count.

An apico-alveolar `[s̺]` therefore scores the same as `[s]` against a gold that writes only `[s]`. Specs that transcribe place of articulation, such as Mirandese and several northern European Portuguese dialects, then lose nothing for detail that broad conventions never encode. A narrow gold file also compares with the broad files of other languages. `--keep-stress` keeps the stress marks and `--narrow` keeps the narrow marks.

A gold file is downloaded once and read from a cache after that, so a row is scored against the snapshot that the machine holds. Upstream corpora grow, and a stale snapshot looks exactly like a current one. The `N` column is the only visible symptom, and it is easy to read as ordinary drift. The flag `--refresh-cache` downloads every gold file the run reads and names the files that upstream changed. Scoring never refreshes the cache on its own, so a board row stays reproducible from the cache that produced it.

### Full-dataset scoreboard

The committed scoreboard ([`docs/evaluation/generated/scoreboard.md`](generated/scoreboard.md) and `benchmarks/results.json`) scores the whole gold set of every registered dataset and language, with no cap. `python scripts/benchmark.py --scoreboard` writes both files. The `N` column is therefore the real number of covered gold words, not a sample size. A full run is slow, and `portuguese_unified` takes most of the time. This command counts the committed rows and datasets:

```bash
python3 -c "import json; r = json.load(open('benchmarks/results.json')); print(len(r), 'rows,', len({x['dataset'] for x in r}), 'datasets')"
```

The chart below shows how the PER of the board rows spreads inside each quality tier. The scoreboard table has the exact values.

![Histograms of row PER per quality tier; the research tier holds most of the rows and spreads widest.](../img/per_distribution.png)

`docs/img/plot_per_distribution.py` draws this figure from `benchmarks/results.json`.

The next chart sets the lexicon-free o2i PER against the rules-only espeak-ng PER. It keeps only rows with gold-tier references that neither engine wrote, as the "beats espeak" rule of the comparison page requires, and it leaves out every lexicon-backed column. The [comparison page](generated/comparison.md) has the table.

![Scatter of o2i against rules-only espeak-ng PER on gold-tier rows; most dots lie above the equal line, where o2i is lower.](../img/o2i_vs_espeak.png)

`docs/img/plot_o2i_vs_espeak.py` draws this figure from `benchmarks/comparison.json`.

`--limit N` exists for fast ad-hoc runs. It applies the same cap to every language, never a different cap per language. One loader stays bounded in a full run: [`hitz_basque_ipa`](datasets.md#hitz-basque-wikipedia-ipa-corpus-hitz_basque_ipa) stops after `_HITZ_BASQUE_MAX_PARAGRAPHS` paragraphs. That is a paging bound that applies to every language alike, not a sampling limit.

A `--scoreboard` run with `--lang` or `--dataset` rescores only those rows. It merges them into the committed board and keeps every other row as it was. Each run prints the rows in and the rows out, and one diff line for each changed field of each changed row:

```text
rows in: 743 committed, 1 rescored; rows out: 743
rows changed: 1
  ~ wikipron/pt-PT: per 0.2 -> 0.19
```

[contributing/board.md](../contributing/board.md) gives the procedure for a change that writes board files, including such a scoped run.

### The CI regression sample

A pull-request job cannot rerun the full scoreboard. A sampled run compared against the full baseline would compare two different slices and report false regressions. The gate therefore never mixes slices. The script `scripts/check_benchmark_regression.py` rescores every row at one uniform sample, `benchmark.CI_SAMPLE_LIMIT` (1000 rows). It compares the result with a separate baseline committed at the same cap, `benchmarks/results_ci_sample.json`, which `python scripts/benchmark.py --ci-sample` writes. Both sides are sliced the same way, so a flagged regression is a real change in PER.

`--ci-sample --lang L --dataset D` rescores only the sample rows of that language and dataset, and keeps every other row byte for byte. It prints the same summary as a `--scoreboard` run: rows in, rows out, and a diff of each changed row. A run without `--lang` and `--dataset` rescores the whole sample and prints the same summary.

In a pull request, CI tests the merge of the branch with one base commit. The baseline is the sample of that base commit, which the script reads with `--base-ref HEAD^1`. For a local run, use `--base-ref origin/dev`. A pull request that regenerates the board commits its own sample, and a comparison with that copy would compare the change with itself. When the change makes a row worse on purpose, name the row on a `Board-Rows:` line in the pull request body, for example `Board-Rows: pt-PT/wikipron`. The row then reports as `declared` and does not block. `Board-Rows: all` declares no row for this gate. When the base sample was scored with a different harness version or sample cap, no row can be compared with it. The gate then uses the sample in the checkout and prints why.

A row fails the gate when its PER worsens by more than the epsilon, which defaults to 0.005 and which `--epsilon` changes. It also fails when its `stress_acc` drops by more than that epsilon. A row that cannot gate reports its worsening as `drifted`, not `regressed`, and does not block. The gate also fails closed when fewer than 20 rows score at all (`MIN_SCORED_ROWS`), so a failure to load the datasets cannot pass as green.

### The row files

`benchmarks/rows/<lang>/<dataset>.json` holds one board row. A `--scoreboard` run writes the file of each row that it scores, and scores the full gold and the CI sample of that row in the same run. The files hold the same numbers as `results.json` and `results_ci_sample.json`. Two changes to different languages write different files, so they merge without a conflict.

| Field | Value |
| :--- | :--- |
| `lang`, `dataset` | The identity of the row. |
| `dataset_repo`, `dataset_revision` | The gold source and its pin in `benchmarks/gold_pins.json`: a Hugging Face dataset id and a commit sha. For `coruss_ru` they are the URL of a file and `sha256:<hash>`. |
| `o2i_version` | The package version of the tree that scored the row. |
| `spec_revision` | The `orthography2ipa.spec_revision` of the language in that tree, as `sha256:<hash>`. |
| `provenance`, `gating` | As in `results.json`. |
| `harness_version` | The version of the scoring method, as a string. Scores with different versions are not comparable. |
| `ci_reproducible` | `false` for a dataset in `NOT_CI_REPRODUCIBLE` of `scripts/benchmark.py`. Other rows do not have the field. |
| `n_skipped` | The number of gold texts of the full run with no score: the engine raises an error, or its output is empty after normalization. `full.n + n_skipped` is the number of distinct texts that the loader gives. For the two pinned datasets, that is every distinct text of the source. The loaders of the `upstream` sources can leave texts out. |
| `hyp_sha256` | The SHA-256 over one line `<gold id>`, tab, `<engine output>`, newline for each scored text of the full run. The text is UTF-8, and the lines are in the code-point order of the gold ids. |
| `full`, `ci_sample` | The scores on the whole gold set and on the CI sample. Only `full` has the oracle fields. |

Both score objects have these fields, except the `oracle_*` fields, which only `full` has:

| Field | Value |
| :--- | :--- |
| `n` | The number of scored texts. The CI sample takes at most 1000 gold entries, before the engine skips any. |
| `per`, `per_ci_low`, `per_ci_high` | The PER and its [confidence interval](#confidence-intervals). Both bounds are `null` when `n` is less than 20. |
| `exact_match` | The share of texts with a PER of 0. |
| `stress_acc`, `n_stress` | The [stress accuracy](#stress-accuracy) and its number of eligible words. `stress_acc` is `null` when `n_stress` is less than 20. |
| `oracle_per_top3`, `oracle_exact_top3`, `oracle_per_top5`, `oracle_exact_top5` | The top-k oracle scores. When `oracle_scored_words` is 0, they repeat the 1-best scores up to rounding, so ignore them. |
| `oracle_scored_words`, `oracle_fallback_words` | The number of texts with a candidate list, and the number that the oracle scores with the 1-best because they have none. |
| `oracle_injected_alternatives` | A list of `"<spec code> <ending>"` strings, for example `"fr-FR ent"`. They name the endings whose [injected alternatives](#injected-alternatives-do-not-count-as-ranking-error) the oracle leaves out. A language that declares none does not have the field. |

`hyp_sha256` changes when any 1-best output changes, also when the PER stays equal. It does not cover the lower candidates, so a change there can move the oracle scores and keep the hash. The gold id of a text is the lowest `id` of its rows in the pinned dataset. The board uses no row id for the six `upstream` sources, so the text is the id.

The engine outputs are too large for git. `--rows-out DIR` writes them to `DIR/<lang>/<dataset>.jsonl`, one object for each scored text, in the order of the hash. `id` is the gold id, which the pinned dataset maps to its `text`. `hyp` is the raw engine output. `per` is rounded to four decimals, and `exact` is true when the PER is 0 after normalization, so `hyp` can still differ from the gold string. `--rows-out` works with a `--scoreboard` run, and with `--dataset` alone, which changes no board file:

```bash
PYTHONPATH=$PWD python scripts/benchmark.py --dataset wikipron --lang fi --rows-out word-rows
```

A run with `--limit` writes fewer lines than `full.n`, and they do not give the committed hash. To compare two trees that both have `--rows-out`, write one directory from each tree at the same `dataset_revision`, then join the lines on `id` and compare `hyp`.

`tests/test_board_rows.py` fails when a row file does not match the two board files or the gold pin.

### The results summary

`benchmarks/results_summary.json` is the file to copy board numbers from. It holds one row for each dataset and language of `benchmarks/results.json`, with these fields:

| Field | Value |
| :--- | :--- |
| `dataset`, `lang` | The identity of the row. |
| `gold_source` | Where the gold comes from. |
| `gold_provenance` | How the gold was made. |
| `reliability_tier` | The reliability tier of the row. |
| `gating` | Whether the row may qualify or block a language. |
| `headline` | Whether the row stands for its language (see below). |
| `n` | The number of scored words. |
| `strict_per` | The board PER, with no notation fold. |
| `folded_per`, `folds` | The PER with the per-source notation folds, and the fold names. `null` and `[]` when no fold applies. |

The top level gives `o2i_version`, `o2i_git_sha` (the `HEAD` commit of the tree that wrote the file), `harness_version` and `min_n`. The file `benchmarks/gold_sources.json` defines the gold source, the provenance and the dataset-wide tier of each dataset. `scripts/benchmark.py` reads the tiers from that file.

The function `benchmark.headline_row` picks the headline row of a language. It takes the gating rows, or all rows when no row gates. Of those, it keeps the rows with `n` of at least `MIN_N` (1000), or all of them when no row reaches it. Then the row on the most trusted reliability tier wins, then the row with the largest `n`, then the first dataset name.

A `--scoreboard` run writes the summary. This command writes it from the committed board, with no scoring:

```bash
python scripts/benchmark.py --results-summary
```

`tests/test_results_summary.py` fails when the committed summary does not match the committed board.

### Stale board rows

The regression gate is one-sided and fires only when a row gets worse. A row left behind by a change to its own gold loader can therefore publish a stale number while CI stays green. The script `scripts/check_board_row_counts.py` catches that. It reloads the gold of each committed row and fails when the `n` of the row exceeds the number of pairs that the loader yields. That cannot happen in a fresh row, because scoring consumes the output of the loader. A `--tolerance` of 1% by default absorbs the small drift of a loader that fetches a live snapshot.

The check is one-directional on purpose, because an `n` below the pair count is normal. A pair drops out when the engine writes nothing for its word, as on the [Japanese `ipadict` row](datasets.md#ipa-dict-pronunciation-dictionaries-ipadict). A row whose loader refuses the language is reported too, which catches a row left behind by a deregistration. The page [contributing/board.md](../contributing/board.md#the-guards) says when to run the check.

### Confidence intervals

Every scoreboard row carries a 95% bootstrap confidence interval on the mean PER, next to the point estimate. Read a single PER together with its uncertainty, not as an entry on a precise leaderboard.

The harness resamples the per-word PER list of a row with replacement `BOOTSTRAP_REPS` (1000) times and computes the mean of each resample. The interval is the 2.5th and 97.5th percentile of those means. This is the percentile interval of the nonparametric bootstrap ([Efron 1979](https://doi.org/10.1214/aos/1176344552); [Efron and Tibshirani, *An Introduction to the Bootstrap*](https://doi.org/10.1201/9780429246593), ch. 13). Resampling uses `random.Random(BOOTSTRAP_SEED)`, never the global random generator. The same PER list therefore gives the same bounds on any machine and any run, so the interval cannot itself cause false regression reports.

The regression gate still compares the point estimate. The interval is a diagnostic and takes no part in the pass or fail decision. A wide interval tells you that the PER of the row is noisy for its sample size. Grow the gold set before you trust a small PER movement on that row.

A narrow interval is informative only when `N` supports it. The bootstrap draws from the row's own list, so on a few words it only reshuffles the same values. A row of one word would get a `[x, x]` interval that looks precise and means nothing.

A row with fewer than `THIN_ROW_N` (20) scored words therefore has `null` for `per_ci_low` and `per_ci_high`, and the scoreboard shows `n too small` in its `95% CI` cell. The floor comes from a simulation of the percentile interval on per-word PERs with many zeros. Against a nominal 0.95, the interval covered the true mean in 0.48 of trials at n=2 and 0.79 at n=5. Coverage was 0.88 at n=10, and 0.90 to 0.92 from n=15 up.

The same floor decides whether a row gates. A row under `THIN_ROW_N` words has `gating: false` in `results.json`, so it can neither qualify a language nor block one. The function `row_gates()` also sets `gating: false` for a tier that cannot gate and for a corrections overlay. The scoreboard writes `†` after the `N` of a thin row and `‡` after the `PER` of every row that does not gate.

Read the PER of a thin row as one anecdote. Never rank it against, or average it with, a row scored on thousands of words. The weight of a row is its `N`, not its position in a PER sort.

### Stress accuracy

PER strips stress marks from both sides. A transcription with every segment right and the stress on the wrong syllable therefore scores a perfect PER. The `Stress` column of the [scoreboard](generated/scoreboard.md) measures that one thing. The field `stress_acc` is the share of eligible gold words whose primary stress the engine puts on the syllable of the gold. The field `n_stress` is the number of eligible words. Both come from the same 1-best transcriptions as PER, and PER does not change.

A gold entry is eligible when its spelling is one word with no space and it carries exactly one primary mark `ˈ`. It must also have at least two syllables. The harness reads an ASCII apostrophe as `ˈ`. A word with several golds counts once, and it is a hit when the hypothesis matches the stress of any eligible gold. That is the rule PER uses, which scores a word against its best gold.

A multi-word entry is never eligible, even when its gold has no space. A hyphenated compound is one word. Its gold has one primary mark, so a hypothesis with a primary mark on every element is a miss. A row with fewer than 20 eligible words reports `stress_acc` as null, which is the floor for thin rows. A gold with no stress marks reports null and `n_stress` 0. That is not a score of zero.

The hypothesis misses when it has no primary mark, more than one, or a mark on another syllable. To find the syllable, the harness splits both transcriptions into segments and removes the stress marks and syllable boundaries. A segment is a character with its diacritics, and a tie bar (U+0361, U+035C) joins the two characters it links into one segment. Each segment gets the folds that PER applies.

The harness then aligns the two segment strings by unit-cost edit distance. It asks whether the stressed nucleus of the gold aligns with the stressed nucleus of the hypothesis. When two alignments have the same cost, it takes the one that pairs vowels with vowels.

A nucleus is one of the 28 vowel letters of the IPA chart, or a rhotic vowel `ɚ ɝ`, with its diacritics. It must not carry the non-syllabic mark (U+032F). Any letter marked syllabic (U+0329) is a nucleus too. The glides `j w ɥ ɰ` are never a nucleus. The stressed nucleus is the first nucleus after the mark, and where a transcription writes syllable boundaries (`.`), they bound the syllables too.

The first two cases below show why the harness aligns instead of counting nuclei from the end of the word. The last two fix the details of the alignment.

| Word | Gold | Hypothesis | Result |
|---|---|---|---|
| `saída` | `sɐˈidɐ` | `ˈsajdɐ` | Miss. The hypothesis reads the hiatus as a diphthong. The stressed `i` of the gold aligns with `j`. |
| `texto` | `ˈtɐjʃtu` | `ˈtɐʃtu` | Hit. The lost glide is a segment error. The stressed `ɐ` aligns with the stressed `ɐ`. |
| `melhor` | `meˈʎɒɹ` | `meˈʎɔ` | Hit. Deleting `ɹ` and deleting `ɒ` cost the same. Only the first pairs `ɒ` with the vowel `ɔ`. |
| `exigência` | `ˌeziʒˈe͡ɪŋsjæ` | `eziˈʒẽsjɐ` | Hit. The tied `e͡ɪ` is one segment, so it pairs with `ẽ`. |

## Top-k oracle PER (lattice quality vs ranking error)

A single PER says whether the first guess was right. It cannot say why a wrong guess was wrong, and two different failures hide behind one score. A ranking error means that a better reading than the one ranked first is in the top k. Nothing is missing from the language data. The weights ordered the beam badly, and a consumer that rescores the lattice can recover the reading.

A model error means that no better reading exists in the lattice at any depth. No reranking can find one, and only new rules or new data fix it.

Oracle PER@k separates the two. It is the per-word minimum PER over the top k readings of the engine. It is averaged exactly like the 1-best PER, with the same normalization, edit distance and multi-gold rule. So:

```text
PER − Oracle@k   = ranking error  (the rescoring headroom)
Oracle@k         = model error    (what rules or data must fix)
```

The scoreboard has the columns `Oracle@3` and `Oracle@5`, and `results.json` has the fields `oracle_per_top3` and `oracle_per_top5`.

The headroom is an upper bound, not a forecast. An oracle picks the best candidate per word after it sees the gold. No real rescorer has that information, so `PER − Oracle@k` is the most that any reranking could gain. Quote it as a ceiling.

A lower `Oracle@k` means that a closer candidate is in the beam, closer in edit distance and usually still wrong. The strict version is the `OracleX@k` columns (`oracle_exact_top3`, `oracle_exact_top5`). Each is the share of words where some top-k candidate equals a gold exactly, which is the `Exact match` column taken from k=1 to k. On the French and German rows, exact hits are a minority of the PER-oracle gain. The PER oracle therefore overstates how often the engine already knows the answer.

Use `OracleX@k` for any claim of that kind. Take the ratio from the committed row's `PER` to `Oracle@5` and `Exact match` to `OracleX@5`, never from figures measured with injected alternatives, which would inflate it.

### Finding where the beam ranks a better reading wrong

[`scripts/rank_diag.py`](../../scripts/rank_diag.py) shows which decision went wrong when the beam holds a better reading than the 1-best. It reads the `wikipron` gold of one language and takes a random sample with a fixed seed. It keeps every word where some top-5 reading beats the 1-best, and it aligns the two beam paths of that word slot by slot. Each disagreement goes into a bucket keyed by the grapheme, the chosen IPA and the better IPA. The key also says whether the choice came from the flat grapheme table or from a positional override. A bucket names the one decision that went wrong, not the whole word.

The sample is random over the whole corpus on purpose. The corpora are in alphabetical order, so a `--limit` prefix samples the letter A, not the language. The bucket `<unaligned>` counts words where the two paths have different numbers of segments, for example after a grammatical-ending rewrite or an allophone expansion. No per-slot blame is possible for those words.

[`scripts/rank_sweep.py`](../../scripts/rank_sweep.py) writes the per-word PER of one engine state as `word`, `per`, `hyp` and `gold` columns. Run it before and after a spec change, and diff the two files word by word and bucket by bucket. A candidate fix is accepted or rejected on such a sweep, never on an opinion. The script [`scripts/rank_eval.py`](../../scripts/rank_eval.py) prints the top-1 PER, WER and oracle figures for a random sample of a row. All three scripts read their arguments by position and read gold from the cache:

```bash
PYTHONPATH=. python scripts/rank_diag.py fr 2000              # bucket table, as JSON
PYTHONPATH=. python scripts/rank_eval.py fr 5000 wikipron     # PER and oracle on a sample
PYTHONPATH=. python scripts/rank_sweep.py fr a.tsv wikipron   # per-word dump, for diffs
PYTHONPATH=. python scripts/benchmark.py --dataset wikipron --lang fr   # the full row
```

[known_limitations.md](../guide/known_limitations.md) records the rewrites that such sweeps rejected and the gaps they left open.

### Injected alternatives do not count as ranking error

Some oracle movement is not a discovery about the engine. It is a reading that the data deliberately puts into the beam. A list-valued `grammatical_endings` entry adds a licit reading that the spec cannot choose between. A downstream rescorer can then choose (see [SCHEMA.md](../../orthography2ipa/data/SCHEMA.md#ambiguous-endings)). French ⟨-ent⟩ is an example: it is silent in the third-person plural verb *parlent* and nasal in the noun *vent*.

Hard rule: report oracle@k movement caused by an injected alternative separately, under its own heading. It never counts toward ranking-error analysis or any claim to beat espeak-ng.

The code enforces the rule. The scoreboard run builds its engine with `G2P(lang, expose_ambiguous_endings=False)`, so a list-valued ending adds nothing to the beam it scores. Every oracle cell on the scoreboard and in `results.json`, for every language and dataset, is measured on the beam that the engine ranks.

A row whose language declares injected alternatives records the excluded ones in `oracle_injected_alternatives`, for example `["fr-FR ent"]` on the `fr` `wikipron` row. The exclusion therefore travels with the numbers. That field comes from the flag the row was scored with, not from the spec. A row measured with exposure on claims no exclusion and leaves the field out, because a false exclusion is worse than no field. This command lists every row that carries the field:

```bash
python3 -c "import json; [print(x['dataset'], x['lang'], x['oracle_injected_alternatives']) for x in json.load(open('benchmarks/results.json')) if x.get('oracle_injected_alternatives')]"
```

An injected alternative can never reach rank 1, so the `PER` and `Exact match` columns are the same in both modes. To see the injected movement, pass the flag explicitly. Run this from the root of a checkout:

```python
import sys
sys.path.insert(0, "scripts")
from benchmark import evaluate_words_oracle

pairs = [("parlent", "paʁl"), ("vent", "vɑ̃"), ("chantent", "ʃɑ̃t")]
for expose in (False, True):
    n, covered, pers, per, wer, oracle = evaluate_words_oracle(
        pairs, "fr", strip_stress=True, broad=True,
        expose_ambiguous_endings=expose)
    print(expose, f"PER={per:.4f}", f"oracle@5={oracle.oracle_per[5]:.4f}")
```

```text
False PER=0.3333 oracle@5=0.1667
True PER=0.3333 oracle@5=0.0000
```

PER does not move, and the oracle drops only because the mute reading of ⟨-ent⟩ joined the beam. The full French `wikipron` row behaves the same way. `PER` and `Exact match` are identical in both modes, and `Oracle@5` and `OracleX@5` improve with exposure. `Oracle@3` does not move, because the mute reading lands at rank 4 or 5. The first pair is the accuracy claim, and its invariance proves that an injected reading never reaches rank 1. The second pair is reachability and belongs only under this heading.

Without the rule, both quantities would be one number measured two ways. The headroom `PER − Oracle@k` says that the engine already produced a better answer and ranked it wrong. That is a property of the weights that a rescorer could use.

An injected alternative moves that gap by construction. Adding candidates to the beam can only lower an oracle, so a spec could lower its own oracle without limit by declaring more alternatives. The 1-best would not move, and the ranking would not improve. Folding that into the headroom would grade our own diagnostic with our own edit.

When you report such a change:

1. Give the 1-best columns first, and say that they did not change. That is the only accuracy claim an injected alternative may make.
2. Give the oracle delta under an explicit heading for injected-alternative oracle movement. Name the ending and the spec that declares it.
3. Do not add the delta to a `PER − Oracle@k` headroom figure, a ranking-error budget or a count of ranking failures per phenomenon.
4. Never carry it into [comparison.md](generated/comparison.md) or into a sentence that says this engine beats espeak-ng, epitran or another system. Those compare one pronunciation with one pronunciation.

The value of an injected alternative is reachability: the reading exists for a rescorer that knows a fact this engine does not. Report it as reachability, for example "gold in the top 10 for N of M gold-mute types", not as accuracy.

### The Oracle@1 self-check

The readings come from `G2P.word_candidates`, which runs every beam path through the same word-final pipeline as `transcribe_word`: geminate collapse, grammatical-ending rewrite, stress marking and lexicon override. Element 0 is therefore normally the answer of `transcribe_word`, and that is why Oracle@1 equals the PER column.

Nothing guarantees that identity by construction. The method `transcribe_word` defaults to greedy search with width 1. The method `word_candidates` runs a beam of width `max(k, 8)`, which can reach a cheaper path that greedy pruning discarded.

The two agree on every gold set measured, but the harness verifies the identity on every run. Oracle@1 can differ from PER, or the candidate 0 of a word can differ from its 1-best. In either case the run prints `ENGINE BUG` and exits non-zero without writing the scoreboard. A corrupt artifact reported as a success is worse than a failed run.

### Limits of the oracle

Oracle@k is a diagnostic for this engine only. It must never appear in a cross-system comparison or in a claim to beat another system. Every system in [comparison.md](generated/comparison.md), espeak-ng and epitran included, gives one pronunciation. Setting their one answer against the best of k of ours compares k guesses with one. Any conclusion from that is an artifact of k. The script `scripts/compare_systems.py` does not read the oracle fields, and the CI regression sample stays 1-best.

The oracle is word-level only, because the beam is per word. Sentence-level sets, such as the `4catac` gold and the [TTS silver sets](silver_sets.md), get no oracle. Their columns read `-` and their `oracle_scored_words` is 0. The `vox_communis` gold is word-level and does get an oracle. Building a sentence-level beam out of word beams would invent a ranking that the engine never produces, so the harness does not do it.

A cell reads `·` when the row was not rescored with the oracle columns, and `-` when the row is sentence-level and can never have them. The two states are never merged into one blank, because an unrescored row must not read as "no ranking error".

The gap does not name a phonological phenomenon. It says that a better reading was ranked wrong, not which phenomenon is involved. Use [`error_analysis.py`](../../scripts/error_analysis.py) for that, as [Diagnosing a language](#diagnosing-a-language) describes.

The oracle costs about 1.6 times the 1-best run, measured on French `wikipron` with beam width 8. It is on by default for `--scoreboard` and for a single-row run, and `--no-topk` turns it off for a fast ad-hoc rerun. The function `build_scoreboard(..., oracle=...)` defaults to off, and each caller turns it on explicitly. The regression gate and the `--ci-sample` baseline compare 1-best PER only, and they would otherwise pay that cost on every row for columns they never read.

## Rules-only vs with-lexicon PER (lexicon overlay)

A language with a lexicon overlay is scored twice on the same gold. The overlay is a TSV that the caller supplies and that the library never bundles (see [lexicon.md](../guide/lexicon.md)). The first score is the rules-only PER, from an engine with an empty `Pipeline.lexicon`. The second is the with-lexicon PER, from an engine that holds the overlay. Inline `word_exceptions` stay active in both runs.

The comparison keeps rule quality honest: the overlay must improve PER, and the grapheme rules must not decay behind lexicon coverage. The results go to a separate report and leave the main scoreboard unchanged. The command reads every `{code}.tsv` file in the directory it is given:

```bash
PYTHONPATH=$PWD python scripts/benchmark.py --lexicon-report /data/lexicons
```

This writes [`lexicon_scoreboard.md`](generated/lexicon_scoreboard.md) and `benchmarks/lexicon_results.json`. Each row reports the delta on the full slice and on the covered subset, which is the gold words that the lexicon contains. The covered-subset delta is the honest measure of the lexicon's own accuracy against the rules on the same words. The full-slice delta is diluted by every gold word outside the lexicon.

The `en-GB` pilot lexicon proves the mechanism. The script `scripts/build_en_lexicon.py` builds it from the [CMU Pronouncing Dictionary](https://github.com/cmusphinx/cmudict). It keeps at most `MAX_ENTRIES` (5,000) words, chosen by the frequency list [google-10000-english](https://github.com/first20hours/google-10000-english). A full production lexicon belongs downstream, in a package such as [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons).

## Board environment

A whole-board `--scoreboard` run writes `benchmarks/results_environment.json`. It lists the resolved version of every registered plugin entry point and of every optional scorer package, or `null` for one that is not installed. A scoped run with `--lang` or `--dataset` does not write it. The repository does not commit it either, so the file exists only on the machine that ran the whole board. When a row moves with no spec change, compare this file between the two machines first. A package with a floor pin, such as [scriptconv](https://github.com/TigreGotico/scriptconv), resolves to the newest release on each machine.

A whole-board run exits non-zero and writes nothing when it cannot score a row that the committed board carries. The message names each row as `dataset/lang`. A run scoped with `--lang` or `--dataset` prints the same names as a warning and keeps the committed values. A row whose scorer package no CI job installs carries `"ci_reproducible": false`, and the scoreboard shows `(not CI-reproducible)` in its `Provenance` cell.

## Diagnosing a language

The scoreboard says that a language scores badly. It does not say why. The script [`scripts/error_analysis.py`](../../scripts/error_analysis.py) runs a gold dataset through the engine and reports where the errors concentrate, so spec work can start from evidence. It only reads. It never writes to a spec or any other file.

```bash
PYTHONPATH=$PWD python scripts/error_analysis.py pt-PT --dataset portuguese_unified --limit 300
```

The language is required. `--dataset` is optional, and without it the script uses the first registered dataset that covers the language. `--limit` caps the gold slice and defaults to 300. `--json` writes all three sections as one JSON object instead of the text report. The script aligns with the same routine as the scoreboard (`scripts.benchmark.align`) and the same default normalization, so what it shows matches how PER is scored. Read the three sections of the report in order.

The first section lists the 20 most frequent phoneme confusion pairs (`gold -> hyp`). Each row is an aligned mismatch. An empty gold side (`∅`) is an insertion, a phoneme that the gold does not have. An empty hypothesis side is a deletion, a gold phoneme that the engine dropped. One pair with a high count, such as `'r' -> 'ɾ'`, usually points at one wrong or missing rule, and it is the fastest fix.

The second section lists the 20 words with the highest per-word PER, gold and hypothesis side by side. Use them to see the confusion pairs in context. They show whether a substitution happens in every word or only in one context, such as at the end of a word. That tells you whether the fix is a flat grapheme change or a positional rule.

The third section is the blame per grapheme. It takes each character or digraph in the grapheme map of the spec and gives the mean PER of the gold words that contain it, worst first. A grapheme needs at least 3 occurrences (`MIN_GRAPHEME_OCCURRENCES`) to appear. The section uses substring containment, not tokenization. Treat a grapheme with high blame as the place to look first, and confirm it against the confusion pairs and the worst words.

Then classify each systematic error: a missing or wrong grapheme mapping, a missing positional rule, missing sandhi, wrong stress placement, or a lexical fact. Cite a published source for every spec change, and run the tool again to confirm that the count of the pair dropped.

## Agreement with espeak-ng

[`scripts/espeak_agreement.py`](../../scripts/espeak_agreement.py) compares the output of this engine with [espeak-ng](https://github.com/espeak-ng/espeak-ng) on the same word lists. It is not an accuracy benchmark, because espeak-ng is not a gold standard. It answers a deployment question. A TTS model trained on espeak-ng phonemization maps phoneme symbols to embedding IDs, and a [phoonnx](https://github.com/TigreGotico/phoonnx) voice built on its espeak phonemizer is one example. A replacement front-end therefore needs symbol-level compatibility, not correctness.

The script reports four signals:

| Signal | Meaning |
|---|---|
| exact | The two transcriptions are identical. |
| exact-nostress | The two are identical after stress marks are removed. espeak-ng puts stress inside the syllable, and this engine puts it before. |
| segmental | Mean character similarity with stress stripped. |
| oov-rate | The share of words whose transcription contains a symbol that espeak-ng never writes for that voice. |

A symbol outside the espeak-ng inventory becomes an unknown embedding ID, so oov-rate is the signal for a hard failure. Each run lists the symbols that cause it.

Coverage is the overlap between the languages that have a gold loader here and the voice list of espeak-ng. A language with a loader and no espeak-ng voice, such as Galician or Mirandese, is skipped, not scored as zero. The committed results are in [`docs/evaluation/generated/espeak_agreement.md`](generated/espeak_agreement.md) and [`benchmarks/espeak_agreement.json`](../../benchmarks/espeak_agreement.json). Regenerate them with:

```bash
PYTHONPATH=$PWD python scripts/espeak_agreement.py --scoreboard
```

The table is a snapshot, not a CI-gated check. It has no ground truth to regress against, so `check_benchmark_regression.py` never reads it. `en-US` needs the optional `scriptconv` package for its CMUdict loader. A few sentence-level sources (`ca` and its regional variants) trip the sentence splitting of espeak-ng on punctuation, which misaligns the word-for-word comparison. Both cases are skipped with a visible warning. Install the missing dependency and run again to fill the rows.

Stress placement alone rules out a byte-exact replacement almost everywhere. Segmental similarity shows how close the phone sequences are, and the oov-rate decides whether a swap can work. A near-zero oov-rate means that a symbol-mapping shim is enough. A high one means that a per-symbol translation table must be built and validated before a swap. English is the clear case: espeak-ng writes the TRAP vowel as ⟨a⟩ where this engine writes ⟨æ⟩. A low oov-rate shows output of a shape compatible with espeak-ng, not linguistic correctness, so this table never replaces the gold scoreboard.

---
[← Silver IPA correction](../contributing/silver_correction.md) · [Home](../index.md) · [Benchmark gold datasets →](datasets.md)
