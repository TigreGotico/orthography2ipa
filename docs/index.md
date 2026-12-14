# orthography2ipa

<!-- agent-hint
covers: what the library does, where its accuracy stops and the reading order of every documentation page
source: `docs/`, `scripts/docs_nav.py:reading_order`, `benchmarks/results_summary.json`
generated: no
verify: `python scripts/docs_nav.py --check`
see: `docs/guide/getting_started.md`, `AGENTS.md`
-->

`orthography2ipa` converts the spelling of a language into the
[International Phonetic Alphabet](https://www.internationalphoneticassociation.org/content/full-ipa-chart)
(IPA), and it measures how languages relate to each other. Each language is a cited JSON
spec. A shared engine with no language-specific code turns the specs into
transcriptions, ranked pronunciation lattices and distances. The package
ships no trained weights and no word lists. A compiler turns each spec into
a versioned IR, and a small interpreter runs it, in Python or in Lua inside
loom ([engine/ir.md](engine/ir.md)).

**Headline result.** On the 345 languages whose headline row gates a quality
decision, the median strict PER is 16.6 %, and 109 languages score 10 % or
lower. This is agreement with gold sets, and most of them are scraped from
Wiktionary. It is not accuracy against expert transcription: see
[the provenance tiers](evaluation/benchmarks.md#provenance-and-reliability-read-this-before-trusting-any-number).
Of the registered specs, 1,108 are not stubs (704 `research`, 402 `skeleton`
and 2 `production`). This script gives the PER numbers by provenance tier:

```python
import json
from collections import defaultdict
from statistics import median

rows = json.load(open("benchmarks/results_summary.json"))["rows"]
rows = [r for r in rows if r["headline"] and r["gating"] and r["strict_per"] is not None]
tiers = defaultdict(list)
for r in rows:
    tiers[r["reliability_tier"]].append(r["strict_per"])
print(len(rows), f"{median(r['strict_per'] for r in rows):.1%}", sum(r["strict_per"] <= 0.10 for r in rows))
for tier, pers in tiers.items():
    print(tier, len(pers), f"{median(pers):.1%}")
# 345 16.6% 109
# crowd-scraped 273 18.5%
# lexicon-derived 48 13.8%
# expert-human 17 9.5%
# machine-generated 7 7.8%
```

The number of non-stub specs comes from this script:

```python
from collections import Counter
import orthography2ipa as o2i

print(Counter(o2i.get(c).quality.value for c in o2i.available_codes(include_stubs=True)))
# Counter({'stub': 6297, 'research': 704, 'skeleton': 402, 'production': 2})
```

## Quickstart

```python
>>> import orthography2ipa
>>> orthography2ipa.transcribe("olá mundo", "pt")
'ɔˈla ˈmũdu'
>>> orthography2ipa.transcribe("hello world", "en")
'ˈhɛləʊ ˈwɔːld'
```

`available_codes()` returns the languages that have cited rules.
`available_codes(include_stubs=True)` adds the stub specs, and
`available_codes(include_clades=True)` adds the classification-only clade
nodes. Run them for the live counts, or run `orthography2ipa list`, which
prints both counts.

## Pick a starting page

| You want to | Start with | Then read |
| :--- | :--- | :--- |
| Turn text into IPA in a TTS or ASR pipeline | [guide/getting_started.md](guide/getting_started.md) | `engine/tokenizer.md`, `engine/lattice.md`, `specs/quality_tiers.md` |
| Use the command line | [guide/command_line.md](guide/command_line.md) | `reference/cli.md` |
| Choose a language or a lect, and spot a stub | [guide/lects_and_fallback.md](guide/lects_and_fallback.md) | `reference/registry.md`, `specs/quality_tiers.md` |
| Compile a spec and run the IR in Lua | [guide/run_ir_in_lua.md](guide/run_ir_in_lua.md) | `engine/ir.md`, `ir/o2i-ir-v1.md` |
| Embed the IR in a host, or ship a library as an IR fragment | [ir/index.md](ir/index.md) | `ir/why.md`, `ir/embed.md`, `ir/compatibility.md` |
| Add or correct a language | [contributing/spec_authoring.md](contributing/spec_authoring.md) | `contributing/citations.md`, `specs/data_model.md`, `SCHEMA.md` |
| Build a phonemizer on the engine | [engine/lattice.md](engine/lattice.md) | `engine/architecture.md`, `reference/api.md` |
| Ship a phonemizer with a voice in loom | [guide/loom_export.md](guide/loom_export.md) | `guide/revisions.md`, `engine/plugins.md` |
| Compare two languages | [guide/distance.md](guide/distance.md) | `specs/ancestry.md` |
| Know how far a score can be trusted | [evaluation/benchmarks.md](evaluation/benchmarks.md) | `evaluation/datasets.md`, `evaluation/generated/scoreboard.md`, `evaluation/gold_defects.md` |
| Check production readiness | [reference/api_stability.md](reference/api_stability.md) | `specs/quality_tiers.md`, `evaluation/generated/scoreboard.md` |
| Change the repository | [`AGENTS.md`](../AGENTS.md) | the pages under `contributing/` |

Downstream engines build on this library for one language each:
[tugaphone](https://github.com/TigreGotico/tugaphone) for Portuguese,
[arbtok](https://github.com/TigreGotico/arbtok) for Arabic
and [euskaphone](https://github.com/TigreGotico/euskaphone) for Basque.
arbtok and tugaphone each pass their
steps to the shared engine in a `Pipeline`. arbtok passes `expand`, `mark`,
`rescore` and `sandhi` steps, and tugaphone passes a lexicon and the `expand`
and `mark` steps. The [ecosystem page](guide/ecosystem.md) lists the rest of the
ecosystem: lexicons, a syllabifier, script conversion, a TTS engine and the
C++ ports.

For Barranquenho, use `G2P("ext-PT-x-barranco")`. For Mirandese, use
`G2P("mwl")`, `G2P("mwl-x-sendim")` or `G2P("mwl-x-ifanes")`.

## Reading order

The tables below set the order of the documentation. Each page ends with a
footer that links its neighbours in this order. The folders group the pages
by reader: `guide/` for users of the library, `reference/` for exact names,
`ir/` for the IR and its use in a host,
`engine/` for how the engine works, `specs/` for what a spec holds,
`contributing/` for the rules of change, and `evaluation/` for the scores.
The pages under `evaluation/generated/` are written by scripts.

### Guide

| Page | Covers |
| :--- | :--- |
| [getting_started.md](guide/getting_started.md) | The first transcription, the two maps, language lookup, plugins and the explorer |
| [lects_and_fallback.md](guide/lects_and_fallback.md) | Pick a language or a lect, follow the order of the lookup, understand the fallback, and spot a stub spec |
| [run_ir_in_lua.md](guide/run_ir_in_lua.md) | Compile a spec to the IR, run it in Python and in Lua, and compare both |
| [command_line.md](guide/command_line.md) | One example for each subcommand of the `orthography2ipa` command, `syllables` included |
| [lexicon.md](guide/lexicon.md) | Lexicon sidecars and caller overrides for words the rules cannot predict |
| [loom_export.md](guide/loom_export.md) | Export the phonemizer of a voice to one loom GGUF, pinned to a release of the spec data |
| [revisions.md](guide/revisions.md) | Which revision names a phonemizer, what moves it, and how to compare it later |
| [distance.md](guide/distance.md) | Every relational axis between languages and its API |
| [known_limitations.md](guide/known_limitations.md) | What the specs and the ranker do not do, classified |
| [ecosystem.md](guide/ecosystem.md) | How o2i differs from other G2P systems, and the projects that build on it |

### Reference

| Page | Covers |
| :--- | :--- |
| [api.md](reference/api.md) | Every name `orthography2ipa` exports, with its docstring summary (generated) |
| [cli.md](reference/cli.md) | The `--help` output of every `orthography2ipa` subcommand (generated) |
| [registry.md](reference/registry.md) | Code resolution, the alias table and plugin discovery |
| [api_stability.md](reference/api_stability.md) | The public, version-guarded surface |

### IR

| Page | Covers |
| :--- | :--- |
| [why.md](ir/why.md) | Why the IR exists, what a phonemizer inside a model file gains, and the limits |
| [index.md](ir/index.md) | The data flow from spec to IPA, the fragment merge, the reading order of the IR pages and the headline figures |
| [o2i-ir-v1.md](ir/o2i-ir-v1.md) | The format of the compiled IR, the interpreter stages and the versioning rules |
| [embed.md](ir/embed.md) | Run an IR in a host program through the Lua interpreter, or write an interpreter in another language |
| [fragments.md](ir/fragments.md) | The parts of a fragment, one example for each, and how to merge a fragment |
| [compatibility.md](ir/compatibility.md) | What "o2i-IR compatible" promises, the three requirements and the README block |
| [vectors.md](ir/vectors.md) | The format of the conformance vector files that every IR interpreter must pass |
| [host-hooks.md](ir/host-hooks.md) | The host hooks the IR does not hold, their users, and the export guard |

### Engine

| Page | Covers |
| :--- | :--- |
| [architecture.md](engine/architecture.md) | Module layout, the pipeline stages and the design decisions |
| [ir.md](engine/ir.md) | The compiler, the IR and the interpreters, with one word followed through every stage |
| [plugins.md](engine/plugins.md) | The extensions that run in the Python host, and why an export leaves them out |
| [tokenizer.md](engine/tokenizer.md) | `PhonetokTokenizer`, maximal-munch tokenization and beam search |
| [lattice.md](engine/lattice.md) | Candidate costs, the lattice, rescorers, per-word confidence, the sentence seam and feature export |
| [lattice_per.md](engine/lattice_per.md) | Phone error rate for ASR against every reading the lattice admits |
| [allophony.md](engine/allophony.md) | Post-lexical `allophone_rules` |
| [positional_graphemes.md](engine/positional_graphemes.md) | Context-sensitive grapheme overrides |

### Specs

| Page | Covers |
| :--- | :--- |
| [data_model.md](specs/data_model.md) | `LanguageSpec` and its accessors, the types and the kinds of orthography |
| [quality_tiers.md](specs/quality_tiers.md) | What `stub`, `skeleton`, `research` and `production` require |
| [ancestry.md](specs/ancestry.md) | Ancestor roles, clade nodes, ancestry distance and the Glottolog alignment |
| [ipa_reference.md](specs/ipa_reference.md) | IPA symbols, code points and common errors |
| [bibliography.md](specs/bibliography.md) | Reference works by family, and `LinguisticSource` |
| [citations.md](specs/citations.md) | The `cited`, `inferred` and `unsourced` status of each rule, and the totals |

### Contributing

| Page | Covers |
| :--- | :--- |
| [spec_authoring.md](contributing/spec_authoring.md) | The steps to add a spec or a dialect, and the rules a spec keeps |
| [citations.md](contributing/citations.md) | Where to find a source, how to quote it, and which gold sets are silver |
| [board.md](contributing/board.md) | How to regenerate the benchmark board, and the guards that check it |
| [engine.md](contributing/engine.md) | How to add an engine capability, and the review gate for engine code |
| [behaviour_is_data.md](contributing/behaviour_is_data.md) | How to add a behaviour as data, when the IR needs another mechanism, and the IR guards |
| [silver_correction.md](contributing/silver_correction.md) | How to correct the IPA of the silver sentence sets with Claude |

### Orthographies

| Page | Covers |
| :--- | :--- |
| [index.md](orthographies/index.md) | The provisional working spellings for varieties with no official spelling |
| [rionor.md](orthographies/rionor.md) | The working spelling of Rionorês: letters, digraphs, accents, stress and the normalization of a transcript |
| [guadrami.md](orthographies/guadrami.md) | The working spelling of Guadramilês as a list of differences from Rionorês, with the variants of one transcript |

### Evaluation

| Page | Covers |
| :--- | :--- |
| [benchmarks.md](evaluation/benchmarks.md) | What a score means, how it is computed and reproduced, and how to diagnose one |
| [datasets.md](evaluation/datasets.md) | Every gold dataset, where it comes from, and the caveats on its rows |
| [wikipron_mirror.md](evaluation/wikipron_mirror.md) | The pinned WikiPron snapshot and how to refresh it |
| [silver_sets.md](evaluation/silver_sets.md) | The sentence sets for TTS voices, which a language model wrote |
| [gold_defects.md](evaluation/gold_defects.md) | Defects in gold rows, and how much of a row is alphabet-chart entries |
| [scoreboard.md](evaluation/generated/scoreboard.md) | Every measured PER and exact-match result (generated) |
| [comparison.md](evaluation/generated/comparison.md) | PER against espeak-ng, epitran, gruut and other systems (generated) |
| [espeak_agreement.md](evaluation/generated/espeak_agreement.md) | Symbol-level agreement with espeak-ng (generated) |
| [lexicon_scoreboard.md](evaluation/generated/lexicon_scoreboard.md) | Rules-only against with-lexicon PER (generated) |
| [spec_diagnostics.md](evaluation/generated/spec_diagnostics.md) | A mechanical hunt for specs that are wrong rather than imprecise (generated) |

### Per language

| Page | Covers |
| :--- | :--- |
| [languages/index.md](languages/index.md) | The per-language pages, by family |

## Honest limitations (read this before you trust a tier)

The engine ranks the readings of an ambiguous spelling by how common each
reading is in the language. It does not look at the neighbouring words or the
meaning. The beam shows the alternatives, but it does not choose between them
for you. A downstream engine adds that context through a rescorer.

Some specs read an input that is not plain native text. `zh` reads Pinyin,
and its `orthography_kind` is `ROMANIZATION`. The native `zh-Hani` spec has no
grapheme map, because a Han character encodes no sound: its reading is a
dictionary lookup, which this library does not do. `ko` maps Hangul jamo. The
tokenizer decomposes a precomposed syllable block such as 한 into its
conjoining jamo by Unicode canonical decomposition, so native Hangul text
works. The `ko` output is a citation form for each syllable: it does not
model resyllabification or the other sound changes across a syllable
boundary. Read `orthography2ipa.get(code).notes` before you send raw native
script to a spec.

Of the registered specs, 6,297 are `stub`, 402 are `skeleton`, 698 are `research` and 8 are `production`. A `production`
spec passed the volume and accuracy bar of [quality_tiers.md](specs/quality_tiers.md),
and a test checks that bar against the board. Check
`orthography2ipa.get(code).quality` before you depend on a language. This
expression lists the `production` specs:

```python
import orthography2ipa as o2i
from orthography2ipa import QualityTier

[c for c in o2i.available_codes() if o2i.get(c).quality is QualityTier.PRODUCTION]
```

PER is poor for several major languages, English among them. The
[scoreboard](evaluation/generated/scoreboard.md) shows every row without a filter, and
`scripts/benchmark.py --scoreboard` reproduces it on the full gold set of each
dataset. A row's `N` is the number of gold words it scored, not a sample size.

Reliable G2P gold is rare. Most gold sets are extracted from dictionaries,
scraped from a wiki, or produced by another phonemizer, so read a PER as a
direction and check its bootstrap confidence interval. A row whose gold is
espeak-ng or epitran output measures agreement with that tool, and a
divergence can mean that the spec is right. A row whose gold a language model
wrote has no error model, so it certifies nothing. Each row in
[`benchmarks/results.json`](../benchmarks/results.json) carries a `gating`
flag: a row gates a quality decision only when its provenance tier can gate,
it scored at least 20 words, and it is not a corrections overlay. The
scoreboard marks a non-gating PER with `‡`.
[benchmarks.md](evaluation/benchmarks.md#provenance-and-reliability-read-this-before-trusting-any-number)
defines the tiers.
