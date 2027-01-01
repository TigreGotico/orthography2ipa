# Language JSON Schema

<!-- agent-hint
covers: every JSON key that the loader reads from a spec, with its type, default and meaning
source: `orthography2ipa/types.py`, `orthography2ipa/json_loader.py`, `orthography2ipa/schema.py`
generated: no
verify: `PYTHONPATH=$PWD python -m pytest tests/test_schema_documents_loader_keys.py`
see: `docs/specs/data_model.md`, `docs/contributing/spec_authoring.md`
-->

Each `.json` file in this directory defines one or more `LanguageSpec` entries.
Files are named `{code}.json` where `code` is the primary BCP-47 language code.

## Schema

```json
{
  "code": "es-ES",
  "name": "Spanish (Castilian)",
  "script": "Latin",
  "graphemes_base": null,
  "graphemes": {
    "a": [
      "a"
    ],
    "ch": [
      "tʃ"
    ],
    "th": {
      "ipa": ["θ", "ð"],
      "weights": [0.7, 0.3]
    }
  },
  "allophones_base": null,
  "allophones": {
    "b": [
      "b",
      "β"
    ]
  },
  "positional_graphemes_base": null,
  "positional_graphemes": {
    "b": {
      "intervocalic": [
        "β"
      ]
    }
  },
  "inherits": "la-x-hispania",
  "ancestors": [
    {
      "code": "la-x-hispania",
      "role": "parent",
      "weight": 0.80,
      "notes": "Primary descent from Hispanic Vulgar Latin"
    }
  ],
  "notes": "Peninsular Castilian with distinción."
}
```

## Fields

