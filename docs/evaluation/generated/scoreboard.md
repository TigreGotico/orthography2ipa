# Scoreboard

<!-- agent-hint
covers: the committed PER, exact-match rate and provenance of every gold dataset and language row the harness scores
source: `benchmarks/results.json`, `scripts/benchmark.py` (`DATASETS`, `write_scoreboard`)
generated: yes, by `scripts/benchmark.py --scoreboard`. Edit the generator, not the page
verify: `PYTHONPATH=$PWD python -m pytest tests/test_thin_row_marker.py`
see: `docs/evaluation/benchmarks.md`, `docs/evaluation/datasets.md`, `docs/contributing/board.md`
-->

**Grain of salt — read this first.** Reliable G2P "gold" barely exists. Most datasets below are semi-automated, dictionary-extracted, community-scraped, or a phonemizer's OWN output reused as a reference. A low PER against a `machine-generated` gold means "agrees with that tool", NOT "correct". Absolute PER is noisy — read every number as **directional/relative**, and cross-reference the `95% CI` (a wide or degenerate interval, common on small-`N` rows, means the row cannot support a conclusion). Full per-dataset classification and the honest caveats: [`docs/evaluation/benchmarks.md`](../benchmarks.md) ("Provenance and reliability").

`Provenance` legend (most → least trustworthy, all still subject to notation conventions and small-`N` noise): **expert-human** (phonetician / native-speaker / expert-annotator) > **lexicon-derived** (dictionary, human lexicographers) > **crowd-scraped** (Wiktionary) > **lexicon-unverified** (a published lexicon whose source does not document how the transcriptions were made; never certifies `production`) > **machine-generated** (some other tool's output; agreement-with-tool, not correctness) > **espeak-derived** / **epitran-derived** / **lupo-derived** (a COMPETITOR's output: measures agreement with another G2P system, so it can neither qualify a language for `production` nor block one) > **llm-generated** (an LLM's output: no lexicon, no rules, therefore no error model — a disagreement is not even diagnostic; never gate on it).

Committed PER/exact-match results for every gold dataset/language combination registered in `scripts/benchmark.py`. Regenerate with:

```bash
PYTHONPATH=$PWD python scripts/benchmark.py --scoreboard
```

Machine-readable form: [`benchmarks/results.json`](../../../benchmarks/results.json). Methodology and dataset provenance: [`docs/evaluation/benchmarks.md`](../benchmarks.md).

The `95% CI` column is a bootstrap confidence interval on the mean PER (per-word PERs resampled with replacement, 1000 reps, fixed seed 20260710) — see [`docs/evaluation/benchmarks.md`](../benchmarks.md#confidence-intervals).

The `Oracle@3` / `Oracle@5` columns are the per-word MINIMUM PER over the engine's top-3 / top-5 readings, averaged like `PER`. They are an **orthography2ipa-only lattice-quality diagnostic** and **must never be used in a cross-system comparison or a "beats X" claim**: espeak, epitran and every other system benchmarked in [`docs/evaluation/generated/comparison.md`](comparison.md) emit ONE pronunciation, so setting their single answer against k of ours compares k guesses to one. `scripts/compare_systems.py` therefore does not read these columns, and the CI regression gate (`benchmarks/results_ci_sample.json`) stays 1-best.

How to read the gap: `PER − Oracle@k` is **ranking error** — some reading in the top-k scores better than the one the engine ranked first, so a downstream rescorer reading our lattice could recover that much. That gap is the **rescoring headroom**, and it is an UPPER BOUND no real rescorer reaches: an oracle is allowed to pick the best candidate per word after seeing the answer. What is left at `Oracle@k` is **model error**: no better reading exists in the lattice, and only new rules or data can fix it.

`Oracle@k` improving does NOT mean the correct transcription is in the beam — only that a CLOSER one is. The separate `OracleX@k` columns are the strict version: the fraction of words where some top-k candidate **equals** a gold exactly (compare against the `Exact match` column, which is the same measure at k=1). Most of the PER-oracle gain is closer-but-still-wrong readings, so quote `OracleX@k` for any "the engine already knows the answer" claim. It is phenomena-neutral either way: it says nothing about WHICH phonological phenomenon is wrong.

Oracle cells EXCLUDE injected alternatives. A spec may declare a `grammatical_endings` value as an ordered candidate list, which deliberately puts a reading it cannot choose between into the beam for a downstream rescorer. Adding candidates can only lower an oracle, so scoring with them on would let a spec inflate its own `PER − Oracle@k` headroom — the gap this board defines as RANKING error — by declaring more alternatives. The run therefore scores with them off, and a row whose language declares any records them in `oracle_injected_alternatives` in [`benchmarks/results.json`](../../../benchmarks/results.json). `PER` and `Exact match` are unaffected either way: an injected alternative can never reach rank 1. The movement they do cause is reported separately, as reachability, in [`docs/evaluation/benchmarks.md`](../benchmarks.md#injected-alternatives-do-not-count-as-ranking-error).

Oracle cells read `·` when the row has **not been rescored** since the oracle columns were added (most rows: a full scoreboard is ~10M scored words, so rows are refreshed in batches), and `-` when the row is **sentence-level** and can never have an oracle: the beam is per WORD, and composing a sentence-level beam out of word beams would invent a ranking the engine never produces. The two are different states and are never merged into one blank.

A row's `N` is its sample size in scored words, and it is not cosmetic: below 20 words a bootstrap `95% CI` cannot be computed — resampling one or two words with replacement can only reproduce the same one or two values, so the interval would be a single point that reads as certainty. Such a row has a null interval, shown as `n too small`, and cannot gate (`gating` is `false`). Rows with fewer than 20 scored words carry a `†` after `N` for this reason, and must never be read as comparable to a row scored on thousands of words.

The `Stress` column is the share of the row's stress-marked gold words whose primary stress the engine puts on the gold's syllable. `PER` strips stress marks, so it cannot see a stress error; this column measures only that. A word counts when its gold is one word with exactly one primary mark and at least two syllables, and `n_stress` in [`benchmarks/results.json`](../../../benchmarks/results.json) is that count. A row with fewer than 20 such words reads `-`, and so does a gold with no stress marks. A `-` is not a score of zero. The definition is in [`docs/evaluation/benchmarks.md`](../benchmarks.md#stress-accuracy).

The `Ceiling` column is a `valid_ceiling` measurement, when one has been executed for the row's (language, dataset) pair: the PER once an orthographically-unwritten contrast (tone, vowel length, or both — these give different numbers and are never conflated) is folded out of BOTH sides before rescoring. A fold is defined against ONE gold's conventions, so it renders only on the row whose dataset it was measured against, never on a sibling row of the same language scored against a different gold. It reads `-` when no such measurement has been recorded — that is "not measured", never "measured as zero". A ceiling below 0.25 is marked `†`: the row's raw `PER` may look like an open failure, but the language has been proved input-limited rather than defective. `valid_ceiling` never changes `PER` itself — see [`orthography2ipa/data/SCHEMA.md`](../../../orthography2ipa/data/SCHEMA.md#valid-ceiling-schema).

A `PER` marked `‡` is a **non-qualifying** row: its `provenance` tier cannot gate a `production` promotion (see the `Provenance` legend above and `docs/index.md`) or it has fewer than 20 scored words, so this number can neither qualify a language for promotion nor block one, no matter how good or bad it looks. `gating` in [`benchmarks/results.json`](../../../benchmarks/results.json) carries the same boolean and is DERIVED from `provenance` and `N` via `row_gates()` at scoreboard-generation time, never hand-set — on top of the `can_gate_promotion()` source of truth `docs/specs/quality_tiers.md`'s `production` criteria already use.

| Lang | Dataset | N | PER | Stress | Ceiling | Oracle@3 | Oracle@5 | OracleX@3 | OracleX@5 | 95% CI | Exact match | Quality tier | Provenance |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| aa | wikipron | 1713 | 0.2151 | - | - | 0.2151 | 0.2151 | 0.2685 | 0.2685 | [0.2074, 0.2239] | 0.2685 | research | crowd-scraped |
| ab | vox_communis | 32180 | 0.1964‡ | - | - | 0.1964 | 0.1964 | 0.1921 | 0.1921 | [0.1949, 0.1980] | 0.1921 | research | epitran-derived |
| ab | wikipron | 165 | 0.2311 | - | - | 0.2296 | 0.2296 | 0.5636 | 0.5636 | [0.1755, 0.2917] | 0.5636 | research | crowd-scraped |
| ace | wikipron | 267 | 0.1102 | - | - | 0.0864 | 0.0864 | 0.6404 | 0.6404 | [0.0926, 0.1266] | 0.5693 | research | crowd-scraped |
| acm | wikipron | 97 | 0.3666 | - | - | 0.3172 | 0.3172 | 0.1546 | 0.1546 | [0.3267, 0.4083] | 0.1134 | research | crowd-scraped |
| acm-IQ | arabic_tts | 20 | 0.0728‡ | - | - | - | - | - | - | [0.0550, 0.0901] | 0.1500 | research | llm-corrected |
| acm-IQ | gold20_arabic | 20 | 0.0719‡ | - | - | - | - | - | - | [0.0535, 0.0915] | 0.1500 | research | llm-corrected |
| acm-IQ | primary_sources | 12† | 0.2907‡ | - | - | 0.2907 | 0.2907 | 0.2500 | 0.2500 | n too small | 0.2500 | research | expert-human |
| acw-SA | arabic_tts | 20 | 0.0723‡ | - | - | - | - | - | - | [0.0506, 0.0973] | 0.1500 | research | llm-corrected |
| acw-SA | gold20_arabic | 20 | 0.0677‡ | - | - | - | - | - | - | [0.0458, 0.0924] | 0.2000 | research | llm-corrected |
| acw-SA | primary_sources | 30 | 0.1229 | - | - | 0.1144 | 0.1144 | 0.5667 | 0.5667 | [0.0733, 0.1755] | 0.5333 | research | expert-human |
| acw-SA | wikipron | 1889 | 0.2842 | - | - | 0.2550 | 0.2478 | 0.1334 | 0.1387 | [0.2769, 0.2911] | 0.0794 | research | crowd-scraped |
| acx-OM | arabic_tts | 20 | 0.1448‡ | - | - | - | - | - | - | [0.1185, 0.1706] | 0.0000 | research | llm-corrected |
| acx-OM | gold20_arabic | 20 | 0.1432‡ | - | - | - | - | - | - | [0.1180, 0.1675] | 0.0000 | research | llm-corrected |
| ady | northeuralex | 928 | 0.1684 | - | - | 0.1587 | 0.1586 | 0.4483 | 0.4494 | [0.1565, 0.1812] | 0.4224 | research | lexicon-derived |
| aeb-TN | arabic_tts | 20 | 0.1243‡ | - | - | - | - | - | - | [0.1015, 0.1466] | 0.0000 | research | llm-corrected |
| aeb-TN | gold20_arabic | 20 | 0.1247‡ | - | - | - | - | - | - | [0.0999, 0.1497] | 0.0000 | research | llm-corrected |
| aeb-TN | primary_sources | 9† | 0.3059‡ | - | - | 0.2549 | 0.2549 | 0.2222 | 0.2222 | n too small | 0.1111 | research | expert-human |
| af | wikipron | 2076 | 0.1653 | - | - | 0.1394 | 0.1373 | 0.4711 | 0.4783 | [0.1575, 0.1738] | 0.4220 | research | crowd-scraped |
| afb | arabic_tts | 20 | 0.0638‡ | - | - | - | - | - | - | [0.0404, 0.0909] | 0.3000 | research | llm-corrected |
| afb | gold20_arabic | 20 | 0.0527‡ | - | - | - | - | - | - | [0.0312, 0.0759] | 0.3000 | research | llm-corrected |
| afb | wikipron | 614 | 0.3764 | - | - | 0.3315 | 0.3183 | 0.0879 | 0.0928 | [0.3617, 0.3914] | 0.0521 | research | crowd-scraped |
| afb-AE | arabic_tts | 20 | 0.0688‡ | - | - | - | - | - | - | [0.0515, 0.0877] | 0.1000 | research | llm-corrected |
| afb-AE | gold20_arabic | 20 | 0.0688‡ | - | - | - | - | - | - | [0.0515, 0.0867] | 0.1000 | research | llm-corrected |
| afb-BH | arabic_tts | 20 | 0.1122‡ | - | - | - | - | - | - | [0.0782, 0.1453] | 0.1500 | research | llm-corrected |
| afb-BH | gold20_arabic | 20 | 0.1050‡ | - | - | - | - | - | - | [0.0699, 0.1376] | 0.1500 | research | llm-corrected |
| afb-KW | arabic_tts | 20 | 0.0860‡ | - | - | - | - | - | - | [0.0640, 0.1083] | 0.1000 | research | llm-corrected |
| afb-KW | gold20_arabic | 20 | 0.0785‡ | - | - | - | - | - | - | [0.0591, 0.0984] | 0.1000 | research | llm-corrected |
| afb-QA | arabic_tts | 20 | 0.1140‡ | - | - | - | - | - | - | [0.0849, 0.1486] | 0.0500 | research | llm-corrected |
| afb-QA | gold20_arabic | 20 | 0.1207‡ | - | - | - | - | - | - | [0.0914, 0.1546] | 0.0000 | research | llm-corrected |
| afb-SA-x-dawasir | primary_sources | 5† | 0.0800‡ | - | - | 0.0400 | 0.0400 | 0.8000 | 0.8000 | n too small | 0.8000 | stub | expert-human |
| afb-SA-x-sharqiya | arabic_tts | 20 | 0.1132‡ | - | - | - | - | - | - | [0.0858, 0.1426] | 0.1000 | research | llm-corrected |
| afb-SA-x-sharqiya | gold20_arabic | 20 | 0.1170‡ | - | - | - | - | - | - | [0.0892, 0.1470] | 0.1000 | research | llm-corrected |
| afb-SA-x-sharqiya | primary_sources | 6† | 0.1944‡ | - | - | 0.1389 | 0.1389 | 0.5000 | 0.5000 | n too small | 0.5000 | research | expert-human |
| aii | wikipron | 4836 | 0.3758 | - | - | 0.3280 | 0.3057 | 0.0463 | 0.0567 | [0.3714, 0.3802] | 0.0209 | research | crowd-scraped |
| ain | northeuralex | 858 | 0.0200 | - | - | 0.0200 | 0.0200 | 0.8811 | 0.8811 | [0.0160, 0.0243] | 0.8811 | research | lexicon-derived |
| akk | wikipron | 671 | 0.0123 | - | - | 0.0123 | 0.0123 | 0.9180 | 0.9180 | [0.0091, 0.0156] | 0.9180 | research | crowd-scraped |
| ale | northeuralex | 896 | 0.2634 | - | - | 0.2634 | 0.2634 | 0.0926 | 0.0926 | [0.2532, 0.2737] | 0.0926 | skeleton | lexicon-derived |
| ale | wikipron | 118 | 0.1100 | - | - | 0.1100 | 0.1100 | 0.7458 | 0.7458 | [0.0639, 0.1693] | 0.7458 | skeleton | crowd-scraped |
| am | vox_communis | 5453 | 0.2376‡ | - | - | 0.2376 | 0.2376 | 0.1058 | 0.1058 | [0.2337, 0.2416] | 0.1058 | research | epitran-derived |
| am | wikipron | 388 | 0.3296 | - | - | 0.3296 | 0.3296 | 0.1211 | 0.1211 | [0.3105, 0.3503] | 0.1211 | research | crowd-scraped |
| an | spain_romance_tts | 20 | 0.0420‡ | - | - | - | - | - | - | [0.0272, 0.0569] | 0.3000 | research | llm-corrected |
| an | wikipron | 902 | 0.0580 | - | - | 0.0229 | 0.0207 | 0.8570 | 0.8703 | [0.0523, 0.0640] | 0.6630 | research | crowd-scraped |
| an-x-ansotano | spain_romance_tts | 20 | 0.0649‡ | - | - | - | - | - | - | [0.0426, 0.0936] | 0.2000 | skeleton | llm-corrected |
| an-x-belsetan | spain_romance_tts | 20 | 0.0633‡ | - | - | - | - | - | - | [0.0455, 0.0826] | 0.2000 | research | llm-corrected |
| an-x-benasque | spain_romance_tts | 20 | 0.0510‡ | - | - | - | - | - | - | [0.0335, 0.0716] | 0.2000 | research | llm-corrected |
| an-x-cheso | spain_romance_tts | 20 | 0.0520‡ | - | - | - | - | - | - | [0.0337, 0.0704] | 0.2500 | research | llm-corrected |
| an-x-chistau | spain_romance_tts | 20 | 0.0555‡ | - | - | - | - | - | - | [0.0365, 0.0745] | 0.3000 | research | llm-corrected |
| an-x-occident | spain_romance_tts | 20 | 0.0550‡ | - | - | - | - | - | - | [0.0363, 0.0721] | 0.2000 | research | llm-corrected |
| an-x-oriental | spain_romance_tts | 20 | 0.0858‡ | - | - | - | - | - | - | [0.0655, 0.1085] | 0.1000 | skeleton | llm-corrected |
| an-x-tensino | spain_romance_tts | 20 | 0.0611‡ | - | - | - | - | - | - | [0.0421, 0.0811] | 0.2000 | skeleton | llm-corrected |
| ang | wikipron | 54696 | 0.2103 | - | - | 0.1588 | 0.1512 | 0.2471 | 0.2632 | [0.2091, 0.2116] | 0.1545 | research | crowd-scraped |
| aot | wikipron | 181 | 0.1367 | - | - | 0.1367 | 0.1367 | 0.4475 | 0.4475 | [0.1160, 0.1591] | 0.4475 | research | crowd-scraped |
| apc | arabic_tts | 20 | 0.0978‡ | - | - | - | - | - | - | [0.0800, 0.1153] | 0.0000 | research | llm-corrected |
| apc | gold20_arabic | 20 | 0.0968‡ | - | - | - | - | - | - | [0.0772, 0.1156] | 0.0500 | research | llm-corrected |
| apc-JO | arabic_tts | 20 | 0.0968‡ | - | - | - | - | - | - | [0.0719, 0.1203] | 0.1000 | research | llm-corrected |
| apc-JO | gold20_arabic | 20 | 0.0995‡ | - | - | - | - | - | - | [0.0798, 0.1192] | 0.0500 | research | llm-corrected |
| apc-JO | primary_sources | 13† | 0.2179‡ | - | - | 0.1833 | 0.1833 | 0.3077 | 0.3077 | n too small | 0.3077 | research | expert-human |
| apc-JO | wikipron | 2513 | 0.3424 | - | - | 0.3091 | 0.2990 | 0.0879 | 0.0939 | [0.3357, 0.3493] | 0.0577 | research | crowd-scraped |
| apc-LB | arabic_tts | 20 | 0.1045‡ | - | - | - | - | - | - | [0.0828, 0.1267] | 0.0500 | research | llm-corrected |
| apc-LB | gold20_arabic | 20 | 0.1079‡ | - | - | - | - | - | - | [0.0814, 0.1343] | 0.0500 | research | llm-corrected |
| apc-PS | arabic_tts | 20 | 0.1094‡ | - | - | - | - | - | - | [0.0900, 0.1277] | 0.0000 | research | llm-corrected |
| apc-PS | gold20_arabic | 20 | 0.1106‡ | - | - | - | - | - | - | [0.0909, 0.1297] | 0.0000 | research | llm-corrected |
| apc-PS | primary_sources | 4† | 0.1667‡ | - | - | 0.1000 | 0.1000 | 0.7500 | 0.7500 | n too small | 0.2500 | research | expert-human |
| apc-SY | arabic_tts | 20 | 0.0802‡ | - | - | - | - | - | - | [0.0690, 0.0906] | 0.0000 | research | llm-corrected |
| apc-SY | gold20_arabic | 20 | 0.0775‡ | - | - | - | - | - | - | [0.0687, 0.0853] | 0.0000 | research | llm-corrected |
| apc-SY | primary_sources | 11† | 0.1318‡ | - | - | 0.1318 | 0.1318 | 0.4545 | 0.4545 | n too small | 0.4545 | research | expert-human |
| apc-SY | wikipron | 410 | 0.3160 | - | - | 0.2823 | 0.2742 | 0.1366 | 0.1439 | [0.2981, 0.3331] | 0.0927 | research | crowd-scraped |
| apd-SD | arabic_tts | 20 | 0.1007‡ | - | - | - | - | - | - | [0.0836, 0.1167] | 0.0000 | research | llm-corrected |
| apd-SD | gold20_arabic | 20 | 0.1069‡ | - | - | - | - | - | - | [0.0905, 0.1254] | 0.0000 | research | llm-corrected |
| apw | wikipron | 147 | 0.3076 | - | - | 0.3006 | 0.3006 | 0.2449 | 0.2449 | [0.2669, 0.3506] | 0.2449 | research | crowd-scraped |
| ar | arabic_tts | 20 | 0.0707‡ | - | - | - | - | - | - | [0.0563, 0.0858] | 0.0000 | research | llm-corrected |
| ar | gold20_arabic | 20 | 0.0707‡ | - | - | - | - | - | - | [0.0569, 0.0857] | 0.0000 | research | llm-corrected |
| ar | ipadict | 857160 | 0.3779 | - | - | 0.3388 | 0.3343 | 0.0052 | 0.0057 | [0.3777, 0.3781] | 0.0030 | research | machine-generated |
| ar | wikipron | 14268 | 0.3133 | - | 0.1650† (short vowels (harakat)) | 0.2512 | 0.2492 | 0.0821 | 0.0870 | [0.3108, 0.3155] | 0.0461 | research | crowd-scraped |
| ar | wikipron_ar_diacritized | 14240 | 0.1708 | - | - | 0.1692 | 0.1692 | 0.3096 | 0.3096 | [0.1682, 0.1732] | 0.3070 | research | crowd-scraped (not CI-reproducible) |
| ar-IQ-x-qeltu | arabic_tts | 20 | 0.0529‡ | - | - | - | - | - | - | [0.0410, 0.0671] | 0.0500 | research | llm-corrected |
| ar-IQ-x-qeltu | gold20_arabic | 20 | 0.0498‡ | - | - | - | - | - | - | [0.0375, 0.0625] | 0.0500 | research | llm-corrected |
| ar-IQ-x-qeltu | primary_sources | 12† | 0.3417‡ | - | - | 0.3417 | 0.3417 | 0.2500 | 0.2500 | n too small | 0.2500 | research | expert-human |
| ar-LY | arabic_tts | 20 | 0.1776‡ | - | - | - | - | - | - | [0.1526, 0.2038] | 0.0000 | research | llm-corrected |
| ar-LY | gold20_arabic | 20 | 0.1776‡ | - | - | - | - | - | - | [0.1527, 0.2026] | 0.0000 | research | llm-corrected |
| ar-LY | primary_sources | 6† | 0.2042‡ | - | - | 0.1833 | 0.1833 | 0.3333 | 0.3333 | n too small | 0.1667 | research | expert-human |
| ar-SA-x-rijal-alma | arabic_tts | 20 | 0.1117‡ | - | - | - | - | - | - | [0.0835, 0.1394] | 0.1000 | research | llm-corrected |
| ar-SA-x-rijal-alma | gold20_arabic | 20 | 0.1091‡ | - | - | - | - | - | - | [0.0810, 0.1362] | 0.1000 | research | llm-corrected |
| ar-SA-x-rijal-alma | primary_sources | 8† | 0.2454‡ | - | - | 0.2454 | 0.2454 | 0.1250 | 0.1250 | n too small | 0.1250 | research | expert-human |
| ar-SA-x-tihama-qahtan | primary_sources | 16† | 0.1084‡ | - | - | 0.1084 | 0.1084 | 0.5000 | 0.5000 | n too small | 0.5000 | research | expert-human |
| ar-x-maghrebi | arabic_tts | 20 | 0.1832‡ | - | - | - | - | - | - | [0.1574, 0.2108] | 0.0000 | research | llm-corrected |
| ar-x-maghrebi | gold20_arabic | 20 | 0.1788‡ | - | - | - | - | - | - | [0.1531, 0.2059] | 0.0000 | research | llm-corrected |
| ar-x-mashriqi | arabic_tts | 20 | 0.0568‡ | - | - | - | - | - | - | [0.0439, 0.0701] | 0.0500 | research | llm-corrected |
| ar-x-mashriqi | gold20_arabic | 20 | 0.0550‡ | - | - | - | - | - | - | [0.0432, 0.0669] | 0.0500 | research | llm-corrected |
| ar-x-peninsul | arabic_tts | 20 | 0.0373‡ | - | - | - | - | - | - | [0.0209, 0.0545] | 0.4000 | research | llm-corrected |
| ar-x-peninsul | gold20_arabic | 20 | 0.0375‡ | - | - | - | - | - | - | [0.0211, 0.0546] | 0.4000 | research | llm-corrected |
| arb | arabic_tts | 20 | 0.0688‡ | - | - | - | - | - | - | [0.0534, 0.0852] | 0.0000 | research | llm-corrected |
| arb | gold20_arabic | 20 | 0.0688‡ | - | - | - | - | - | - | [0.0530, 0.0841] | 0.0000 | research | llm-corrected |
| arn | wold | 1269 | 0.0112 | - | - | 0.0112 | 0.0112 | 0.9511 | 0.9511 | [0.0082, 0.0144] | 0.9511 | research | lexicon-derived |
| arq-DZ | arabic_tts | 20 | 0.1815‡ | - | - | - | - | - | - | [0.1530, 0.2072] | 0.0000 | research | llm-corrected |
| arq-DZ | gold20_arabic | 20 | 0.1800‡ | - | - | - | - | - | - | [0.1529, 0.2060] | 0.0000 | research | llm-corrected |
| arq-DZ | primary_sources | 1† | 0.7143‡ | - | - | 0.7143 | 0.7143 | 0.0000 | 0.0000 | n too small | 0.0000 | research | expert-human |
| ars-SA | arabic_tts | 20 | 0.0326‡ | - | - | - | - | - | - | [0.0159, 0.0513] | 0.4500 | research | llm-corrected |
| ars-SA | gold20_arabic | 20 | 0.0272‡ | - | - | - | - | - | - | [0.0143, 0.0422] | 0.4500 | research | llm-corrected |
| ars-SA | primary_sources | 25 | 0.0891 | - | - | 0.0834 | 0.0834 | 0.6800 | 0.6800 | [0.0352, 0.1443] | 0.6400 | research | expert-human |
| ars-SA-x-qassim | arabic_tts | 20 | 0.0925‡ | - | - | - | - | - | - | [0.0687, 0.1179] | 0.1000 | research | llm-corrected |
| ars-SA-x-qassim | gold20_arabic | 20 | 0.0900‡ | - | - | - | - | - | - | [0.0637, 0.1163] | 0.1000 | research | llm-corrected |
| ars-SA-x-qassim | primary_sources | 12† | 0.1119‡ | - | - | 0.1119 | 0.1119 | 0.5000 | 0.5000 | n too small | 0.5000 | research | expert-human |
| ary-MA | arabic_tts | 20 | 0.1488‡ | - | - | - | - | - | - | [0.1178, 0.1809] | 0.0000 | research | llm-corrected |
| ary-MA | gold20_arabic | 20 | 0.1498‡ | - | - | - | - | - | - | [0.1195, 0.1835] | 0.0000 | research | llm-corrected |
| ary-MA | primary_sources | 5† | 0.1733‡ | - | - | 0.1000 | 0.1000 | 0.6000 | 0.6000 | n too small | 0.2000 | research | expert-human |
| ary-MA | wikipron | 1833 | 0.3001 | - | - | 0.2176 | 0.2144 | 0.2226 | 0.2308 | [0.2930, 0.3079] | 0.1097 | research | crowd-scraped |
| arz-EG | arabic_tts | 20 | 0.1039‡ | - | - | - | - | - | - | [0.0851, 0.1260] | 0.0000 | research | llm-corrected |
| arz-EG | gold20_arabic | 20 | 0.1015‡ | - | - | - | - | - | - | [0.0822, 0.1229] | 0.0000 | research | llm-corrected |
| arz-EG | primary_sources | 18† | 0.2267‡ | - | - | 0.1782 | 0.1782 | 0.3333 | 0.3333 | n too small | 0.1111 | research | expert-human |
| arz-EG | wikipron | 590 | 0.3228 | - | - | 0.2908 | 0.2846 | 0.1559 | 0.1576 | [0.3078, 0.3386] | 0.1153 | research | crowd-scraped |
| as | vox_communis | 5328 | 0.2451‡ | - | - | 0.2447 | 0.2447 | 0.2992 | 0.2992 | [0.2383, 0.2515] | 0.2988 | research | epitran-derived |
| as | wikipron | 2981 | 0.0915 | - | - | 0.0859 | 0.0858 | 0.6458 | 0.6461 | [0.0865, 0.0967] | 0.6327 | research | crowd-scraped |
| ast | spain_romance_tts | 20 | 0.0334‡ | - | - | - | - | - | - | [0.0199, 0.0473] | 0.4000 | research | llm-corrected |
| ast | wikipron | 4169 | 0.0696 | - | - | 0.0696 | 0.0696 | 0.6004 | 0.6004 | [0.0667, 0.0725] | 0.6004 | research | crowd-scraped |
| ast-ES-x-leon | spain_romance_tts | 20 | 0.0503‡ | - | - | - | - | - | - | [0.0338, 0.0671] | 0.2000 | research | llm-corrected |
| ast-PT-x-guadrami | portuguese_tts | 20 | 0.1449‡ | - | - | - | - | - | - | [0.1115, 0.1817] | 0.0500 | research | llm-corrected |
| ast-PT-x-medieval | portuguese_tts | 20 | 0.0442‡ | - | - | - | - | - | - | [0.0255, 0.0639] | 0.3500 | research | llm-corrected |
| ast-PT-x-rionor | portuguese_tts | 20 | 0.2389‡ | - | - | - | - | - | - | [0.2057, 0.2729] | 0.0000 | research | llm-corrected |
| ast-x-cantabri | spain_romance_tts | 20 | 0.0118‡ | - | - | - | - | - | - | [0.0036, 0.0225] | 0.7500 | research | llm-corrected |
| ast-x-leon | spain_romance_tts | 20 | 0.0856‡ | - | - | - | - | - | - | [0.0673, 0.1055] | 0.0500 | research | llm-corrected |
| ast-x-occident | spain_romance_tts | 20 | 0.0656‡ | - | - | - | - | - | - | [0.0493, 0.0822] | 0.1000 | research | llm-corrected |
| ast-x-oriental | spain_romance_tts | 20 | 0.0612‡ | - | - | - | - | - | - | [0.0459, 0.0771] | 0.1000 | research | llm-corrected |
| ast-x-pasiego | spain_romance_tts | 20 | 0.1364‡ | - | - | - | - | - | - | [0.0993, 0.1809] | 0.1000 | skeleton | llm-corrected |
| ast-x-sanabria | spain_romance_tts | 20 | 0.1236‡ | - | - | - | - | - | - | [0.0978, 0.1532] | 0.0500 | research | llm-corrected |
| av | northeuralex | 954 | 0.0990 | - | - | 0.0501 | 0.0378 | 0.7086 | 0.8029 | [0.0918, 0.1063] | 0.4591 | research | lexicon-derived |
| ayl | wikipron | 156 | 0.3049 | - | - | 0.2689 | 0.2656 | 0.1987 | 0.1987 | [0.2676, 0.3418] | 0.1538 | research | crowd-scraped |
| ayn-YE | arabic_tts | 20 | 0.0678‡ | - | - | - | - | - | - | [0.0473, 0.0896] | 0.1000 | research | llm-corrected |
| ayn-YE | gold20_arabic | 20 | 0.0688‡ | - | - | - | - | - | - | [0.0504, 0.0891] | 0.1000 | research | llm-corrected |
| ayn-YE | primary_sources | 15† | 0.1706‡ | - | - | 0.1706 | 0.1706 | 0.1333 | 0.1333 | n too small | 0.1333 | research | expert-human |
| az | wikipron | 434 | 0.2440 | - | - | 0.2382 | 0.2382 | 0.3134 | 0.3134 | [0.2253, 0.2636] | 0.3111 | research | crowd-scraped |
| ba | vox_communis | 70528 | 0.4047‡ | - | - | 0.4047 | 0.4047 | 0.0191 | 0.0191 | [0.4038, 0.4057] | 0.0191 | research | epitran-derived |
| ba | wikipron | 171 | 0.2685 | - | - | 0.2685 | 0.2685 | 0.4211 | 0.4211 | [0.2254, 0.3180] | 0.4211 | research | crowd-scraped |
| ban | wikipron | 299 | 0.1630 | - | - | 0.1355 | 0.1313 | 0.4013 | 0.4214 | [0.1478, 0.1767] | 0.3378 | research | crowd-scraped |
| bbl | wikipron | 414 | 0.2790 | - | 0.2635 (lateral+pharyngeal) | 0.2790 | 0.2790 | 0.2802 | 0.2802 | [0.2542, 0.3048] | 0.2802 | research | crowd-scraped |
| bbn | wikipron | 194 | 0.0689 | - | - | 0.0689 | 0.0689 | 0.6495 | 0.6495 | [0.0555, 0.0835] | 0.6495 | research | crowd-scraped |
| bcl | wikipron | 4793 | 0.0652 | - | - | 0.0652 | 0.0652 | 0.6359 | 0.6359 | [0.0626, 0.0682] | 0.6359 | research | crowd-scraped |
| bdq | wikipron | 198 | 0.3355 | - | - | 0.3355 | 0.3355 | 0.1515 | 0.1515 | [0.3042, 0.3663] | 0.1515 | research | crowd-scraped |
| be | vox_communis | 153529 | 0.1276‡ | - | - | 0.1253 | 0.1252 | 0.2591 | 0.2591 | [0.1271, 0.1282] | 0.2523 | research | epitran-derived |
| be | wikipron | 7229 | 0.0064 | - | - | 0.0064 | 0.0064 | 0.9521 | 0.9521 | [0.0057, 0.0072] | 0.9519 | research | crowd-scraped |
| bg | vox_communis | 18447 | 0.1980‡ | - | - | 0.1980 | 0.1980 | 0.1935 | 0.1935 | [0.1959, 0.2001] | 0.1935 | research | epitran-derived |
| bjb | wikipron | 136 | 0.1021 | - | - | 0.1021 | 0.1021 | 0.5956 | 0.5956 | [0.0786, 0.1265] | 0.5956 | research | crowd-scraped |
| bn | vox_communis | 30261 | 0.1587‡ | - | - | 0.1533 | 0.1532 | 0.2928 | 0.2928 | [0.1570, 0.1604] | 0.2928 | research | epitran-derived |
| bn | wikipron | 6424 | 0.2390 | - | 0.2274† (inherent_vowel_word_final_quality) | 0.2031 | 0.2008 | 0.2811 | 0.2839 | [0.2341, 0.2443] | 0.2419 | research | crowd-scraped |
| bo | wikipron | 1564 | 0.3860 | - | - | 0.3795 | 0.3792 | 0.2180 | 0.2180 | [0.3686, 0.4049] | 0.2180 | research | crowd-scraped |
| br | wikipron | 803 | 0.3073 | - | 0.1726† (the /r/~/ʁ/ realisation difference, contingent vowel nasalisation, and the close/open ⟨e⟩ contrast) | 0.2237 | 0.2083 | 0.2354 | 0.2615 | [0.2940, 0.3214] | 0.1233 | research | crowd-scraped |
| bua | northeuralex | 1174 | 0.0398 | - | - | 0.0398 | 0.0398 | 0.7726 | 0.7726 | [0.0352, 0.0443] | 0.7726 | research | lexicon-derived |
| bua | wikipron | 140 | 0.3571 | - | - | 0.3120 | 0.3114 | 0.1571 | 0.1571 | [0.3225, 0.3914] | 0.1143 | research | crowd-scraped |
| ca | 4catac | 160 | 0.0641 | - | - | - | - | - | - | [0.0585, 0.0701] | 0.0437 | research | expert-human |
| ca | ipa_childes | 3813 | 0.2557‡ | - | - | 0.1669 | 0.1451 | 0.3685 | 0.4330 | [0.2492, 0.2621] | 0.2219 | research | espeak-derived |
| ca | spain_romance_tts | 20 | 0.0562‡ | - | - | - | - | - | - | [0.0383, 0.0770] | 0.2000 | research | llm-corrected |
| ca | vox_communis | 141623 | 0.1317‡ | 0.9537 | - | 0.1170 | 0.1064 | 0.5137 | 0.5505 | [0.1306, 0.1329] | 0.4729 | research | epitran-derived |
| ca | wikipron | 106 | 0.2565 | - | - | 0.1488 | 0.1289 | 0.5094 | 0.5660 | [0.2126, 0.3005] | 0.3396 | research | crowd-scraped |
| ca-x-balear | 4catac | 160 | 0.1360 | - | - | - | - | - | - | [0.1281, 0.1446] | 0.0062 | research | expert-human |
| ca-x-balear | spain_romance_tts | 20 | 0.0775‡ | - | - | - | - | - | - | [0.0617, 0.0926] | 0.0500 | research | llm-corrected |
| ca-x-medieval | spain_romance_tts | 20 | 0.0762‡ | - | - | - | - | - | - | [0.0555, 0.0960] | 0.1000 | research | llm-corrected |
| ca-x-occident | 4catac | 160 | 0.0822 | - | - | - | - | - | - | [0.0765, 0.0881] | 0.0125 | research | expert-human |
| ca-x-occident | spain_romance_tts | 20 | 0.0724‡ | - | - | - | - | - | - | [0.0516, 0.0920] | 0.1500 | research | llm-corrected |
| ca-x-valencia | 4catac | 160 | 0.0677 | - | - | - | - | - | - | [0.0623, 0.0730] | 0.0312 | research | expert-human |
| ca-x-valencia | spain_romance_tts | 20 | 0.0624‡ | - | - | - | - | - | - | [0.0463, 0.0785] | 0.1000 | research | llm-corrected |
| car | wikipron | 232 | 0.3116 | - | - | 0.3116 | 0.3116 | 0.1336 | 0.1336 | [0.2848, 0.3368] | 0.1336 | research | crowd-scraped |
| car | wold | 1191 | 0.1400 | - | 0.0845† (vowel length) | 0.1400 | 0.1400 | 0.2762 | 0.2762 | [0.1328, 0.1476] | 0.2762 | research | lexicon-derived |
| ce | wikipron | 461 | 0.2541 | - | - | 0.2319 | 0.2319 | 0.2842 | 0.2842 | [0.2354, 0.2732] | 0.2364 | research | crowd-scraped |
| ceb | wikipron | 3895 | 0.1058 | - | - | 0.1058 | 0.1058 | 0.5214 | 0.5214 | [0.1016, 0.1101] | 0.5214 | research | crowd-scraped |
| chb | wikipron | 99 | 0.1313 | - | - | 0.1313 | 0.1313 | 0.4545 | 0.4545 | [0.0998, 0.1644] | 0.4545 | research | crowd-scraped |
| cho | wikipron | 140 | 0.3381 | - | - | 0.2795 | 0.2743 | 0.1143 | 0.1214 | [0.3057, 0.3739] | 0.0714 | research | crowd-scraped |
| cic | wikipron | 394 | 0.1028 | - | - | 0.1028 | 0.1028 | 0.4442 | 0.4442 | [0.0905, 0.1137] | 0.4442 | research | crowd-scraped |
| ckb | vox_communis | 26140 | 0.2607‡ | - | - | 0.2337 | 0.2318 | 0.1511 | 0.1511 | [0.2583, 0.2630] | 0.1436 | research | epitran-derived |
| ckb | wikipron | 972 | 0.2107 | - | - | 0.1789 | 0.1769 | 0.3066 | 0.3086 | [0.1997, 0.2213] | 0.2726 | research | crowd-scraped |
| ckt | northeuralex | 993 | 0.0972 | - | - | 0.0972 | 0.0972 | 0.5801 | 0.5801 | [0.0884, 0.1058] | 0.5801 | research | lexicon-derived |
| cnk | wikipron | 342 | 0.2608 | - | - | 0.2592 | 0.2592 | 0.0000 | 0.0000 | [0.2538, 0.2676] | 0.0000 | research | crowd-scraped |
| co | wikipron | 459 | 0.1955 | - | - | 0.1171 | 0.1055 | 0.5708 | 0.5991 | [0.1775, 0.2150] | 0.3834 | research | crowd-scraped |
| cop | wikipron | 591 | 0.3667 | - | - | 0.3667 | 0.3667 | 0.1032 | 0.1032 | [0.3489, 0.3858] | 0.1032 | research | crowd-scraped |
| cri | primary_sources | 13† | 0.2147‡ | - | - | 0.2019 | 0.2019 | 0.3077 | 0.3077 | n too small | 0.2308 | research | expert-human |
| crk | wikipron | 159 | 0.1871 | - | - | 0.1871 | 0.1871 | 0.1698 | 0.1698 | [0.1684, 0.2067] | 0.1698 | research | crowd-scraped |
| crs | wold | 1874 | 0.2114 | - | - | 0.2114 | 0.2114 | 0.5139 | 0.5139 | [0.1982, 0.2251] | 0.5139 | research | lexicon-derived |
| cs | vox_communis | 44148 | 0.0680‡ | - | - | 0.0636 | 0.0636 | 0.5789 | 0.5789 | [0.0671, 0.0689] | 0.5622 | research | epitran-derived |
| csb | wikipron | 2825 | 0.1663 | - | - | 0.1663 | 0.1663 | 0.3816 | 0.3816 | [0.1595, 0.1731] | 0.3816 | research | crowd-scraped |
| cv | vox_communis | 6779 | 0.1264‡ | - | - | 0.1053 | 0.1048 | 0.4507 | 0.4529 | [0.1232, 0.1295] | 0.3999 | research | epitran-derived |
| cy | ipa_childes | 4662 | 0.2985‡ | - | - | 0.2770 | 0.2762 | 0.3048 | 0.3065 | [0.2914, 0.3063] | 0.2731 | research | espeak-derived |
| cy | vox_communis | 18701 | 0.1172‡ | - | - | 0.0539 | 0.0474 | 0.6762 | 0.7070 | [0.1154, 0.1191] | 0.4203 | research | epitran-derived |
| cy | wikipron | 14467 | 0.1809 | - | - | 0.1464 | 0.1416 | 0.4165 | 0.4347 | [0.1781, 0.1836] | 0.3276 | research | crowd-scraped |
| da | ipa_childes | 2233 | 0.4476‡ | - | - | 0.3469 | 0.3415 | 0.1330 | 0.1335 | [0.4365, 0.4590] | 0.0448 | research | espeak-derived |
| da | wikipron | 4331 | 0.3455 | - | - | 0.2917 | 0.2864 | 0.1697 | 0.1718 | [0.3386, 0.3524] | 0.1307 | research | crowd-scraped |
| dar | northeuralex | 1056 | 0.0691 | - | - | 0.0670 | 0.0670 | 0.6449 | 0.6449 | [0.0626, 0.0757] | 0.6439 | research | lexicon-derived |
| ddo | northeuralex | 871 | 0.1090 | - | - | 0.1090 | 0.1090 | 0.5649 | 0.5649 | [0.0990, 0.1190] | 0.5649 | research | lexicon-derived |
| de | wikipron | 53010 | 0.1942 | - | - | 0.1459 | 0.1314 | 0.3488 | 0.3830 | [0.1928, 0.1957] | 0.2662 | research | crowd-scraped |
| de-DE | ipa_childes | 24857 | 0.3979‡ | - | - | 0.2883 | 0.2670 | 0.1072 | 0.1239 | [0.3958, 0.4000] | 0.0508 | research | epitran-derived |
| de-DE | ipadict | 777785 | 0.2066 | 0.6107 | - | 0.1679 | 0.1554 | 0.2348 | 0.2607 | [0.2063, 0.2069] | 0.1791 | research | crowd-scraped |
| de-x-alemanni | wikipron | 448 | 0.1733 | - | - | 0.1379 | 0.1291 | 0.5469 | 0.5625 | [0.1549, 0.1915] | 0.4598 | research | crowd-scraped |
| dga | primary_sources | 35 | 0.1143 | - | - | 0.0500 | 0.0429 | 0.8571 | 0.8857 | [0.0476, 0.1906] | 0.7429 | research | expert-human |
| dlm | wikipron | 180 | 0.2476 | - | - | 0.2476 | 0.2476 | 0.2000 | 0.2000 | [0.2188, 0.2773] | 0.2000 | research | crowd-scraped |
| dng | wikipron | 269 | 0.4087 | - | 0.0244† (tone) | 0.4087 | 0.4087 | 0.0000 | 0.0000 | [0.4004, 0.4182] | 0.0000 | research | crowd-scraped |
| dsb | wikipron | 2010 | 0.1487 | - | - | 0.1487 | 0.1487 | 0.4522 | 0.4522 | [0.1411, 0.1565] | 0.4522 | research | crowd-scraped |
| dum | wikipron | 197 | 0.2776 | - | - | 0.2776 | 0.2776 | 0.2234 | 0.2234 | [0.2519, 0.3047] | 0.2234 | research | crowd-scraped |
| dv | vox_communis | 16770 | 0.0801‡ | - | - | 0.0801 | 0.0801 | 0.4960 | 0.4960 | [0.0786, 0.0815] | 0.4960 | research | epitran-derived |
| dv | wikipron | 1539 | 0.0891 | - | - | 0.0890 | 0.0890 | 0.6602 | 0.6602 | [0.0821, 0.0965] | 0.6602 | research | crowd-scraped |
| dz | wikipron | 230 | 0.3392 | - | - | 0.3378 | 0.3378 | 0.2087 | 0.2087 | [0.3079, 0.3728] | 0.2087 | research | crowd-scraped |
| ee | wikipron | 247 | 0.4445 | - | 0.0080† (tone) | 0.4445 | 0.4445 | 0.0729 | 0.0729 | [0.4235, 0.4651] | 0.0729 | research | crowd-scraped |
| ee | wikipron_restored | 217 | 0.0007 | - | - | 0.0007 | 0.0007 | 0.9954 | 0.9954 | [0.0000, 0.0020] | 0.9954 | research | crowd-scraped |
| egy | wikipron | 2185 | 0.0183 | - | - | 0.0178 | 0.0178 | 0.8993 | 0.8993 | [0.0157, 0.0210] | 0.8989 | research | crowd-scraped |
| el | vox_communis | 5983 | 0.2653‡ | - | - | 0.2394 | 0.2375 | 0.1339 | 0.1342 | [0.2615, 0.2694] | 0.1190 | research | epitran-derived |
| el | wikipron | 19108 | 0.0327 | - | - | 0.0174 | 0.0160 | 0.8972 | 0.9104 | [0.0315, 0.0338] | 0.7909 | research | crowd-scraped |
| en | wikipron | 78437 | 0.2674 | - | - | 0.2241 | 0.2041 | 0.2504 | 0.2768 | [0.2660, 0.2688] | 0.2034 | research | crowd-scraped |
| en-GB | ipa_childes | 11446 | 0.2959‡ | - | - | 0.2463 | 0.2275 | 0.2041 | 0.2244 | [0.2920, 0.2997] | 0.1598 | research | espeak-derived |
| en-GB | ipadict | 65118 | 0.2211‡ | 0.6264 | - | 0.1700 | 0.1487 | 0.3570 | 0.3930 | [0.2195, 0.2225] | 0.2665 | research | espeak-derived |
| en-GB | wikipron | 78379 | 0.2330 | - | - | 0.1805 | 0.1573 | 0.3517 | 0.3941 | [0.2316, 0.2345] | 0.2717 | research | crowd-scraped |
| en-US | cmudict | 126050 | 0.2498 | - | - | 0.1765 | 0.1510 | 0.3825 | 0.4306 | [0.2486, 0.2510] | 0.2581 | research | lexicon-derived |
| en-US | ipa_babylm | 20107 | 0.3515‡ | - | - | 0.2990 | 0.2808 | 0.3460 | 0.3709 | [0.3445, 0.3584] | 0.2847 | research | espeak-derived |
| en-US | ipa_childes | 18054 | 0.2650‡ | - | - | 0.2072 | 0.1877 | 0.3555 | 0.3852 | [0.2617, 0.2684] | 0.2854 | research | espeak-derived |
| en-US | ipadict | 125925 | 0.2902 | 0.6174 | - | 0.2287 | 0.2052 | 0.2553 | 0.2853 | [0.2890, 0.2914] | 0.1879 | research | lexicon-derived |
| enf | northeuralex | 838 | 0.0892 | - | - | 0.0888 | 0.0888 | 0.5346 | 0.5346 | [0.0819, 0.0968] | 0.5346 | research | lexicon-derived |
| enm | wikipron | 6466 | 0.2620 | - | 0.2163† (vowel length mark ː) | 0.2270 | 0.1924 | 0.1681 | 0.2505 | [0.2582, 0.2660] | 0.1174 | research | crowd-scraped |
| eo | ipadict | 23245 | 0.0120 | - | - | 0.0120 | 0.0120 | 0.9039 | 0.9039 | [0.0115, 0.0125] | 0.9039 | research | machine-generated |
| eo | wikipron | 41245 | 0.0328 | - | - | 0.0328 | 0.0328 | 0.7491 | 0.7491 | [0.0322, 0.0334] | 0.7491 | research | crowd-scraped |
| es | vox_communis | 48067 | 0.0612‡ | - | - | 0.0596 | 0.0596 | 0.6576 | 0.6578 | [0.0603, 0.0621] | 0.6492 | research | epitran-derived |
| es | wikipron | 132189 | 0.0802 | - | - | 0.0800 | 0.0800 | 0.4513 | 0.4514 | [0.0797, 0.0807] | 0.4511 | research | crowd-scraped |
| es-419 | spain_romance_tts | 20 | 0.0013‡ | - | - | - | - | - | - | [0.0000, 0.0038] | 0.9500 | skeleton | llm-corrected |
| es-419 | wikipron | 131506 | 0.0779 | - | - | 0.0778 | 0.0777 | 0.4616 | 0.4618 | [0.0775, 0.0784] | 0.4614 | skeleton | crowd-scraped |
| es-AR | primary_sources | 29 | 0.0069 | 0.9655 | - | 0.0069 | 0.0069 | 0.9655 | 0.9655 | [0.0000, 0.0207] | 0.9655 | research | expert-human |
| es-AR | spain_romance_tts | 20 | 0.0648‡ | - | - | - | - | - | - | [0.0474, 0.0803] | 0.1500 | research | llm-corrected |
| es-AR-x-cordoba | spain_romance_tts | 20 | 0.0207‡ | - | - | - | - | - | - | [0.0081, 0.0335] | 0.6000 | stub | llm-corrected |
| es-AR-x-cuyo | spain_romance_tts | 20 | 0.0948‡ | - | - | - | - | - | - | [0.0795, 0.1110] | 0.0000 | stub | llm-corrected |
| es-AR-x-litoral | spain_romance_tts | 20 | 0.0608‡ | - | - | - | - | - | - | [0.0457, 0.0757] | 0.1000 | stub | llm-corrected |
| es-AR-x-norte | spain_romance_tts | 20 | 0.0721‡ | - | - | - | - | - | - | [0.0500, 0.1006] | 0.1000 | stub | llm-corrected |
| es-AR-x-patagoni | spain_romance_tts | 20 | 0.1411‡ | - | - | - | - | - | - | [0.1159, 0.1656] | 0.0000 | stub | llm-corrected |
| es-BO | spain_romance_tts | 20 | 0.0757‡ | - | - | - | - | - | - | [0.0555, 0.0989] | 0.1000 | skeleton | llm-corrected |
| es-BO-x-andino | spain_romance_tts | 20 | 0.0776‡ | - | - | - | - | - | - | [0.0610, 0.0951] | 0.0000 | stub | llm-corrected |
| es-BO-x-camba | spain_romance_tts | 20 | 0.0512‡ | - | - | - | - | - | - | [0.0372, 0.0652] | 0.1500 | stub | llm-corrected |
| es-CL | spain_romance_tts | 20 | 0.0176‡ | - | - | - | - | - | - | [0.0088, 0.0274] | 0.5500 | research | llm-corrected |
| es-CL-x-andino | spain_romance_tts | 20 | 0.0795‡ | - | - | - | - | - | - | [0.0637, 0.0942] | 0.0500 | stub | llm-corrected |
| es-CL-x-chilote | spain_romance_tts | 20 | 0.0620‡ | - | - | - | - | - | - | [0.0451, 0.0799] | 0.1000 | stub | llm-corrected |
| es-CO | spain_romance_tts | 20 | 0.0120‡ | - | - | - | - | - | - | [0.0042, 0.0202] | 0.7000 | skeleton | llm-corrected |
| es-CO-x-costa | spain_romance_tts | 20 | 0.0228‡ | - | - | - | - | - | - | [0.0102, 0.0366] | 0.6000 | research | llm-corrected |
| es-CO-x-llanero | spain_romance_tts | 20 | 0.0808‡ | - | - | - | - | - | - | [0.0640, 0.0975] | 0.0500 | stub | llm-corrected |
| es-CO-x-pacifico | spain_romance_tts | 20 | 0.1524‡ | - | - | - | - | - | - | [0.1205, 0.1854] | 0.0000 | stub | llm-corrected |
| es-CO-x-paisa | spain_romance_tts | 20 | 0.0291‡ | - | - | - | - | - | - | [0.0127, 0.0488] | 0.6000 | skeleton | llm-corrected |
| es-CO-x-santande | spain_romance_tts | 20 | 0.0917‡ | - | - | - | - | - | - | [0.0702, 0.1142] | 0.0500 | stub | llm-corrected |
| es-CO-x-valluno | spain_romance_tts | 20 | 0.1163‡ | - | - | - | - | - | - | [0.0936, 0.1380] | 0.0500 | stub | llm-corrected |
| es-CR | spain_romance_tts | 20 | 0.1460‡ | - | - | - | - | - | - | [0.1204, 0.1720] | 0.0000 | skeleton | llm-corrected |
| es-CU | spain_romance_tts | 20 | 0.0223‡ | - | - | - | - | - | - | [0.0122, 0.0323] | 0.4500 | research | llm-corrected |
| es-DO | spain_romance_tts | 20 | 0.0643‡ | - | - | - | - | - | - | [0.0511, 0.0804] | 0.0000 | research | llm-corrected |
| es-EC | spain_romance_tts | 20 | 0.0438‡ | - | - | - | - | - | - | [0.0298, 0.0581] | 0.2000 | skeleton | llm-corrected |
| es-EC-x-andino | spain_romance_tts | 20 | 0.0343‡ | - | - | - | - | - | - | [0.0225, 0.0471] | 0.2500 | stub | llm-corrected |
| es-EC-x-costa | spain_romance_tts | 20 | 0.0201‡ | - | - | - | - | - | - | [0.0107, 0.0306] | 0.5000 | stub | llm-corrected |
| es-ES | ipa_childes | 13155 | 0.0871‡ | - | - | 0.0814 | 0.0793 | 0.5844 | 0.5926 | [0.0851, 0.0891] | 0.5660 | research | epitran-derived |
| es-ES | ipadict | 595896 | 0.0092 | 0.9969 | - | 0.0081 | 0.0081 | 0.9211 | 0.9211 | [0.0091, 0.0093] | 0.9085 | research | machine-generated |
| es-ES | primary_sources | 41 | 0.0232 | 1.0000 | - | 0.0232 | 0.0232 | 0.9024 | 0.9024 | [0.0041, 0.0496] | 0.9024 | research | expert-human |
| es-ES | spain_romance_tts | 20 | 0.0029‡ | - | - | - | - | - | - | [0.0000, 0.0073] | 0.9000 | research | llm-corrected |
| es-ES-x-andalusi-e | spain_romance_tts | 20 | 0.0991‡ | - | - | - | - | - | - | [0.0704, 0.1320] | 0.1500 | research | llm-corrected |
| es-ES-x-andalusi-w | spain_romance_tts | 20 | 0.0504‡ | - | - | - | - | - | - | [0.0368, 0.0647] | 0.1500 | research | llm-corrected |
| es-ES-x-canarias | spain_romance_tts | 20 | 0.0000‡ | - | - | - | - | - | - | [0.0000, 0.0000] | 1.0000 | research | llm-corrected |
| es-ES-x-cantabri | spain_romance_tts | 20 | 0.0270‡ | - | - | - | - | - | - | [0.0136, 0.0404] | 0.5000 | research | llm-corrected |
| es-ES-x-extremad | spain_romance_tts | 20 | 0.0052‡ | - | - | - | - | - | - | [0.0000, 0.0107] | 0.8500 | research | llm-corrected |
| es-ES-x-medieval | spain_romance_tts | 20 | 0.0438‡ | - | - | - | - | - | - | [0.0238, 0.0632] | 0.4000 | research | llm-corrected |
| es-ES-x-murcia | spain_romance_tts | 20 | 0.0849‡ | - | - | - | - | - | - | [0.0563, 0.1154] | 0.2500 | research | llm-corrected |
| es-GQ | spain_romance_tts | 20 | 0.0743‡ | - | - | - | - | - | - | [0.0565, 0.0912] | 0.1000 | skeleton | llm-corrected |
| es-GT | spain_romance_tts | 20 | 0.0797‡ | - | - | - | - | - | - | [0.0587, 0.0985] | 0.1000 | skeleton | llm-corrected |
| es-HN | spain_romance_tts | 20 | 0.0829‡ | - | - | - | - | - | - | [0.0667, 0.0974] | 0.0500 | stub | llm-corrected |
| es-MX | ipadict | 595885 | 0.0127 | 0.9969 | - | 0.0116 | 0.0116 | 0.8826 | 0.8826 | [0.0126, 0.0128] | 0.8709 | research | machine-generated |
| es-MX | spain_romance_tts | 20 | 0.0167‡ | - | - | - | - | - | - | [0.0091, 0.0245] | 0.5000 | research | llm-corrected |
| es-MX-x-costa | spain_romance_tts | 20 | 0.0214‡ | - | - | - | - | - | - | [0.0103, 0.0329] | 0.5500 | research | llm-corrected |
| es-MX-x-norte | spain_romance_tts | 20 | 0.0105‡ | - | - | - | - | - | - | [0.0031, 0.0206] | 0.7500 | stub | llm-corrected |
| es-MX-x-yucatan | spain_romance_tts | 20 | 0.0092‡ | - | - | - | - | - | - | [0.0012, 0.0196] | 0.8000 | research | llm-corrected |
| es-NI | spain_romance_tts | 20 | 0.0189‡ | - | - | - | - | - | - | [0.0094, 0.0291] | 0.5000 | research | llm-corrected |
| es-PA | spain_romance_tts | 20 | 0.0986‡ | - | - | - | - | - | - | [0.0799, 0.1196] | 0.0000 | research | llm-corrected |
| es-PE | spain_romance_tts | 20 | 0.0866‡ | - | - | - | - | - | - | [0.0619, 0.1143] | 0.0500 | skeleton | llm-corrected |
| es-PE-x-amazonia | spain_romance_tts | 20 | 0.0718‡ | - | - | - | - | - | - | [0.0549, 0.0920] | 0.0500 | stub | llm-corrected |
| es-PE-x-andino | spain_romance_tts | 20 | 0.1037‡ | - | - | - | - | - | - | [0.0868, 0.1209] | 0.0000 | stub | llm-corrected |
| es-PE-x-lima | spain_romance_tts | 20 | 0.0102‡ | - | - | - | - | - | - | [0.0042, 0.0167] | 0.6500 | skeleton | llm-corrected |
| es-PR | spain_romance_tts | 20 | 0.0684‡ | - | - | - | - | - | - | [0.0519, 0.0849] | 0.0500 | research | llm-corrected |
| es-PY | spain_romance_tts | 20 | 0.0400‡ | - | - | - | - | - | - | [0.0244, 0.0581] | 0.3500 | skeleton | llm-corrected |
| es-SV | spain_romance_tts | 20 | 0.0248‡ | - | - | - | - | - | - | [0.0124, 0.0389] | 0.5500 | stub | llm-corrected |
| es-UY | spain_romance_tts | 20 | 0.0660‡ | - | - | - | - | - | - | [0.0509, 0.0799] | 0.1000 | skeleton | llm-corrected |
| es-VE | spain_romance_tts | 20 | 0.0305‡ | - | - | - | - | - | - | [0.0199, 0.0419] | 0.3000 | research | llm-corrected |
| es-VE-x-andino | spain_romance_tts | 20 | 0.0768‡ | - | - | - | - | - | - | [0.0643, 0.0895] | 0.0000 | stub | llm-corrected |
| es-VE-x-llanero | spain_romance_tts | 20 | 0.0909‡ | - | - | - | - | - | - | [0.0741, 0.1076] | 0.0000 | stub | llm-corrected |
| es-VE-x-zulia | spain_romance_tts | 20 | 0.0622‡ | - | - | - | - | - | - | [0.0454, 0.0782] | 0.1000 | stub | llm-corrected |
| ess | northeuralex | 814 | 0.1074 | - | - | 0.1074 | 0.1074 | 0.4730 | 0.4730 | [0.0980, 0.1162] | 0.4730 | research | lexicon-derived |
| et | ipa_childes | 11040 | 0.2769‡ | - | - | 0.2194 | 0.2119 | 0.1951 | 0.2024 | [0.2735, 0.2803] | 0.1369 | research | espeak-derived |
| et | vox_communis | 35140 | 0.2121‡ | - | - | 0.1593 | 0.1491 | 0.1869 | 0.2026 | [0.2103, 0.2139] | 0.1141 | research | epitran-derived |
| et | wikipron | 2763 | 0.1587 | - | - | 0.1177 | 0.1144 | 0.3815 | 0.3815 | [0.1528, 0.1653] | 0.3815 | research | crowd-scraped |
| ett | wikipron | 207 | 0.1444 | - | - | 0.1444 | 0.1444 | 0.5217 | 0.5217 | [0.1207, 0.1707] | 0.5217 | research | crowd-scraped |
| eu | hitz_basque_ipa | 3113 | 0.0984 | 0.8677 | - | 0.0981 | 0.0981 | 0.4616 | 0.4616 | [0.0944, 0.1022] | 0.4600 | research | machine-generated |
| eu | ipa_childes | 3969 | 0.0821‡ | - | - | 0.0820 | 0.0820 | 0.6130 | 0.6130 | [0.0783, 0.0860] | 0.6127 | research | espeak-derived |
| eu | spain_romance_tts | 26 | 0.0436‡ | - | - | - | - | - | - | [0.0238, 0.0652] | 0.5000 | research | llm-corrected |
| eu | vox_communis | 63415 | 0.0429‡ | - | - | 0.0395 | 0.0395 | 0.6841 | 0.6841 | [0.0423, 0.0434] | 0.6617 | research | epitran-derived |
| eu | wikipron | 12008 | 0.0546 | - | - | 0.0545 | 0.0545 | 0.6084 | 0.6084 | [0.0531, 0.0562] | 0.6081 | research | crowd-scraped |
| eu-biscayan | spain_romance_tts | 20 | 0.0935‡ | - | - | - | - | - | - | [0.0641, 0.1247] | 0.1000 | research | llm-corrected |
| eu-x-gipuzkoa | spain_romance_tts | 20 | 0.0250‡ | - | - | - | - | - | - | [0.0129, 0.0385] | 0.5500 | research | llm-corrected |
| eu-x-lapurdi | spain_romance_tts | 20 | 0.0654‡ | - | - | - | - | - | - | [0.0447, 0.0860] | 0.1500 | research | llm-corrected |
| eu-x-nafarra-beherea | spain_romance_tts | 20 | 0.0226‡ | - | - | - | - | - | - | [0.0126, 0.0333] | 0.5000 | research | llm-corrected |
| eu-x-nafarra-garaia | spain_romance_tts | 20 | 0.1107‡ | - | - | - | - | - | - | [0.0802, 0.1416] | 0.0500 | research | llm-corrected |
| eu-x-roncal | spain_romance_tts | 20 | 0.0453‡ | - | - | - | - | - | - | [0.0317, 0.0584] | 0.2000 | research | llm-corrected |
| eu-x-zuberera | spain_romance_tts | 20 | 0.0226‡ | - | - | - | - | - | - | [0.0100, 0.0376] | 0.6000 | research | llm-corrected |
| evn | northeuralex | 1132 | 0.0970 | - | - | 0.0970 | 0.0970 | 0.5088 | 0.5088 | [0.0903, 0.1046] | 0.5088 | research | lexicon-derived |
| evn | wikipron | 145 | 0.2447 | - | - | 0.2447 | 0.2447 | 0.1241 | 0.1241 | [0.2199, 0.2686] | 0.1241 | research | crowd-scraped |
| ext | spain_romance_tts | 20 | 0.0480‡ | - | - | - | - | - | - | [0.0323, 0.0665] | 0.2500 | research | llm-corrected |
| ext-PT-x-barranco | barranquenho_dict | 1508 | 0.0566‡ | 0.9137 | - | 0.0272 | 0.0204 | 0.8329 | 0.8740 | [0.0517, 0.0616] | 0.6996 | research | llm-corrected |
| ext-PT-x-barranco | portuguese_tts | 20 | 0.0405‡ | - | - | - | - | - | - | [0.0225, 0.0596] | 0.4000 | research | llm-corrected |
| ext-PT-x-barranco | primary_sources | 10† | 0.2912‡ | - | - | 0.2352 | 0.2352 | 0.4000 | 0.4000 | n too small | 0.3000 | research | expert-human |
| fa | ipadict | 7695 | 0.2540 | - | - | 0.2309 | 0.2253 | 0.1193 | 0.1220 | [0.2505, 0.2574] | 0.1077 | research | machine-generated |
| fa | wikipron | 9279 | 0.3943 | - | - | 0.3742 | 0.3702 | 0.0177 | 0.0178 | [0.3913, 0.3974] | 0.0170 | research | crowd-scraped |
| fa-x-enp | wikipron | 9279 | 0.2381 | - | - | 0.2121 | 0.2064 | 0.1230 | 0.1258 | [0.2353, 0.2410] | 0.1024 | research | crowd-scraped |
| fax | spain_romance_tts | 20 | 0.0358‡ | - | - | - | - | - | - | [0.0168, 0.0572] | 0.5000 | research | llm-corrected |
| fax | wikipron | 655 | 0.0932 | - | - | 0.0573 | 0.0565 | 0.7023 | 0.7053 | [0.0835, 0.1027] | 0.5435 | research | crowd-scraped |
| fi | ipadict | 92836 | 0.0609 | 1.0000 | - | 0.0609 | 0.0609 | 0.5012 | 0.5012 | [0.0604, 0.0614] | 0.5012 | research | machine-generated |
| fi | vox_communis | 13324 | 0.0037‡ | - | - | 0.0037 | 0.0037 | 0.9678 | 0.9678 | [0.0033, 0.0041] | 0.9678 | research | epitran-derived |
| fi | wikipron | 168808 | 0.0184 | - | - | 0.0184 | 0.0184 | 0.8173 | 0.8173 | [0.0182, 0.0186] | 0.8171 | research | crowd-scraped |
| fo | wikipron | 2957 | 0.1674 | - | - | 0.1504 | 0.1474 | 0.4156 | 0.4231 | [0.1618, 0.1735] | 0.3842 | research | crowd-scraped |
| fpe | wikipron | 261 | 0.0301 | - | - | 0.0301 | 0.0301 | 0.8544 | 0.8544 | [0.0212, 0.0385] | 0.8544 | research | crowd-scraped |
| fr | wikipron | 85500 | 0.0507 | - | - | 0.0402 | 0.0380 | 0.7808 | 0.7874 | [0.0500, 0.0514] | 0.7563 | research | crowd-scraped |
| fr-FR | ipa_childes | 9446 | 0.0775‡ | - | - | 0.0533 | 0.0499 | 0.8083 | 0.8214 | [0.0744, 0.0811] | 0.7313 | research | espeak-derived |
| fr-FR | ipadict | 245717 | 0.0577 | - | - | 0.0469 | 0.0445 | 0.7285 | 0.7336 | [0.0572, 0.0581] | 0.7113 | research | machine-generated |
| fro | wikipron | 663 | 0.2363 | - | - | 0.2352 | 0.2352 | 0.2564 | 0.2564 | [0.2208, 0.2528] | 0.2534 | research | crowd-scraped |
| fy | vox_communis | 10681 | 0.3243‡ | - | - | 0.3036 | 0.3018 | 0.1352 | 0.1369 | [0.3204, 0.3279] | 0.1212 | research | epitran-derived |
| fy | wikipron | 1091 | 0.2182 | - | - | 0.2043 | 0.2032 | 0.3327 | 0.3355 | [0.2057, 0.2298] | 0.3071 | research | crowd-scraped |
| ga | ipa_childes | 1611 | 0.2989‡ | - | - | 0.2651 | 0.2410 | 0.1924 | 0.2216 | [0.2891, 0.3088] | 0.1620 | research | espeak-derived |
| ga | wikipron | 9616 | 0.1834 | - | - | 0.1593 | 0.1498 | 0.3716 | 0.3906 | [0.1801, 0.1871] | 0.3100 | research | crowd-scraped |
| gd | wikipron | 3719 | 0.2774 | - | - | 0.2296 | 0.2074 | 0.2740 | 0.3192 | [0.2703, 0.2843] | 0.2124 | research | crowd-scraped |
| gl-ES | spain_romance_tts | 20 | 0.0986‡ | - | - | - | - | - | - | [0.0728, 0.1294] | 0.1000 | research | llm-corrected |
| gl-ES | vox_communis | 47512 | 0.0653‡ | - | - | 0.0502 | 0.0457 | 0.6758 | 0.6979 | [0.0644, 0.0661] | 0.6082 | research | epitran-derived |
| gl-ES | wikipron | 8091 | 0.0799 | - | - | 0.0349 | 0.0283 | 0.8069 | 0.8455 | [0.0775, 0.0824] | 0.5970 | research | crowd-scraped |
| gl-ES-x-central | spain_romance_tts | 20 | 0.1143‡ | - | - | - | - | - | - | [0.0891, 0.1412] | 0.0500 | research | llm-corrected |
| gl-ES-x-eonavia | spain_romance_tts | 20 | 0.1015‡ | - | - | - | - | - | - | [0.0718, 0.1309] | 0.0500 | research | llm-corrected |
| gl-ES-x-occident | spain_romance_tts | 20 | 0.0734‡ | - | - | - | - | - | - | [0.0477, 0.1075] | 0.1000 | research | llm-corrected |
| gl-ES-x-oriental | spain_romance_tts | 20 | 0.0690‡ | - | - | - | - | - | - | [0.0438, 0.0956] | 0.2500 | research | llm-corrected |
| gl-ES-x-reintegr | spain_romance_tts | 20 | 0.1368‡ | - | - | - | - | - | - | [0.1164, 0.1581] | 0.0000 | research | llm-corrected |
| gld | northeuralex | 887 | 0.1532 | - | - | 0.1532 | 0.1532 | 0.3574 | 0.3574 | [0.1439, 0.1627] | 0.3574 | research | lexicon-derived |
| gmh | wikipron | 1516 | 0.1022 | - | - | 0.0997 | 0.0994 | 0.4769 | 0.4769 | [0.0965, 0.1078] | 0.4769 | research | crowd-scraped |
| gmh | wikipron_restored | 380 | 0.2807 | - | - | 0.2807 | 0.2807 | 0.0026 | 0.0026 | [0.2698, 0.2914] | 0.0026 | research | crowd-scraped |
| gml | wikipron | 143 | 0.2771 | - | - | 0.2727 | 0.2717 | 0.1189 | 0.1189 | [0.2499, 0.3062] | 0.1189 | research | crowd-scraped |
| gn | vox_communis | 4264 | 0.1675‡ | - | - | 0.1393 | 0.1372 | 0.4294 | 0.4379 | [0.1629, 0.1719] | 0.3208 | research | epitran-derived |
| gn | wikipron | 347 | 0.1458 | - | - | 0.0819 | 0.0819 | 0.6254 | 0.6254 | [0.1270, 0.1660] | 0.4986 | research | crowd-scraped |
| got | wikipron | 1816 | 0.0667 | - | - | 0.0221 | 0.0143 | 0.8409 | 0.9009 | [0.0625, 0.0710] | 0.5677 | research | crowd-scraped |
| grc | wikipron | 58093 | 0.1456 | - | - | 0.1456 | 0.1456 | 0.2491 | 0.2491 | [0.1445, 0.1467] | 0.2491 | research | crowd-scraped |
| gu | wikipron | 4082 | 0.1842 | - | - | 0.1840 | 0.1839 | 0.3025 | 0.3028 | [0.1793, 0.1893] | 0.3025 | research | crowd-scraped |
| gul | wikipron | 207 | 0.3341 | - | - | 0.3341 | 0.3341 | 0.2367 | 0.2367 | [0.2999, 0.3684] | 0.2367 | research | crowd-scraped |
| gur | wikipron | 111 | 0.2968 | - | - | 0.2968 | 0.2968 | 0.3063 | 0.3063 | [0.2518, 0.3524] | 0.3063 | research | crowd-scraped |
| guw | wikipron | 595 | 0.4311 | - | - | 0.4148 | 0.4120 | 0.0034 | 0.0034 | [0.4204, 0.4425] | 0.0034 | research | crowd-scraped |
| gv | wikipron | 690 | 0.2460 | - | - | 0.2309 | 0.2259 | 0.3362 | 0.3435 | [0.2310, 0.2614] | 0.3246 | research | crowd-scraped |
| gwc | wikipron | 165 | 0.4170 | - | 0.2626 (tone) | 0.3937 | 0.3782 | 0.0242 | 0.0242 | [0.3908, 0.4438] | 0.0242 | research | crowd-scraped |
| gwd | wold | 976 | 0.0385 | - | - | 0.0385 | 0.0385 | 0.8053 | 0.8053 | [0.0327, 0.0445] | 0.8053 | research | lexicon-derived |
| ha | vox_communis | 3719 | 0.1130‡ | - | - | 0.0427 | 0.0336 | 0.7768 | 0.8209 | [0.1085, 0.1179] | 0.4937 | research | epitran-derived |
| ha | wikipron | 1857 | 0.5340 | - | 0.0223† (tone+length) | 0.5179 | 0.5167 | 0.0022 | 0.0022 | [0.5282, 0.5394] | 0.0022 | research | crowd-scraped |
| haw | wikipron | 2145 | 0.0127 | - | - | 0.0127 | 0.0127 | 0.9562 | 0.9562 | [0.0097, 0.0159] | 0.9562 | research | crowd-scraped |
| he | primary_sources | 33 | 0.1929 | - | - | 0.0222 | 0.0222 | 0.9091 | 0.9091 | [0.1328, 0.2495] | 0.3636 | research | expert-human |
| he | wikipron | 2872 | 0.3554 | - | - | 0.3105 | 0.2942 | 0.0665 | 0.0763 | [0.3500, 0.3611] | 0.0380 | research | crowd-scraped |
| he | wikipron_restored | 1821 | 0.0741 | - | - | 0.0331 | 0.0279 | 0.8364 | 0.8638 | [0.0686, 0.0793] | 0.6551 | research | crowd-scraped |
| hi | vox_communis | 12478 | 0.2754‡ | - | - | 0.2750 | 0.2750 | 0.1330 | 0.1330 | [0.2722, 0.2786] | 0.1329 | research | epitran-derived |
| hi | wikipron | 30376 | 0.1203 | - | - | 0.1203 | 0.1203 | 0.3061 | 0.3061 | [0.1192, 0.1215] | 0.3061 | research | crowd-scraped |
| hil | wikipron | 466 | 0.0966 | - | - | 0.0966 | 0.0966 | 0.5343 | 0.5343 | [0.0856, 0.1084] | 0.5343 | research | crowd-scraped |
| hr | ipa_childes | 4769 | 0.2066‡ | - | - | 0.2066 | 0.2066 | 0.2772 | 0.2772 | [0.2012, 0.2114] | 0.2772 | research | epitran-derived |
| hr | wikipron | 26469 | 0.3000 | - | 0.1733† (four-way pitch-accent diacritics (rising/falling x long/short) + vowel-length mark) | 0.2979 | 0.2979 | 0.0055 | 0.0055 | [0.2985, 0.3015] | 0.0050 | research | crowd-scraped |
| hrx | wikipron | 2002 | 0.0821 | - | - | 0.0700 | 0.0643 | 0.6913 | 0.7148 | [0.0765, 0.0882] | 0.6429 | research | crowd-scraped |
| hsb | vox_communis | 5802 | 0.3177‡ | - | - | 0.3102 | 0.3102 | 0.1015 | 0.1015 | [0.3133, 0.3220] | 0.0907 | research | epitran-derived |
| hsb | wikipron | 1126 | 0.2186 | - | - | 0.2034 | 0.2034 | 0.2806 | 0.2806 | [0.2063, 0.2302] | 0.2629 | research | crowd-scraped |
| ht | wikipron | 1691 | 0.0302 | - | - | 0.0302 | 0.0302 | 0.8669 | 0.8669 | [0.0262, 0.0341] | 0.8669 | research | crowd-scraped |
| hts | wikipron | 329 | 0.0224 | - | - | 0.0224 | 0.0224 | 0.9240 | 0.9240 | [0.0124, 0.0345] | 0.9240 | research | crowd-scraped |
| hu | ipa_childes | 4776 | 0.0996‡ | - | - | 0.0987 | 0.0987 | 0.5519 | 0.5519 | [0.0960, 0.1036] | 0.5496 | research | epitran-derived |
| hu | vox_communis | 74549 | 0.0758‡ | - | - | 0.0753 | 0.0753 | 0.5284 | 0.5284 | [0.0750, 0.0765] | 0.5268 | research | epitran-derived |
| huu | wikipron | 437 | 0.0350 | - | - | 0.0350 | 0.0350 | 0.8101 | 0.8101 | [0.0278, 0.0433] | 0.8101 | research | crowd-scraped |
| hy | vox_communis | 26671 | 0.0465‡ | - | - | 0.0447 | 0.0447 | 0.6720 | 0.6720 | [0.0455, 0.0475] | 0.6720 | research | epitran-derived |
| hy | wikipron | 17704 | 0.1027 | - | - | 0.1025 | 0.1025 | 0.4683 | 0.4683 | [0.1010, 0.1046] | 0.4681 | research | crowd-scraped |
| hyw | wikipron | 17009 | 0.2709 | - | - | 0.2708 | 0.2708 | 0.1333 | 0.1333 | [0.2685, 0.2735] | 0.1332 | research | crowd-scraped |
| ia | wikipron | 443 | 0.0646 | - | - | 0.0557 | 0.0557 | 0.7223 | 0.7223 | [0.0544, 0.0748] | 0.6727 | research | crowd-scraped |
| iba | wikipron | 571 | 0.1655 | - | - | 0.1151 | 0.1096 | 0.5184 | 0.5394 | [0.1534, 0.1780] | 0.3538 | research | crowd-scraped |
| id | ipa_childes | 9646 | 0.1223‡ | - | - | 0.0485 | 0.0347 | 0.7275 | 0.7918 | [0.1197, 0.1248] | 0.4566 | research | epitran-derived |
| id | vox_communis | 13518 | 0.1312‡ | - | - | 0.0557 | 0.0413 | 0.6572 | 0.7354 | [0.1292, 0.1333] | 0.3449 | research | epitran-derived |
| id | wikipron | 17965 | 0.1114 | - | - | 0.0630 | 0.0561 | 0.6921 | 0.7362 | [0.1095, 0.1135] | 0.4582 | research | crowd-scraped |
| ilo | wikipron | 931 | 0.1272 | - | - | 0.1155 | 0.1152 | 0.4834 | 0.4834 | [0.1186, 0.1365] | 0.4501 | research | crowd-scraped |
| inh | wikipron | 284 | 0.1632 | - | - | 0.1582 | 0.1582 | 0.4331 | 0.4331 | [0.1435, 0.1812] | 0.4261 | research | crowd-scraped |
| io | wikipron | 6815 | 0.0974 | - | - | 0.0974 | 0.0974 | 0.4336 | 0.4336 | [0.0949, 0.0999] | 0.4336 | research | crowd-scraped |
| irk | wold | 1117 | 0.1898 | - | - | 0.1898 | 0.1898 | 0.4002 | 0.4002 | [0.1784, 0.2008] | 0.4002 | research | lexicon-derived |
| is | ipa_childes | 4106 | 0.3397‡ | - | - | 0.2966 | 0.2907 | 0.1320 | 0.1386 | [0.3328, 0.3459] | 0.1120 | research | espeak-derived |
| is | ipadict | 60642 | 0.2354 | - | - | 0.2032 | 0.2003 | 0.1551 | 0.1580 | [0.2341, 0.2366] | 0.1117 | research | lexicon-derived |
| is | wikipron | 10093 | 0.2045 | - | - | 0.1729 | 0.1700 | 0.2515 | 0.2569 | [0.2018, 0.2075] | 0.2023 | research | crowd-scraped |
| it | vox_communis | 48570 | 0.0940‡ | - | - | 0.0735 | 0.0683 | 0.8154 | 0.8513 | [0.0910, 0.0968] | 0.6996 | research | epitran-derived |
| it | wikipron | 82278 | 0.0336 | - | - | 0.0175 | 0.0113 | 0.8670 | 0.9185 | [0.0331, 0.0341] | 0.7694 | research | crowd-scraped |
| it-IT | clips_it | 349110 | 0.0257 | 0.8382 | - | 0.0108 | 0.0073 | 0.8949 | 0.9303 | [0.0255, 0.0259] | 0.8000 | research | lexicon-unverified |
| it-IT | ipa_childes | 4583 | 0.2284‡ | - | - | 0.2032 | 0.1994 | 0.2682 | 0.2810 | [0.2231, 0.2335] | 0.2095 | research | espeak-derived |
| itl | northeuralex | 603 | 0.0540 | - | - | 0.0540 | 0.0540 | 0.7894 | 0.7894 | [0.0441, 0.0635] | 0.7894 | research | lexicon-derived |
| izh | wikipron | 7886 | 0.0092 | - | - | 0.0092 | 0.0092 | 0.9369 | 0.9369 | [0.0083, 0.0103] | 0.9369 | research | crowd-scraped |
| ja | ipadict | 115500 | 0.3276 | - | - | 0.3276 | 0.3276 | 0.2845 | 0.2845 | [0.3259, 0.3294] | 0.2845 | research | lexicon-derived |
| ja | vox_communis | 42550 | 0.4273‡ | - | - | 0.4273 | 0.4273 | 0.2000 | 0.2000 | [0.4245, 0.4305] | 0.2000 | research | epitran-derived |
| jam | ipadict | 1869 | 0.1684 | - | - | 0.1684 | 0.1684 | 0.4034 | 0.4034 | [0.1588, 0.1781] | 0.4034 | research | lexicon-derived |
| jam | wikipron | 382 | 0.2762 | - | - | 0.2762 | 0.2762 | 0.4031 | 0.4031 | [0.2446, 0.3062] | 0.4031 | research | crowd-scraped |
| jv | kaikki | 99 | 0.2286 | - | - | 0.0994 | 0.0762 | 0.6465 | 0.7475 | [0.1956, 0.2669] | 0.2424 | skeleton | crowd-scraped |
| ka | vox_communis | 79887 | 0.2337‡ | - | - | 0.2337 | 0.2337 | 0.0725 | 0.0725 | [0.2329, 0.2346] | 0.0725 | research | epitran-derived |
| kab | vox_communis | 54545 | 0.2071‡ | - | - | 0.2071 | 0.2071 | 0.1829 | 0.1829 | [0.2059, 0.2083] | 0.1829 | research | epitran-derived |
| kas | wikipron | 683 | 0.2848 | - | - | 0.2639 | 0.2636 | 0.3880 | 0.3880 | [0.2577, 0.3138] | 0.3748 | research | crowd-scraped |
| kaw | wikipron | 924 | 0.1472 | - | - | 0.1472 | 0.1472 | 0.4643 | 0.4643 | [0.1369, 0.1578] | 0.4643 | research | crowd-scraped |
| kca | northeuralex | 863 | 0.0232 | - | - | 0.0169 | 0.0169 | 0.8830 | 0.8830 | [0.0192, 0.0272] | 0.8517 | research | lexicon-derived |
| ket | northeuralex | 793 | 0.2688 | - | - | 0.2688 | 0.2688 | 0.3380 | 0.3380 | [0.2511, 0.2864] | 0.3380 | research | lexicon-derived |
| kgp | wikipron | 106 | 0.2351 | - | - | 0.2351 | 0.2351 | 0.3396 | 0.3396 | [0.1941, 0.2798] | 0.3396 | research | crowd-scraped |
| ki | wikipron | 1025 | 0.3914 | - | 0.0344† (tone+length) | 0.3896 | 0.3896 | 0.1990 | 0.1990 | [0.3770, 0.4055] | 0.1951 | research | crowd-scraped |
| kix | wikipron | 4240 | 0.0788 | - | - | 0.0788 | 0.0788 | 0.5116 | 0.5116 | [0.0754, 0.0823] | 0.5116 | research | crowd-scraped |
| kk | vox_communis | 1403 | 0.1264‡ | - | - | 0.0624 | 0.0429 | 0.6835 | 0.7598 | [0.1180, 0.1347] | 0.5552 | research | epitran-derived |
| kk | wikipron | 714 | 0.1820 | - | - | 0.1453 | 0.1434 | 0.5462 | 0.5490 | [0.1632, 0.2018] | 0.4832 | research | crowd-scraped |
| kl | wikipron | 1580 | 0.1765 | - | - | 0.1765 | 0.1765 | 0.2753 | 0.2753 | [0.1689, 0.1842] | 0.2753 | research | crowd-scraped |
| kld | wikipron | 515 | 0.0550 | - | - | 0.0550 | 0.0550 | 0.7398 | 0.7398 | [0.0470, 0.0641] | 0.7398 | research | crowd-scraped |
| klj | wikipron | 155 | 0.2995 | - | - | 0.2995 | 0.2995 | 0.2774 | 0.2774 | [0.2611, 0.3379] | 0.2774 | research | crowd-scraped |
| km | ipadict | 3261 | 0.3335 | - | - | 0.3240 | 0.3238 | 0.1518 | 0.1521 | [0.3258, 0.3419] | 0.1389 | research | lexicon-derived |
| km | wikipron | 6628 | 0.1922 | - | - | 0.1816 | 0.1810 | 0.5084 | 0.5124 | [0.1860, 0.1977] | 0.4665 | research | crowd-scraped |
| kn | wikipron | 1706 | 0.0161 | - | - | 0.0161 | 0.0161 | 0.9513 | 0.9513 | [0.0126, 0.0200] | 0.9513 | research | crowd-scraped |
| ko | ipadict | 62447 | 0.2319 | 0.0000 | - | 0.2300 | 0.2299 | 0.0864 | 0.0864 | [0.2310, 0.2329] | 0.0827 | research | crowd-scraped |
| ko | vox_communis | 6123 | 0.0728‡ | - | - | 0.0661 | 0.0660 | 0.6111 | 0.6113 | [0.0703, 0.0754] | 0.5964 | research | epitran-derived |
| koi | wikipron | 229 | 0.0920 | - | - | 0.0807 | 0.0807 | 0.6987 | 0.6987 | [0.0734, 0.1117] | 0.6550 | research | crowd-scraped |
| kok | kaikki | 830 | 0.2240 | - | - | 0.1451 | 0.1332 | 0.3735 | 0.4036 | [0.2109, 0.2379] | 0.2566 | research | crowd-scraped |
| krl | wikipron | 641 | 0.0519 | - | - | 0.0519 | 0.0519 | 0.7176 | 0.7176 | [0.0454, 0.0589] | 0.7176 | research | crowd-scraped |
| kru | wikipron | 187 | 0.1947 | - | - | 0.1947 | 0.1947 | 0.3155 | 0.3155 | [0.1693, 0.2202] | 0.3155 | research | crowd-scraped |
| ktz | wikipron | 134 | 0.3464 | - | - | 0.3464 | 0.3464 | 0.3731 | 0.3731 | [0.2862, 0.4098] | 0.3731 | research | crowd-scraped |
| ku | wikipron | 2147 | 0.1440 | - | - | 0.1440 | 0.1440 | 0.2795 | 0.2795 | [0.1389, 0.1488] | 0.2795 | research | crowd-scraped |
| kv | wikipron | 906 | 0.1570 | - | - | 0.1437 | 0.1435 | 0.5342 | 0.5364 | [0.1443, 0.1696] | 0.4912 | research | crowd-scraped |
| kw | wikipron | 602 | 0.2521 | - | - | 0.2444 | 0.2441 | 0.2326 | 0.2326 | [0.2351, 0.2689] | 0.2226 | research | crowd-scraped |
| kwk | wikipron | 116 | 0.0070 | - | - | 0.0070 | 0.0070 | 0.9655 | 0.9655 | [0.0010, 0.0160] | 0.9655 | research | crowd-scraped |
| kxd | wikipron | 318 | 0.0235 | - | - | 0.0235 | 0.0235 | 0.8962 | 0.8962 | [0.0157, 0.0331] | 0.8962 | research | crowd-scraped |
| ky | vox_communis | 10611 | 0.1915‡ | - | - | 0.1654 | 0.1565 | 0.2474 | 0.3057 | [0.1891, 0.1939] | 0.1642 | research | epitran-derived |
| ky | wikipron | 867 | 0.2217 | - | - | 0.2211 | 0.2211 | 0.3230 | 0.3230 | [0.2079, 0.2342] | 0.3195 | research | crowd-scraped |
| lad | spain_romance_tts | 20 | 0.0399‡ | - | - | - | - | - | - | [0.0253, 0.0545] | 0.3500 | research | llm-corrected |
| lad | wikipron | 131 | 0.1397 | - | - | 0.1108 | 0.1093 | 0.5420 | 0.5496 | [0.1139, 0.1675] | 0.4427 | research | crowd-scraped |
| lb | wikipron | 3893 | 0.2412 | - | - | 0.2320 | 0.2315 | 0.2661 | 0.2669 | [0.2346, 0.2473] | 0.2510 | research | crowd-scraped |
| lbe | northeuralex | 1048 | 0.0387 | - | - | 0.0387 | 0.0387 | 0.8340 | 0.8340 | [0.0327, 0.0448] | 0.8340 | research | lexicon-derived |
| lez | northeuralex | 969 | 0.1329 | - | - | 0.0528 | 0.0384 | 0.7606 | 0.8266 | [0.1213, 0.1451] | 0.5294 | research | lexicon-derived |
| lg | vox_communis | 103344 | 0.1107‡ | - | - | 0.1107 | 0.1107 | 0.3384 | 0.3384 | [0.1101, 0.1113] | 0.3384 | research | epitran-derived |
| li | wikipron | 987 | 0.3099 | - | - | 0.2712 | 0.2569 | 0.1925 | 0.2016 | [0.2971, 0.3224] | 0.1621 | research | crowd-scraped |
| lij | vox_communis | 3416 | 0.0844‡ | - | - | 0.0821 | 0.0821 | 0.5928 | 0.5928 | [0.0805, 0.0881] | 0.5887 | research | epitran-derived |
| lij | wikipron | 817 | 0.1157 | - | - | 0.1115 | 0.1115 | 0.4884 | 0.4884 | [0.1053, 0.1258] | 0.4847 | research | crowd-scraped |
| liv | northeuralex | 1042 | 0.0752 | - | - | 0.0712 | 0.0712 | 0.6823 | 0.6823 | [0.0673, 0.0834] | 0.6823 | research | lexicon-derived |
| liv | wikipron | 2480 | 0.1173 | - | - | 0.1048 | 0.1047 | 0.5698 | 0.5698 | [0.1104, 0.1237] | 0.5242 | research | crowd-scraped |
| lmo | wikipron | 406 | 0.2892 | - | - | 0.2377 | 0.2311 | 0.3079 | 0.3177 | [0.2665, 0.3123] | 0.2463 | research | crowd-scraped |
| lmy | wikipron | 129 | 0.1695 | - | - | 0.1695 | 0.1695 | 0.2558 | 0.2558 | [0.1472, 0.1918] | 0.2558 | research | crowd-scraped |
| lo | kaikki | 2308 | 0.3571 | - | - | 0.3571 | 0.3571 | 0.0000 | 0.0000 | [0.3535, 0.3610] | 0.0000 | research | crowd-scraped |
| lou | wikipron | 262 | 0.1953 | - | - | 0.1953 | 0.1953 | 0.5115 | 0.5115 | [0.1673, 0.2239] | 0.5115 | research | crowd-scraped |
| lsi | wikipron | 96 | 0.4222 | - | - | 0.4212 | 0.4212 | 0.0000 | 0.0000 | [0.4044, 0.4394] | 0.0000 | research | crowd-scraped |
| lt | vox_communis | 28971 | 0.2706‡ | - | - | 0.2705 | 0.2705 | 0.0530 | 0.0530 | [0.2689, 0.2723] | 0.0529 | research | epitran-derived |
| lt | wikipron | 440 | 0.2640 | - | - | 0.2640 | 0.2640 | 0.1477 | 0.1477 | [0.2479, 0.2819] | 0.1477 | research | crowd-scraped |
| lut | wikipron | 135 | 0.2259 | - | - | 0.2259 | 0.2259 | 0.2444 | 0.2444 | [0.1936, 0.2619] | 0.2444 | research | crowd-scraped |
| lv | northeuralex | 1213 | 0.1901 | - | - | 0.1901 | 0.1901 | 0.2383 | 0.2383 | [0.1821, 0.1984] | 0.2383 | research | lexicon-derived |
| lzz | wikipron | 262 | 0.2017 | - | - | 0.2017 | 0.2017 | 0.2557 | 0.2557 | [0.1834, 0.2217] | 0.2557 | research | crowd-scraped |
| mak | wikipron | 832 | 0.0194 | - | - | 0.0194 | 0.0194 | 0.8918 | 0.8918 | [0.0153, 0.0237] | 0.8918 | research | crowd-scraped |
| mch | wikipron | 1746 | 0.1200 | - | - | 0.1200 | 0.1200 | 0.3585 | 0.3585 | [0.1149, 0.1252] | 0.3585 | research | crowd-scraped |
| mcm | primary_sources | 33 | 0.1146 | 0.9565 | - | 0.0500 | 0.0500 | 0.8182 | 0.8182 | [0.0712, 0.1636] | 0.5758 | research | expert-human |
| mdf | wikipron | 330 | 0.2112 | - | - | 0.2112 | 0.2112 | 0.2697 | 0.2697 | [0.1932, 0.2295] | 0.2697 | research | crowd-scraped |
| mdh | wikipron | 205 | 0.0793 | - | - | 0.0793 | 0.0793 | 0.6146 | 0.6146 | [0.0646, 0.0942] | 0.6146 | research | crowd-scraped |
| mey-MR | arabic_tts | 20 | 0.1633‡ | - | - | - | - | - | - | [0.1355, 0.1926] | 0.0000 | research | llm-corrected |
| mey-MR | gold20_arabic | 20 | 0.1673‡ | - | - | - | - | - | - | [0.1414, 0.1949] | 0.0000 | research | llm-corrected |
| mey-MR | primary_sources | 14† | 0.3988‡ | - | - | 0.2651 | 0.2509 | 0.2857 | 0.2857 | n too small | 0.2143 | research | expert-human |
| mfe | wikipron | 206 | 0.1238 | - | - | 0.1238 | 0.1238 | 0.5485 | 0.5485 | [0.1000, 0.1488] | 0.5485 | research | crowd-scraped |
| mga | wikipron | 328 | 0.0594 | - | - | 0.0482 | 0.0458 | 0.7104 | 0.7195 | [0.0489, 0.0697] | 0.6738 | research | crowd-scraped |
| mh | wikipron | 947 | 0.1182 | - | - | 0.0865 | 0.0796 | 0.4762 | 0.5026 | [0.1083, 0.1281] | 0.4002 | research | crowd-scraped |
| mhr | northeuralex | 992 | 0.1736 | - | - | 0.1536 | 0.1509 | 0.1391 | 0.1391 | [0.1670, 0.1807] | 0.1280 | research | lexicon-derived |
| mi | wikipron | 1003 | 0.0719 | - | - | 0.0719 | 0.0719 | 0.6401 | 0.6401 | [0.0650, 0.0785] | 0.6401 | research | crowd-scraped |
| mic | wikipron | 203 | 0.1114 | - | - | 0.1114 | 0.1114 | 0.3547 | 0.3547 | [0.0978, 0.1271] | 0.3547 | research | crowd-scraped |
| mk | vox_communis | 10750 | 0.0221‡ | - | - | 0.0221 | 0.0221 | 0.8439 | 0.8439 | [0.0211, 0.0231] | 0.8439 | research | epitran-derived |
| ml | vox_communis | 6464 | 0.1468‡ | - | - | 0.1468 | 0.1468 | 0.1682 | 0.1682 | [0.1441, 0.1496] | 0.1682 | research | epitran-derived |
| ml | wikipron | 9464 | 0.2623 | - | - | 0.2606 | 0.2606 | 0.0817 | 0.0817 | [0.2594, 0.2654] | 0.0816 | research | crowd-scraped |
| mn | vox_communis | 15592 | 0.2077‡ | - | - | 0.1617 | 0.1593 | 0.2758 | 0.2830 | [0.2052, 0.2100] | 0.1840 | research | epitran-derived |
| mn | wikipron | 3528 | 0.1557 | - | - | 0.1511 | 0.1508 | 0.3311 | 0.3325 | [0.1503, 0.1610] | 0.3245 | research | crowd-scraped |
| mnc | northeuralex | 1205 | 0.1411 | - | - | 0.1411 | 0.1411 | 0.3560 | 0.3560 | [0.1334, 0.1498] | 0.3560 | research | lexicon-derived |
| mns | northeuralex | 992 | 0.1024 | - | - | 0.0732 | 0.0725 | 0.4698 | 0.4698 | [0.0957, 0.1091] | 0.4597 | research | lexicon-derived |
| mqs | wikipron | 790 | 0.0495 | - | - | 0.0495 | 0.0495 | 0.7823 | 0.7823 | [0.0431, 0.0565] | 0.7823 | research | crowd-scraped |
| mr | vox_communis | 16938 | 0.3064‡ | - | - | 0.3058 | 0.3058 | 0.0436 | 0.0436 | [0.3045, 0.3085] | 0.0436 | research | epitran-derived |
| mr | wikipron | 4267 | 0.0532 | - | - | 0.0453 | 0.0453 | 0.7164 | 0.7167 | [0.0505, 0.0558] | 0.6911 | research | crowd-scraped |
| mrj | northeuralex | 1018 | 0.0075 | - | - | 0.0075 | 0.0075 | 0.9548 | 0.9548 | [0.0054, 0.0100] | 0.9548 | research | lexicon-derived |
| ms | ipadict | 28215 | 0.1305 | - | - | 0.0558 | 0.0441 | 0.6437 | 0.7225 | [0.1292, 0.1318] | 0.2999 | research | machine-generated |
| ms | wikipron | 4887 | 0.0967 | - | - | 0.0378 | 0.0303 | 0.8207 | 0.8709 | [0.0930, 0.1005] | 0.5267 | research | crowd-scraped |
| mt | vox_communis | 8399 | 0.3056‡ | - | - | 0.3056 | 0.3056 | 0.0387 | 0.0387 | [0.3025, 0.3084] | 0.0387 | research | epitran-derived |
| mt | wikipron | 15836 | 0.2314 | - | - | 0.2314 | 0.2314 | 0.1570 | 0.1570 | [0.2289, 0.2340] | 0.1570 | research | crowd-scraped |
| mtq | wikipron | 194 | 0.3412 | - | - | 0.3412 | 0.3412 | 0.0000 | 0.0000 | [0.3235, 0.3613] | 0.0000 | research | crowd-scraped |
| mwl | mirandese_dict | 990 | 0.0852‡ | 0.9850 | - | 0.0554 | 0.0468 | 0.7566 | 0.7869 | [0.0751, 0.0952] | 0.6788 | research | llm-corrected |
| mwl | mirandese_g2p | 205 | 0.1278 | 0.9649 | - | 0.1125 | 0.1088 | 0.5171 | 0.5366 | [0.1086, 0.1480] | 0.4585 | research | expert-human |
| mwl | portuguese_tts | 20 | 0.0744‡ | - | - | - | - | - | - | [0.0520, 0.0980] | 0.1500 | research | llm-corrected |
| mwl-x-ifanes | mirandese_dict | 4† | 0.2500‡ | - | - | 0.2500 | 0.2500 | 0.7500 | 0.7500 | n too small | 0.7500 | research | llm-corrected |
| mwl-x-ifanes | mirandese_g2p | 2† | 0.5000‡ | - | - | 0.5000 | 0.5000 | 0.0000 | 0.0000 | n too small | 0.0000 | research | expert-human |
| mwl-x-ifanes | portuguese_tts | 20 | 0.1778‡ | - | - | - | - | - | - | [0.1360, 0.2226] | 0.0000 | research | llm-corrected |
| mwl-x-sendim | mirandese_dict | 79 | 0.1060‡ | 0.9863 | - | 0.0884 | 0.0868 | 0.6582 | 0.6582 | [0.0747, 0.1408] | 0.6076 | research | llm-corrected |
| mwl-x-sendim | mirandese_g2p | 11† | 0.3561‡ | - | - | 0.3561 | 0.3561 | 0.2727 | 0.2727 | n too small | 0.2727 | research | expert-human |
| mwl-x-sendim | portuguese_tts | 20 | 0.1035‡ | - | - | - | - | - | - | [0.0765, 0.1325] | 0.0000 | research | llm-corrected |
| mww | wikipron | 489 | 0.0107 | - | - | 0.0107 | 0.0107 | 0.9611 | 0.9611 | [0.0057, 0.0163] | 0.9611 | research | crowd-scraped |
| mxi | spain_romance_tts | 20 | 0.0432‡ | - | - | - | - | - | - | [0.0294, 0.0596] | 0.3000 | research | llm-corrected |
| my | wikipron | 7941 | 0.1926 | - | - | 0.1899 | 0.1898 | 0.4440 | 0.4440 | [0.1880, 0.1980] | 0.4381 | research | crowd-scraped |
| myv | vox_communis | 6442 | 0.0944‡ | - | - | 0.0944 | 0.0944 | 0.3890 | 0.3890 | [0.0923, 0.0965] | 0.3890 | research | epitran-derived |
| nap | wikipron | 198 | 0.2792 | - | - | 0.2387 | 0.2307 | 0.1263 | 0.1263 | [0.2543, 0.3038] | 0.1162 | research | crowd-scraped |
| nb | ipa_childes | 3176 | 0.3455‡ | - | - | 0.2867 | 0.2804 | 0.1751 | 0.1814 | [0.3375, 0.3537] | 0.1439 | research | espeak-derived |
| nb | ipadict | 10169 | 0.2911 | 0.6357 | 0.2096† (vowel length + consonant gemination) | 0.2383 | 0.2272 | 0.1833 | 0.1947 | [0.2872, 0.2946] | 0.1462 | research | machine-generated |
| nb | wikipron | 2725 | 0.3569 | - | 0.2995 (vowel length + consonant gemination + toneme) | 0.2945 | 0.2851 | 0.1622 | 0.1699 | [0.3483, 0.3656] | 0.1383 | research | crowd-scraped |
| nci | wikipron | 839 | 0.1198 | - | - | 0.1197 | 0.1197 | 0.2896 | 0.2896 | [0.1136, 0.1271] | 0.2896 | research | crowd-scraped |
| nds | wikipron | 308 | 0.2231 | - | - | 0.1674 | 0.1503 | 0.5065 | 0.5292 | [0.1979, 0.2538] | 0.4091 | research | crowd-scraped |
| ne | kaikki | 2052 | 0.1153 | - | - | 0.1140 | 0.1140 | 0.5312 | 0.5312 | [0.1084, 0.1221] | 0.5297 | research | crowd-scraped |
| new | wikipron | 416 | 0.0282 | - | - | 0.0282 | 0.0282 | 0.8558 | 0.8558 | [0.0185, 0.0402] | 0.8558 | research | crowd-scraped |
| ngh | wikipron | 263 | 0.2616 | - | - | 0.2616 | 0.2616 | 0.2966 | 0.2966 | [0.2316, 0.2880] | 0.2966 | skeleton | crowd-scraped |
| nhg | wikipron | 295 | 0.2367 | - | - | 0.2367 | 0.2367 | 0.1898 | 0.1898 | [0.2162, 0.2574] | 0.1898 | research | crowd-scraped |
| nhx | wikipron | 145 | 0.1852 | - | - | 0.1852 | 0.1852 | 0.2345 | 0.2345 | [0.1635, 0.2060] | 0.2345 | research | crowd-scraped |
| nio | northeuralex | 1024 | 0.0972 | - | - | 0.0887 | 0.0886 | 0.4834 | 0.4834 | [0.0901, 0.1038] | 0.4678 | research | lexicon-derived |
| niv | northeuralex | 833 | 0.0695 | - | - | 0.0695 | 0.0695 | 0.7215 | 0.7215 | [0.0606, 0.0783] | 0.7215 | research | lexicon-derived |
| niv | wikipron | 624 | 0.2246 | - | - | 0.2246 | 0.2246 | 0.3413 | 0.3413 | [0.2079, 0.2420] | 0.3413 | research | crowd-scraped |
| nl-NL | ipa_childes | 8108 | 0.2495‡ | - | - | 0.2178 | 0.2108 | 0.2849 | 0.2890 | [0.2454, 0.2540] | 0.2468 | research | espeak-derived |
| nl-NL | ipadict | 117869 | 0.2256 | 0.7597 | - | 0.2101 | 0.2024 | 0.0987 | 0.1083 | [0.2248, 0.2263] | 0.0830 | research | machine-generated |
| nl-NL | vox_communis | 25904 | 0.3784‡ | - | - | 0.3289 | 0.3137 | 0.0550 | 0.0594 | [0.3765, 0.3801] | 0.0333 | research | epitran-derived |
| nl-NL | wikipron | 45872 | 0.1587 | - | - | 0.1385 | 0.1327 | 0.2963 | 0.3089 | [0.1574, 0.1599] | 0.2501 | research | crowd-scraped |
| nmy | wikipron | 354 | 0.1091 | - | - | 0.1088 | 0.1088 | 0.5989 | 0.5989 | [0.0919, 0.1277] | 0.5989 | research | crowd-scraped |
| nn | wikipron | 3829 | 0.2596 | - | - | 0.2058 | 0.1983 | 0.3949 | 0.4074 | [0.2511, 0.2680] | 0.3249 | research | crowd-scraped |
| nn | wikipron_nor | 1093 | 0.1705 | - | - | 0.1398 | 0.1344 | 0.5517 | 0.5645 | [0.1580, 0.1829] | 0.4904 | research | crowd-scraped |
| non | wikipron | 270 | 0.2365 | - | - | 0.2213 | 0.2213 | 0.3111 | 0.3111 | [0.2127, 0.2611] | 0.2815 | research | crowd-scraped |
| nrf | wikipron | 143 | 0.2557 | - | - | 0.2120 | 0.2026 | 0.4266 | 0.4406 | [0.2097, 0.3029] | 0.3636 | research | crowd-scraped |
| nup | wikipron | 393 | 0.3979 | - | - | 0.3979 | 0.3979 | 0.1501 | 0.1501 | [0.3798, 0.4162] | 0.1501 | research | crowd-scraped |
| nv | wikipron | 989 | 0.2514 | - | - | 0.2514 | 0.2514 | 0.0940 | 0.0940 | [0.2416, 0.2612] | 0.0940 | research | crowd-scraped |
| ny | wikipron | 1564 | 0.3119 | - | 0.2604 (lexical high-tone acute diacritic) | 0.3025 | 0.3018 | 0.0959 | 0.0972 | [0.3037, 0.3212] | 0.0850 | research | crowd-scraped |
| oc | wikipron | 675 | 0.1283 | - | - | 0.0903 | 0.0818 | 0.5763 | 0.6044 | [0.1180, 0.1395] | 0.4800 | research | crowd-scraped |
| oc-x-aranes | spain_romance_tts | 20 | 0.0787‡ | - | - | - | - | - | - | [0.0522, 0.1076] | 0.1500 | research | llm-corrected |
| oji | wikipron | 136 | 0.2973 | - | - | 0.2973 | 0.2973 | 0.0662 | 0.0662 | [0.2706, 0.3263] | 0.0662 | research | crowd-scraped |
| olo | wikipron | 278 | 0.0801 | - | - | 0.0801 | 0.0801 | 0.6007 | 0.6007 | [0.0672, 0.0933] | 0.6007 | research | crowd-scraped |
| om | kaikki | 13380 | 0.1001 | 0.0000 | - | 0.1001 | 0.1001 | 0.1940 | 0.1940 | [0.0990, 0.1010] | 0.1940 | research | crowd-scraped |
| or | ipadict | 6216 | 0.1102 | - | - | 0.1102 | 0.1102 | 0.4134 | 0.4134 | [0.1072, 0.1131] | 0.4134 | research | machine-generated |
| or | vox_communis | 7918 | 0.2694‡ | - | - | 0.2694 | 0.2694 | 0.1274 | 0.1274 | [0.2655, 0.2734] | 0.1274 | research | epitran-derived |
| orv | wikipron | 609 | 0.2203 | - | - | 0.2203 | 0.2203 | 0.2660 | 0.2660 | [0.2075, 0.2330] | 0.2660 | research | crowd-scraped |
| osp | wikipron | 667 | 0.1605 | - | - | 0.1605 | 0.1605 | 0.2894 | 0.2894 | [0.1500, 0.1711] | 0.2894 | research | crowd-scraped |
| osx | wikipron | 244 | 0.2786 | - | - | 0.2664 | 0.2664 | 0.1230 | 0.1230 | [0.2603, 0.2973] | 0.1025 | research | crowd-scraped |
| ota | wikipron | 161 | 0.3536 | - | - | 0.3100 | 0.3072 | 0.1180 | 0.1180 | [0.3265, 0.3819] | 0.0807 | research | crowd-scraped |
| pa | vox_communis | 4003 | 0.4304‡ | - | - | 0.4304 | 0.4304 | 0.1137 | 0.1137 | [0.4215, 0.4384] | 0.1137 | research | epitran-derived |
| pa | wikipron | 1360 | 0.2346 | - | - | 0.2346 | 0.2346 | 0.2191 | 0.2191 | [0.2252, 0.2441] | 0.2191 | research | crowd-scraped |
| pag | wikipron | 227 | 0.1277 | - | - | 0.0998 | 0.0969 | 0.5991 | 0.6123 | [0.1073, 0.1487] | 0.5286 | research | crowd-scraped |
| pam | wikipron | 860 | 0.2861 | - | 0.0843† (glottal stop + unwritten-stress vowel quality (a/ə, i/ɪ, u/ʊ)) | 0.1802 | 0.1697 | 0.3395 | 0.3663 | [0.2622, 0.3217] | 0.1186 | research | crowd-scraped |
| pbv | wikipron | 101 | 0.3358 | - | - | 0.3358 | 0.3358 | 0.2475 | 0.2475 | [0.2867, 0.3908] | 0.2475 | research | crowd-scraped |
| pcc | wikipron | 153 | 0.0038 | - | - | 0.0038 | 0.0038 | 0.9869 | 0.9869 | [0.0000, 0.0102] | 0.9869 | research | crowd-scraped |
| pdc | wikipron | 405 | 0.2729 | - | - | 0.2308 | 0.2114 | 0.2074 | 0.2420 | [0.2563, 0.2907] | 0.1704 | research | crowd-scraped |
| phl | wikipron | 2173 | 0.2660 | - | - | 0.2660 | 0.2660 | 0.0451 | 0.0451 | [0.2609, 0.2712] | 0.0451 | research | crowd-scraped |
| pjt | wikipron | 125 | 0.0027 | - | - | 0.0027 | 0.0027 | 0.9920 | 0.9920 | [0.0000, 0.0080] | 0.9920 | research | crowd-scraped |
| pl | ipa_childes | 15523 | 0.2465‡ | - | - | 0.2382 | 0.2380 | 0.1906 | 0.1906 | [0.2434, 0.2495] | 0.1891 | research | espeak-derived |
| pl | vox_communis | 47592 | 0.0186‡ | - | - | 0.0122 | 0.0119 | 0.9042 | 0.9068 | [0.0182, 0.0191] | 0.8537 | research | epitran-derived |
| pl | wikipron | 148990 | 0.0480 | - | - | 0.0464 | 0.0463 | 0.6722 | 0.6727 | [0.0476, 0.0484] | 0.6633 | research | crowd-scraped |
| pms | wikipron | 899 | 0.1652 | - | - | 0.1295 | 0.1271 | 0.4238 | 0.4283 | [0.1556, 0.1762] | 0.3571 | research | crowd-scraped |
| pox | wikipron | 314 | 0.2538 | - | - | 0.2538 | 0.2538 | 0.1975 | 0.1975 | [0.2360, 0.2733] | 0.1975 | research | crowd-scraped |
| ppl | wikipron | 185 | 0.1322 | - | - | 0.1322 | 0.1322 | 0.4486 | 0.4486 | [0.1107, 0.1533] | 0.4486 | research | crowd-scraped |
| pqm | wikipron | 151 | 0.1759 | - | - | 0.1759 | 0.1759 | 0.1589 | 0.1589 | [0.1590, 0.1925] | 0.1589 | research | crowd-scraped |
| ps | wikipron | 1075 | 0.2453 | - | - | 0.1938 | 0.1840 | 0.3265 | 0.3433 | [0.2345, 0.2571] | 0.2558 | research | crowd-scraped |
| pt-AO | portal_lupo | 53144 | 0.2290‡ | 0.9957 | - | 0.1677 | 0.1522 | 0.2145 | 0.2635 | [0.2279, 0.2301] | 0.1063 | research | lupo-derived |
| pt-AO | portuguese_tts | 20 | 0.1800‡ | - | - | - | - | - | - | [0.1500, 0.2122] | 0.0000 | research | llm-corrected |
| pt-BR | ipa_childes | 2116 | 0.2016‡ | - | - | 0.1753 | 0.1644 | 0.3043 | 0.3370 | [0.1939, 0.2083] | 0.2637 | production | espeak-derived |
| pt-BR | ipadict | 95933 | 0.2297 | 0.9905 | - | 0.2265 | 0.2209 | 0.0501 | 0.0516 | [0.2288, 0.2306] | 0.0478 | production | machine-generated |
| pt-BR | ipadict_corrected | 95933 | 0.2297‡ | 0.9973 | - | 0.2265 | 0.2209 | 0.0501 | 0.0516 | [0.2288, 0.2306] | 0.0478 | production | machine-generated |
| pt-BR | portuguese_tts | 20 | 0.0525‡ | - | - | - | - | - | - | [0.0350, 0.0725] | 0.2000 | production | llm-corrected |
| pt-BR | portuguese_unified | 23123 | 0.1179 | 0.9910 | - | 0.1138 | 0.1081 | 0.4996 | 0.5240 | [0.1161, 0.1199] | 0.4880 | production | lexicon-derived |
| pt-BR | portuguese_unified_corrected | 23107 | 0.1170‡ | 0.9912 | - | 0.1133 | 0.1077 | 0.5003 | 0.5247 | [0.1148, 0.1189] | 0.4905 | production | lexicon-derived |
| pt-BR | primary_sources | 21 | 0.0690 | - | - | 0.0690 | 0.0690 | 0.7619 | 0.7619 | [0.0214, 0.1286] | 0.7619 | production | expert-human |
| pt-BR | vox_communis | 33958 | 0.3886‡ | - | - | 0.2978 | 0.2714 | 0.0892 | 0.1206 | [0.3868, 0.3903] | 0.0365 | production | epitran-derived |
| pt-BR | wikipron | 57897 | 0.0225 | - | - | 0.0187 | 0.0133 | 0.8934 | 0.9234 | [0.0219, 0.0232] | 0.8794 | production | crowd-scraped |
| pt-BR-x-bahia | portuguese_tts | 20 | 0.1594‡ | - | - | - | - | - | - | [0.1379, 0.1782] | 0.0000 | research | llm-corrected |
| pt-BR-x-caipira | portuguese_tts | 20 | 0.0506‡ | - | - | - | - | - | - | [0.0346, 0.0664] | 0.1500 | research | llm-corrected |
| pt-BR-x-caipira | portuguese_unified | 31 | 0.3331 | 1.0000 | - | 0.3216 | 0.3057 | 0.0000 | 0.0000 | [0.2720, 0.3877] | 0.0000 | research | crowd-scraped |
| pt-BR-x-carioca | portuguese_unified | 111 | 0.2862 | 0.9904 | - | 0.2810 | 0.2615 | 0.0180 | 0.0360 | [0.2573, 0.3188] | 0.0090 | production | crowd-scraped |
| pt-BR-x-ce | portuguese_tts | 20 | 0.1162‡ | - | - | - | - | - | - | [0.0942, 0.1395] | 0.0000 | research | llm-corrected |
| pt-BR-x-fluminen | portuguese_tts | 20 | 0.0654‡ | - | - | - | - | - | - | [0.0433, 0.0891] | 0.2000 | research | llm-corrected |
| pt-BR-x-mg | portuguese_tts | 20 | 0.1146‡ | - | - | - | - | - | - | [0.0927, 0.1364] | 0.0000 | research | llm-corrected |
| pt-BR-x-norte | portuguese_tts | 20 | 0.1397‡ | - | - | - | - | - | - | [0.1056, 0.1785] | 0.0500 | research | llm-corrected |
| pt-BR-x-pr | portuguese_tts | 20 | 0.0870‡ | - | - | - | - | - | - | [0.0611, 0.1150] | 0.1000 | research | llm-corrected |
| pt-BR-x-recife | portuguese_tts | 20 | 0.1591‡ | - | - | - | - | - | - | [0.1346, 0.1851] | 0.0000 | research | llm-corrected |
| pt-BR-x-rj | portal_lupo | 53143 | 0.1676‡ | 0.9983 | - | 0.1476 | 0.1395 | 0.2154 | 0.2425 | [0.1666, 0.1686] | 0.1411 | research | lupo-derived |
| pt-BR-x-rj | portuguese_tts | 20 | 0.0350‡ | - | - | - | - | - | - | [0.0251, 0.0451] | 0.2000 | research | llm-corrected |
| pt-BR-x-sp | portal_lupo | 53143 | 0.1747‡ | 0.9978 | - | 0.1575 | 0.1489 | 0.1829 | 0.2113 | [0.1737, 0.1758] | 0.1177 | research | lupo-derived |
| pt-BR-x-sp | portuguese_tts | 20 | 0.1263‡ | - | - | - | - | - | - | [0.0953, 0.1571] | 0.0000 | research | llm-corrected |
| pt-BR-x-sul | portuguese_tts | 20 | 0.1314‡ | - | - | - | - | - | - | [0.1016, 0.1668] | 0.0000 | research | llm-corrected |
| pt-CV | portuguese_tts | 20 | 0.2570‡ | - | - | - | - | - | - | [0.2110, 0.3066] | 0.0500 | skeleton | llm-corrected |
| pt-GW | portuguese_tts | 20 | 0.3198‡ | - | - | - | - | - | - | [0.2917, 0.3492] | 0.0000 | research | llm-corrected |
| pt-MO | portuguese_tts | 20 | 0.1146‡ | - | - | - | - | - | - | [0.0873, 0.1407] | 0.1000 | skeleton | llm-corrected |
| pt-MZ | portal_lupo | 53143 | 0.1650‡ | 0.9981 | - | 0.1420 | 0.1267 | 0.3311 | 0.3853 | [0.1637, 0.1663] | 0.2641 | research | lupo-derived |
| pt-MZ | portuguese_tts | 20 | 0.2095‡ | - | - | - | - | - | - | [0.1890, 0.2318] | 0.0000 | research | llm-corrected |
| pt-PT | ep_dialects | 30 | 0.0621 | - | - | - | - | - | - | [0.0422, 0.0835] | 0.3667 | research | expert-human |
| pt-PT | ipa_childes | 3846 | 0.2258‡ | - | - | 0.1762 | 0.1660 | 0.3755 | 0.3983 | [0.2189, 0.2327] | 0.2816 | research | espeak-derived |
| pt-PT | portuguese_tts | 20 | 0.0230‡ | - | - | - | - | - | - | [0.0113, 0.0382] | 0.5500 | research | llm-corrected |
| pt-PT | portuguese_unified | 105553 | 0.1763 | 0.9907 | - | 0.1687 | 0.1669 | 0.2328 | 0.2361 | [0.1754, 0.1772] | 0.2182 | research | lexicon-derived |
| pt-PT | portuguese_unified_corrected | 105534 | 0.1762‡ | 0.9914 | - | 0.1686 | 0.1668 | 0.2329 | 0.2362 | [0.1753, 0.1771] | 0.2182 | research | lexicon-derived |
| pt-PT | wikipron | 56979 | 0.0470 | - | - | 0.0403 | 0.0386 | 0.7414 | 0.7493 | [0.0463, 0.0478] | 0.7131 | research | crowd-scraped |
| pt-PT-x-acores | clup_dialect | 2† | 0.2989‡ | - | - | - | - | - | - | n too small | 0.0000 | research | expert-human |
| pt-PT-x-acores | ep_dialects | 29 | 0.1032 | - | - | - | - | - | - | [0.0752, 0.1314] | 0.1379 | research | expert-human |
| pt-PT-x-acores | portuguese_tts | 20 | 0.1080‡ | - | - | - | - | - | - | [0.0819, 0.1375] | 0.0000 | research | llm-corrected |
| pt-PT-x-alentejo | clup_dialect | 1† | 0.2294‡ | - | - | - | - | - | - | n too small | 0.0000 | research | expert-human |
| pt-PT-x-alentejo | ep_dialects | 30 | 0.2151 | - | - | - | - | - | - | [0.1587, 0.2757] | 0.0333 | research | expert-human |
| pt-PT-x-alentejo | portuguese_tts | 20 | 0.1162‡ | - | - | - | - | - | - | [0.0829, 0.1503] | 0.1000 | research | llm-corrected |
| pt-PT-x-alentejo | primary_sources | 5† | 0.3000‡ | - | - | 0.2333 | 0.2333 | 0.2000 | 0.2000 | n too small | 0.0000 | research | expert-human |
| pt-PT-x-alfena | clup_dialect | 1† | 0.2998‡ | - | - | - | - | - | - | n too small | 0.0000 | research | expert-human |
| pt-PT-x-alfena | portuguese_tts | 20 | 0.0486‡ | - | - | - | - | - | - | [0.0319, 0.0662] | 0.2500 | research | llm-corrected |
| pt-PT-x-algarve | clup_dialect | 3† | 0.3114‡ | - | - | - | - | - | - | n too small | 0.0000 | research | expert-human |
| pt-PT-x-algarve | ep_dialects | 30 | 0.0903 | - | - | - | - | - | - | [0.0637, 0.1187] | 0.2667 | research | expert-human |
| pt-PT-x-algarve | portuguese_tts | 20 | 0.0749‡ | - | - | - | - | - | - | [0.0560, 0.0934] | 0.0500 | research | llm-corrected |
| pt-PT-x-aveiro | clup_dialect | 6† | 0.2691‡ | - | - | - | - | - | - | n too small | 0.0000 | research | expert-human |
| pt-PT-x-aveiro | portuguese_tts | 20 | 0.0411‡ | - | - | - | - | - | - | [0.0245, 0.0580] | 0.3500 | research | llm-corrected |
| pt-PT-x-beira | clup_dialect | 8† | 0.2920‡ | - | - | - | - | - | - | n too small | 0.0000 | research | expert-human |
| pt-PT-x-beira | portuguese_tts | 20 | 0.0618‡ | - | - | - | - | - | - | [0.0438, 0.0814] | 0.1500 | research | llm-corrected |
| pt-PT-x-beira | primary_sources | 8† | 0.4149‡ | - | - | 0.4149 | 0.4149 | 0.1250 | 0.1250 | n too small | 0.1250 | research | expert-human |
| pt-PT-x-braga | portuguese_tts | 20 | 0.0549‡ | - | - | - | - | - | - | [0.0395, 0.0702] | 0.1000 | research | llm-corrected |
| pt-PT-x-coimbra | portuguese_tts | 20 | 0.0488‡ | - | - | - | - | - | - | [0.0304, 0.0667] | 0.3500 | research | llm-corrected |
| pt-PT-x-lisbon | clup_dialect | 5† | 0.2625‡ | - | - | - | - | - | - | n too small | 0.0000 | research | expert-human |
| pt-PT-x-lisbon | ep_dialects | 45 | 0.0563 | - | - | - | - | - | - | [0.0404, 0.0736] | 0.3333 | research | expert-human |
| pt-PT-x-lisbon | portal_lupo | 53145 | 0.0612‡ | 0.9985 | - | 0.0540 | 0.0522 | 0.6203 | 0.6274 | [0.0605, 0.0619] | 0.5817 | research | lupo-derived |
| pt-PT-x-lisbon | portuguese_tts | 20 | 0.0257‡ | - | - | - | - | - | - | [0.0085, 0.0455] | 0.6500 | research | llm-corrected |
| pt-PT-x-lisbon | primary_sources | 33 | 0.0288 | 1.0000 | - | 0.0288 | 0.0288 | 0.8788 | 0.8788 | [0.0061, 0.0591] | 0.8788 | research | expert-human |
| pt-PT-x-madeira | clup_dialect | 4† | 0.2943‡ | - | - | - | - | - | - | n too small | 0.0000 | research | expert-human |
| pt-PT-x-madeira | ep_dialects | 30 | 0.0717 | - | - | - | - | - | - | [0.0475, 0.1003] | 0.3667 | research | expert-human |
| pt-PT-x-madeira | portuguese_tts | 20 | 0.0643‡ | - | - | - | - | - | - | [0.0420, 0.0864] | 0.2500 | research | llm-corrected |
| pt-PT-x-medieval | portuguese_tts | 20 | 0.2720‡ | - | - | - | - | - | - | [0.2411, 0.3018] | 0.0000 | research | llm-corrected |
| pt-PT-x-minho | clup_dialect | 9† | 0.2782‡ | - | - | - | - | - | - | n too small | 0.0000 | research | expert-human |
| pt-PT-x-minho | portuguese_tts | 20 | 0.0542‡ | - | - | - | - | - | - | [0.0353, 0.0758] | 0.3000 | research | llm-corrected |
| pt-PT-x-porto | clup_dialect | 17† | 0.3923‡ | - | - | - | - | - | - | n too small | 0.0000 | research | expert-human |
| pt-PT-x-porto | ep_dialects | 40 | 0.1500 | - | - | - | - | - | - | [0.1236, 0.1764] | 0.0750 | research | expert-human |
| pt-PT-x-porto | portuguese_tts | 20 | 0.0465‡ | - | - | - | - | - | - | [0.0296, 0.0646] | 0.3000 | research | llm-corrected |
| pt-PT-x-porto | primary_sources | 5† | 0.1000‡ | - | - | 0.0667 | 0.0667 | 0.8000 | 0.8000 | n too small | 0.6000 | research | expert-human |
| pt-PT-x-sao-miguel | portuguese_tts | 20 | 0.0372‡ | - | - | - | - | - | - | [0.0204, 0.0545] | 0.4500 | research | llm-corrected |
| pt-PT-x-sao-miguel | primary_sources | 12† | 0.3917‡ | - | - | 0.3917 | 0.3917 | 0.0833 | 0.0833 | n too small | 0.0833 | research | expert-human |
| pt-PT-x-terceira | portuguese_tts | 20 | 0.0689‡ | - | - | - | - | - | - | [0.0425, 0.0961] | 0.3500 | research | llm-corrected |
| pt-PT-x-terceira | primary_sources | 10† | 0.2179‡ | - | - | 0.1369 | 0.1369 | 0.4000 | 0.4000 | n too small | 0.3000 | research | expert-human |
| pt-PT-x-tras-os-montes | clup_dialect | 6† | 0.2913‡ | - | - | - | - | - | - | n too small | 0.0000 | research | expert-human |
| pt-PT-x-tras-os-montes | portuguese_tts | 20 | 0.0733‡ | - | - | - | - | - | - | [0.0475, 0.1032] | 0.2000 | research | llm-corrected |
| pt-PT-x-viana | clup_dialect | 4† | 0.3226‡ | - | - | - | - | - | - | n too small | 0.0000 | research | expert-human |
| pt-PT-x-viana | portuguese_tts | 20 | 0.0664‡ | - | - | - | - | - | - | [0.0422, 0.0941] | 0.2000 | research | llm-corrected |
| pt-ST | portuguese_tts | 20 | 0.2796‡ | - | - | - | - | - | - | [0.2455, 0.3126] | 0.0000 | research | llm-corrected |
| pt-TL | portal_lupo | 53142 | 0.3609‡ | 0.9947 | - | 0.3366 | 0.3188 | 0.0192 | 0.0240 | [0.3597, 0.3620] | 0.0154 | research | lupo-derived |
| pt-TL | portuguese_tts | 20 | 0.1651‡ | - | - | - | - | - | - | [0.1377, 0.1948] | 0.0000 | research | llm-corrected |
| pt-UY | portuguese_tts | 20 | 0.0785‡ | - | - | - | - | - | - | [0.0561, 0.1004] | 0.1000 | research | llm-corrected |
| quz | ipa_childes | 1853 | 0.3549‡ | - | - | 0.3549 | 0.3549 | 0.0621 | 0.0621 | [0.3468, 0.3635] | 0.0621 | research | espeak-derived |
| rgn | wikipron | 261 | 0.3270 | - | - | 0.3270 | 0.3270 | 0.1226 | 0.1226 | [0.2980, 0.3591] | 0.1226 | research | crowd-scraped |
| rif | wold | 1533 | 0.0929 | - | - | 0.0929 | 0.0929 | 0.5669 | 0.5669 | [0.0867, 0.0996] | 0.5669 | research | lexicon-derived |
| ro | vox_communis | 10679 | 0.0693‡ | - | - | 0.0687 | 0.0684 | 0.5626 | 0.5636 | [0.0675, 0.0711] | 0.5608 | production | epitran-derived |
| ro | wikipron | 8977 | 0.0198 | - | - | 0.0192 | 0.0189 | 0.8852 | 0.8865 | [0.0185, 0.0213] | 0.8830 | production | crowd-scraped |
| ro-RO | ipa_childes | 2311 | 0.2644‡ | - | - | 0.2617 | 0.2616 | 0.1939 | 0.1943 | [0.2568, 0.2729] | 0.1900 | production | espeak-derived |
| ro-RO | ipadict | 72375 | 0.0359 | - | - | 0.0354 | 0.0352 | 0.7367 | 0.7376 | [0.0354, 0.0364] | 0.7344 | production | lexicon-derived |
| roa-x-galaico-pt | portuguese_tts | 20 | 0.1283‡ | - | - | - | - | - | - | [0.0894, 0.1679] | 0.0500 | research | llm-corrected |
| ru | alphacep_ru_book | 6175 | 0.2380 | 0.4936 | - | 0.1239 | 0.0835 | 0.3151 | 0.5014 | [0.2351, 0.2406] | 0.0640 | research | machine-generated |
| ru | coruss_ru | 9527 | 0.3575 | 0.5183 | - | 0.2797 | 0.2653 | 0.1477 | 0.1684 | [0.3532, 0.3616] | 0.0638 | research | expert-human |
| ru | primary_sources | 36 | 0.1867 | - | - | 0.1267 | 0.1267 | 0.5833 | 0.5833 | [0.1297, 0.2475] | 0.3611 | research | expert-human |
| ru | vox_communis | 50517 | 0.3463‡ | - | - | 0.2412 | 0.1989 | 0.1251 | 0.2154 | [0.3450, 0.3475] | 0.0235 | research | epitran-derived |
| ru | wikipron | 403870 | 0.1441 | - | - | 0.1080 | 0.1038 | 0.3693 | 0.3711 | [0.1437, 0.1445] | 0.3367 | research | crowd-scraped |
| rw | vox_communis | 381086 | 0.1388‡ | - | - | 0.1388 | 0.1388 | 0.3128 | 0.3128 | [0.1383, 0.1393] | 0.3128 | research | epitran-derived |
| sa | wikipron | 9796 | 0.0161 | - | - | 0.0161 | 0.0161 | 0.9219 | 0.9219 | [0.0148, 0.0174] | 0.9219 | research | crowd-scraped |
| sah | vox_communis | 11989 | 0.0862‡ | - | - | 0.0862 | 0.0862 | 0.6330 | 0.6330 | [0.0834, 0.0890] | 0.6330 | research | epitran-derived |
| sah | wikipron | 238 | 0.2492 | - | - | 0.2314 | 0.2308 | 0.3151 | 0.3151 | [0.2142, 0.2879] | 0.2857 | research | crowd-scraped |
| sc | wikipron | 703 | 0.0630 | - | - | 0.0462 | 0.0460 | 0.8051 | 0.8065 | [0.0545, 0.0724] | 0.7511 | research | crowd-scraped |
| sce | wikipron | 168 | 0.0640 | - | - | 0.0640 | 0.0640 | 0.7143 | 0.7143 | [0.0481, 0.0818] | 0.7143 | research | crowd-scraped |
| scn | wikipron | 1396 | 0.1944 | - | - | 0.1760 | 0.1744 | 0.3410 | 0.3431 | [0.1848, 0.2038] | 0.3266 | research | crowd-scraped |
| sdc | wikipron | 321 | 0.1865 | - | - | 0.1865 | 0.1865 | 0.3738 | 0.3738 | [0.1675, 0.2069] | 0.3738 | research | crowd-scraped |
| se | wikipron | 4125 | 0.2749 | - | - | 0.2749 | 0.2749 | 0.0742 | 0.0742 | [0.2703, 0.2795] | 0.0742 | research | crowd-scraped |
| sel | northeuralex | 886 | 0.0342 | - | - | 0.0292 | 0.0291 | 0.8149 | 0.8160 | [0.0294, 0.0394] | 0.7935 | research | lexicon-derived |
| sga | wikipron | 3700 | 0.0888 | - | - | 0.0630 | 0.0602 | 0.6832 | 0.6878 | [0.0843, 0.0934] | 0.6095 | research | crowd-scraped |
| shn | wikipron | 2604 | 0.2985 | - | 0.2547 (tone) | 0.2985 | 0.2985 | 0.0545 | 0.0545 | [0.2924, 0.3055] | 0.0545 | research | crowd-scraped |
| shu-NG | arabic_tts | 20 | 0.1248‡ | - | - | - | - | - | - | [0.0964, 0.1584] | 0.0500 | research | llm-corrected |
| shu-NG | gold20_arabic | 20 | 0.1211‡ | - | - | - | - | - | - | [0.0891, 0.1556] | 0.0500 | research | llm-corrected |
| shu-NG | primary_sources | 6† | 0.2444‡ | - | - | 0.2444 | 0.2444 | 0.5000 | 0.5000 | n too small | 0.5000 | research | expert-human |
| shu-TD | arabic_tts | 20 | 0.1220‡ | - | - | - | - | - | - | [0.1018, 0.1434] | 0.0000 | research | llm-corrected |
| shu-TD | gold20_arabic | 20 | 0.1239‡ | - | - | - | - | - | - | [0.1010, 0.1460] | 0.0000 | research | llm-corrected |
| si | wikipron | 386 | 0.1394 | - | - | 0.1269 | 0.1269 | 0.5570 | 0.5570 | [0.1208, 0.1587] | 0.5207 | research | crowd-scraped |
| sia | wikipron | 179 | 0.0948 | - | - | 0.0948 | 0.0948 | 0.6089 | 0.6089 | [0.0725, 0.1169] | 0.6089 | research | crowd-scraped |
| sid | wikipron | 297 | 0.0622 | - | - | 0.0622 | 0.0622 | 0.6768 | 0.6768 | [0.0502, 0.0745] | 0.6768 | research | crowd-scraped |
| sjd | northeuralex | 1011 | 0.1368 | - | - | 0.1368 | 0.1368 | 0.4807 | 0.4807 | [0.1264, 0.1478] | 0.4807 | research | lexicon-derived |
| sjd | wikipron | 756 | 0.2298 | - | - | 0.2298 | 0.2298 | 0.2553 | 0.2553 | [0.2162, 0.2434] | 0.2553 | research | crowd-scraped |
| sjs | wikipron | 845 | 0.0467 | - | - | 0.0467 | 0.0467 | 0.7432 | 0.7432 | [0.0411, 0.0524] | 0.7432 | research | crowd-scraped |
| sk | vox_communis | 15944 | 0.0902‡ | - | - | 0.0659 | 0.0637 | 0.6066 | 0.6237 | [0.0884, 0.0919] | 0.4752 | research | epitran-derived |
| sk | wikipron | 15893 | 0.1346 | - | - | 0.1174 | 0.1164 | 0.4797 | 0.4832 | [0.1320, 0.1373] | 0.4556 | research | crowd-scraped |
| skr | wikipron | 309 | 0.2869 | - | - | 0.2418 | 0.2365 | 0.2136 | 0.2201 | [0.2687, 0.3055] | 0.1553 | research | crowd-scraped |
| sl | vox_communis | 6603 | 0.3451‡ | - | 0.0712† (pitch-accent and stress marks + vowel length + e/o mid-vowel quality + schwa for ⟨e⟩) | 0.3266 | 0.3123 | 0.0011 | 0.0011 | [0.3421, 0.3483] | 0.0011 | research | epitran-derived |
| sl | wikipron | 5139 | 0.3166 | - | 0.1901† (tonal-accent diacritics (acute/grave/circumflex) + stress placement + vowel length + e/o mid-vowel quality + syllabic-r epenthetic schwa) | 0.2967 | 0.2857 | 0.0173 | 0.0175 | [0.3133, 0.3201] | 0.0163 | research | crowd-scraped |
| slr | wikipron | 752 | 0.2850 | - | - | 0.2847 | 0.2847 | 0.1250 | 0.1250 | [0.2726, 0.2988] | 0.1250 | research | crowd-scraped |
| smn | northeuralex | 1055 | 0.1600 | - | - | 0.1600 | 0.1600 | 0.3137 | 0.3137 | [0.1514, 0.1685] | 0.3137 | research | lexicon-derived |
| sms | northeuralex | 1063 | 0.2200 | - | - | 0.1758 | 0.1700 | 0.1543 | 0.1712 | [0.2130, 0.2269] | 0.0809 | research | lexicon-derived |
| sms | wikipron | 111 | 0.0045 | - | - | 0.0045 | 0.0045 | 0.9820 | 0.9820 | [0.0000, 0.0120] | 0.9820 | research | crowd-scraped |
| so | kaikki | 230 | 0.5567 | 0.0000 | 0.4092 (tone) | 0.5403 | 0.5403 | 0.0565 | 0.0565 | [0.5286, 0.5844] | 0.0435 | research | crowd-scraped |
| sq | vox_communis | 11713 | 0.1432‡ | - | - | 0.1432 | 0.1432 | 0.3056 | 0.3056 | [0.1409, 0.1452] | 0.3056 | research | epitran-derived |
| sq | wikipron | 4900 | 0.0964 | - | - | 0.0964 | 0.0964 | 0.5606 | 0.5606 | [0.0927, 0.1002] | 0.5606 | research | crowd-scraped |
| sr | ipa_childes | 9838 | 0.3232‡ | - | - | 0.3232 | 0.3232 | 0.0811 | 0.0811 | [0.3201, 0.3265] | 0.0811 | research | epitran-derived |
| sr | vox_communis | 3624 | 0.3298‡ | - | - | 0.3298 | 0.3298 | 0.0571 | 0.0571 | [0.3250, 0.3351] | 0.0571 | research | epitran-derived |
| srn | wikipron | 702 | 0.0450 | - | - | 0.0450 | 0.0450 | 0.8376 | 0.8376 | [0.0364, 0.0556] | 0.8376 | research | crowd-scraped |
| srs | wikipron | 137 | 0.1765 | - | - | 0.1765 | 0.1765 | 0.2847 | 0.2847 | [0.1509, 0.2016] | 0.2847 | research | crowd-scraped |
| stq | wikipron | 818 | 0.1959 | - | - | 0.1475 | 0.1417 | 0.4401 | 0.4548 | [0.1832, 0.2085] | 0.3313 | research | crowd-scraped |
| su | kaikki | 396 | 0.0969 | 0.0000 | - | 0.0969 | 0.0969 | 0.6389 | 0.6389 | [0.0825, 0.1113] | 0.6389 | skeleton | crowd-scraped |
| sv | ipa_childes | 5202 | 0.3412‡ | - | - | 0.2524 | 0.2447 | 0.2649 | 0.2785 | [0.3344, 0.3471] | 0.1788 | research | espeak-derived |
| sv | ipadict | 21094 | 0.2377 | 0.5701 | - | 0.1735 | 0.1617 | 0.2936 | 0.3117 | [0.2353, 0.2401] | 0.2163 | research | lexicon-derived |
| sv | vox_communis | 19492 | 0.3658‡ | - | - | 0.2102 | 0.2014 | 0.2541 | 0.2749 | [0.3634, 0.3683] | 0.0846 | research | epitran-derived |
| sv | wikipron | 5076 | 0.2336 | - | - | 0.1639 | 0.1524 | 0.4279 | 0.4496 | [0.2278, 0.2396] | 0.3469 | research | crowd-scraped |
| sw | ipadict | 48308 | 0.1608 | - | - | 0.1422 | 0.1416 | 0.3999 | 0.4013 | [0.1593, 0.1623] | 0.3458 | research | machine-generated |
| sw | vox_communis | 48334 | 0.1286‡ | - | - | 0.1149 | 0.1144 | 0.4321 | 0.4335 | [0.1273, 0.1299] | 0.3853 | research | epitran-derived |
| sw | wikipron | 307 | 0.2539 | - | - | 0.2486 | 0.2486 | 0.2117 | 0.2117 | [0.2328, 0.2733] | 0.2085 | research | crowd-scraped |
| syc | wikipron | 96 | 0.3707 | - | - | 0.3576 | 0.3576 | 0.0208 | 0.0208 | [0.3445, 0.3959] | 0.0208 | research | crowd-scraped |
| szl | wikipron | 2377 | 0.2148 | - | - | 0.2148 | 0.2148 | 0.2869 | 0.2869 | [0.2069, 0.2226] | 0.2869 | research | crowd-scraped |
| ta | vox_communis | 135937 | 0.1214‡ | - | - | 0.1213 | 0.1212 | 0.2368 | 0.2368 | [0.1209, 0.1219] | 0.2368 | research | epitran-derived |
| ta | wikipron | 10093 | 0.3757 | - | - | 0.3726 | 0.3722 | 0.0240 | 0.0240 | [0.3729, 0.3784] | 0.0238 | research | crowd-scraped |
| te | wikipron | 5101 | 0.0990 | - | - | 0.0764 | 0.0758 | 0.5546 | 0.5548 | [0.0956, 0.1024] | 0.5368 | research | crowd-scraped |
| tet | primary_sources | 55 | 0.0683 | 0.9800 | - | 0.0520 | 0.0483 | 0.7636 | 0.7818 | [0.0383, 0.0979] | 0.7091 | research | expert-human |
| tew | wikipron | 106 | 0.0000 | - | - | 0.0000 | 0.0000 | 1.0000 | 1.0000 | [0.0000, 0.0000] | 1.0000 | research | crowd-scraped |
| tft | wikipron | 293 | 0.1041 | - | - | 0.1041 | 0.1041 | 0.6792 | 0.6792 | [0.0841, 0.1273] | 0.6792 | research | crowd-scraped |
| tg | wikipron | 3245 | 0.0296 | - | - | 0.0296 | 0.0296 | 0.8354 | 0.8354 | [0.0269, 0.0324] | 0.8354 | research | crowd-scraped |
| th | vox_communis | 23704 | 0.4281‡ | - | - | 0.4237 | 0.4236 | 0.0403 | 0.0403 | [0.4258, 0.4306] | 0.0392 | research | epitran-derived |
| th | wikipron | 16937 | 0.1790 | - | - | 0.1766 | 0.1766 | 0.3308 | 0.3308 | [0.1761, 0.1821] | 0.3300 | research | crowd-scraped |
| tk | vox_communis | 5881 | 0.1629‡ | - | - | 0.1423 | 0.1416 | 0.3187 | 0.3231 | [0.1596, 0.1663] | 0.2588 | research | epitran-derived |
| tk | wikipron | 424 | 0.2316 | - | - | 0.2257 | 0.2257 | 0.3679 | 0.3679 | [0.2113, 0.2539] | 0.3420 | research | crowd-scraped |
| tkl | wikipron | 340 | 0.0497 | - | - | 0.0497 | 0.0497 | 0.7824 | 0.7824 | [0.0387, 0.0608] | 0.7824 | research | crowd-scraped |
| tl | wikipron | 25857 | 0.1179 | - | - | 0.1042 | 0.1039 | 0.4743 | 0.4745 | [0.1163, 0.1195] | 0.4318 | research | crowd-scraped |
| tn | vox_communis | 2271 | 0.3953‡ | - | - | 0.3953 | 0.3953 | 0.0555 | 0.0555 | [0.3876, 0.4034] | 0.0555 | research | epitran-derived |
| tpn | wikipron | 372 | 0.0951 | - | - | 0.0557 | 0.0477 | 0.7554 | 0.7715 | [0.0753, 0.1150] | 0.7016 | research | crowd-scraped |
| tr | ipa_childes | 2748 | 0.1372‡ | - | - | 0.1077 | 0.1065 | 0.3934 | 0.3937 | [0.1326, 0.1420] | 0.3654 | research | espeak-derived |
| tr | vox_communis | 47013 | 0.0399‡ | - | - | 0.0051 | 0.0015 | 0.9505 | 0.9850 | [0.0393, 0.0406] | 0.6869 | research | epitran-derived |
| tr | wikipron | 11579 | 0.1230 | - | - | 0.0817 | 0.0760 | 0.6026 | 0.6329 | [0.1202, 0.1259] | 0.4477 | research | crowd-scraped |
| tru | wikipron | 168 | 0.3607 | - | - | 0.3104 | 0.3092 | 0.0357 | 0.0357 | [0.3367, 0.3860] | 0.0298 | research | crowd-scraped |
| tt | vox_communis | 22220 | 0.2455‡ | - | - | 0.1986 | 0.1843 | 0.2101 | 0.2442 | [0.2433, 0.2477] | 0.1545 | research | epitran-derived |
| twf | wikipron | 135 | 0.0240 | - | - | 0.0221 | 0.0221 | 0.9111 | 0.9111 | [0.0101, 0.0391] | 0.8963 | research | crowd-scraped |
| tzm | wikipron | 658 | 0.0160 | - | - | 0.0160 | 0.0160 | 0.9483 | 0.9483 | [0.0106, 0.0223] | 0.9483 | research | crowd-scraped |
| uby | wikipron | 1317 | 0.0247 | - | - | 0.0214 | 0.0209 | 0.9043 | 0.9043 | [0.0199, 0.0299] | 0.8998 | research | crowd-scraped |
| udm | northeuralex | 973 | 0.2110 | - | - | 0.1908 | 0.1896 | 0.3875 | 0.3905 | [0.1991, 0.2237] | 0.3350 | research | lexicon-derived |
| ug | vox_communis | 40503 | 0.0864‡ | - | - | 0.0864 | 0.0864 | 0.4905 | 0.4905 | [0.0853, 0.0874] | 0.4905 | research | epitran-derived |
| ug | wikipron | 2644 | 0.0419 | - | - | 0.0062 | 0.0061 | 0.9675 | 0.9682 | [0.0388, 0.0453] | 0.7610 | research | crowd-scraped |
| uk | primary_sources | 45 | 0.0714 | - | - | 0.0316 | 0.0219 | 0.8000 | 0.8667 | [0.0418, 0.1043] | 0.6667 | research | expert-human |
| uk | vox_communis | 51621 | 0.2665‡ | - | - | 0.1687 | 0.1324 | 0.2500 | 0.3442 | [0.2652, 0.2679] | 0.0851 | research | epitran-derived |
| uk | wikipron | 51646 | 0.0980 | - | - | 0.0712 | 0.0680 | 0.5000 | 0.5078 | [0.0971, 0.0990] | 0.4472 | research | crowd-scraped |
| ulw | wikipron | 102 | 0.0888 | - | - | 0.0888 | 0.0888 | 0.7353 | 0.7353 | [0.0586, 0.1234] | 0.7353 | research | crowd-scraped |
| ur | wikipron | 6296 | 0.3077 | - | - | 0.2733 | 0.2620 | 0.0718 | 0.0821 | [0.3046, 0.3110] | 0.0384 | research | crowd-scraped |
| uz | vox_communis | 77898 | 0.0787‡ | - | - | 0.0787 | 0.0787 | 0.4705 | 0.4705 | [0.0780, 0.0793] | 0.4705 | research | epitran-derived |
| uz | wikipron | 330 | 0.2458 | - | - | 0.2458 | 0.2458 | 0.2424 | 0.2424 | [0.2234, 0.2678] | 0.2424 | research | crowd-scraped |
| vep | northeuralex | 1004 | 0.2065 | - | - | 0.2065 | 0.2065 | 0.2629 | 0.2629 | [0.1969, 0.2168] | 0.2629 | research | lexicon-derived |
| vi | ipadict | 70899 | 0.0777 | - | - | 0.0777 | 0.0777 | 0.4620 | 0.4620 | [0.0770, 0.0784] | 0.4620 | research | machine-generated |
| vi | vox_communis | 2475 | 0.5596‡ | - | - | 0.5596 | 0.5596 | 0.0024 | 0.0024 | [0.5519, 0.5670] | 0.0024 | research | epitran-derived |
| vi | vox_communis_corrected | 2475 | 0.5596‡ | - | - | 0.5596 | 0.5596 | 0.0024 | 0.0024 | [0.5520, 0.5679] | 0.0024 | research | epitran-derived |
| vo | wikipron | 442 | 0.0185 | - | - | 0.0185 | 0.0185 | 0.9118 | 0.9118 | [0.0124, 0.0263] | 0.9118 | research | crowd-scraped |
| vot | wikipron | 2832 | 0.0898 | - | - | 0.0898 | 0.0898 | 0.5011 | 0.5011 | [0.0864, 0.0936] | 0.5011 | research | crowd-scraped |
| wa | wikipron | 2348 | 0.1443 | - | - | 0.1377 | 0.1332 | 0.5515 | 0.5673 | [0.1361, 0.1523] | 0.5353 | research | crowd-scraped |
| war | wikipron | 380 | 0.1478 | - | - | 0.1478 | 0.1478 | 0.3658 | 0.3658 | [0.1344, 0.1629] | 0.3658 | research | crowd-scraped |
| wau | wikipron | 146 | 0.2968 | - | - | 0.2968 | 0.2968 | 0.1438 | 0.1438 | [0.2626, 0.3323] | 0.1438 | research | crowd-scraped |
| wbk | wikipron | 153 | 0.2022 | - | - | 0.2022 | 0.2022 | 0.3922 | 0.3922 | [0.1699, 0.2382] | 0.3922 | research | crowd-scraped |
| wiy | wikipron | 151 | 0.0164 | - | - | 0.0164 | 0.0164 | 0.9338 | 0.9338 | [0.0059, 0.0295] | 0.9338 | research | crowd-scraped |
| wlm | wikipron | 403 | 0.2498 | - | - | 0.2498 | 0.2498 | 0.2357 | 0.2357 | [0.2311, 0.2696] | 0.2357 | research | crowd-scraped |
| xaa | arabic_tts | 20 | 0.1228‡ | - | - | - | - | - | - | [0.0932, 0.1580] | 0.0000 | research | llm-corrected |
| xal | wikipron | 318 | 0.2813 | - | - | 0.2813 | 0.2813 | 0.1478 | 0.1478 | [0.2626, 0.3010] | 0.1478 | research | crowd-scraped |
| xh | kaikki | 887 | 0.3779 | - | 0.1519† (tone) | 0.3761 | 0.3761 | 0.0304 | 0.0304 | [0.3689, 0.3871] | 0.0282 | research | crowd-scraped |
| xsl | wikipron | 146 | 0.0273 | - | - | 0.0234 | 0.0234 | 0.9041 | 0.9041 | [0.0137, 0.0431] | 0.8904 | research | crowd-scraped |
| ycl | wikipron | 111 | 0.0108 | - | - | 0.0108 | 0.0108 | 0.9369 | 0.9369 | [0.0036, 0.0198] | 0.9369 | research | crowd-scraped |
| yi | wikipron | 4051 | 0.2042 | - | - | 0.1818 | 0.1745 | 0.3261 | 0.3453 | [0.1985, 0.2101] | 0.2735 | research | crowd-scraped |
| ykg | northeuralex | 813 | 0.3052 | - | - | 0.3052 | 0.3052 | 0.0640 | 0.0640 | [0.2954, 0.3145] | 0.0640 | research | lexicon-derived |
| yo | vox_communis | 5263 | 0.6392‡ | - | - | 0.6318 | 0.6315 | 0.0004 | 0.0004 | [0.6346, 0.6440] | 0.0004 | research | epitran-derived |
| yo | wikipron | 4065 | 0.3828 | - | - | 0.3826 | 0.3826 | 0.1065 | 0.1065 | [0.3769, 0.3893] | 0.1063 | research | crowd-scraped |
| yo | wikipron_restored | 3249 | 0.0441 | - | - | 0.0437 | 0.0437 | 0.8292 | 0.8292 | [0.0400, 0.0481] | 0.8283 | research | crowd-scraped |
| yol | wikipron | 1972 | 0.2861 | - | - | 0.2861 | 0.2861 | 0.2104 | 0.2104 | [0.2768, 0.2958] | 0.2104 | research | crowd-scraped |
| yrk | northeuralex | 1016 | 0.1907 | - | - | 0.1905 | 0.1905 | 0.2717 | 0.2717 | [0.1799, 0.2016] | 0.2717 | research | lexicon-derived |
| yrk | wikipron | 295 | 0.3500 | - | - | 0.3492 | 0.3492 | 0.0712 | 0.0712 | [0.3276, 0.3714] | 0.0712 | research | crowd-scraped |
| yux | wikipron | 242 | 0.2711 | - | - | 0.2711 | 0.2711 | 0.1694 | 0.1694 | [0.2480, 0.2925] | 0.1694 | research | crowd-scraped |
| za | wikipron | 1682 | 0.2124 | - | - | 0.2124 | 0.2124 | 0.2426 | 0.2426 | [0.2049, 0.2208] | 0.2426 | research | crowd-scraped |
| zh | ipa_childes | 4718 | 0.2879 | - | - | 0.2668 | 0.2662 | 0.2338 | 0.2342 | [0.2823, 0.2941] | 0.2126 | research | machine-generated |
| zom | wikipron | 134 | 0.4399 | - | - | 0.4399 | 0.4399 | 0.0000 | 0.0000 | [0.4207, 0.4614] | 0.0000 | research | crowd-scraped |
| zu | wikipron | 1754 | 0.2311 | - | - | 0.2269 | 0.2267 | 0.0593 | 0.0593 | [0.2254, 0.2366] | 0.0576 | research | crowd-scraped |
| zza | wikipron | 196 | 0.2464 | - | - | 0.2387 | 0.2387 | 0.2551 | 0.2551 | [0.2166, 0.2732] | 0.2449 | research | crowd-scraped |

## Per-source notation folds (reported, not gated)

Each fold applies only to a gold reading from a source whose own rows show no contrast for it (`scripts/source_notation_per.py`). The Michaelis folds rest on counts of its rows, not on its transcription key, so the folded numbers never gate. The section is a list, not a table, because the board checks read every table row of this page as a board row.

- pt-BR portuguese_unified (23125 words): PER 0.1179, folded 0.0648. Segment PER 0.1021, folded 0.0645. Folds: `michaelis_ã`, `michaelis_no_palatal`, `michaelis_final_r`.
- pt-BR portuguese_unified_corrected (23109 words): PER 0.1170, folded 0.0638. Segment PER 0.1010, folded 0.0633. Folds: `michaelis_ã`, `michaelis_no_palatal`, `michaelis_final_r`.

---
[← Gold defects](../gold_defects.md) · [Home](../../index.md) · [Comparison to other G2P systems →](comparison.md)
