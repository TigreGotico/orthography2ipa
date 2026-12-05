# Getting Started

<!-- agent-hint
covers: how to transcribe text, read a spec, pick a language code, use the command line and prepare text before the lattice
source: `orthography2ipa/g2p.py`, `orthography2ipa/registry.py`, `orthography2ipa/pipeline.py`, `orthography2ipa/cli.py`, `pyproject.toml`
generated: no
verify: `PYTHONPATH=$PWD python examples/01_basic_usage.py`
see: `docs/guide/lexicon.md`, `docs/reference/api.md`, `docs/reference/cli.md`
-->

This page starts from one call, `transcribe()`, and works out to the rest of the API. It covers the specs and their two maps, beam search, language lookup, the command line, plugins and the data explorer. Every output on this page is IPA, the alphabet of the [International Phonetic Association](https://www.internationalphoneticassociation.org/content/full-ipa-chart); [ipa_reference.md](../specs/ipa_reference.md) lists the symbols that the specs use.

## Why the library has no model weights

Most G2P (grapheme-to-phoneme) tools take one of two forms. One form is a hand-tuned rule set that serves one TTS engine, such as the rules inside [espeak-ng](https://github.com/espeak-ng/espeak-ng). The other form is a trained sequence model, for one language or for many at once as in the multilingual [CharsiuG2P](https://github.com/lingjzhu/CharsiuG2P), which needs data collection and retraining. [comparison.md](../evaluation/generated/comparison.md) scores this library against both kinds on the same gold sets.

`orthography2ipa` is data. Each language is a JSON file that states which graphemes map to which IPA phonemes. A grapheme is a letter, a digraph or a trigraph. The same file states how those phonemes surface as allophones in context, and it cites the grammars and phonologies behind its mappings. To add a language, you write data, not a model or code.

This design has a consequence that you must know first. For an ambiguous spelling, the engine picks the most common reading in the language, not the reading that the context requires. No language model scores the candidates against the neighbouring words. Read the [limitations](../index.md#honest-limitations-read-this-before-you-trust-a-tier) before you use the output where a mistake is costly.

## Install

The [README](../../README.md#install) gives the install command. The runtime dependencies are [`numpy`](https://numpy.org), [`linguatag`](https://github.com/TigreGotico/linguatag) and [`phonematcher`](https://github.com/TigreGotico/phonematcher), as `pyproject.toml` lists them. `phonematcher` tells the compiler which phones are vowels, so a spec that is not precompiled needs it on the machine that compiles it. The distinctive-feature matrix that the distance metrics use is part of the package (`orthography2ipa/feats.py`). Each optional extra in this table adds one feature, and none of them changes a transcription on install:

| Extra | Adds | Use it for |
| :--- | :--- | :--- |
| `hf` | [`huggingface_hub`](https://huggingface.co/docs/huggingface_hub/index) | Lexicons fetched from a Hugging Face dataset id ([lexicon.md](lexicon.md)) |
| `lexicons` | [`o2i-lexicons`](https://github.com/TigreGotico/o2i-lexicons) | Packaged lexicons that the caller reads with `packaged_lexicon()` ([lexicon.md](lexicon.md#packaged-lexicons)) |
| `validation` | [`pydantic`](https://docs.pydantic.dev) | `orthography2ipa validate` on spec JSON files |
| `portuguese` | [`silabificador`](https://github.com/TigreGotico/silabificador) | A real Portuguese syllabifier that a caller can pass in place of the bundled vowel-group splitter |
| `test` | `pytest` and the tools that the gold-set loaders need | The test suite of a clone ([CONTRIBUTING.md](../../CONTRIBUTING.md#tests)) |

Two more extras serve the scripts of a clone and are never runtime dependencies. The `compare` extra installs four of the G2P systems that `scripts/compare_systems.py` scores: epitran, gruut, pycotovia and ahotts-g2p. The `silver-correction` extra installs the Anthropic SDK for `scripts/correct_silver_ipa.py` ([silver_correction.md](../contributing/silver_correction.md)).

## Your first transcription

`transcribe(text, language_code)` returns an IPA string with the stress marks (`ˈ`) in place:

```python
import orthography2ipa
orthography2ipa.transcribe("hello world", "en")    # 'ˈhɛləʊ ˈwɔːld'
orthography2ipa.transcribe("bona nuèit", "oc")     # 'ˈbunɔ ˈnɥɛit'
```

`transcribe()` runs a fixed pipeline. It tokenizes each word into graphemes with the spec of the target language. It then picks the most likely IPA for each grapheme, with greedy search by default. Next it applies the spec's allophone rules and stress rules, and the cross-word sandhi rules if the language has any. Data in the language's `LanguageSpec` drives each step, and no hidden model sits behind it. [architecture.md](../engine/architecture.md) gives the full order of the stages.

The library does not normalise text. Number expansion, diacritic restoration and script conversion belong to separate packages, such as [text2spoken](https://github.com/TigreGotico/text2spoken) for numbers and dates and [scriptconv](https://github.com/TigreGotico/scriptconv) for script and notation conversion. A caller passes such a step in a `Pipeline` ([Preparing text before the lattice](#preparing-text-before-the-lattice)).

## The two maps: graphemes and allophones

Each language spec keeps two maps apart, because a G2P system that mixes them gets bugs from it. The grapheme map says which phonemes a spelling can stand for. The allophone map says how a phoneme surfaces in context. Transcription, from text to phonemes, reads the grapheme map. A model of pronunciation, from phoneme to surface form, reads the allophone map.

### The grapheme map

Each grapheme key maps to a list of IPA phonemes, and the first entry is the most common one:

```python
import orthography2ipa
en = orthography2ipa.get("en-GB")
en.graphemes["th"]      # ['θ', 'ð']: the sounds of "thin" and "this"
en.graphemes["c"]       # ['k', 's']
es = orthography2ipa.get("es-ES")
es.graphemes["c"]       # ['k', 'θ']: Castilian /k/ or /θ/
es.graphemes["ll"]      # ['ʝ']: the yeísmo merger of ⟨ll⟩ with ⟨y⟩
pt_br = orthography2ipa.get("pt-BR")
pt_br.graphemes["lh"]   # ['ʎ']
```

Digraphs and trigraphs are keys of their own. The tokenizer matches the longest key first, which is the [maximal-munch](https://en.wikipedia.org/wiki/Maximal_munch) rule of lexical analysis. [tokenizer.md](../engine/tokenizer.md) explains the match.

### The allophone map

The allophone map lists the surface forms of a phoneme after the engine chooses it. The map is an inventory, not a rule: the `allophone_rules` of the spec choose the form in context ([allophony.md](../engine/allophony.md)).

```python
en.allophones["t"]      # ['t', 'tʰ', 'ʔ', 'ɾ']
# tʰ: aspirated, word-initial. ʔ: glottalised, before a pause.
# ɾ: flapped between vowels, as in American "butter".
es.allophones["b"]      # ['b', 'β']
# b: after a pause or a nasal. β: between vowels (lenition).
```

## Fetching a language spec

`transcribe()` is a wrapper. To rank alternatives, inspect allophones or compare languages, start from `get()`, which returns the `LanguageSpec`:

```python
import orthography2ipa
en = orthography2ipa.get("en-GB")     # by BCP-47 code
eng = orthography2ipa.get("eng")      # ISO 639-3 alias: the same spec object
pt_br = orthography2ipa.get("pt-BR")  # a regional variety
```

## Finding a language code

Codes are [BCP 47](https://www.rfc-editor.org/info/bcp47) tags (`pt-BR`, `en-GB`, `zh`), and [ISO 639-3](https://iso639-3.sil.org/) codes work as aliases. The set of specs changes with each data change, so no page lists it by hand. Use one of these live sources:

| Source | What it gives |
| :--- | :--- |
| `orthography2ipa list` | Each language code, and `--family <name>` filters by any step of the family path |
| `orthography2ipa.available_codes()` | The codes of the languages with cited rules, as a sorted list. `include_stubs=True` adds the stub specs |
| `orthography2ipa.available_families()` | The codes grouped by family path |
| The [explorer](#browsing-the-specs-in-the-explorer) | One browsable page for each spec |
| [languages/index.md](../languages/index.md) | The languages that have a page of notes of their own |

To see which spec a code reaches before you load it, call `resolve()`:

```python
orthography2ipa.resolve("por")    # 'pt-PT'
orthography2ipa.resolve("pt")     # 'pt-PT'
orthography2ipa.resolve("en-NZ")  # 'en-GB'
```

`get()` raises `KeyError` for a code that reaches no spec:

```python
try:
    orthography2ipa.get("xx")
except KeyError as e:
    print(e)  # "unsupported language: 'xx' is not a registered code. Close codes: ... List all codes with orthography2ipa.available_codes()."
```

An unregistered regional tag such as `en-NZ` reaches the nearest registered variety. Pass `strict=True` to `get()` to refuse that guess and get the `KeyError`. [registry.md](../reference/registry.md) gives the resolution order, the curated defaults and the alias table.

## Ranking ambiguous spellings with beam search

`transcribe()` uses greedy search, so it takes the best candidate at each grapheme. For the full ranked list, use `PhonetokTokenizer`, which runs a [beam search](https://en.wikipedia.org/wiki/Beam_search) over the candidates. The list helps you debug a bad transcription or rescore the output downstream.

```python
from orthography2ipa import get
from orthography2ipa.phonetok import PhonetokTokenizer
tok = PhonetokTokenizer(get("en-GB"))
tok.ipa_best("through")   # 'θɹɔː'
for path in tok.ipa_beam("through", beam_width=8):
    print(path.ipa, path.score)
# θɹɔː 0.0
# ðɹɔː 1.0
# θɹəʊ 1.0
# ðɹəʊ 2.0
# θɹʌf 2.0
# ðɹʌf 3.0
# θɹɒf 3.0
# θɹaʊ 4.0
```

The score is a cost, and the best path has the lowest cost. A spec without candidate weights costs each candidate by its rank: the first costs 0.0, the second 1.0 and so on. A spec with weights costs a candidate `-log(p)`. [lattice.md](../engine/lattice.md#how-cost-works) gives the rule. Only the word itself informs the ranking, as the [limitations](../index.md#honest-limitations-read-this-before-you-trust-a-tier) explain.

`G2P.transcribe_detailed` gives the ranked candidates of each word together with the transcription of the full sentence:

```python
from orthography2ipa import G2P
engine = G2P("pt-PT")
result = engine.transcribe_detailed("um café", search="beam", beam_width=4)
result.ipa                      # 'ˈũ kɐˈfɛ'
result.words[1].candidates[:3]
# (IPAPath('kɐfɛ', score=0.0), IPAPath('kafɛ', score=1.0), IPAPath('sɐfɛ', score=1.0))
```

To re-cost the candidates with your own rules, write a `LatticeRescorer`. [lattice.md](../engine/lattice.md) explains when to write one and when to keep a separate tokenizer. The downstream engines [tugaphone](https://github.com/TigreGotico/tugaphone) (Portuguese), [arbtok](https://github.com/TigreGotico/arbtok) (Arabic) and [euskaphone](https://github.com/TigreGotico/euskaphone) (Basque) are worked examples: each one adds the context that this library leaves out.

## Measuring distance between languages

The `orthography2ipa.distance` module compares two languages, or two dialects of one language, on several independent axes. [distance.md](distance.md) describes each metric and its limits, and [ancestry.md](../specs/ancestry.md) gives the variants that descent weights. The command line gives the phonological distance of two specs. The figures below are one run on the specs as they stand, and they move when a spec changes:

```bash
orthography2ipa distance pt-BR pt-PT
```

```text
Brazilian Portuguese (pt-BR) ↔ European Portuguese (pt-PT)
  combined:   0.0511
  inventory:  0.0172
  allophone:  0.8980
  grapheme:   0.0235   (orthography — not part of combined)
```

## The command line

The `orthography2ipa` command reaches the same functions from the shell:

```bash
orthography2ipa list                           # every language code
orthography2ipa list --family Romance          # matches any step of the family path
orthography2ipa list --family Ibero-Romance    # a sub-branch matches too
orthography2ipa info pt-BR                     # spec summary
orthography2ipa info pt-BR --graphemes         # the full grapheme-to-IPA map
orthography2ipa transcribe en-GB "through" --search beam --beam-width 8
```

Each subcommand accepts `--json` for output that a program reads. `orthography2ipa --help` lists the subcommands, and [reference/cli.md](../reference/cli.md) documents each flag.

## Inspecting language metadata

Each `LanguageSpec` carries its provenance and its ancestry together with the phoneme data:

```python
es = orthography2ipa.get("es-ES")
es.name      # 'Castilian Spanish'
es.family    # 'Indo-European > Italic > Romance > Ibero-Romance'
es.script    # 'Latin'
es.quality   # QualityTier.PRODUCTION: see quality_tiers.md
es.location  # Location(latitude=40.416944, longitude=-3.703333, source='wikidata', ...)
for anc in es.get_ancestors():
    print(anc)
# Ancestor('es-ES-x-medieval', parent, w=0.85)
# Ancestor('xaq', substrate, w=0.06)
# Ancestor('got', superstrate, w=0.04)
# Ancestor('xaa', adstrate, w=0.06)
```

The loader derives `family`, and no spec author writes it. It is the chain of clade nodes above the spec in the ancestry graph, joined with `" > "`. A clade node (`Romance`, `West Germanic`) is a spec for classification only, and `available_codes()` leaves it out unless you pass `include_clades=True`. Each clade node cites its [Glottolog](https://glottolog.org) languoid where one exists, and [ancestry.md](../specs/ancestry.md#clade-nodes-and-the-derived-family) explains the chain.

`location` is one representative point for the language, with the source that gave it. Most points come from Glottolog. A point from [Wikidata](https://www.wikidata.org) cites its item and property in `notes`, as the `es-ES` point above does.

## Engine options

`G2P(lang, **options)` takes these keyword options. All are optional.

| Option | Behaviour |
| :--- | :--- |
| `spec` | Run on this `LanguageSpec` and not on the registry's. Use it for a variation of a shipped spec, such as a `dataclasses.replace` copy. The engine compiles the spec to its IR once and never reads the attribute again. The compiler raises `IRUnsupportedFeature` at the first transcription for a spec that it refuses. The engine never writes to the spec, so the shared registry object is unchanged. `lang` is still resolved, and still names the language of the result |
| `expand_allophones` | Branch the beam over every allophone in `spec.allophones`, at a cost of `+0.5` per rank after the first. This adds every variant to the search space. It does not pick the variant that fits the context. Independent of `apply_allophony` |
| `apply_allophony` | Apply the `allophone_rules` of the spec after phoneme selection and the caller's rescorers, and before the stress marks and sandhi (default `True`). `False` gives the broad, phonemic output |
| `dialect_profile` | A `DIALECT_PROFILES` key that `transcribe` and `transcribe_detailed` apply to the sentence IPA. The word methods do not apply it |
| `apply_sandhi` | Apply the `sandhi_rules` of the spec (default `True`). `False` does not turn off `Pipeline(sandhi=...)` |
| `apply_stress` | Insert stress marks when the spec declares stress rules (default `True`) |
| `allow_undeclared_phonemes` | Accept a forced `<phoneme ph="...">` reading that holds a segment outside the declared inventory. The default `False` raises `MarkupError` for such a reading |
| `expose_ambiguous_endings` | Let a list-valued `grammatical_endings` entry add its lower-ranked readings to the beam (default `True`). The 1-best output is the same either way. The benchmark scoreboard sets it `False`, so that its oracle columns measure ranking error only |
| `on_unmapped` | The reaction to a character that the spec does not map. See [api_stability.md](../reference/api_stability.md#unmapped-characters) |
| `pipeline` | The steps of this engine alone. See the sections below. Another engine in the same process does not see them |

## Preparing text before the lattice

A `Pipeline` holds two roles that prepare the text. The caller supplies each one, and the library depends on neither.

```python
from functools import partial

from orthography2ipa import G2P, Pipeline


def write_out_numbers(text):
    return text.replace("2", "dois")


def add_extra_diacritics(text, lang):
    return text.replace("tranquilo", "tranqüilo") if lang == "pt-PT" else text


engine = G2P("pt-PT", pipeline=Pipeline(
    expand=write_out_numbers,
    mark=partial(add_extra_diacritics, lang="pt-PT"),
))
engine.transcribe("2 tranquilo")  # 'ˈdojʃ tɾɐ̃ˈkwilu'
```

The two functions stand in for a number expander and a diacritic marker, such as the ones a downstream package supplies.

`expand` takes a string and returns a string, and the words may change. It runs once per plain run of the input, so it never sees a `<phoneme>` tag or a forced word. A run that starts or ends with whitespace must still do so after `expand`. When the pipeline has a `mark` stage, the engine joins the runs and the forced words with no separator before `mark` reads the sentence.

`mark` takes the whole sentence after `expand` and returns the same words with marks. It runs once per call, and it sees a forced word as spelled. A forced word keeps its written surface. Removing the combining marks from the output must give the input back. If it does not, the engine raises `ValueError` and names the first word that differs.

`transcribe`, `transcribe_detailed`, `sentence_lattice` and `features` run both roles. A word method such as `transcribe_word` takes a prepared word and runs neither.

`normalizer=` and `plugins={"normalize": ...}` cannot run with these fields, and `G2P` raises `ValueError` if a caller passes both. A field replaces a `normalize` plugin that the spec names.

## Rescorers and sandhi in a pipeline

`Pipeline(rescore=...)` holds the rescorers of one engine, in order. They run in every word path, before the allophone rules of the spec.

`Pipeline(sandhi=...)` holds a `SandhiPlugin` instance. Its `apply` method gets the IPA, the spelling and the pause flag of each word, after the `sandhi_rules` of the spec, and it returns one IPA string per word. A different length raises `ValueError`. `apply_sandhi=False` turns off the rules of the spec, not this field.

`rescorer=` or `plugins={"rescore": ...}` with `rescore`, and `sentence_rescorer=` or `plugins={"sandhi": ...}` with `sandhi`, raise `ValueError`. A field replaces a plugin of that stage that the spec names.

## The deprecated stage arguments

The `G2P` arguments `normalizer=`, `rescorer=`, `sentence_rescorer=` and `plugins=` are deprecated. They keep working for one stable cycle. Each one raises a `DeprecationWarning` that names the release that removes it and the field to use.

| Deprecated argument | Use in its place |
| :--- | :--- |
| `normalizer=` | `Pipeline(expand=...)`, and `Pipeline(mark=...)` for the marks that it adds |
| `plugins={"normalize": name}` | `Pipeline(expand=...)` or `Pipeline(mark=...)`, by what the plugin does |
| `rescorer=`, `plugins={"rescore": name}` | `Pipeline(rescore=...)` |
| `sentence_rescorer=`, `plugins={"sandhi": name}` | `Pipeline(sandhi=...)` |

A `SentenceRescorer` runs before the `sandhi_rules` of the spec, and `Pipeline(sandhi=...)` runs after them. A `SandhiPlugin` gets the spelling and the pause flag of each word, which a cross-word rule needs.

## Installing and writing a plugin

A plugin is an object that does one step of the pipeline. A caller passes it to one engine in a `Pipeline` field. [architecture.md](../engine/architecture.md#pluggable-steps) lists the steps and their fields. An install of a package changes no transcription. The `portuguese` extra installs `silabificador`:

```bash
uv pip install --prerelease=allow 'orthography2ipa[portuguese]'
```

The caller then passes the syllabifier to one engine:

```python
from orthography2ipa import G2P, Pipeline
from orthography2ipa.syllabifiers import SilabificadorSyllabifier

engine = G2P("pt-PT", pipeline=Pipeline(syllabifier=SilabificadorSyllabifier()))
```

`engine.pipeline` holds the steps that this engine runs:

```python
engine.pipeline.syllabifier             # the SilabificadorSyllabifier instance
G2P("pt-PT").pipeline == Pipeline()     # True: no step, the rules alone
```

`orthography2ipa.who_answers(code)` is deprecated. It lists the installed rescorer plugins, and `G2P` does not run them.

`language_codes` is optional on `SyllabifierPlugin` and `SandhiPlugin`, because the caller chooses the engine that runs the step.

To write a plugin, do these steps:

1. Write the step. A syllabifier subclasses `SyllabifierPlugin`, and a sandhi step subclasses `SandhiPlugin`. A rescorer is a `LatticeRescorer`, and a text step is a function from text to text. The engine reads no `language_codes` and no `priority`.
2. Test the class in your own suite. Compare `G2P(lang)` with `G2P(lang, pipeline=Pipeline(...))` over words of your language, and check that a syllabifier joins back to the word. The contract checks `assert_syllabifier_conforms` and `assert_rescorer_conforms` in `orthography2ipa.conformance` are deprecated, and go in the next major release. Each call raises a `DeprecationWarning`.
3. For a syllabifier, pass an instance in `Pipeline(syllabifier=...)`. This stage has no entry point.
4. For a rescorer, pass the `LatticeRescorer` objects in `Pipeline(rescore=...)`. For a sandhi plugin, pass the instance in `Pipeline(sandhi=...)`. A text step for `Pipeline(expand=...)` or `Pipeline(mark=...)` is a function from text to text.
5. Do not register an entry point. Discovery by entry point, and the base classes `NormalizePlugin`, `RescorerPlugin` and `StressPlugin`, are deprecated and go in the next major release. A subclass of one of these classes raises a `DeprecationWarning`.

A syllabifier for Italian that closes a syllable after each vowel run joins back to each word, and moves no transcription of these words:

```python
import re
from orthography2ipa import G2P, Pipeline, SyllabifierPlugin

V = "aeiouàèéìòù"

class ItalianSyllabifier(SyllabifierPlugin):
    language_codes = ["it-IT"]

    def syllabify(self, word, lang=None):
        return re.findall(f"[^{V}]*[{V}]+(?:[^{V}]+$)?", word) or [word]

plugin = ItalianSyllabifier()
plugin.syllabify("amore")    # ['a', 'mo', 're']
words = ["amore", "casa", "parlare"]
assert all("".join(plugin.syllabify(word)) == word for word in words)
with_plugin = G2P("it-IT", pipeline=Pipeline(syllabifier=plugin))
assert [with_plugin.transcribe_word(w) for w in words] == [G2P("it-IT").transcribe_word(w) for w in words]
```

A caller passes it to one engine:

```python
from orthography2ipa import G2P, Pipeline

engine = G2P("it-IT", pipeline=Pipeline(syllabifier=plugin))
```

## Browsing the specs in the explorer

The language data explorer is one HTML page that shows each registered `LanguageSpec`. It is published at [tigregotico.pt/orthography2ipa](https://tigregotico.pt/orthography2ipa/). The page needs no network after it loads, so you can also open a local copy from disk.

The sidebar lists each code. You can search it, and filter it by family, script or quality tier. The page for one language shows these sections:

| Section | Content |
| :--- | :--- |
| Header | Name, code, family, script and the quality tier |
| Gold benchmark results | Each scored row from `benchmarks/results.json`: dataset, `n`, PER, 95% CI, exact match, provenance |
| Ancestry | The parent and the weighted ancestors, as links to their specs |
| Mappings | The grapheme table, the allophone map, the positional overrides and the allophone rules |
| Sources | The citations behind the spec: author, year, title, pages and URL |
| Notes | The notes of the spec, with input-contract warnings (Pinyin, jamo, tashkeel) set apart |

The address bar holds the selected language as a fragment, for example `#eu-x-zuberera`. Share that URL to open one language.

To build the page on your machine, run this command from a checkout:

```bash
python scripts/gen_explorer.py --write
```

The script writes `docs/explorer.html`, with the data embedded in the page. The same specs and the same results file give the same bytes on each run. The file is not in the repository, because `.gitignore` lists it. The workflow `.github/workflows/pages.yml` builds it on each push to `dev` and publishes it to the `gh-pages` branch as `index.html`. [benchmarks.md](../evaluation/benchmarks.md) and [scoreboard.md](../evaluation/generated/scoreboard.md) say how far each PER figure on the page goes.

## Where to go next

| You want to | Read |
| :--- | :--- |
| Build a pipeline on the engine | [tokenizer.md](../engine/tokenizer.md), [architecture.md](../engine/architecture.md), [lattice.md](../engine/lattice.md) |
| Feed the lattice to a learned model | [lattice.md](../engine/lattice.md#feature-export-for-a-learned-model) |
| Add or correct a language | [spec_authoring.md](../contributing/spec_authoring.md) |
| Decide if a language is accurate enough to ship | [quality_tiers.md](../specs/quality_tiers.md), [scoreboard.md](../evaluation/generated/scoreboard.md) |
| Read every field of `LanguageSpec` | [data_model.md](../specs/data_model.md) |
| Force the pronunciation of a word | [lexicon.md](lexicon.md) |

---
[Home](../index.md) · [Choose a language and a lect →](lects_and_fallback.md)
