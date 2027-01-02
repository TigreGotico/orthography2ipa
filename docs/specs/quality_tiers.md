# Quality tiers

<!-- agent-hint
covers: what each `quality` tier of a spec means and which test enforces it
source: `orthography2ipa/types.py:QualityTier`, `tests/test_data_quality.py`
generated: no
verify: `PYTHONPATH=$PWD python -m pytest tests/test_docs_prose.py tests/test_data_quality.py`
see: `docs/evaluation/benchmarks.md`, `docs/contributing/citations.md`
-->

Every spec states how mature its data is, in the `quality` field, as one of the four values of `orthography2ipa.types.QualityTier`. [`tests/test_data_quality.py`](../../tests/test_data_quality.py) fails a spec that leaves the field out. This page defines what a spec must meet for each tier, so that a reader can check a tier claim against the repository before depending on it.

| Tier | What it means | What a test enforces |
|---|---|---|
| `stub` | A placeholder with metadata and no phonology of its own | No own letter table, except a delta over an inherited base |
| `skeleton` | A grapheme and allophone inventory | Content after inheritance, and at least one real source |
| `research` | A cited description, with stress and a measured gold | The `skeleton` checks |
| `production` | Measured on an expert or lexicon gold of 500 words or more | The `skeleton` checks and the benchmark bar |

Most specs are stubs, and only a few reach `production`. Count the tiers from the data, because a printed figure goes stale when a spec changes tier:

```python
import collections
import orthography2ipa as o2i

collections.Counter(o2i.get(c).quality.value for c in o2i.available_codes(include_stubs=True))
```

## `stub`

A stub holds `code`, `name`, `script` and an `inherits`, so that the clade chain resolves and `family` derives from it. A grouping that is not a clade states `family` instead. Its `graphemes` and `allophones` may be empty, and it needs no gold. The tier is for a language that the library does not encode yet, and for an extinct language with a metadata-only entry.

A stub carries no letter table of its own. A stub dialect may still state a small delta over a base that it inherits a table from (`graphemes_base` or `positional_graphemes_base`), and `test_stub_carries_no_table_of_its_own` enforces this. A table on a stub hides the `StubSpecWarning` and makes the engine print IPA that no source supports. A spec whose table a listed source supports is a candidate for promotion, not a stub.

## `skeleton`

A skeleton spec resolves, after inheritance, to a grapheme table and an allophone map that are not empty, and `test_non_stub_resolves_to_content` enforces this. When a spec states graphemes and no allophones, `LanguageSpec.__post_init__` derives an identity allophone map from the grapheme values. An extinct language with no graphemes and no allophones fails the test, because such a spec must be a stub.

Every spec above `stub` names at least one real work in `sources`, and `test_non_stub_has_sources` in `tests/test_sources.py` enforces this. A skeleton spec needs no positional rules, no stress rules and no gold.

## `research`

A research spec meets every `skeleton` criterion and adds two more. Reviewers check these two criteria, because no test checks them for every spec.

The first is a `stress` block, when the language has lexical or predictable word stress. A language without lexical stress is exempt, and so is a language whose stress the orthography does not predict. The spec states the exemption in its `notes`.

The second is a measured gold. A gold set in the `DATASETS` registry of `scripts/benchmark.py` covers at least one of the spec's language tags, and the set has a PER in [`benchmarks/results.json`](../../benchmarks/results.json).

## `production`

A production spec meets every `research` criterion. It also has a row in `benchmarks/results.json` that passes all of these checks:

| Check | The rule | Where the code holds it |
|---|---|---|
| Size | At least 500 evaluated words (`n`) | `MIN_N` in `tests/test_production_tier_is_earned.py` |
| Provenance | The tier of the gold is `expert-human` or `lexicon-derived` | `CERTIFYING_TIERS` in `tests/test_production_tier_is_earned.py` |
| Overlay | The dataset is not a corrections overlay | `CORRECTED_DATASETS` in `scripts/benchmark.py` |
| PER | At or below 0.15 for a shallow orthography, and at or below 0.25 for the others | `DEEP_PER_CEILING`, `SHALLOW_PER_CEILING` and `SHALLOW_CODES` in `tests/test_production_tier_is_earned.py` |
| Language | The row's language tag resolves to this spec | `certifying_rows()` in `tests/test_production_tier_is_earned.py` |

The `quality` label is earned and never granted. Only a row of the tier `expert-human` or the tier `lexicon-derived` can certify `production`. The tier `lexicon-unverified` is a published lexicon whose method is not documented: its rows gate a regression check and never certify. A row on any other tier can diagnose a spec and can never certify it: `crowd-scraped`, `machine-generated`, `epitran-derived`, `espeak-derived`, `llm-corrected`, `lupo-derived` and `llm-generated`. `tests/test_production_tier_is_earned.py` fails a production spec that has no certifying row. The tier of a row is the `provenance` value of that row, which can differ from the tier of its dataset when a per-language tier applies.

The language check resolves a row tag the way the engine does. A WikiPron row registered as `es` counts for `es-ES`, because the registry resolves `es` to that spec. A row with no `provenance` field cannot qualify a spec.

### Which gold can gate

