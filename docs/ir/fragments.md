# Fragments

<!-- agent-hint
covers: what a fragment is, its scope by langs, each part with one example and its effect on a word, how to merge a fragment in Python and in the loom export, and what the unsupported part is for
source: `orthography2ipa/ir/compiler.py:_FRAGMENT_PARTS`, `orthography2ipa/ir/compiler.py:merge_fragments`, `orthography2ipa/ir/compiler.py:build_ir`, `orthography2ipa/pipeline.py:Pipeline`, `orthography2ipa/export_to_loom.py:export_to_loom`, `docs/ir/examples/fragments/`
generated: no
verify: `python -m pytest tests/test_ir_docs_examples.py tests/test_docs_examples.py -k "fragment or claims or pipeline or unsupported or export"`
see: `docs/ir/o2i-ir-v1.md`, `docs/ir/compatibility.md`, `docs/ir/host-hooks.md`, `docs/guide/loom_export.md`
-->

A fragment is a small JSON document that adds the data of a library to the IR of a language. This page is for the author of such a library. It shows each part of a fragment with one example, and the effect of the part on a word. [o2i-ir-v1.md](o2i-ir-v1.md#35-overrides-and-grammatical-endings-s3-s8b) is the normative text.

## What a fragment is

A fragment is a JSON object with an `ir_version` and any of eleven parts. `ir_version` must equal the `ir_version` of the IR, which is 1. The compiler checks every fragment, also a fragment that is out of scope, and it refuses an unknown part with `ValueError`. A typo therefore fails at once.

| Part | Holds | Lands in the IR as | Section |
| :--- | :--- | :--- | :--- |
| `langs` | The codes of the languages that the fragment applies to | nothing: it is the scope | [3.5](o2i-ir-v1.md#35-overrides-and-grammatical-endings-s3-s8b) |
| `words` | Whole words with their IPA | `word.words`, after the lexicon and before the exceptions | [3.5](o2i-ir-v1.md#35-overrides-and-grammatical-endings-s3-s8b) |
| `respell` | A spelling rewrite that runs before the rules | `respell` | [3.2.1](o2i-ir-v1.md#321-respell-s2b) |
| `sandhi` | Rules between words | `sandhi`, after the rules of the spec | [3.10.1](o2i-ir-v1.md#3101-sandhi) |
| `syllable` | Tables of the written syllable splitter | `syllable` | [3.7.6](o2i-ir-v1.md#376-fragment-syllable-tables) |
| `stress` | Keys of the `stress` block of a spec | `stress` and `syllable`, with the word tables added and the other keys replaced | [3.5.2](o2i-ir-v1.md#352-stress) |
| `allophony` | Sound rules for the stems that they list | `allophony.rules`, between the rules of the spec | [3.5.3](o2i-ir-v1.md#353-allophony) |
| `composition` | The table of first parts and their second parts | `composition`, in place of the table of the spec | [3.5.4](o2i-ir-v1.md#354-composition) |
| `compounds` | The last parts that keep their own reading in a compound, and the sounds at the seam | `word.compounds` | [3.5.6](o2i-ir-v1.md#356-listed-last-part-of-a-compound) |
| `contact` | Loanwords read through a donor language | `contact`, and the donor IRs | [3.5.1](o2i-ir-v1.md#351-contact) |
| `unsupported` | Names of the rules that the library keeps in Python | no IR field | [3.5](o2i-ir-v1.md#35-overrides-and-grammatical-endings-s3-s8b) |

Each example below is a file in the repository, and a test compiles it and checks the lines of its `text` block. A line has the form `code mode text: output without the fragment -> output with it`. The values of the examples are illustrative data, not claims about a language.

## Scope with `langs`

`langs` is a non-empty list of language codes. The compiler merges a fragment into the IR of a code only when `registry.resolve` gives the same code for one code of `langs` and for the code of the engine. The match is exact after resolution. A fragment without `langs` applies to every code. The IR does not hold `langs`: a fragment out of scope leaves the IR of that code as it was.

## `words`

`words` maps a word to its IPA. A key is lowercase NFC. A later fragment wins on a duplicate word. The table ranks after the lexicon of the host and before the exceptions of the spec. The exception of a cliticless word comes first.

`docs/ir/examples/fragments/words.json`:

```json
{"ir_version": 1, "langs": ["pt-PT"], "words": {"wifi": "ˈwifi"}}
```

The word changes in `pt-PT`. It does not change in `pt-BR`, and it does not change in the lect `pt-PT-x-lisbon`, because the scope is exact:

```text
pt-PT transcribe wifi: wiˈfi -> ˈwifi
pt-PT transcribe o wifi: u wiˈfi -> u ˈwifi
pt-BR transcribe wifi: wiˈfi -> wiˈfi
pt-PT-x-lisbon transcribe wifi: wiˈfi -> wiˈfi
```

## `respell`

`respell` rewrites the spelling of a word before the rules read it. `words` is an exact lookup. `rewrite` is a list of rows with a `pattern` and a `template`. A hit in `words` skips the rows. The rows run in order, and each row reads the output of the row before it.

`tests/data/ir_fragment_respell.json`:

```json
{"ir_version": 1, "langs": ["pt-PT"],
 "respell": {"words": {"acção": "ação", "phyton": "biton"},
             "rewrite": [{"pattern": "ph", "template": "f", "source": "invented test row"},
                         {"pattern": "fy", "template": "fi", "source": "invented test row: it reads the output of the row before"}]}}
```

```text
pt-PT transcribe acção: ɐkˈsɐ̃w̃ -> ɐˈsɐ̃w̃
pt-PT transcribe phylo: ˈfilu -> ˈfilu
pt-PT transcribe phyton: ˈfitõ -> ˈbitõ
pt-PT transcribe casa: ˈkazɐ -> ˈkazɐ
```

## `sandhi`

A `sandhi` rule changes the IPA at the edge of two words. `left` and `right` are patterns on the IPA of the two words, and `left_out` and `right_out` are the replacements. The compiler appends the rules after the rules of the spec. The rule of the example is invented: it voices a final ʃ before a word that starts with p.

`docs/ir/examples/fragments/sandhi.json`:

```json
{"ir_version": 1, "langs": ["pt-PT"],
 "sandhi": [{"left": "ʃ$", "right": "^[ˈˌ]*p", "left_out": "ʒ"}]}
```

```text
pt-PT transcribe dois pães: ˈdojʃ ˈpɐ̃j̃ʃ -> ˈdojʒ ˈpɐ̃j̃ʃ
pt-PT transcribe dois bolos: ˈdojʒ ˈboluʃ -> ˈdojʒ ˈboluʃ
```

A rule with `"scope": "word"` changes one word and has no `right`. It has `left`, `left_out`, and optionally `left_spelling` and `at`. The value of `at` is `start` (the first word of the input), `after_pause` (a word after a pause mark), `start_or_after_pause` or `any`, which is the default. The interpreter applies the word rules to each word before the pair rules, in list order, and the first rule that matches a word rewrites it. The rules of the example are invented: they put a marker before a word that starts with the letter ⟨e⟩ at the start of the input, and before a word that starts with ⟨o⟩ after a comma.

`docs/ir/examples/fragments/sandhi_word.json`:

```json
{"ir_version": 1, "langs": ["pt-PT"],
 "sandhi": [{"scope": "word", "at": "start", "left": "^([ˈˌ]*)", "left_spelling": "^e", "left_out": "E\\1"},
            {"scope": "word", "at": "after_pause", "left": "^([ˈˌ]*)", "left_spelling": "^o", "left_out": "O\\1"}]}
```

```text
pt-PT transcribe ema ovo: ˈemɐ ˈovu -> Eˈemɐ ˈovu
pt-PT transcribe ema, ovo: ˈemɐ ˈovu -> Eˈemɐ Oˈovu
pt-PT transcribe ovo ema: ˈovu ˈemɐ -> ˈovu ˈemɐ
```

## `syllable`

The `syllable` part holds tables for the written syllable splitter: glides, pairs that split, hiatus, stem cuts, prefix boundaries, seams, onsets and foreign units. A table of a fragment replaces the table of the spec with the same name as a whole. The example is the file that the conformance vectors use. It splits ⟨rr⟩ between two syllables, keeps the vowels of ⟨boo⟩ in one nucleus, and lets the onset table of the fragment replace the onset table of the spec.

`tests/data/ir_fragment_syllable.json`:

```json
{
 "ir_version": 1,
 "syllable": {
  "glides": ["i", "u", "y"],
  "heterosyllabic_pairs": ["rr", "sc", "sç", "ss", "xc"],
  "hiatus": {"glides": ["i", "u", "y"], "before": ["nh"], "codas": ["l", "m", "n", "r", "z"],
             "diphthong_words": ["ao", "aos"]},
  "stem_cuts": {"adleriano": [2, 4, 6, 7], "ruin": [2]},
  "prefix_boundaries": [{"prefix": "sub", "onset": ["l", "r"], "stems": ["linh", "loc"]}],
  "seams": {"suffixes": [{"pattern": "[^gq]uidades?$", "cut": 2}], "stems": ["constru", "distribu"],
            "next": ["i"]},
  "onsets": {"complex": ["bl", "br", "cl", "cr", "dl", "dr", "fl", "fr", "gl", "gr", "pl", "pr", "tl", "tr",
                         "vl", "vr"],
             "max_onset": 2, "digraphs": ["ch", "gu", "gü", "lh", "nh", "qu", "qü"]},
  "foreign": {"units": ["ph", "sh", "th", "tsch", "zh"],
              "pattern": "[kwyäöüë]|ck|sch|sh|th|ph|tz|eau|[bcdgt]$|ch$",
              "nuclei": ["ee", "oo", "ou"], "final_nuclei": {"eau": ["", "s", "x"], "eu": ["r", "rs"]}}
 }
}
```

The `syllables` mode of a claim line gives the written syllables with a `.` between them:

```text
pt-PT syllables carro: ca.rro -> car.ro
pt-PT syllables subliminar: sub.li.mi.nar -> su.bli.mi.nar
pt-PT syllables facebookiano: fa.ce.bo.o.ki.a.no -> fa.ce.boo.ki.a.no
```

## `stress`

The `stress` part holds keys of the `stress` block of a spec. It needs `langs`. The rows of `stress_words`, `neutral_endings`, `compound_parts` and `compound_first_parts` are added to the rows of the spec, and a row of the fragment wins. An empty table clears the table of the spec. When two fragments name the same table, the table of the later one applies. Each other key replaces the value of that key in the spec as a whole. The key `stress_words` maps a word to the stressed syllable counted from the end: 1 is the last syllable and 2 is the penultimate. The key `neutral_endings` maps an ending to the base endings that give the word its stress ([o2i-ir-v1.md, 3.8.1](o2i-ir-v1.md)).

`tests/data/ir_fragment_stress_words.json`:

```json
{"ir_version": 1, "langs": ["pt-PT"], "stress": {"stress_words": {"cactus": 2, "abut": 1, "cônjuge": 2, "tofu": 3}}}
```

```text
pt-PT transcribe cactus: kɐkˈtuʃ -> ˈkaktuʃ
pt-PT transcribe abut: ˈabut -> ɐˈbut
pt-PT transcribe tofu: tuˈfu -> tuˈfu
```

## `allophony`

The `allophony` part is a list of sound rules. A row has the keys of an `allophone_rules` row of a spec. It is the place for a sound that only some stems have: the stems stand in `word_contains_grapheme`, so the rule also reads a compound that no lexicon lists. It needs `langs`. Two more keys are optional: `before` names the rule of the spec that the row goes in front of, and `langs` narrows the row to some languages of the fragment. A row with no `before` goes after the rules of the spec.

`tests/data/ir_fragment_allophony.json`:

```json
{"ir_version": 1, "langs": ["nl-NL", "nl-BE"],
 "allophony": [{"id": "X_TIE_AFTER_OBSTRUENT", "phonemes": ["t"], "surface": "s", "grapheme": ["t"],
                "preceded_by_grapheme": ["c", "n", "p"], "followed_by_grapheme": ["ie"],
                "word_contains_grapheme": ["functie", "vakantie"]},
               {"id": "X_TIE", "phonemes": ["t"], "surface": "ts", "grapheme": ["t"], "followed_by_grapheme": ["ie"],
                "word_contains_grapheme": ["informatie"], "langs": ["nl-NL"]}]}
```

```text
nl-NL transcribe functiegroep: ˈfʏŋktiχrup -> ˈfʏŋksiχrup
nl-NL transcribe informatieavond: ˈɪnfɔɹmaːtiaːvɔnt -> ˈɪnfɔɹmaːtsiaːvɔnt
nl-BE transcribe informatieavond: ˈɪnfɔrmaːtiaːvɔnt -> ˈɪnfɔrmaːtiaːvɔnt
```

## `composition`

The `composition` part is the table that finds the start of the second part of a compound or of a prefixed word. It has the layout of the `composition` block of a spec and it replaces that block. It needs `langs`.

`tests/data/ir_fragment_composition.json`:

```json
{"ir_version": 1, "langs": ["nl-NL"],
 "composition": {"first": [{"element": "college", "stems": ["geld"]}]}}
```

```text
nl-NL transcribe collegegeldavond: ˈkɔləχəχəldaːvɔnt -> ˈkɔləχəχɛldaːvɔnt
```

## `compounds`

The `compounds` part lists the words that keep their own reading at the end of a compound. `joins` gives the sounds at the seam, in the languages of its own `langs` when it has the key. The part needs `langs`.

`docs/ir/examples/fragments/compounds.json`:

```json
{"ir_version": 1, "langs": ["nl-NL"], "words": {"deal": "ˈdil"},
 "compounds": {"last_parts": ["deal"], "joins": [{"left": "k", "right": "d", "left_out": "ɡ", "right_out": "d"}]}}
```

```text
nl-NL transcribe boekdeal: ˈbuɡdəɑl -> ˈbuɡdil
```

## `contact`

`contact` reads a word in another script through a donor language, and maps the donor phones to the phonemes of the lect. An entry names the `donor`, its `words`, a `donor_words` lexicon, `rewrite` rows and a `map` of phones. The interpreter needs the donor interpreter, so this example builds both.

`tests/data/ir_fragment_contact.json`:

```json
{"ir_version": 1, "langs": ["arz-EG"],
 "contact": [{"script": "Latn", "donor": "en-GB",
              "words": {"model": "mɒdəl"},
              "donor_words": {"bank": "bæŋk", "jazz": "dʒæz"},
              "rewrite": [{"pattern": "ŋ(?=k)", "template": "n"}],
              "map": {"dʒ": "ɡ", "θ": "s", "ð": "z"}}]}
```

```python
import json
from orthography2ipa.ir import layout
from orthography2ipa.ir.compiler import build_ir
from orthography2ipa.ir.interpreter import Interpreter

fragment = json.load(open("tests/data/ir_fragment_contact.json", encoding="utf-8"))
donor = Interpreter(layout.encode(build_ir("en-GB")))
donors = {"en-GB": (donor, fragment["contact"][0]["donor_words"])}
it = Interpreter(layout.encode(build_ir("arz-EG", fragments=[fragment])), donors=donors)
it.transcribe("model")  # 'mɑdeːl'
it.transcribe("jazz")  # 'ɡaz'
it.transcribe("bank")  # 'bank'
it.transcribe("كتاب")  # 'ˈktaːb'
```

## Merge a fragment in Python

`Pipeline(fragments=...)` passes fragments to the engine. `build_ir(code, fragments=[...])` and `compile_spec(code, fragments=[...])` pass them to the compiler:

```python
import json
from orthography2ipa import G2P, Pipeline
from orthography2ipa.ir.compiler import build_ir

fragment = json.load(open("docs/ir/examples/fragments/words.json", encoding="utf-8"))
G2P("pt-PT", pipeline=Pipeline(fragments=(fragment,))).transcribe("wifi")  # 'ˈwifi'
build_ir("pt-PT", fragments=[fragment])["word"]["words"]  # [('wifi', 'ˈwifi')]
```

The revision of the IR covers the merged fragments ([o2i-ir-v1.md, 8.1](o2i-ir-v1.md#81-versions-and-the-revision)).

## Merge a fragment in the loom export

`--fragment PATH` passes a fragment file to the export. Repeat the flag for more than one file. A later file wins on a duplicate word.

```bash
python -m orthography2ipa.export_to_loom --langs pt-PT --fragment docs/ir/examples/fragments/words.json --out voice.gguf
```

The export merges the fragment into each language in its scope. [loom_export.md](../guide/loom_export.md) shows how to check the file.

## `unsupported`

A library keeps a rule in Python when no part can express it. The `unsupported` part lists the names of those rules. The IR does not hold the list, so the part changes no output. The export records the sorted names of every fragment in the GGUF field `loom.phonemizer.unsupported`, and a library builds its limits list from the same names ([compatibility.md](compatibility.md)).

`docs/ir/examples/fragments/unsupported.json`:

```json
{"ir_version": 1, "langs": ["pt-PT"], "unsupported": ["plural: the library pluralises a word, and the IR does not"]}
```

The IR with this fragment equals the IR without it:

```python
import json
from orthography2ipa.ir.compiler import build_ir

fragment = json.load(open("docs/ir/examples/fragments/unsupported.json", encoding="utf-8"))
build_ir("pt-PT", fragments=[fragment]) == build_ir("pt-PT")  # True
```

---
[← Embed an IR in a host](embed.md) · [Home](../index.md) · [o2i-IR compatibility →](compatibility.md)
