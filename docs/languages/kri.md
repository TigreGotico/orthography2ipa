# Krio (`kri`)

<!-- agent-hint
covers: what the `kri` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/kri.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
Krio is an English Creole language, written in the Latin script. Glottolog places it in 5 countries. The `kri` spec is at the research tier. It cites 2 sources and has 0 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `kri` |
| ISO 639-3 | [kri](https://iso639-3.sil.org/code/kri), Krio |
| Glottolog | [krio1253](https://glottolog.org/resource/languoid/id/krio1253), Krio |
| Wikidata | [Q35744](https://www.wikidata.org/wiki/Q35744) |
| Wikipedia | [Krio language](https://en.wikipedia.org/wiki/Krio_language) |
| Family | [English Creole](by-family.md#english-creole) |
| Region | [Africa](by-region.md#africa) > [Gambia](by-region.md#gambia), [Guinea](by-region.md#guinea), [Senegal](by-region.md#senegal), [Sierra Leone](by-region.md#sierra-leone), [United States](by-region.md#united-states) |
| Script | [Latin](by-script.md#latin) (alphabet) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Attested | from 1787, living |
| Explorer | [`kri` in the data explorer](https://tigregotico.github.io/orthography2ipa/#kri) |
| Spec file | [`kri.json`](../../orthography2ipa/data/kri.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> Krio, English-lexifier creole of Sierra Leone (5-10% native speakers, lingua franca for the whole country).

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. No board row scores it yet, so the measured gold of that tier is still missing. It cites 2 works, from 2013 to 2026. 1 of them is a Wikipedia article. [Sources](#sources) lists them. The spec file writes all 36 spellings of its letter table itself.

The [spec file](../../orthography2ipa/data/kri.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

No spec names `kri` as its parent.
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 2 works. 2 of them have a DOI or a URL. The spec file holds a note on what each work supports.

1. <a id="src-finney_apics15"></a>Finney, Malcolm Awadajin (2013). *Krio structure dataset (survey chapter 15)*. In: Michaelis, S.M. et al. (eds.), The Atlas of Pidgin and Creole Language Structures (APiCS), Oxford University Press. [apics-online.info](https://apics-online.info/surveys/15)
2. <a id="src-krio_language_wiki"></a>Wikipedia contributors (2026). *Krio language*. Wikipedia. [en.wikipedia.org](https://en.wikipedia.org/wiki/Krio_language)
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

No dataset on the board scores this spec. See the [dataset catalogue](../evaluation/datasets.md).
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 39 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Alveolar | Postalveolar | Palatal | Velar | Uvular | Glottal |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b p |  | d t |  |  | k ɡ |  |  |
| Affricate |  |  |  | dʒ tʃ |  |  |  |  |
| Nasal | m |  | n |  | ɲ | ŋ |  |  |
| Fricative |  | f v | s z | ʃ ʒ |  |  | ʁ | h |
| Approximant |  |  |  |  | j |  |  |  |
| Lateral approximant |  |  | l |  |  |  |  |  |

| Vowels | Front | Back |
|:--|:-:|:-:|
| Close | i ĩ | u ũ |
| Close-mid | e ẽ | o õ |
| Open-mid | ɛ ɛ̃ | ɔ ɔ̃ |
| Open | a ã |  |

Sequences that the spec writes as one unit: [k͡p] [w] [ɡ͡b].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨a⟩ | [a] |  |
| ⟨aw⟩ | [au] |  |
| ⟨ay⟩ | [ai] |  |
| ⟨b⟩ | [b] |  |
| ⟨ch⟩ | [tʃ] |  |
| ⟨d⟩ | [d] |  |
| ⟨e⟩ | [e] |  |
| ⟨f⟩ | [f] |  |
| ⟨g⟩ | [ɡ] |  |
| ⟨gb⟩ | [ɡ͡b] |  |
| ⟨h⟩ | [h] |  |
| ⟨i⟩ | [i] |  |
| ⟨j⟩ | [dʒ] |  |
| ⟨k⟩ | [k] |  |
| ⟨kp⟩ | [k͡p] |  |
| ⟨l⟩ | [l] |  |
| ⟨m⟩ | [m] |  |
| ⟨n⟩ | [n] |  |
| ⟨ng⟩ | [ŋ] |  |
| ⟨ny⟩ | [ɲ] |  |
| ⟨o⟩ | [o] |  |
| ⟨p⟩ | [p] |  |
| ⟨r⟩ | [ʁ] |  |
| ⟨s⟩ | [s] |  |
| ⟨sh⟩ | [ʃ] |  |
| ⟨t⟩ | [t] |  |
| ⟨u⟩ | [u] |  |
| ⟨v⟩ | [v] |  |
| ⟨w⟩ | [w] |  |
| ⟨y⟩ | [j] |  |
| ⟨z⟩ | [z] |  |
| ⟨zh⟩ | [ʒ] |  |
| ⟨ŋ⟩ | [ŋ] |  |
| ⟨ɔ⟩ | [ɔ] |  |
| ⟨ɔy⟩ | [ɔi] |  |
| ⟨ɛ⟩ | [ɛ] |  |

The spec declares no stress rule.
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 8 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

| Rule | Change | Example | Cited |
|:--|:--|:--|:--|
| `KRI_NASAL_a` | /a/ → [ã], before a coda nasal | - | - |
| `KRI_NASAL_e` | /e/ → [ẽ], before a coda nasal | - | - |
| `KRI_NASAL_ɛ` | /ɛ/ → [ɛ̃], before a coda nasal | - | - |
| `KRI_NASAL_i` | /i/ → [ĩ], before a coda nasal | - | - |
| `KRI_NASAL_o` | /o/ → [õ], before a coda nasal | - | - |
| `KRI_NASAL_ɔ` | /ɔ/ → [ɔ̃], before a coda nasal | - | - |
| `KRI_NASAL_u` | /u/ → [ũ], before a coda nasal | - | - |
| `KRI_NASAL_ABSORB` | /n m ŋ/ → ∅, in the coda, after a vowel | - | - |
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "kri")`. They are engine output, not reference transcriptions.

No example words are chosen for this page yet.
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

No downstream repository of the TigreGotico organisation covers this spec. The [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons) package ships no lexicon for it.
<!-- atlas:related end -->

---
[← Kpelle](kpe.md) · [Home](../index.md) · [Kumyk →](kum.md)