| Field                       | Type   | Required | Description                                  |
|-----------------------------|--------|----------|----------------------------------------------|
| `code`                      | string | yes      | BCP-47 or ISO 639 language code              |
| `name`                      | string | yes      | Human-readable language name                 |
| `script`                    | string | yes      | Primary writing script                       |
| `family`                    | string | no       | **Do not author this.** `family` is DERIVED from the clade nodes on the ancestry chain (see [Clade nodes](#clade-nodes-and-the-derived-family)). It stays accepted as an override only for groupings that are not genetic clades: creoles, constructed languages, isolates, unclassified languages. |
| `clade`                     | bool   | no       | This spec is a classification-only node: a family, not a language (default: `false`). See [Clade nodes](#clade-nodes-and-the-derived-family). |
| `graphemes`                 | object | see note | Grapheme → IPA mapping. Each value is either a plain IPA list `[str]` **or** a weighted object `{"ipa": [str], "weights": [float]}` (candidate frequencies). Both normalise to the same internal shape; absent weights == rank ordering. See [candidate scoring](../../docs/engine/lattice.md#how-cost-works). |
| `allophones`                | object | see note | Phoneme → allophone mapping (`{str: [str]}`). Derived as an identity map from `graphemes` when absent. |
| `phonemes`                  | array  | see note | The phoneme inventory, stated directly and independently of `graphemes` (`["p", "t", "k", ...]`). **A spec must declare `graphemes` or `phonemes`; it may not be silent about both.** See [The inventory](#phonemes-the-inventory-stated-directly). |
| `orthography_kind`          | string | no       | What kind of writing the graphemes are: `"native"` (default), `"romanization"`, `"transliteration"`. See [Orthography kind](#orthography-kind). |
| `positional_graphemes`      | object | no       | Position-dependent grapheme mappings         |
| `inherits`                  | string | no       | Code of the spec whose rules this spec starts from |
| `parent`                    | -      | refused  | Not a spec key: the loader raises `ValueError`. Use `inherits`, or an `ancestors` entry with the role `parent` |
| `ancestors`                 | array  | no       | Full ancestry specification                  |
| `notes`                     | string | no       | Free-form notes and sources                  |
| `graphemes_base`            | string | no       | Code to inherit graphemes from               |
| `allophones_base`           | string | no       | Code to inherit allophones from              |
| `positional_graphemes_base` | string | no       | Code to inherit positional graphemes from    |
| `word_exceptions_base`      | string | no       | Code to inherit whole-word overrides from    |
| `grammatical_endings_base`  | string | no       | Code to inherit grammatical endings from     |
| `quality`                   | string | no       | Data maturity: `"stub"`, `"skeleton"`, `"research"`, `"production"` (default: `"research"`) |
| `script_type`               | string | no       | Script typology: `"alphabet"`, `"abjad"`, `"abugida"`, `"syllabary"`, `"logographic"`, `"featural"`, `"mixed"`, `"reconstruction"` (default: `"alphabet"`) |
| `inherent_vowel`            | string | no       | For abugidas: vowel assumed when no vowel mark (e.g. `"ə"`) |
| `inherent_vowel_final`      | string | no       | What `inherent_vowel` becomes on a word-final consonant letter. Several Indo-Aryan orthographies write the inherent vowel on every consonant letter but do not pronounce it at the end of a word: Assamese ⟨বছৰ⟩ is /bɔsɔɹ/, not \*/bɔsɔɹɔ/ (Roy & Mahanta 2018). `""` deletes it; any other string substitutes that vowel. Unset (default) leaves it standing. The substitution is skipped unless the syllable being closed already has a nucleus, so it neither empties a word of its only syllable (⟨ক⟩ stays /kɔ/) nor manufactures a complex coda (⟨অংক⟩ stays /ɔŋkɔ/): the floor `requires_other_nucleus` puts under a vowel-deleting rule, applied where the vowel is unwritten and so has no slot to target |
| `virama_final_vowel`        | string | no       | What an ABSOLUTE word-final virama-marked consonant is realised with, instead of true deletion. A virama elsewhere still deletes the inherent vowel to form its conjunct (C+virama+C). Malayalam's word-final consonant+chandrakkala is not mute but carries the non-phonemic "enunciative" [ɨ] (samvrutokaram): ⟨അത്⟩ /ɐd̪ɨ/ 'that', not */ɐd̪/ (Valentine 1976; Mohanan 1986; Asher & Kumari 1997; Namboodiripad & Garellek 2017: 115). Unset (default) leaves virama-final deletion in place. |
| `consonant_marks`           | array  | no       | Combining marks that stay part of the consonant letter before them in an abugida, one codepoint per entry, such as the nukta (`["\u093c"]` for Hindi). A grapheme key made of a letter followed only by listed marks takes the inherent vowel as the plain letter does: ⟨क़लम⟩ is /qələm/, as ⟨कलम⟩ is /kələm/. Any other key that ends in a combining mark reads as that mark and takes no inherent vowel. Empty (default) lists no mark. |
| `vowel_graphemes`           | array  | no       | Whole grapheme strings this spec declares vowel letters, overriding the closed Latin/Greek/harakat inventory (e.g. `["w"]` for Hmong RPA ⟨w⟩ = /ɨ/). Empty (default) keeps the closed-inventory answer. See [data_model.md](../../docs/specs/data_model.md#vowel_graphemes-overriding-a-closed-inventory-consonant-letter). |
| `trailing_vowel_axis_digraphs` | array | no    | Multi-letter vowel graphemes (matched case-insensitively) for which the AFTER_FRONT_VOWEL/AFTER_BACK_VOWEL axis for a FOLLOWING grapheme is read off the digraph's trailing letter rather than its opening one, e.g. `["ía", "úa"]` for Old Irish, where quality under *caol le caol* is set by the digraph's closing letter. Empty (default) keeps the opening-letter (`grapheme[0]`) reading every other spec uses. |
| `prevocalic_glide_backoff` | array | no | Multigraphs (matched case-insensitively) whose last letter is a glide that opens the next syllable when a vowel letter follows, e.g. `["ew"]` for Limburgish, where ⟨geweun⟩ is ⟨g·e·w·eu·n⟩. Before a vowel letter the tokenizer backs off to the multigraph without its last letter, when that shorter key and the last letter are both graphemes of the spec. Before a consonant or at the end of a word the multigraph is kept (⟨kew⟩). Empty (default) cuts no multigraph. |
| `consonant_nuclei`          | object | no       | Consonant letters that spell a syllable's nucleus, mapped to that nucleus (`{"ว": "uːa"}` for Thai ⟨กรวด⟩ /kruːat̚/). A listed letter is read as the nucleus only when the syllable has no nucleus yet, the next letter is a consonant, and nothing after that consonant supplies a vowel; elsewhere it keeps its ordinary reading. The consonant before it then takes no inherent vowel, and a cluster key ending in the letter backs off to its head. Unset (default) changes nothing |
| `word_internal_apostrophe`  | bool   | no       | An apostrophe (`'` or `’`) between two letters is part of the written word, as in English `doesn't` and `that's`. The whole token is then the unit looked up in `word_exceptions` and the lexicon of the engine, and the unit transcribed. The same holds for an elided clitic, as in French `l'homme` [lɔm]: clitic and host are one unit, and the clitic's consonant is not word-final. Default `false`: the mark is a boundary and splits two words (German `geht's`). An apostrophe at the end of a token is unaffected. An apostrophe at the start of a token stays part of the word only when `word_exceptions` or the lexicon lists the word with it, as English `'re` and `'ve` (the detached clitics of `they 're`, `we 've`). A word in single quotes (`'we'`) is read as the bare word. Inherited along `graphemes_base`; a spec states `false` to opt out. |
| `apostrophe_elision`        | bool   | no       | An apostrophe inside a word ends an elided clitic: the clitic lost its final vowel before a vowel-initial host (French `l'hiver`, Italian `dell'uomo`, Portuguese `d'Os`). A word with no whole-word entry of its own then takes the host's `word_exceptions` or lexicon entry with the clitic's reading in front (`l'hiver` [livɛʁ]), or with no entry the reading that the rules give the host alone (`l'ultima` [ˈlultima]), and it is a prosodic clitic when its host is one (`d'Os` reads as `dos`). The apostrophe counts only with a consonant grapheme before it and a vowel letter or `h` after it. The tokenizer's vowel gate for a consonant-plus-`u`/`i` grapheme then reads the letter after the apostrophe as the letter that follows it (French `qu'il`: `qu` before `i`), unless the spec spells a sound with that apostrophe (a glottal stop). Needs `word_internal_apostrophe`. Default `false`: English keeps the apostrophe for contractions, and `Chang'an` holds no clitic. Inherited along `graphemes_base`. |
| `apostrophe_suffixes`       | object | no       | Suffixes that follow an apostrophe, each with its IPA (Dutch `{"s": "s", "tje": "tjə"}`). The word before the last apostrophe is read as a word of its own, with its `word_exceptions` or lexicon entry, and the IPA of the suffix follows it: `baby's` is the reading of `baby` and [s]. The letter before the apostrophe must be alphabetic. An entry for the whole word wins. Needs `word_internal_apostrophe`. Unset (default) changes nothing. Inherited along `graphemes_base`. |
| `codas`                     | array  | no       | IPA segments a syllable of the language may close on (Lao `["p̚", "t̚", "k̚", "ʔ", "m", "n", "ŋ", "w", "j"]`). Where a spec declares them, a preposed vowel before a silent-head digraph is not read as putting the head in the onset and the tail in the coda when the tail's segment is not in the list; the head stays a tone-class marker. Empty (default) means the inventory is not stated and nothing is refused, so a spec without the field reads as before |
| `optional_marks`            | array  | no       | The diacritics this orthography often omits, such as the Arabic ḥarakāt or the Hebrew niqqud. They change no transcription. `orthography2ipa.underspecification` reads them to report where a reading is a guess. |
| `fold_diacritics`           | array  | no       | Combining marks that the loader strips from the input before tokenizing, one codepoint per entry. Use it for a mark that is not a segment, such as the Ancient Greek pitch accents: ⟨λόγος⟩ then reads as ⟨λογος⟩. A mark that is a segment belongs in `graphemes`. |
| `dependent_vowels`          | array  | no       | Dependent vowel signs that cancel the inherent vowel, for scripts where Unicode does not mark them as combining (Thai ⟨า ะ⟩, Lao ⟨າ ະ⟩). Devanagari and most Brahmic scripts do not need it. |
| `preposed_vowels`           | array  | no       | Vowel signs written before their consonant and read after it (Thai ⟨เ แ โ ใ ไ⟩). The tokenizer emits the consonant first, so ⟨เก⟩ reads /keː/. |
| `coda_no_inherent_vowel`    | bool   | no       | A bare consonant letter that closes a syllable takes no inherent vowel, when the token before it already gave the syllable its nucleus (default `false`). Tai abugidas write no vowel sign on a coda: Lao ⟨ລາວ⟩ is /laːw/, and without the flag it reads /laːʋo/. The `"after_vowel"` readings of a spec bound the search for the nucleus ([Positional Grapheme Keys](#positional-grapheme-keys)). |
| `collapse_geminates`        | bool   | no       | Merge the two phonemes of a doubled consonant letter into one (default `false`). Set it where doubling spells a single short consonant, as in English ⟨summer⟩ /sʌmə/. A language that contrasts length (Italian, Finnish, Arabic) leaves it off. |
| `doubled_letters_geminate`  | bool   | no       | Two identical adjacent consonant letters spell one long segment, so an allophone rule cannot rewrite one half (default `true`). Set `false` for a consonant-skeleton transliteration such as Egyptological ⟨bbr⟩, where the two letters are two consonants. |
| `constrain_onsets`          | bool   | no       | Limit the syllabifier's maximal onset to the onset shapes in `orthography2ipa.stress` (default `false`). These shapes fit Germanic and Romance. Do not set it for a language with other onsets, such as Greek ⟨κτ σμ⟩. Inherited along `graphemes_base`. A spec states `false` to opt out. |
| `allophone_passes`          | int    | no       | How many times the `allophone_rules` pass runs (default `1`). Each extra pass reads the previous pass's output, so one rule can feed another: pt-BR ⟨estes⟩ raises its final vowel to [i] and then affricates the /t/. Not inherited. |
| `plugins`                   | object | no       | Deprecated: `G2P` raises a `DeprecationWarning` for a spec that sets it, once per engine. The plugin to use for a pipeline stage, keyed by stage (`normalize`, `stress`, `rescore`, `sandhi`) and naming an entry point: `{"sandhi": "arbtok"}`. A named plugin that is not installed raises `MissingPlugin`. No shipped spec declares it. The `Pipeline` field of a stage overrides the plugin named here. The deprecated `G2P(code, plugins=...)` takes the same mapping. See `orthography2ipa/plugins.py`. |
| `iso639_3`                  | string | no       | ISO 639-3 three-letter code for cross-referencing |
| `sandhi_rules`              | array  | no       | Cross-word-boundary phonological rules       |
| `drop_sandhi`               | array  | no       | Ids of inherited `sandhi_rules` that the spec does not apply. Its children inherit the list without them. An id that names no inherited rule raises `ValueError` at load. Example: a colloquial Arabic root drops the MSA rule `AR_HAMZAT_WASL_WORD`. |
| `stress`                    | object or `false` | no | Declarative stress placement (see [Stress Schema](#stress-schema)); `false` opts out of an inherited block |
| `lexicon_base`              | string or `false` | no | Code of the spec whose packaged lexicon this spec inherits. The default is the `graphemes_base`, when that is the same language (same or absent `iso639_3`). `false` turns the inheritance off, for a lect whose sounds differ from those of the parent: a lexicon row holds the finished reading of the parent, and no rule of the child changes it. Own rows win over inherited rows, and so does a `word_exceptions` entry that differs from that of the parent. Only `packaged_lexicon()` reads the key, and the spec holds no lexicon |
| `composition`               | object | no       | The morpheme-boundary table (see [Composition Schema](#composition-schema)). A spec with no block of its own takes the block of its `graphemes_base`, else of the same-language `inherits` spec. The IR route (`G2P`) reads it; `PhonetokTokenizer` does not |
| `word_exceptions`           | object | no       | Whole-word overrides for a closed irregular set that a grammar lists in full (`{"one": "wʌn"}`), never dictionary words ([spec_authoring.md](../../docs/contributing/spec_authoring.md#supply-a-lexicon-never-bundle-one)); beats the rules. The lexicon of the engine (`Pipeline(lexicon=...)`) beats it, unless the word is in `cliticless_words` ([lexicon.md](../../docs/guide/lexicon.md)) |
| `grammatical_endings`       | object | no       | Suffix morphology: orthographic ending → IPA at the effective word end (`{"tion": "ʃən"}`), or an ordered candidate list for an ending that is genuinely ambiguous (`{"ent": [null, ""]}`); see [Grammatical endings](#grammatical-endings) |
| `allophone_rules`          | array  | no       | Post-lexical `phoneme → surface` rewrites (see [Allophone Rule Schema](#allophone-rule-schema) and [allophony](../../docs/engine/allophony.md)) |
| `tone_rules`                | object | no       | Tone the orthography spells with the SHAPE of the syllable rather than with a tone letter (see [Tone Rules Schema](#tone-rules-schema)) |
| `tone_inventory`            | object | no       | IPA tone mark → label (e.g. `{"˥": "high"}`) |
| `tone_marks_syllable_final` | bool   | no       | Dock every tone mark at the end of its syllable. Set it when the orthography writes tone on the nucleus letter, so that ⟨ōng⟩ comes out `oŋ³³` and not `o³³ŋ` |
| `sources`                   | array  | no       | Works consulted for the phonological claims in this spec (see Sources Schema below). A Wikipedia article is not a source; see `wikipedia` below |
| `phoible_id`                | string | no       | PHOIBLE identifier: attested phoneme inventories, the reference a spec's emitted phoneme set can be validated against |
| `wals_code`                 | string | no       | WALS (World Atlas of Language Structures) code: typological cross-reference |
| `wikipedia`                 | array  | no       | Wikipedia article URLs (`https://<lang>.wikipedia.org/wiki/…`): a reading path into the literature, not itself a citation; see Sources Schema below |
| `urls`                      | array  | no       | Other reference URLs (Glottolog, Ethnologue, dialect articles, …) |
| `orthography_standard`      | object | no       | The official published spelling norm, when the language has one (see [Orthography Standard Schema](#orthography-standard-schema)) |
| `location`                  | object | no       | Representative point for where the variety is spoken (see [Location Schema](#location-schema)) |
| `timespan`                  | object | no       | Attestation period (see [Timespan Schema](#timespan-schema)) |
| `valid_ceiling`             | object | no       | Measured PER floors once an orthographically-unwritten contrast is folded out of both sides, keyed by the gold **dataset** each was measured against (see [Valid Ceiling Schema](#valid-ceiling-schema)) |
| `audit`                     | object | no       | Machine-readable audit conclusions, keyed by the gold **dataset** each was reached against (see [Audit Schema](#audit-schema)) |
| *(lexicon)*                 | n/a | n/a | **Not a spec field, and never bundled.** A word lexicon is a corpus, not a description of a language. Supply one at runtime from a local file, a URL or a Hugging Face id: `G2P("en-GB", pipeline=Pipeline(lexicon=load_lexicon("hf://TigreGotico/en-lexicon/en-GB.tsv")))`. A separate package such as `o2i-lexicons` (the `lexicons` extra) can supply one through the `orthography2ipa.lexicons` entry points, and the caller reads it with `packaged_lexicon()`. Its patches, the words that a rule could reach but does not yet, come through the `orthography2ipa.lexicon_patches` entry points, and the caller reads them only with `packaged_lexicon(code, patches=True)`. |

## Clade Nodes and the Derived `family`

A language family is a **clade node**: a spec file whose JSON sets
`"clade": true` and carries classification and nothing else: a `name`, a
`inherits` pointing at the next clade up, and (optionally) sources, identifiers and
a centroid `location`. It has no graphemes and no allophones, is never inherited
from, is never a data source, and is excluded from `available_codes()` unless
`include_clades=True` is passed.

```json
{
  "code": "x-clade-iberrom",
  "name": "Ibero-Romance",
  "clade": true,
  "script": "Zyyy",
  "quality": "stub",
  "graphemes": {},
  "allophones": {},
  "inherits": "la-x-hispania",
  "notes": "Classification-only clade node for the Ibero-Romance branch."
}
```

Clade files are named `x-clade-{slug}.json`, use `Zyyy` (undetermined) as their
script, and sit at `quality: "stub"` with empty maps. A clade's `inherits` is
whatever comes next up the chain: another clade, or the ancestral language the
branch descends from (`la-x-hispania` here).

The loader derives each spec's `family_path` by walking `inherits` upwards and
collecting the clade names it passes, broadest first; `family` is that path joined
with `" > "`:

```python
get("pt-BR").family_path   # ('Indo-European', 'Italic', 'Romance', 'Ibero-Romance')
get("pt-BR").family        # 'Indo-European > Italic > Romance > Ibero-Romance'
```

So a language is classified by pointing its `inherits` at the right node, never by
authoring a `family` string. If the clade does not exist yet, add the node. The
CLI filter matches any single step of the path, so `--family Romance` and
`--family Ibero-Romance` both return `pt-BR`.

## `phonemes`: the inventory, stated directly

A language's sounds are not a property of its writing system. Most of the world's
languages are unwritten or barely written (PHOIBLE catalogues inventories for
thousands of them), and a logographic script encodes no sound at all, so reading
the inventory out of the spelling cannot work for either.

```json
{
  "code": "zh-Hani",
  "name": "Chinese (Han script)",
  "script": "Han",
  "script_type": "logographic",
  "orthography_kind": "native",
  "graphemes": {},
  "allophones": {},
  "phonemes": ["p", "pʰ", "m", "f", "t", "tʰ", "n", "l", "..."]
}
```

When `phonemes` is absent the inventory is DERIVED from `graphemes` (every phoneme
any grapheme can produce) so a spec that declares nothing keeps the inventory it
always had. That derivation is a **fallback, not the definition**: it reads the
sounds out of the spelling, which is backwards, and it is why a reconstructed
language (Proto-Indo-European) once had to fake an identity orthography, `p` → [p],
merely to have an inventory at all. A reconstruction now declares its 30 phonemes.

**Integrity invariant:** a spec must declare `graphemes` **or** `phonemes`. It may
not be silent about both. "Every language has graphemes" is false (logographic
scripts and unwritten languages are the counterexamples) but a spec that has
neither sounds nor spelling describes nothing.

## Orthography kind

`orthography_kind` says what kind of writing a spec's `graphemes` encode, because
Han characters, Pinyin and Buckwalter ASCII are three different claims:

| Value | Meaning | Standards body |
|---|---|---|
| `native` (default) | The language's own writing system | Usually |
| `romanization` | An alternative orthography people READ AND WRITE: Pinyin (ISO 7098), Jyutping, Hepburn. A real orthography *of* the language, usually a plain alphabet, which is why it can be rule-transcribed when the native script cannot. | Yes |
| `transliteration` | A lossless machine re-encoding of ANOTHER script: Buckwalter, ITRANS, Harvard-Kyoto. Nobody reads it as a language, and it inherits every limit of the script it re-encodes. | No: that absence is the tell |

So `zh` is a **romanization** (it reads Pinyin, not Hanzi), `zh-Hani` is the
**native** spec with an empty grapheme map and a declared phonology, and
`ar-Latn-x-buckwalt` is a **transliteration**. See
[orthography kind](../../docs/specs/data_model.md#orthography_kind-native-scripts-romanizations-and-transliterations).

## Inheritance

The `*_base` fields support data inheritance. When set, the loader:

1. Loads the referenced spec's data for that field
2. Merges the current file's data on top, one level deep (overrides only)

```json
{
  "code": "es-ES-x-andalusi-w",
  "graphemes_base": "es-ES",
  "graphemes": {
    "c": [
      "k",
      "s",
      "θ"
    ],
    "z": [
      "s",
      "θ"
    ],
    "s": [
      "s",
      "h"
    ],
    "ll": [
      "ʝ"
    ]
  }
}
```

The loader resolves `es-ES` first, copies its graphemes, then overlays
the four overridden entries.

The merge is one level deep. The loader replaces the value of each key that
the current file states. For `positional_graphemes`, the key is the letter and
the value is that letter's full context object. A child file that states one
context for a letter removes all the other contexts that the base file gives to
that letter.

For example, `es-ES` gives `n` the contexts `word_final` and
`before_consonant`. The child spec `es-CU` states `default` and `word_final`
for `n`, so the loaded `es-CU` spec has no `before_consonant` context for `n`.

To keep a context from the base file, write it again in the child file.

> To mark a deletion, when a grapheme is no longer valid or an allophone no longer present, it can be set to None
> explicitly to avoid inheritance

## Sandhi Rule Schema

```json
{
  "sandhi_rules": [
    {
      "id": "FR_LIAISON_Z",
      "name": "z-liaison",
      "left_context": "z$",
      "right_context": "^[aeiouɛɔɑãɛ̃ɔ̃]",
      "transform": "z‿",
      "obligatory": true,
      "notes": "les amis → /lez‿ami/"
    }
  ]
}
```

| Sandhi Field   | Type   | Required | Description                          |
|----------------|--------|----------|--------------------------------------|
| `id`           | string | yes      | Unique rule identifier               |
| `name`         | string | yes      | Human-readable name                  |
| `left_context` | string | yes      | Regex on word-final IPA              |
| `right_context`| string | yes      | Regex on next-word-initial IPA       |
| `transform`    | string | no       | Replacement for the `left_context` match in the left word. Absent or `null` leaves the left word unchanged. `""` deletes the match |
| `right_transform` | string | no    | Replacement for the `right_context` match in the right word. Absent or `null` (default) leaves the right word unchanged. Use it when the next word changes, as in Catalan spirantization of a word-initial /b d ɡ/ after a continuant |
| `left_spelling` | string | no     | Regex that must also find a match in the spelling of the left word. Absent or `null` (default) sets no spelling condition |
| `right_spelling` | string | no    | Regex that must also find a match in the spelling of the right word. Absent or `null` (default) sets no spelling condition |
| `left_joined_spelling` | string | no | Regex that must also find a match in the joined spelling of the left word. Absent or `null` (default) sets no condition |
| `right_joined_spelling` | string | no | Regex that must also find a match in the joined spelling of the right word. Absent or `null` (default) sets no condition |
| `obligatory`   | bool   | no       | Whether rule is obligatory (default: true) |
| `notes`        | string | no       | Optional notes                       |
| `source_id` | string | no | The `id` of an entry in this spec's `sources`. Citation metadata, ignored by the loader and the IR. See [citations](../../docs/specs/citations.md) |
| `locator` | string | no | Page or section in that source, for example `p. 46` |
| `citation_status` | string | no | `cited`, `inferred`, `partial` or `unsourced`. `cited` needs a `source_id`. `partial`: a source reports the change, not its exact value or scope. Absent: derived from `notes` |

The IPA contexts cannot tell apart two words that sound the same: French
⟨cent⟩ and ⟨sang⟩ are both [sɑ̃], and only ⟨cent ans⟩ links with [t]. A rule
then adds a spelling condition, and it fires only when its IPA contexts and
its spelling conditions all hold. The spelling of a word is its written form,
casefolded and without the punctuation around it, so a pattern names
lowercase letters. A hyphen ends a word: in ⟨vingt-deux⟩ the spellings are
`vingt` and `deux`. The joined spelling of a word joined to the one before
by a hyphen is that word, `-` and the word; for any other word it is the
spelling. It spans at most two words. In ⟨quatre-vingt-deux⟩ the joined
spellings are `quatre`, `quatre-vingt` and `vingt-deux`, so
`"left_joined_spelling": "^(?!quatre-vingt$)"` tells ⟨vingt-deux⟩ from
⟨quatre-vingt-deux⟩. An anchored word list in a joined spelling also says
that the word is not joined: `"left_joined_spelling": "^(?:les|des)$"` holds
for ⟨les amis⟩ and not for ⟨donne-les à⟩.

A rule with a spelling condition does not fire when the caller of
`SandhiEngine.apply` passes no spellings. Keep a rule that must run without
them free of spelling conditions, and state a spelling exception as a rule of
its own, ordered before it.

```json
{
  "id": "FR_NEUF_V_BEFORE_ANS",
  "name": "neuf ans",
  "left_context": "^nœf$",
  "right_context": "^ɑ̃$",
  "right_spelling": "^ans$",
  "transform": "nœv‿"
}
```

Sandhi rules inherit by id, like allophone rules. A child spec switches off
an inherited sandhi rule by redeclaring its `id` with the context `(?!)`, a
pattern that never matches, and `transform` `""`. The language atlas lists
such a rule as switched off, not as a rule the spec applies.

A sandhi rule applies only within its prosodic domain (Nespor & Vogel 1986,
*Prosodic Phonology*). Punctuation that writes a pause (a comma, a full stop,
and their equivalents in every script) closes the intonational phrase (IP),
and no rule of any language reaches across that break.

The engine blocks at IP boundaries only, and there is no field for it: it is a
property of the rule type, not a per-rule choice. This is a LOWER BOUND, not
the full story. Most cross-word rules take the smaller phonological phrase (φ)
as their domain, and φ boundaries also fall clause-internally where no
punctuation is written, so IP-only blocking UNDER-restricts. A per-rule
prosodic domain (`"domain": "phi"` blocking φ-internally too) is a possible
future refinement; it needs a φ-parser the engine does not have and evidence
per rule, so it is deliberately not added here.

## Allophone Rule Schema

`allophone_rules` is the POST-lexical half of the "two maps": an ordered
list of declarative, context-conditioned `phoneme → surface` rewrites (the
mirror of `positional_graphemes`, on the phoneme side). They compile into a
lattice rescorer the engine applies after phoneme selection and before
stress/sandhi. Empty by default → no-op: the rules alone decide the output. See
[allophony](../../docs/engine/allophony.md).

```json
{
  "allophone_rules": [
    {
      "id": "CA_DEVOICE_D",
      "phonemes": ["d"],
      "surface": "t",
      "word_final": true,
      "notes": "Final-obstruent devoicing: word-final /d/ → [t]."
    },
    {
      "id": "CA_NASAL_VELAR",
      "phonemes": ["n"],
      "surface": "ŋ",
      "followed_by_phoneme": ["k", "ɡ"],
      "notes": "Nasal place assimilation: /n/ → [ŋ] before a velar."
    }
  ]
}
```

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Unique rule identifier (id-keyed inheritance overlay, like `sandhi_rules`) |
| `phonemes` | string \| array | yes | Target underlying phoneme(s); a bare string is accepted. `""` targets a slot that the tables read as silent, so a rule can give a silent letter a sound in one context: English word-final ⟨e⟩ is `""`, and `EN_GB_FINAL_E_SOLE_VOWEL` reads it /iː/ when it is the only vowel of the word |
| `surface` | string | yes, unless `append` | Surface realisation the matched phoneme is rewritten to |
| `append` | string | no | IPA inserted AFTER the matched phoneme, which is otherwise left alone, so one rule states an insertion for a whole class of targets: what epenthesis needs, since a fixed `surface` can only name one target's output. Mutually exclusive with `surface`. See [allophony](../../docs/engine/allophony.md#inserting-instead-of-rewriting-append) and the Egyptian (`egy`) reading convention |
| `word_initial` | bool | no | Require (or, if `false`, forbid) word-initial position |
| `word_final` | bool | no | Require (or forbid) word-final position |
| `stem_initial` | bool | no | Require (or forbid) that the slot starts the second part of a compound or prefixed word, as `composition` finds it. IR route only |
| `stem_final` | bool | no | Require (or forbid) that the next slot starts such a second part, so that the slot ends the first part. IR route only |
| `stem_follows` | int | no | Require that the slot this many places to the right starts such a second part. `1` is the same as `stem_final: true`. Portuguese ⟨foto⟩ + ⟨cópia⟩: the first ⟨o⟩ has the value `3`. IR route only |
| `stress` | string | no | `"stressed"`, `"unstressed"`, `"pretonic"`, `"posttonic"` or `"secondary"`: engine path only (needs stress context). `"secondary"` is a syllable with the secondary stress of `secondary_stress`; `"unstressed"` includes it |
| `syllable_position` | string | no | `"onset"` / `"coda"` / `"nucleus"` (maximal-onset heuristic) |
| `preceded_by` | string | no | Previous-grapheme class: `vowel`, `consonant`, `consonant_cluster`, `coda`, `coda_nasal`, `front_vowel`, `back_vowel`, `palatal`, `emphatic`, `word_boundary`. `consonant_cluster` = the neighbour begins two or more consonant segments counting away from this grapheme (a geminate, a multi-consonant grapheme such as ⟨x⟩ /ks/, or a consonant whose own neighbour is a consonant) (the context closed-syllable shortening and complementary quantity need. `coda` = the neighbour is in coda position; `coda_nasal` = a coda nasal) what a vowel nasalises before (⟨bon⟩ [bɔ̃] vs ⟨bonne⟩ [bɔn]). `emphatic` = a pharyngealized ("emphatic") consonant, decided by the neighbour's IPA carrying the `ˤ` diacritic (`orthography2ipa.vowels.is_pharyngealized_consonant`): a generic feature class (not Arabic-specific) that backs emphasis-spread/tafkhim vowel backing (Watson 2002; Davis 1995). **Never enumerate clusters or nasal vowels as grapheme keys** (⟨an⟩ is not a digraph); see [allophony](../../docs/engine/allophony.md#consonant_cluster) |
| `followed_by` | string | no | Next-grapheme class (same value set) |
| `preceded_by_phoneme` | array | no | Previous slot's chosen phoneme must be one of these |
| `followed_by_phoneme` | array | no | Next slot's chosen phoneme must be one of these |
| `preceded_by_2` | string | no | The `preceded_by` class, tested on the grapheme two slots back. The value set also has `"any"`, which matches any grapheme |
| `followed_by_2` | string | no | The `followed_by` class, tested two slots ahead. Russian ⟨любовь⟩ [lʲʊˈbofʲ] devoices ⟨в⟩ because the silent ⟨ь⟩ after it is word-final: `followed_by_phoneme: ["ʲ"]` with `followed_by_2: "word_boundary"` |
| `preceded_by_3` | string | no | The `preceded_by` class, tested three slots back. English ⟨-ed⟩ uses it to tell a stem plus ending from a stem that is only ⟨fed⟩ |
| `followed_by_3` | string | no | The `followed_by` class, tested three slots ahead. Portuguese ⟨homens⟩ uses it to find a word-final ⟨-ens⟩ |
| `preceded_by_phoneme_2` | array | no | The underlying phoneme two slots back must be one of these. The engine reads the first declared candidate of that grapheme, before any rule runs |
| `followed_by_phoneme_2` | array | no | The underlying phoneme two slots ahead must be one of these. Russian ⟨гости⟩ softens ⟨с⟩ because the ⟨т⟩ after it stands before a soft vowel |
| `followed_by_phoneme_3` | array | no | The underlying phoneme three slots ahead must be one of these, read like `followed_by_phoneme_2`: the first segment of the grapheme's first declared candidate. fr-FR-x-midi closes ⟨o⟩ in ⟨cobra⟩ [kobʁa] because a full vowel, not a schwa, follows the onset [bʁ] |
| `preceded_by_surface_phoneme_2` | array | no | The surface candidate two slots back must be one of these. The engine reads the lattice slot as earlier passes left it, not the declared order |
| `preceded_by_grapheme` | array | no | Previous slot's source grapheme must be one of these (case-insensitive). The backward twin of `followed_by_grapheme`, for a trigger letter that spells nothing |
| `followed_by_grapheme` | array | no | Next slot's source grapheme must be one of these (case-insensitive). For processes a letter group triggers while its phoneme hides the cluster (Swedish short vowel before ⟨ng⟩ ⟨nk⟩ ⟨sk⟩) |
| `followed_by_grapheme_2` | array | no | Source grapheme two slots ahead must be one of these (case-insensitive). The twin of `followed_by_grapheme` one slot further. Arabic ⟨ك⟩ before the digraph ⟨ِي⟩ and an alif keeps its stop, but the first candidate of ⟨ا⟩ is the hamza /ʔ/, as it is for ⟨ء⟩, so `followed_by_phoneme_2` cannot tell the two apart |
| `followed_by_grapheme_not` | array | no | Next slot's source grapheme must NOT be one of these. For shortness-marking letter groups whose phonemes look like plain single consonants (German ⟨ss⟩ ⟨ck⟩ ⟨tz⟩ ⟨ng⟩) |
| `word_contains_grapheme` | array | no | At least one of these letters occurs ANYWHERE in the source word (case-insensitive). Word scope, not neighbour scope: some orthographies mark a property of the whole word on a single consonant letter standing any distance from the segment it conditions. Ottoman Turkish (`ota`) is the motivating case: the abjad leaves most vowels unwritten and signals which member of a vowel-harmony pair is meant by whether the word is spelt with a hard letter ⟨ح خ ص ض ط ظ ع غ ق⟩ or a soft one ⟨ت س ك گ ه⟩. The check is a raw substring test over the joined source word, so a multi-character grapheme key matches wherever that sequence occurs as a substring, not by slot-grapheme membership |
| `word_contains_grapheme_not` | array | no | None of these letters occurs anywhere in the source word. The negative twin of `word_contains_grapheme`, so an unmarked-harmony default can be stated as "no hard letter anywhere" instead of enumerated |
| `requires_other_nucleus` | bool | no | Require (or, if `false`, forbid) that some OTHER slot in the word carries a syllable nucleus. A vowel-deleting rule (`surface: ""`) must not empty the word of its only nucleus: every prosodic word contains at least one syllable (Hayes 2009; Blevins 1995). Romanian's asyllabic word-final ⟨i⟩ is the motivating case: ⟨lupi⟩ is [lupʲ], but the monosyllables ⟨și⟩ [ʃi], ⟨fi⟩ [fi], ⟨zi⟩ [zi] keep a full vowel (Chitoran 2002) |
| `followed_by_nucleus` | bool | no | Require (or, if `false`, forbid) that a syllable nucleus occurs LATER in the word than this slot: the final-syllable predicate. `false` selects the last nucleus of the word, `true` every earlier one. Unlike `requires_other_nucleus`, which is direction-blind, this one carries the direction that non-final reduction and final-syllable strengthening both need |
| `grapheme` | array | no | The slot's own source grapheme must be one of these (case-insensitive). Portuguese reduced ⟨o⟩ and lexical ⟨u⟩ are both [u], and only the source letter tells them apart |
| `word` | array | no | The whole source word must be one of these (case-insensitive). A lexeme-level condition for facts that only the word decides, such as Portuguese ⟨sopa⟩ [ˈsopɐ] against ⟨sova⟩ [ˈsɔvɐ]. Unlike `word_exceptions`, it changes one segment and leaves the rest to the rules |
| `mutates_neighbor` | string | no | An IPA modifier (e.g. `"ʲ"`) this rule ADDS to an adjacent slot's candidate when it fires: paired with `surface: ""` this is the "marker grapheme" pattern: a letter that deletes itself while palatalising (or otherwise mutating) a neighbour, atomically. Requires `mutates_neighbor_side`. See [allophony](../../docs/engine/allophony.md#marker-graphemes-delete-a-vowel-while-mutating-a-neighbour) and the Manx (`gv`) slender-marking rules. |
| `mutates_neighbor_side` | string | no | `"preceding"` / `"following"`, which adjacent slot, relative to THIS rule's own anchor grapheme, receives `mutates_neighbor`'s feature. Required together with `mutates_neighbor`. |
| `notes` | string | no | Provenance / convention notes |
| `source_id` | string | no | The `id` of an entry in this spec's `sources`. Citation metadata, ignored by the loader and the IR. See [citations](../../docs/specs/citations.md) |
| `locator` | string | no | Page or section in that source, for example `p. 46` |
| `citation_status` | string | no | `cited`, `inferred`, `partial` or `unsourced`. `cited` needs a `source_id`. `partial`: a source reports the change, not its exact value or scope. Absent: derived from `notes` |

All declared conditions are ANDed; an unset condition is "don't care". A rule
fires for a slot when the slot's chosen phoneme is in `phonemes` **and** every
condition holds, rewriting that candidate to `surface` at the same beam cost.
Inheritance is id-keyed overlay: a child spec setting `graphemes_base`
inherits the parent's rules and can override one by `id` or append new ones.

## Stress Schema

Declarative stress placement. The engine applies it after phoneme selection.

A spec that states a `stress` block keeps that block whole. The loader does not
merge it key by key with a base block. A spec that states no block takes a block
from one base, in this order:

1. The resolved block of its `graphemes_base`.
2. Without a `graphemes_base`, the resolved block of the nearest data ancestor
   on `inherits` (clade nodes are skipped). The loader takes it only when that
   ancestor is the same language: the spec's `iso639_3` is unset, or it is
   equal to the ancestor's `iso639_3`.

A spec that gets no block from these steps has no stress marks. A spec that
states `"stress": false` takes no block and has no stress marks. Use `false`
only when a cited source says that the spec's accent differs from its base's
and no block can be written from the sources. The spec's `notes` cite that
source. An empty object `{}` and `null` do not opt out: they take the base's
block.

The language check exists because stress placement is a property of one
language, and the accent marks that override it (`marked_vowels`) are graphemes
of its orthography. A regional variety that has no ISO 639-3 code of its own
shares them with its language: `el-CY` takes the block of `el`, and
`it-IT-x-toscana` (`iso639_3` `ita`) takes the block of `it-IT`. A language
with its own code that sets `inherits` only for its genealogy has its own stress
system. Angolar (`aoa`, under `pt-PT`) and A Fala (`fax`, under `gl-ES`) do not
take their parent's block. Such a spec states its own block, with a citation,
or has none.

Do not copy a base's block into a child. A child that differs from its base
states its whole block, and its `notes` say how it differs.

```json
"stress": {
  "default_position": -2,
  "final_stress_endings": ["r", "l", "z"],
  "marked_vowels": ["á", "é", "í", "ó", "ú"],
  "stress_mark": "ˈ",
  "notes": "Paroxytone by default; oxytone before the listed final consonants."
}
```

| Field | Type | Required | Description |
|---|---|---|---|
| `default_position` | int | no | Default stressed syllable. Negative counts from the end (`-1` oxytone, `-2` paroxytone: the default, down to `-4`); positive counts from the start (`1` first syllable, `2` second). `0` is invalid. |
| `final_stress_endings` | array | no | Word endings that force final stress |
| `penult_stress_endings` | array | no | Word endings that force penultimate stress |
| `antepenult_stress_endings` | array | no | Word endings that force antepenultimate stress (the end-anchored twin of `penult_stress_endings`, for two-syllable pre-stressed suffixes such as English `-ity`, `-ography`) |
| `second_stress_beginnings` | array | no | Word beginnings that force the stress onto the second syllable, tested after the ending lists and before `default_position`. An entry may be longer than the first syllable (English `remem` in *remember*) |
| `unstressed_prefixes` | array | no | Word-initial prefixes that never take the default stress, such as Dutch-type `ge`, `be`, `ver`. When `default_position` puts the stress on a syllable that lies wholly inside a listed prefix, the stress moves to the first syllable after the prefix. A word that is the prefix alone keeps it. The stress never moves onto a final syllable that ends in a vowel letter. This guards against a false match on the spelling: an unprefixed disyllable with a final schwa (Limburgish `geve`, `beste`) starts with the same letters as a prefix, and keeps its default. Written accents and the ending lists still win. The match is on the spelling only, so a stem that starts with the same letters moves too. Empty (default) changes nothing |
| `schwa_rimes` | array | no | Spelt rimes (the letters from the vowel on) of a word-final syllable whose vowel is a schwa, such as Dutch `en`, `er`, `el`, `em`. A schwa takes no stress, so when the rest of the word after an `unstressed_prefixes` match is one such syllable, the word has no prefix and keeps its default (`geven` is ge+ven). The match is on the spelling only, so a prefixed stem with a full vowel spelt the same way (`gezel`) keeps the default too. Empty (default) changes nothing |
| `marked_vowels` | array | no | Orthographic vowels whose diacritic marks stress directly |
| `marked_vowel_is_nucleus` | bool | no | A vowel that carries a mark from `marked_vowels` is a nucleus of its own, even beside another vowel letter (default `false`). It acts where `diphthongs` is empty: the written splitter cuts before and after the marked vowel, so Russian стои́т is сто-и́т and the mark names the second vowel. A word with no mark keeps its merged vowel run. Set it only where a source says that every vowel of the language is a nucleus. Greek writes a vowel digraph with the tonos on its second letter, so Greek leaves it off |
| `stress_mark` | string | no | IPA mark to insert (default `"ˈ"`) |
| `diphthongs` | array | no | Orthographic vowel sequences that form ONE syllable nucleus. The bundled syllabifier splits a vowel run into nuclei with this list, longest first, and every other vowel letter is a nucleus of its own, so Catalan ⟨tenia⟩ is te-ni-a and ⟨ciutat⟩ keeps ciu-tat. Empty (the default) merges each vowel run into one nucleus |
| `ipa_diphthongs` | array | no | IPA vowel sequences that form ONE nucleus in the TRANSCRIPTION, read only where the stress mark is placed. Left undeclared, the transcription is split with `diphthongs`. Declare it where the spelling writes a diphthong as two vowel letters but the transcription writes it with a glide: Portuguese ⟨ui⟩ is [uj], so an IPA [ui] comes only from a hiatus such as ⟨uí⟩, and the orthographic entry would merge ⟨proíbe⟩ into two syllables. An empty list makes every IPA vowel its own nucleus |
| `closed_hiatus` | object | no | Where a written vowel pair is two nuclei because a consonant closes the syllable of its second letter. Keys: `pairs` (the written vowel pairs the rule splits; the second letter becomes a nucleus of its own), `onsets` (consonant graphemes that split the pair wherever they follow it) `codas` (consonant letters that split it when no vowel letter follows them and they do not start a longer grapheme), `atonic_onsets` (consonant graphemes that split the pair wherever they follow it, also where the split-off vowel is atonic) and `written_codas` (coda letters that split the pair in the written syllables of `syllabify_text` also where the split-off vowel is atonic: the pair, the coda and no vowel letter after it are one syllable; the transcription does not read it). Except after an `atonic_onsets` grapheme, the split holds only where the split-off vowel is the stressed one. Both the bundled syllabifier and the grapheme tokenizer read it, so the vowel is a nucleus in the transcription too. pt-PT declares `{"pairs": ["ai", "au", "ei", "eu", "iu", "oi", "ui"], "atonic_onsets": ["nh"], "codas": ["l", "m", "n", "r", "z"], "written_codas": ["m", "n"]}` for Acordo Ortográfico 1990, Base X, 2.º: ra-i-nha, Ra-ul, ju-iz, and em-ba-i-nhar (Infopédia ẽbɐiˈɲar); `written_codas` gives the Infopédia division a-gro-in-dus-tri-al, ba-in-guis. Absent (the default), every listed pair is one nucleus |
| `final_diphthongs` | object | no | Written diphthongs that end a word as one stressed nucleus after a vowel. Keys: `diphthongs` (the written diphthongs; a vowel letter before one is a nucleus of its own and does not take its first letter as a glide) and `finals` (letters that may follow the diphthong at the end of the word). The split holds only where the diphthong is the stressed syllable. The bundled syllabifier and the grapheme tokenizer read it, as they read `closed_hiatus`. Portuguese declares `{"diphthongs": ["iu", "ui"], "finals": ["s"]}` for Acordo Ortográfico 1990, Base X, 6.º: dis-tra-iu, ins-tru-iu, pa-uis. Absent (the default), the vowel before the diphthong may form a diphthong with its first letter |
| `hiatus_endings` | array | no | Lowercase written word endings. A word that ends in one of them has a hiatus before its last letter when a vowel letter comes first: the last two vowel letters are two nuclei, no glide forms between them, and the default stress rule can fall on the first. Italian lists the learned endings with a stressed hiatus, for example `emia`, `logia`, `fobia` (anemia [aneˈmia], fonologia [fonoloˈdʒia]), while balia [ˈbalja] keeps its glide. Overlapping entries give one cut. A `word_exceptions` entry for the word wins. Absent (the default), every word is read as the diphthong lists read it |
| `tonic_after_diphthong` | array | no | Vowel letters, with their accented forms, that open a stressed syllable of their own after a written diphthong. Where the stressed written syllable starts with one of them and the syllable before it ends in one of `diphthongs`, the glide of that diphthong stays in the syllable before, and the stress mark is written after it. Portuguese declares `["i", "u", "í", "ú"]` for Acordo Ortográfico 1990, Base X, 4.º and 5.º: bai-u-ca [bajˈukɐ], tei-ú. Empty (the default), the mark is written before the glide, as the transcription's division puts the glide in the onset of the next vowel |
| `vowel_letters` | array | no | The letters this orthography uses as syllable NUCLEI, for the bundled syllabifier. Left undeclared, the splitter uses a cross-linguistic test that reads a letter's shape, and it reads ⟨y⟩ and ⟨w⟩ from the spec's grapheme table: a letter that writes only a vowel is a nucleus, one that writes only a consonant or a glide is not, and one that writes both is a nucleus only where no vowel letter is beside it (Spanish ⟨y⟩ /ʝ i/: ma-yo, rey, ru-gby). Declaring the set states the language's own answer: the listed letters are nuclei, no other letter is. Inert for any spec that does not declare it |
| `accent2_mark` | string | no | Scandinavian pitch-accent 2 marker (e.g. `"²"`). When set, a penult-stressed word ending in one of `accent2_final_letters` takes this mark instead of `stress_mark` (Riad 2014); empty = no pitch accent |
| `accent2_final_letters` | array | no | Final orthographic letters selecting `accent2_mark` (e.g. `["a", "e"]`) |
| `secondary_stress` | string | no | Second prominence level below the main word accent. `""` (default) = the binary system, nothing changes. `"alternating"` = binary feet built leftward from the main stress, so every second syllable before it is a foot head (Liberman & Prince 1977; Hayes 1995 ch. 3): English ˌcombiˈnation, reˌsponsiˈbility. A foot head is NOT unstressed: it takes the `nucleus_secondary` position instead of `nucleus_unstressed`, so the spec's reduction entries no longer reach it, and `ˌ` is written before it |
| `quantity_sensitive` | bool | no | Place stress by syllable weight read from the IPA, not by an orthographic ending (default `false`). A superheavy final takes the stress, else a heavy penult, else `default_position`. This is the Arabic and Latin system. It needs a complete transcription, so an abjad needs diacritized input |
| `superheavy_final_attracts` | bool | no | A superheavy final syllable (CVːC, CVCC) takes the stress (default `true`, as in Arabic kiˈtaːb). Set `false` for Latin. Read only with `quantity_sensitive` |
| `max_onset` | int | no | The most consonants a syllable onset may take (default `1`). It decides where a medial cluster splits, so Arabic ⟨mudarris⟩ is mu-dar-ris with a heavy penult. When a spec declares it, it also caps the orthographic syllabifier |
| `onset_clusters` | array | no | The complex onsets of the language, in IPA. Declared, they replace the built-in sonority shapes for every complex onset the stress marker judges. An onset that ends in a glide is licit without a declaration, unless the list holds one: then the list decides those onsets also (Dutch tʋ, but not rʋ). Empty (default) keeps the built-in shapes |
| `mark_onsets` | array | no | More complex onsets, in IPA, for the place of the stress mark only. They do not divide the written word: Dutch pj in kɔmˈpjutəɹ, and hap-je stays closed. Declare `onset_clusters` too: the two lists together replace the built-in shapes |
| `constrain_mark_onsets` | bool | no | The stress mark's syllable division reads onset phonotactics (default `true`). Set `false` for a language the built-in shapes get wrong and whose onset inventory is not declared, such as Khmer. The mark then falls at a plain vowel-group split |
| `coda_liquid_capture` | bool | no | A liquid that begins a medial cluster closes the syllable before it (default `false`), so the mark falls at buɾˈmejʎu, not buˈɾmejʎu. It moves only where the mark is drawn, never which nucleus has the stress |
| `mark_closed_vowels` | array | no | IPA vowels that stand only in a closed syllable. After one of them, a consonant run of two or more gives its first unit to the syllable of the vowel, unless the run is in `mark_closed_onsets`: Dutch arresteren is ɑrɛsˈteᵊrən. It moves only where the mark is drawn |
| `mark_closed_onsets` | array | no | The complex onsets, in IPA, that stay whole after a vowel of `mark_closed_vowels`: Dutch april is ɑˈprɪl |
| `mark_at_prefix_boundary` | bool | no | The boundary that `syllable_tables.prefix_boundaries` puts after a prefix is also a boundary for the mark (default `false`): Dutch ontslaan is ɔntˈslaːn |
| `iambic_length` | bool | no | Prominent syllables have a long nucleus, apart from where the accent mark goes (default `false`). Galibi Carib lengthens syllables by a weight-alternating foot rule (Courtz 2008, §2.3.1) |
| `compound_stress` | string | no | How the words of a hyphen-joined group share the main stress. `""` (default) = each element keeps its own main stress mark. `"last"` = the group is one prosodic word: the last marked element keeps `stress_mark` and every earlier one is written with `ˌ`. Elements that `cliticless_words` leaves unmarked stay unmarked. `transcribe_word` also reads a hyphenated word element by element and returns one token with the same marks. Portuguese guarda-chuva is gwˌaɾdɐˈʃuvɐ |
| `noncohering_suffixes` | array of strings | no | Suffixes that form a prosodic word of their own. A word that ends in one, after a base that ends in a vowel letter, is read as two stress domains: the base is transcribed as a word alone, its main mark becomes `ˌ`, and the suffix carries the main stress. A base that ends in a consonant stays joined, because a base read alone loses the assimilation to the suffix onset. The first entry that matches wins. A lexicon or `word_exceptions` entry for the whole word wins over the split. Portuguese claramente is ˌklaɾɐˈmẽtɨ |
| `written_split` | array of strings | no | Doubled consonant letters that the written syllable division splits between two syllables, though they spell one onset: Portuguese ⟨rr ss⟩, car.ro, pas.so (Acordo Ortográfico 1990, Base XX, 2.º). Only the written mode of `syllabify_text` reads them; the transcription keeps the onset whole |
| `written_join` | array of strings | no | Two-letter consonant clusters that the written syllable division keeps as one onset before a vowel, though the transcription splits them: Portuguese ⟨tl⟩, a.tlas (Acordo Ortográfico 1990, Base XX, 1.º). Only the written mode of `syllabify_text` reads them |
| `syllable_tables` | object | no | Written syllable tables that the bundled syllabifier reads, as the `syllable` part of an IR fragment (docs/ir/o2i-ir-v1.md, 3.7.6). Keys: `stem_cuts` (`source`, `entries`: rows of `stem`, `split`, optional `base`, `source`; `split` is the stem with a `.` at each syllable boundary the stem forces), `prefix_boundaries` (`source`, `entries`: rows of `prefix`, `onset`, `stems`; a boundary after the prefix when the rest of the word starts with an `onset` letter and a listed stem) and `seams` (`stems`: `source`, `entries`, `next`, a boundary after a listed stem when a `next` letter follows; `suffixes`: `source`, `entries` of `pattern` and `cut`, a boundary `cut` letters after the start of the match). The compiler reads them as a fragment placed before every plugin fragment, so a plugin fragment's table replaces the spec's table of the same name. The cuts apply in the bundled syllabifier, so both modes of `syllabify_text` and the syllable count that `detect_stress` reads see them. Portuguese declares the silabificador stems, the latinate prefixes ab- ad- ob- sub- before ⟨l r⟩ (Acordo Ortográfico 1990, Base XX, 1.º: sub-lunar), the vowel-final verb stems before ⟨i⟩ (Base XX, 4.º: flu-idez) and ⟨-uidade⟩ after a letter other than ⟨g q⟩ (Mateus & d'Andrade 1998, pp. 20-21). Absent (the default), the spec adds no table |
| `noncohering_exceptions` | array of strings | no | Words that end in a `noncohering_suffixes` entry but are one stress domain, because the ending is not the suffix: Portuguese mente, semente, comente |
| `noncohering_bases` | object of string to string | no | Bases that a derived word spells without their written accent, each with its own spelling. The split reads the base with that spelling. Portuguese `{"rapida": "rápida"}` makes rapidamente ˌʁapidɐˈmẽtɨ. A word that is not split does not use the map |
| `noncohering_base_final` | object of string to string | no | The IPA at the end of a base, and the IPA that replaces it before the suffix, because the base does not end the word there. Brazilian Portuguese `{"ɐ": "a"}` makes claramente ˌklaɾaˈmẽt͡ʃi. The keys are tried in sorted order, and the first one that matches wins |
| `cliticless_words` | array | no | Written forms that carry no lexical stress of their own, the prosodic clitics: Mesopotamian Arabic `["مَا", "مُو", "مِن"]`. A listed word gets no stress mark. The match uses the same key as `word_exceptions`: the word in lowercase and NFC. A stress mark written in the input outranks the list |
| `stress_words` | object | no | Whole-word stress table `{"<word>": n}`. The key is the whole word in lowercase NFC (each hyphen-separated member of a compound is a word). `n` is an integer of 1 or more: the stressed syllable counted from the end (1 last, 2 penult, 3 antepenult). The table is tested before `marked_vowels` and every ending test. A word with fewer than `n` syllables takes the normal decision. Portuguese `{"campus": 2}` stresses *campus* on the first syllable. A `word_exceptions` entry for the word wins |
| `compound_parts` | array | no | Second parts of compounds. A word that ends in one has the stress of the rest, which is the first part: Dutch `draad` gives *telefoondraad* the stress of *telefoon*. Tested after `stress_words` and `marked_vowels` and before the ending lists. The longest part applies, and it must leave a vowel letter before it. When the rest is an entry of `unstressed_prefixes`, or such an entry and consonants only (*bes-preek*), the word is a derivation and the list does not apply; a first part of that form that is a word (*geld*) needs a row in `stress_words`. The list does not divide two vowel letters that make a digraph. The first part can take the default. The rules read the vowels of the second part with the stress that it has as a word: Dutch *inruilpremie* keeps the [eː] of *premie* |
| `compound_links` | array | no | Letters that join the parts of a compound (Dutch ⟨s⟩ in *fabrieksmuur*). The first part is read with them, and then without them when no table knows it |
| `compound_first_parts` | object of string to integer | no | Words that begin a compound, each with its stressed syllable counted from the start: Dutch `{"machine": 2}` gives *machinebouw* the stress of *machine*, also when `compound_parts` does not list *bouw*. Tested after `stress_words` and `marked_vowels` and before `compound_parts`. The longest word applies, and it must leave three letters or more, with a vowel letter. A second part of `compound_parts` does not begin inside that word. The list holds words, so it belongs in a fragment of o2i-lexicons |
| `derivation_endings` | array | no | Endings that make no compound after a word of `compound_first_parts`, because they carry or place the stress: Dutch `eren` in *protesteren*. The whole rest of the word must be equal to an entry |
| `neutral_endings` | object of string to array | no | Endings that leave the stress of the base in place, each with the base endings to try in order. Dutch `{"uten": ["uut"]}` gives *minuten* the stress of *minuut*. The table is the last test before `default_position`. Only the longest ending that matches applies, and an empty array stops the test. The base takes its stress from `stress_words`, `marked_vowels`, an ending list, `second_stress_beginnings` or this table, never from the default. A base ending is not longer than its ending |
| `source` | string | no | Where the stress comes from. `"rules"` (default) is this block. `"plugin"` is deprecated: `G2P` raises a `DeprecationWarning` for a spec that sets it, once per engine. It hands the placement to the registered `StressPlugin` for the code, and the engine raises `MissingStressPlugin` when none is installed (see [plugin discovery](../../docs/reference/registry.md#plugin-discovery)) |
| `notes` | string | no | Provenance / convention notes |

## Timespan Schema

```json
"timespan": {"start_year": -800, "end_year": 1500}
```

| Field | Type | Required | Description |
|---|---|---|---|
| `start_year` | int | yes | First year of attestation. A negative year is BCE |
| `end_year` | int or null | no | Last year of attestation. `null` or absent means the language is still spoken |

## Location Schema

Where the variety is spoken: a single representative point, read by
`linguatag.geographic_distance`.

```json
"location": {
  "latitude": 41.453,
  "longitude": 1.569,
  "source": "glottolog",
  "notes": "Glottolog's representative point for Catalan."
}
```

| Field | Type | Required | Description |
|---|---|---|---|
| `latitude` | float | **yes** | −90.0 … 90.0 |
| `longitude` | float | **yes** | −180.0 … 180.0 |
| `source` | string | no | Where the point comes from (`glottolog`, `wikidata`, …) |
| `notes` | string | no | Why this point, and what it does *not* claim |

A point is a crude proxy for an AREA. It is a fair summary for a dialect anchored
to a region (which is where the geographic axis earns its keep) and close to
meaningless for a widespread macrolanguage, where the point is arbitrary. Prefer
a point that describes *this* variety (the centre of the norm, the heart of the
dialect region) over a generic national point, and say so in `notes`. Omit the
field entirely rather than guess: `linguatag.geographic_distance` returns `None` for a spec
without a location, which is honest, whereas a made-up point is not.

## Composition Schema

The `composition` table lets a position or a rule see the start of the second part of a compound or of a prefixed word. The IR route (`G2P`) reads it, and `PhonetokTokenizer` does not. The algorithm is section 3.4.1 of [o2i-ir-v1.md](../../docs/ir/o2i-ir-v1.md). A spec that states the table keeps it whole. A spec that does not state it takes the table of its `graphemes_base`, else of its same-language `inherits` spec. A spec that redefines `positional_graphemes` for a letter replaces that letter's whole entry and so loses its `stem_initial`, `nucleus_stem_open` and `nucleus_stem_closed` keys.

| Key | Type | Required | Description |
|---|---|---|---|
| `first` | array | yes | First elements: prefixes and combining forms. Each row is an object |
| `second` | array | no | Stems that may start a second part after a `first` row that has no `stems` |
| `notes` | string | no | Free text |

A `first` row has these keys. No other key is valid.

| Key | Type | Required | Description |
|---|---|---|---|
| `element` | string | yes | Lowercase NFC letters, two or more. One letter only with its own `stems`. Each element is listed once |
| `stems` | array | no | The second parts that this element takes. A row with `stems` makes a boundary only before them, and does not chain |
| `onset` | array | no | The strings that the text after the element must start with. Same meaning as `onset` of `prefix_boundaries` |
| `source_id`, `locator`, `citation_status`, `notes` | | no | Citation fields, as on a rule. `source_id` names an entry of `sources` |

## Syllable Tables Schema

`stress.syllable_tables` holds written syllable tables. The compiler reads them as the `syllable` part of an IR fragment (docs/ir/o2i-ir-v1.md, 3.7.6). Each table has a `source` and a list of `entries`. A plugin fragment table of the same name replaces the spec table as a whole, with no warning: the spec rows of that table do not apply, so a fragment that adds rows must repeat them. The spec tables that the fragment does not name stay.

| Key | Type | Required | Description |
|-----|------|----------|-------------|
| `stem_cuts` | object | no | Stems that force syllable boundaries: `source` and `entries`. Each entry has `stem`, `split`, `base` and `source` |
| `prefix_boundaries` | object | no | Prefixes that end a syllable before some stems: `source` and `entries`. Each entry has `prefix`, `onset` and `stems` |
| `seams` | object | no | Boundaries after a stem or inside a suffix: `stems`, `suffixes` and `closed_next` |
| `source` | string | yes | The source of the table or of the row |
| `entries` | array | yes | The rows of the table |
| `stem` | string | yes | A stem row: the letters that the row matches anywhere in the word, lowercase |
| `split` | string | yes | A stem row: the stem with a `.` at each syllable boundary that the stem forces. The dots give the cut offsets |
| `base` | string | no | A stem row: the word that the stem comes from |
| `prefix` | string | yes | A prefix row: the letters at the start of the word |
| `onset` | array | no | A prefix row: the letters that the stem after the prefix must start with |
| `stems` | array or object | no | A prefix row: the stems after the prefix that take the boundary. In `seams`: an object of `source`, `entries` (stems) and `next`; a boundary goes after a listed stem when a `next` letter follows |
| `next` | array | yes | In `seams.stems`: the letters that must follow the stem |
| `suffixes` | object | no | In `seams`: `source` and `entries`. Each entry has `pattern` and `cut` |
| `pattern` | string | yes | A suffix row: the IR pattern that the word must match |
| `cut` | int | no | A suffix row: the boundary is this number of letters after the start of the match (default `0`) |
| `closed_next` | object | no | In `seams`: `source`, `letters` and `vowels`. A stem boundary before a letter of `letters` does not apply when the letter after that letter is in `vowels` (im.bui.a, but dis.tri.bu.i.dor) |
| `letters` | array | yes | In `seams.closed_next`: the `next` letters that the check applies to |
| `vowels` | array | yes | In `seams.closed_next`: the letters that stop the boundary when they follow a letter of `letters` |

## Tone Rules Schema

`tone_rules` describes an orthography whose tone is not written by any one
grapheme. In a Tai-style writing system the tone of a syllable follows from
four things the spelling states jointly: the class its initial consonant
belongs to, whether the rime is checked, how long the vowel is, and which
tone mark (if any) rides the initial. All four are recoverable from the
written word, but only once the syllable has been assembled, so no grapheme
table can hold the answer.

| Field         | Type   | Description |
|---------------|--------|-------------|
| `classes`     | object | Consonant letter → class name (`{"ก": "mid", "ข": "high"}`) |
| `marks`       | object | Tone mark → mark name (`{"่": "mai_ek"}`) |
| `tones`       | object | Tone name → the IPA it is transcribed with (`{"rising": "˩˩˦"}`) |
| `table`       | object | The system: `table[class][shape][mark]` → tone name, where *shape* is `live`, `dead_short`, `dead_long`, or `any` for a mark whose reading does not depend on the rime |
| `dead_codas`  | array  | Coda phonemes that check a syllable (`["p", "t", "k", "ʔ"]`); a syllable with no coda is dead when its vowel is short |
| `no_mark`     | string | The name the table uses for "no tone mark" (default `none`) |
| `notes`       | string | What the block asserts, and its sources |

The class of a syllable is read off the first letter of its onset grapheme
that `classes` names, so a cluster or a digraph takes the class of the letter
that opens it, and a silent tone-class marker (Thai ho nam ⟨ห⟩) lends its own.
The tone letter is written at the end of its syllable, which is where IPA
writes it; a spec whose transcription convention puts it on the nucleus reads
it back with `tone_marks_syllable_final`.

## Sources Schema

The `sources` array contains bibliographic references for the phonological data in the spec.
Each entry names a real author and a real title of a work someone actually
consulted: a reference grammar, a peer-reviewed paper, a university dataset,
or (for a language with an active community orthography) the publication of
the body that publishes the standard. `sources` is not satisfied by pointing
at Wikipedia: an encyclopedia article is not the authority for a phonemic
claim, and an entry whose only content is a `wikipedia_url` is not a
citation, however it is dressed up. The top-level `wikipedia` field is the
correct place for Wikipedia: it is a reading path that helps a future
contributor find the descriptive literature, not itself part of the evidence
for any specific rule. `wikipedia_url` on an individual source entry exists
only to note that a specific already-cited work happens to also be
mentioned or linked from a Wikipedia article; it does not turn that entry
into a citation on its own, and a `sources` array containing only such
entries is treated as unsourced by `tests/test_sources.py`.

```json
{
  "sources": [
    {
      "id": "wells1982_vol2",
      "author": "Wells, J.C.",
      "year": 1982,
      "title": "Accents of English, Vol. 2: The British Isles",
      "publisher": "Cambridge University Press",
      "url": null,
      "pages": null,
      "notes": null
    }
  ]
}
```

| Source Field  | Type    | Required | Description                                         |
|---------------|---------|----------|-----------------------------------------------------|
| `id`          | string  | yes      | Short cite key (e.g. `"wells1982"`)                 |
| `author`      | string  | yes      | Author(s), e.g. `"Wells, J.C."`                     |
| `year`        | integer | yes      | Publication year                                    |
| `title`       | string  | yes      | Full title of the work                              |
| `publisher`   | string  | no       | Publisher name                                      |
| `url`         | string  | no       | URL for online resources; use `null` for print-only works |
| `doi`         | string  | no       | DOI (e.g. `"10.1017/S0025100323000105"`), the preferred stable identifier for a citation: it resolves for as long as the publisher exists, where a `url` can rot |
| `wikipedia_url` | string | no       | Wikipedia article URL for quick human reference     |
| `pages`       | string  | no       | Specific page range, e.g. `"pp. 45-72"`            |
| `notes`       | string  | no       | Annotation about what this source supports          |

## Positional Grapheme Keys

Position keys in `positional_graphemes` use lowercase string values
matching the `GraphemePosition` enum. The loader accepts each value in this
table. [positional_graphemes.md](../../docs/engine/positional_graphemes.md#the-graphemeposition-values)
gives the meaning of each position and the order in which they resolve.

| JSON key                    | Enum value                                 |
|-----------------------------|--------------------------------------------|
| `"default"`                 | `GraphemePosition.DEFAULT`                 |
| `"nucleus"`                 | `GraphemePosition.NUCLEUS`                 |
| `"first_pretonic"`          | `GraphemePosition.FIRST_PRETONIC`          |
| `"pretonic"`                | `GraphemePosition.PRETONIC`                |
| `"posttonic"`               | `GraphemePosition.POSTTONIC`               |
| `"onset"`                   | `GraphemePosition.ONSET`                   |
| `"nucleus_stressed"`        | `GraphemePosition.NUCLEUS_STRESSED`        |
| `"nucleus_unstressed"`      | `GraphemePosition.NUCLEUS_UNSTRESSED`      |
| `"nucleus_secondary"`       | `GraphemePosition.NUCLEUS_SECONDARY`       |
| `"nucleus_stressed_open"`   | `GraphemePosition.NUCLEUS_STRESSED_OPEN`   |
| `"nucleus_stressed_closed"` | `GraphemePosition.NUCLEUS_STRESSED_CLOSED` |
| `"nucleus_unstressed_open"` | `GraphemePosition.NUCLEUS_UNSTRESSED_OPEN` |
| `"nucleus_unstressed_closed"` | `GraphemePosition.NUCLEUS_UNSTRESSED_CLOSED` |
| `"open_syllable"`           | `GraphemePosition.OPEN_SYLLABLE`           |
| `"closed_syllable"`         | `GraphemePosition.CLOSED_SYLLABLE`         |
| `"coda"`                    | `GraphemePosition.CODA`                    |
| `"word_initial"`            | `GraphemePosition.WORD_INITIAL`            |
| `"word_final"`              | `GraphemePosition.WORD_FINAL`              |
| `"stem_initial"`            | `GraphemePosition.STEM_INITIAL`            |
| `"intervocalic"`            | `GraphemePosition.INTERVOCALIC`            |
| `"nucleus_stem_open"`       | `GraphemePosition.NUCLEUS_STEM_OPEN`       |
| `"nucleus_stem_closed"`     | `GraphemePosition.NUCLEUS_STEM_CLOSED`     |
| `"intervocalic_cross_word"` | `GraphemePosition.INTERVOCALIC_CROSS_WORD` |
| `"before_vowel"`            | `GraphemePosition.BEFORE_VOWEL`            |
| `"before_final_vowel"`      | `GraphemePosition.BEFORE_FINAL_VOWEL`      |
| `"before_mute_e"`           | `GraphemePosition.BEFORE_MUTE_E`           |
| `"after_vowel"`             | `GraphemePosition.AFTER_VOWEL`             |
| `"before_consonant"`        | `GraphemePosition.BEFORE_CONSONANT`        |
| `"after_consonant"`         | `GraphemePosition.AFTER_CONSONANT`         |
| `"before_a"`                | `GraphemePosition.BEFORE_A`                |
| `"before_e"`                | `GraphemePosition.BEFORE_E`                |
| `"before_i"`                | `GraphemePosition.BEFORE_I`                |
| `"before_o"`                | `GraphemePosition.BEFORE_O`                |
| `"before_u"`                | `GraphemePosition.BEFORE_U`                |
| `"before_y"`                | `GraphemePosition.BEFORE_Y`                |
| `"before_front_vowel"`      | `GraphemePosition.BEFORE_FRONT_VOWEL`      |
| `"before_back_vowel"`       | `GraphemePosition.BEFORE_BACK_VOWEL`       |
| `"after_front_vowel"`       | `GraphemePosition.AFTER_FRONT_VOWEL`       |
| `"after_back_vowel"`        | `GraphemePosition.AFTER_BACK_VOWEL`        |
| `"before_palatal"`          | `GraphemePosition.BEFORE_PALATAL`          |
| `"after_palatal"`           | `GraphemePosition.AFTER_PALATAL`           |
| `"after_a"`                 | `GraphemePosition.AFTER_A`                 |
| `"after_e"`                 | `GraphemePosition.AFTER_E`                 |
| `"after_i"`                 | `GraphemePosition.AFTER_I`                 |
| `"after_o"`                 | `GraphemePosition.AFTER_O`                 |
| `"after_u"`                 | `GraphemePosition.AFTER_U`                 |
| `"consonantal"`             | `GraphemePosition.CONSONANTAL`             |
| `"vocalic"`                 | `GraphemePosition.VOCALIC`                 |

The `*_front_vowel` / `*_back_vowel` positions condition on the whole vowel
**class** of the neighbouring grapheme rather than a single letter: e.g. one
`"before_front_vowel"` entry replaces `"before_e"` + `"before_i"` plus every
accented ⟨e⟩/⟨i⟩ variant (Romance c/g softening). Membership is owned by
`orthography2ipa.vowels.is_front_vowel` / `is_back_vowel`, which classify a
letter by NFD-decomposing it to its base and reading the base (`e i y` are
front, `a o u` are back) whenever every diacritic preserves the front/back
axis (acute, grave, circumflex, caron, macron, breve, ogonek, dot, tilde), so
`é ě ī į ý` are front and `á â ã ā ą` are back without hand-listing. Diaeresis
changes the axis, so `ä ö ü ë ï ÿ` are front by explicit rule, as are dotless
`ı` and non-decomposing `ø œ æ`; ring `å` straddles the axis and is in neither
class. Resolution order is **exact-letter position > vowel-class
position > default `graphemes` mapping**: an exact `"before_e"` entry declared
for the same grapheme wins over `"before_front_vowel"`, and the class positions
are inert (change nothing) for any spec that does not declare them.

The `"before_palatal"` / `"after_palatal"` positions are the consonant-side
mirror: they condition on the neighbouring grapheme being a **palatal /
palato-alveolar consonant** (`ʎ ɲ ʃ ʒ j c ɟ ç ʝ ɕ ʑ` and the affricates
`tʃ dʒ tɕ dʑ`, tie-bar `t͡ʃ` too). Membership is owned by
`orthography2ipa.vowels.is_palatal_consonant`, which reads the **IPA the
neighbour maps to** (its `ipa[0]`), not its spelling, so one `"before_palatal"`
entry covers every digraph producing a palatal (⟨lh⟩→ʎ, ⟨nh⟩→ɲ, ⟨ch⟩→ʃ, ⟨x⟩,
⟨j⟩), e.g. European-Portuguese stressed ⟨e⟩ → [ɐ] before ⟨lh⟩. They sit at the
class tier (below exact-letter positions, so `"before_i"` wins over
`"before_palatal"` when the neighbour ⟨i⟩ realises the palatal glide /j/) and are
likewise inert for any spec that does not declare them.

`"after_vowel"` reads the neighbour's **nucleus**, not its spelling, so in an
abugida it also matches after a consonant LETTER whose inherent vowel still
stands: Tibetan ⟨ལག⟩ is [lak], where ⟨ག⟩ closes the syllable ⟨ལ⟩ opened
rather than opening one of its own, and no vowel letter is written between
them. Only a spec that declares `inherent_vowel` matches this way, and a
letter whose inherent vowel was suppressed (one inside a subjoined stack, or
one the spec silences with `"before_consonant": [""]`) does not carry a
nucleus and does not trigger it. Such a neighbour is a consonant letter as
well, so `"after_consonant"` is still offered for the same slot, one tier
below `"after_vowel"`.

Declaring `"after_vowel"` for a grapheme is also what tells the engine the
letter can **close** a syllable. `coda_no_inherent_vowel` uses that
declaration to bound its search for the syllable's nucleus: it looks back
past letters the spec describes post-vocalically (which for Tibetan is the
suffix set ⟨ག ང ད ན བ མ འ ར ལ ས⟩, so the post-suffix ⟨ས⟩ of ⟨ཁམས⟩ finds the
nucleus two letters behind it) and stops at any other letter. A spec that
declares no post-vocalic reading at all (Thai, Lao) keeps the one-token
behaviour, which is what stops the search from deleting the unwritten vowel
of a following syllable's onset.

## Grammatical endings

`grammatical_endings` maps an orthographic **word ending** to the IPA it
realises, for cases where the realisation belongs to the grammatical ending
rather than to the letter sequence that spells it: suffix morphology.

```json
"grammatical_endings": {
  "er": "e",
  "ez": "e"
}
```

Three phenomena it exists for:

- **French mute ⟨-er⟩ / ⟨-ez⟩.** The infinitive and agent-noun ⟨-er⟩ is [e]
  (`parler`, `boulanger`, `boulangers`) and the 2pl ⟨-ez⟩ is [e] (`mangez`,
  and the frozen `nez`, `chez`, `assez`): final-consonant elision in the
  grammatical ending (Fouché 1959, *Traité de prononciation française*;
  Tranel 1987 §3).
- **English suffix palatalization.** ⟨-tion⟩ → /ʃən/, ⟨-cious⟩ → /ʃəs/,
  ⟨-tial⟩ → /ʃəl/: palatalization of the stem-final coronal before the `-ion`
  suffix (Chomsky & Halle 1968, *The Sound Pattern of English*; surface values
  per Wells 2008, *Longman Pronunciation Dictionary*).
- **A morphologically ambiguous ending, exposed for downstream rescoring.**
  See [Ambiguous endings](#ambiguous-endings) below.

**Every ending is a cited linguistic claim about a suffix's realisation, never
a PER-chasing pattern.** This applies to every key, single-valued and
list-valued alike, and it is the same prohibition that keeps n-grams out of
`graphemes`: an ending earns its place from a published source (a paper or a
reference grammar) that states how that suffix is realised. Corpus frequency
supports the *ordering* of a list value, but a frequency count on its own is
not a citation and never licenses a key. An ending added because it moved the
score, with the source found afterwards or not at all, is rejected.

Two mechanical gates enforce this (`tests/test_grammatical_endings.py`): every
declared ending must be named in its spec's `notes`, and that passage must
carry a citation traceable to the spec's `sources` array.

Rules of the match:

- **Effective word end only.** The ending must occupy the word's last grapheme
  tokens, or its last tokens before a *transparent grammatical suffix* the spec
  already silences word-finally (French plural ⟨-s⟩/⟨-x⟩): the same question
  `effective_word_end` answers for positional graphemes. So `boulangers`
  matches, and the word-internal ⟨er⟩ of `personne`, `version` or `terre`
  never does.
- **Token-aligned.** The ending must start where a grapheme token starts. The
  word is tokenized exactly as it would be without the table, and only the
  emitted IPA of the trailing tokens is replaced: this is why a morpheme is
  **not** written as a grapheme key (forbidden, see `AGENTS.md`): a morpheme
  key would change how the word's interior is cut.
- **A head is required.** At least one token must precede the ending.
- **Longest match wins.** English ⟨-stion⟩ → /stʃən/ overrides the ⟨-tion⟩ it
  contains, so `question` keeps its /t/.
- **Reduced vowels follow the stress.** Declare an ending in its unstressed
  reading. When the value has one vowel for each vowel letter of the tail, a
  declared vowel that the spec lists for that letter in an unstressed position
  (`first_pretonic`, `pretonic`, `posttonic`, `nucleus_unstressed*`) gives way
  to the vowel the positional tables chose for the word's stress. Russian
  ⟨-ого⟩ is declared [əvə], and большо́го reads [bɐlʲˈʂovə], with a full
  stressed [o]. A vowel the ending owns, such as French ⟨-er⟩ [e], is not an
  unstressed reading of its letter and stays as declared.

Precedence: `word_exceptions` **>** `grammatical_endings` **>**
`graphemes` / `positional_graphemes`. The closed set of French nouns that keep
/ɛʁ/ (`mer`, `hiver`, `super`, and their plurals) therefore stays in
`word_exceptions` and is unaffected.

Inheritance is `base_merge`, opt-in through `grammatical_endings_base`: a
dialect that shares its parent's graphemes shares its suffix morphology
(en-US palatalizes ⟨-tion⟩ exactly as en-GB does) and overrides per ending.

### Ambiguous endings

Some endings have more than one licit reading and orthography does not say
which. French verbal ⟨-ent⟩ is the reference case: the 3PL inflection is mute
(*ils parlent* [paʁl]) while the noun or adjective is [ɑ̃] (*vent*, *cent*,
*moment*). The two are separated by part of speech and by nothing spelled.

**o2i does not decide, and does not accept a POS tag as an input.** That
decision belongs to a downstream rescorer. What this layer owes is that the
reading it cannot choose still **exists in the lattice**, because a ranking
error is downstream-fixable and a missing candidate is not. Before this, [paʁl]
was in no French beam at any width.

An ambiguous ending is therefore declared as an **ordered candidate list**: the same discipline `graphemes` and `positional_graphemes` already use:

```json
"grammatical_endings": {
  "ent": [null, ""]
}
```

- **Element 0 is rank 1.** A string there rewrites the matched tail exactly as
  the plain-string form does, so `["ʃən"]` is exactly `"ʃən"`.
- **`null` at element 0 means "defer".** Rank 1 stays whatever the grapheme
  tables already produced, and the entry contributes only the alternatives.
  French uses this shape because the nasal reading of ⟨-ent⟩ is already what
  nasal ⟨en⟩ + silent ⟨t⟩ yields: deferring keeps every 1-best *and* every
  existing candidate ordering byte-identical.
- **Elements 1..n are lower-ranked licit readings.** Each becomes an extra
  costed path, ranked by declaration order with the same rank cost an ordered
  grapheme list gets, so it reaches `word_candidates`, oracle@k and any
  rescorer plugin, and can never displace rank 1.
- **`null` is only valid at element 0.** As an alternative it would have to
  mean "this ending may also be silent", which is written `""`. An empty list
  is rejected.

`[null]` alone declares an ending that is *not* ambiguous: it rewrites nothing
and adds nothing, and its only effect is longest-match shielding: a way to keep
a longer, unambiguous ending off a shorter ambiguous one.

Ordering the list is a claim, and it should be made on what the consumer pays
for. French keeps the nasal reading at rank 1 even though gold *types* run
3873 mute to 287 nasal, because this library feeds TTS, where type counts do
not price a mispronounced *vent*. The consequence is deliberate: oracle@k
improves and 1-best does not move. That is the intended shape of the change,
not a disappointing result, and the oracle movement it causes is kept OUT of
the published scoreboard entirely, because that board defines `PER − Oracle@k`
as ranking error. See [benchmarks.md](../../docs/evaluation/benchmarks.md#injected-alternatives-do-not-count-as-ranking-error).

#### Admissibility: a proven lattice hole, never a guess

**A list-valued ending is admissible only where the missing reading is a
demonstrated lattice hole, shown with gold evidence.** The bar is the
**0-in-top-k test**: take a sample of the gold types that carry the missing
reading, run `word_candidates` at a generous *k* and beam width, and show the
gold reading appears **0 times anywhere in the top k**. That is what separates
a *coverage* hole (which nothing downstream can repair, and which this
mechanism exists for) from a *ranking* error, which any downstream rescorer
already fixes without a spec change. French ⟨-ent⟩ cleared it at 0/300 in the
top 10.

Declaring a list because a reading "also exists", or "might help", or to raise
an oracle column, is **forbidden**. An unproven alternative costs beam width and
inflates our own diagnostic while fixing nothing (see
[benchmarks.md](../../docs/evaluation/benchmarks.md#injected-alternatives-do-not-count-as-ranking-error)). If the reading is already
reachable at any *k*, the fix belongs in weights or in a downstream rescorer,
not here.

Record the evidence where the data lives: the sample size, the measured
0-in-top-k result, and the source of the gold, in the spec's `notes` beside the
ending.

#### Not a paradigm table

A list value states the **attested realisations of one spelled ending**, ordered
by frequency and cited. It is not a place to enumerate a paradigm.

**Adding ending keys shaped like a conjugation or declension table is
forbidden**, and it is forbidden by the same clause that forbids morpheme
chunks as grapheme keys (see `AGENTS.md`: morphology belongs to a downstream
consumer, and the package ships no word lists, stem lists or vocabularies).
Concretely, a key earns its place only if it is a *spelling* that a reader can
see at the end of a word and that has its own attested realisation. Enumerating
`ons`, `ez`, `ent`, `ais`, `ait`, `aient`, `èrent`, `assions`… because they are
the cells of a verb paradigm is a lexicon of morphology written in the schema's
notation, and it is rejected on sight: even though each individual key would
match orthographically.

The two tests to apply, both of which must pass:

1. **Is it a spelling fact?** State the entry without naming a part of speech,
   a tense, a person, a number, a gender or a case. If the justification cannot
   survive that, it is morphology and it does not belong here.
2. **Is the ordering cited?** Each list must carry a frequency claim traceable
   to a source or a measurement on gold, not an intuition about which reading
   "feels" more common.

## Ancestor Schema

Each entry of `ancestors` is one link from this language to an ancestor.

| Field | Type | Required | Description |
|---|---|---|---|
| `code` | string | yes | Code of the ancestor spec |
| `role` | string | yes | The relationship, one of the values below |
| `weight` | float | no | Approximate share of the ancestor in this language's phonology, from 0.0 to 1.0 (default `0.0`). A `parent` link is usually 0.7 to 1.0, a substrate 0.05 to 0.30 |
| `notes` | string | no | Notes about this link |

## Ancestor Role Values

| JSON value         | Enum value                    |
|--------------------|-------------------------------|
| `"parent"`         | `AncestorRole.PARENT`         |
| `"parent_dialect"` | `AncestorRole.PARENT_DIALECT` |
| `"proto_language"` | `AncestorRole.PROTO_LANGUAGE` |
| `"ancestor"`       | `AncestorRole.ANCESTOR`       |
| `"substrate"`      | `AncestorRole.SUBSTRATE`      |
| `"superstrate"`    | `AncestorRole.SUPERSTRATE`    |
| `"adstrate"`       | `AncestorRole.ADSTRATE`       |
| `"lexifier"`       | `AncestorRole.LEXIFIER`       |
| `"creole_base"`    | `AncestorRole.CREOLE_BASE`    |
| `"related"`        | `AncestorRole.RELATED`        |

## Guidelines:

- under `"graphemes"` mark ONLY canonical phonemes, ordered from most common to less common phoneme
- if a grapheme value is exactly the same as their parent, don't redefine it, set `"graphemes_base"` instead
- when a parent grapheme is no longer valid or no longer present, set it explicitly to None to avoid inheritance
- under `"allophones"` map ALL canonical phonemes to their possible allophones, ordered from most common to less common
  phoneme realization
- if an allophone value is exactly the same as their parent, don't redefine it, set `"allophones_base"` instead
- when a parent allophone is no longer valid or no longer present, set it explicitly to None to avoid inheritance
- under `"positional_graphemes"` mark ALL context around ambiguous graphemes, ordered from most common to less common
  phoneme
- if a grapheme is unambiguous skip defining it in `"positional_graphemes"`
- if an allophone is predictable, use it in  `"positional_graphemes"`

## Minting a private-use lect code

A variety with an ISO 639-3 individual code of its own is keyed by that code,
not by a private-use tag. The key is `{iso}-{REGION}`, where the region is the
country where the variety is spoken, or the CLDR likely region when the spec
names no country: `ars-SA` for Najdi Arabic, `bar-AT` for Bavarian. An
abstract node that groups the varieties of several countries takes the bare
code: `afb` for Gulf Arabic, `apc` for Levantine Arabic. A historical or
extinct variety that is spoken in no country also takes the bare code: `vsn`
for Vedic Sanskrit, `tpn` for Tupinambá. A code that SIL retired is not a key:
the key takes the code SIL names in its place, as `tpn` replaces `tpw`.

A variety with no ISO 639-3 code of its own is keyed as a private-use extension
of the language it descends from: `{parent-language}-{REGION}-x-{slug}`. The
language subtag comes from the parent's key, and the region is the country
where the variety is spoken: `ars-SA-x-qassim` under `ars-SA`,
`apc-TR-x-cukurova` under `apc-SY`. The slug names the place or the variety in
lowercase ASCII and has 1 to 8 characters, the BCP 47 limit for a private-use
subtag. A variety that IANA registers as a variant takes the variant subtag
in place of a slug (`eu-biscayan`, `oc-provenc`). When the name is longer than
8 characters, the slug is its standard short or local form if that has 8
characters or fewer (`gipuzkoa`, `roncal`). A name of several words becomes
several subtags (`pt-PT-x-tras-os-montes`). A name with no short form is cut to
its first 8 characters (`ext-PT-x-barranco`). A transliteration or
romanization after the script subtag is a variant that IANA registers
(`nan-Latn-pehoeji`), or it goes after the `x` (`ar-Latn-x-buckwalt`). The
prefix is not a label of convenience: it must agree with the spec's
own `inherits` and with the heaviest-weighted entry in `ancestors`. A spec whose
`inherits` is `pt-PT` cannot be keyed under a Castilic prefix, and a mismatch
between the code and those two fields is a defect in the code, not in the
fields. A parentless mixed language is the one exception: its private-use key
takes its prefix from its documented external classification and need not
match its heaviest-weighted ancestor, and the loader's `family_path` is empty
for it, so the spec sets `family` itself.

Glottolog is the authority consulted for the genealogy. Where it carries a
languoid for the variety, linguatag holds its code (`linguatag.catalog_ids`) and
its classification settles the prefix. Where it carries none (the usual case for
a small contact variety or a recently codified vernacular), there is no code, and that
is a legitimate and final state, not a placeholder: borrowing a neighbouring
languoid's code to fill the field asserts a classification no authority makes.
`iso639_3` follows the same rule and stays `null` when ISO 639-3 has no code for
the variety, so that a code belonging to a different language is never claimed
twice. With no languoid available, the prefix is decided from the cited
descriptive literature and recorded in `notes`.

Renaming a lect keeps the old code resolvable. The old code goes in the alias
table in `orthography2ipa/registry.py`, pointing at the canonical one, and it
stays there with no removal date, so downstream packages that pin it keep
working. The bare ISO 639-3 code also points at the canonical key. One old code
is not kept: a code that is the ISO 639-3 code of another living language. That
code resolves to its own language or to nothing, because an alias would send
that language's users to the wrong spec. `aja`, the old key of Aja (Benin),
is the code of Aja (South Sudan), so it is not kept for `ajg-BJ`. When
the bare code names no spec file, as `pnb` names `pnb-PK`, the alias of the
bare code keeps it on the spec.

## File Organisation

```
data/
├── SCHEMA.md  (this file)
├── es-ES.json
├── es-ES-x-andalusi-w.json
├── fr-FR.json
├── pt-PT.json
├── en-GB.json
├── de-DE.json
├── ru.json
├── eu.json
└── ...
```

## Orthography Standard Schema

Many languages are governed by a named spelling norm issued by a language academy
or state body. Where such a norm exists **and is public**, it is the primary
authority for what a grapheme *is* in that language, so it is recorded as a
separate field, not one entry among the `urls`.

| Key         | Type   | Required | Description                                        |
|-------------|--------|----------|----------------------------------------------------|
| `name`      | string | **yes**  | Title of the standard, in the language's own naming |
| `authority` | string | no       | The academy or body that issues it                  |
| `year`      | int    | no       | Year of the edition referenced                      |
| `url`       | string | no       | Public link to the standard itself                  |
| `notes`     | string | no       | Caveats: a variety that does not follow it, a competing norm |

```json
"orthography_standard": {
  "name": "Normas ortográficas e morfolóxicas do idioma galego",
  "authority": "Real Academia Galega / Instituto da Lingua Galega",
  "year": 2012,
  "url": "https://academia.gal/documents/10157/704901/Normas...pdf",
  "notes": "Defines the standard spelling; seseo and gheada are dialectal, not normative."
}
```

A standard is a property of the *language*, not of every dialect of it: a dialect
that spells by its standard language's norm simply omits the field, and consumers
walk the ancestry chain. Omit it entirely for varieties with no official norm and
for reconstructions.

## Valid Ceiling Schema

A row's raw PER conflates two very different failures: the engine getting
something wrong that the orthography *does* encode, and the gold transcribing a
contrast (tone, vowel length, both) that the orthography simply never writes.
`valid_ceiling` records the second kind, and only when it has actually been
MEASURED: fold the named contrast out of both the prediction and the gold and
rescore. An unmeasured ceiling must never be recorded: it would read as proof
a row is fine when nobody checked.

A fold is defined relative to **one gold's notation conventions** (how that
particular dataset marks tone, length, or whatever else is folded) so the
measurement is scoped to a (language, dataset) pair, never to the language
alone. `valid_ceiling` is therefore an object **keyed by dataset name**, one
entry per gold the language has actually been measured against:

```json
"valid_ceiling": {
  "wikipron": {
    "per": 0.0223,
    "folded": "tone+length",
    "citation": "Hausa tone and vowel length are unmarked in standard Boko orthography (Newman 2000, A Grammar of Hausa, ch. 3-4); measured across PRs #1063, #1109, #1203, #1295; see docs/languages/ha.md"
  }
}
```

Each dataset's entry has the same three required keys:

| Key        | Type   | Required | Description                                        |
|------------|--------|----------|----------------------------------------------------|
| `per`      | float  | **yes**  | The PER measured after folding `folded` out of both sides, against THIS dataset's gold |
| `folded`   | string | **yes**  | The contrast(s) folded, e.g. `"tone"`, `"vowel length"`, `"tone+length"`: these give different numbers on the same row and must not be conflated |
| `citation` | string | **yes**  | Why the contrast is unwritten in the orthography, and where the measurement is published (a grammar, a PR number, a `docs/languages/<code>.md` page) |

A language with more than one gold may legitimately carry more than one entry: each gold has its own conventions and must be folded and rescored on its
own. Resolving a language's ceiling for every row of that language regardless
of which dataset the row scores against would spread one gold's measurement
across golds it was never run on; the benchmark script (`scripts/benchmark.py`,
`_valid_ceiling`) looks the dataset up by name and only ever attaches a
ceiling to the row whose dataset matches the key.

The old shape (a single `{per, folded, citation}` object hung directly off
the language, with no dataset key) is rejected by the loader rather than
silently reinterpreted, since it cannot be resolved to the row it was
measured against.

Not inherited: it is a measurement executed against this code's own gold rows,
so a dialect child that inherits graphemes from a parent does not thereby
inherit the parent's ceilings and must fold+rescore its own gold before
recording one.

## Audit Schema

A language can be fully audited, with a firm conclusion that nothing needs
fixing, and still leave no trace a machine can find: the conclusion lands in
`notes` prose or a `docs/languages/*.md` page in whatever wording that audit
happened to use. `audit` is the machine-readable record of that conclusion, so
a later pass can ask "has this row been audited, and what was decided?"
without re-deriving the answer from scratch (issue #1369).

Like `valid_ceiling`, an audit conclusion is reached by looking at ONE gold's
rows and is scoped to a (language, dataset) pair, never to the language alone: a different gold of the same language may carry a different orthography, a
different sample size, or different transcription conventions and has not
itself been examined. `audit` is therefore an object **keyed by dataset
name**, one entry per gold the language has actually been audited against:

```json
"audit": {
  "wikipron": {
    "conclusion": "input_limited",
    "measured": "Raw PER of 0.4445 against the ewe_latn_broad gold (which transcribes a tone on every vowel); dropped to 0.008 once tone diacritics were folded out of both sides (245 of 247 spellings match exactly).",
    "reference": "spec notes; see also valid_ceiling.wikipron"
  }
}
```

Each dataset's entry has the same three required keys:

| Key          | Type   | Required | Description                                        |
|--------------|--------|----------|----------------------------------------------------|
| `conclusion` | string | **yes**  | One of a **closed enum** (see below): the part that makes the record screenable. Free text here would reproduce the exact problem `audit` exists to solve, in a new location |
| `measured`   | string | **yes**  | What was actually looked at or computed to reach the conclusion. Free text is fine here: the enum is the index, this is the evidence |
| `reference`  | string | **yes**  | Where the full reasoning lives: spec `notes`, a `docs/languages/<code>.md` page, or a PR number. A measurement is not recorded until it is in the tree: a conclusion that exists only in a merged PR body is invisible to anything reading the repository |

`conclusion` accepts exactly these values:

| Value                     | Meaning |
|---------------------------|---------|
| `input_limited`           | The orthography does not write a contrast the gold transcribes (tone, vowel length, ho nam, ...). Often paired with a `valid_ceiling` entry on the same dataset, but also covers a case where the right instrument was identified without a folded number ever being run |
| `mislabeled_gold`         | The gold does not describe the variety it is filed under: it is mislabelled, or another lect re-symbolised |
| `sample_too_small`        | The dataset has too few rows for a PER to mean anything |
| `at_ceiling_documented`   | The spec already reflects the best-supported analysis and the residual PER is a documented gold transcription convention, not a defect |
| `change_refused_uncited`  | A specific change was measured and would improve the score, but was refused for lack of a citation |
| `logographic`             | The writing system does not encode pronunciation by rule at all: no grapheme-level rule set can close the gap because the script is not phonemic |

The loader rejects any other value outright rather than accepting it as free
text, since a screenable closed set is the entire point of the field. Extend
the enum only when a real audit reaches a verdict none of these represent, never add a value speculatively.

`audit` and `valid_ceiling` answer different questions and commonly travel
together: `valid_ceiling` proves a NUMBER (the row is provably input-limited
to this PER), `audit` records a VERDICT (the row has been looked at and this
is the outcome). An `input_limited` audit conclusion usually cites the
`ValidCeiling` that measured it; `mislabeled_gold`, `sample_too_small` and
`logographic` conclusions typically have no ceiling at all, because folding a
contrast out is not the relevant instrument for those failures.

Not inherited, for the same reason as `valid_ceiling`: an audit is executed by
looking at THIS code's own gold rows and spec state, so a dialect child that
inherits graphemes from a parent has not thereby had its own rows examined and
must earn its own audit record.

An absent `audit` entry for a dataset means that row has not been through a
recorded audit: it is never a signal that the row is known-good, only that
nobody has recorded a conclusion for it yet.