Five provenance tiers can never gate a promotion or a regression check: `espeak-derived`, `epitran-derived`, `lupo-derived`, `llm-corrected` and `llm-generated`. They are the tiers that follow `GATING_CUTOFF_TIER` (`machine-generated`) in the ordered `RELIABILITY_TIERS` of `scripts/benchmark.py`. `can_gate_promotion()` is the single source of truth for this rule, and `tests/test_competitor_derived_gold.py` tests it. The reason differs for each tier.

A gold that a competing G2P system generated measures agreement with that competitor, not correctness. The `espeak-derived` tier is output of [espeak-ng](https://github.com/espeak-ng/espeak-ng), and the `epitran-derived` tier is output of [epitran](https://github.com/dmort27/epitran). This project benchmarks itself against both systems in the [comparison](../evaluation/generated/comparison.md). Their output cannot also be the truth.

The `lupo-derived` tier is the `portal_lupo` dataset, from the Dicionário Fonético of the Portal da Língua Portuguesa. Its entries are the output of LUPo, a rule-based pronunciation generator. The [description page](http://www.portaldalinguaportuguesa.org/index.php?action=fonetica&region=lbx&page=present) says that rules applied to a hand-coded mother lexicon generate the transcription of each dialect. Its entries ask users to cite Ashby et al. (2012), "A Rule Based Pronunciation Generator and Regional Accent Databank for Portuguese", Interspeech 2012. A row on it measures agreement with that generator, as an espeak-ng row does, and a divergence can mean that o2i is right.

A gold that a large language model generated (`llm-generated`) has no lexicon and no rules, so it has no error model. A disagreement with it says nothing about the spec, so it can certify nothing. A silver label that a model corrected (`llm-corrected`) is still a language model's label. Several passes do not give it an error model, so it can certify nothing either.

A language whose only gold of 500 words or more sits in one of these tiers has no usable gold, and it stays at `research`. A poor score on one of these tiers never disqualifies a language that clears the bar on a trusted gold. A cited source can require exactly the divergence that such a row counts as error. The tier of every dataset is in [benchmarks](../evaluation/benchmarks.md#reliability-tiers).

A row on a corrections overlay never gates either, whatever its tier. An automated process applied the corrections, so the row can diagnose and never certify.

`row_gates()` in `scripts/benchmark.py` applies the same rules when it decides whether a row may qualify a language, block one, or fail the regression gate. It adds one more floor: a row with fewer than `THIN_ROW_N` (20) scored words never gates.

### The PER threshold

The threshold depends on how regular the orthography is:

| Orthography | PER at most | Examples | Why |
|---|---|---|---|
| Shallow (phonemic) | 0.15 | Spanish, Finnish, Esperanto | The spelling-to-sound relation is mostly regular, so a rule-driven engine reaches near-perfect accuracy. A higher PER means a gap in the spec |
| Deep | 0.25 | English, French, Portuguese, Danish | The spelling has historical, morphophonemic or dialectal irregularity. Even curated gold sets disagree on regional and optional variants at this rate |

The test applies the threshold of the table. A spec that is not in `SHALLOW_CODES` gets the deep threshold.

`LanguageSpec` has no field for orthographic depth. So `test_production_tier_is_earned` keeps the shallow orthographies in a list, `SHALLOW_CODES` in `tests/test_production_tier_is_earned.py`: `es-ES`, `fi` and `eo`. The test applies the 0.15 ceiling to these specs and the 0.25 ceiling to every other spec. A language that is not in the list gets the deep ceiling, so a reviewer who judges a language shallow adds it to the list.

### The gold behind each production spec

The `pt-BR` spec passes on the `portuguese_unified` dataset. Most of its `pt-BR` rows (86 percent, counted in the comment above `_PT_UNIFIED_PROVENANCE` in `scripts/benchmark.py`) are Michaelis dictionary entries, so the row is `lexicon-derived`. The `ro-RO` spec passes on the Romanian file of `ipadict`. That file is the MaRePhoR phonetic dictionary of the Technical University of Cluj-Napoca (Toma, Stan, Pura and Bârsan, SpeD 2017), with 72,375 words that experts checked.

### The language page

A production spec has a page under [`docs/languages/`](../languages). The page covers the phonology, the sources and the known limitations of the spec. It lists the cases that the engine cannot resolve, so that these cases do not silently change what the measured PER means.

## Promotion is a test-gated act

A change of tier to `production` is a claim that a test checks. The benchmark row must exist and pass the checks above, and `test_production_tier_is_earned` fails every spec that claims `production` without one. The test applies the PER ceiling of the orthography.

## Who writes the specs

Large language models (Anthropic Claude) wrote most specs, under the direction of a human maintainer. No small project can recruit a native-speaker linguist for thousands of languages, so the choice was between an AI-written spec and no spec.

- Every mapping must trace to a published description: a reference grammar, a peer-reviewed paper or a university dataset.
- The engine stays language-agnostic, so a spec cannot hide logic.
- The tests check the structure, and the benchmarks score the output against external data.

A cited spec that a model wrote is still not native-speaker validation, and the `quality` tier records that. If you speak a language and its spec is wrong, [open an issue](https://github.com/TigreGotico/orthography2ipa/issues) with a citation or a native-speaker judgment. Corrections have priority over all other work here.

---
[← Data Model](data_model.md) · [Home](../index.md) · [Ancestry System →](ancestry.md)
