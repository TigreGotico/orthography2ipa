# Extremaduran (`ext`)

<!-- agent-hint
covers: what the `ext` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/ext.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/es-ES.md`, `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
Extremaduran is an Ibero-Romance language, written in the Latin script. Glottolog places it in Portugal and Spain. The `ext` spec is at the research tier. It cites 1 source and has 1 scored dataset.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `ext` |
| ISO 639-3 | [ext](https://iso639-3.sil.org/code/ext), Extremaduran |
| Glottolog | [extr1243](https://glottolog.org/resource/languoid/id/extr1243), Extremaduran |
| Wikidata | [Q30007](https://www.wikidata.org/wiki/Q30007) |
| Wikipedia | [Extremaduran language](https://en.wikipedia.org/wiki/Extremaduran_language) |
| Family | [Indo-European](by-family.md#indo-european) > [Italic > Romance > Ibero-Romance](by-family.md#indo-european--italic--romance--ibero-romance) |
| Region | [Eurasia](by-region.md#eurasia) > [Portugal](by-region.md#portugal), [Spain](by-region.md#spain) |
| Script | [Latin](by-script.md#latin) (alphabet) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Attested | from 1300, living |
| Parent | [Castilian Spanish](es-ES.md) `es-ES` |
| Explorer | [`ext` in the data explorer](https://tigregotico.github.io/orthography2ipa/#ext) |
| Spec file | [`ext.json`](../../orthography2ipa/data/ext.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> Estremeñu (ISO 639-3 ext), written in the OSCEC norm (Carmona García 2017, Ortografía del extremeño, §n is the section number, p. n the printed page, equal to the PDF page). The spec reads the norm letter by letter. Vowels a e i o u are [a e i o u] (§7 p. 14).

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. It cites 1 work, from 2017. [Sources](#sources) lists them. The spec file writes 30 of the 84 spellings of its letter table and takes the other 54 from [Castilian Spanish](es-ES.md) `es-ES`.

The [spec file](../../orthography2ipa/data/ext.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

No spec names `ext` as its parent.
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 1 works. 0 of them have a DOI or a URL. The spec file holds a note on what each work supports.

1. <a id="src-carmona_garcia2017_oscec"></a>Carmona García, I. (2017). *Ortografía del extremeño*. Academia de la Llingua Estremeña, OSCEC.
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

Every row of the board that scores this spec. PER is the phoneme error rate against the dataset. A gold row is human work, a silver row is a language model's label, and a generated row is the output of another tool. Only a row marked as gating can promote or block the spec. The [dataset catalogue](../evaluation/datasets.md) describes each set.

| Dataset | Row tag | Class | Provenance | Licence | Words | PER | Gates |
|:--|:--|:--|:--|:--|--:|--:|:--|
| `spain_romance_tts` | `ext` | silver | llm-corrected | Apache-2.0 (this repository) | 20 | 0.1522 | no |
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 42 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Dental | Alveolar | Postalveolar | Palatal | Velar | Uvular | Glottal |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b p |  |  | d t |  |  | k ɡ |  |  |
| Affricate |  |  |  |  | tʃ |  |  |  |  |
| Nasal | m |  |  | n |  | ɲ | ŋ |  |  |
| Trill |  |  |  | r |  |  |  |  |  |
| Tap |  |  |  | ɾ |  |  |  |  |  |
| Fricative | ɸ β | f | ð θ | s s̺ z |  | ʝ | x ɣ | χ | h |
| Approximant |  |  |  |  |  | j |  |  |  |
| Lateral approximant |  |  |  | l |  | ʎ |  |  |  |

| Vowels | Front | Back |
|:--|:-:|:-:|
| Close | i i̯ | u u̯ |
| Near-close | ɪ | ʊ |
| Close-mid | e | o |
| Open-mid | ɛ | ɔ |
| Open | a |  |

Sequences that the spec writes as one unit: [w] [ɟʝ].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨a⟩ | [a] |  |
| ⟨ai⟩ | [ai̯] | before vowel [aj] · default [ai̯] |
| ⟨au⟩ | [au̯] | before vowel [aw] · default [au̯] |
| ⟨b⟩ | [b] | intervocalic [β] |
| ⟨c⟩ | [k] [θ] | before e [θ] · before i [θ] |
| ⟨ch⟩ | [tʃ] |  |
| ⟨d⟩ | [d] | intervocalic [ð] · word final [ð] |
| ⟨e⟩ | [e] [ɛ] |  |
| ⟨ei⟩ | [ei̯] | before vowel [ej] · default [ei̯] |
| ⟨eu⟩ | [eu̯] | before vowel [ew] · default [eu̯] |
| ⟨f⟩ | [ɸ] |  |
| ⟨g⟩ | [ɡ] [h] | before e [h] · before i [h] · intervocalic [ɣ] |
| ⟨gu⟩ | [ɡ] | before a [ɡw] · before e [ɡ] · before i [ɡ] · before o [ɡw] · default [ɡ] |
| ⟨gü⟩ | [ɡw] |  |
| ⟨güe⟩ | [ɡwe] |  |
| ⟨güei⟩ | [ɡwei̯] |  |
| ⟨güi⟩ | [ɡwi] |  |
| ⟨h⟩ | [h] |  |
| ⟨hiei⟩ | [ʝei̯] |  |
| ⟨i⟩ | [i] |  |
| ⟨ia⟩ | [ja] |  |
| ⟨iai⟩ | [jai̯] |  |
| ⟨iau⟩ | [jau̯] |  |
| ⟨ie⟩ | [je] |  |
| ⟨iei⟩ | [jei̯] |  |
| ⟨ii⟩ | [i̯i] | before vowel [ij] · default [ii] · word final [i̯i] |
| ⟨io⟩ | [jo] |  |
| ⟨iu⟩ | [ju] |  |
| ⟨iá⟩ | [ja] | default [ja] · word initial [ia] |
| ⟨iái⟩ | [jai̯] |  |
| ⟨ié⟩ | [je] | default [je] · word initial [ie] |
| ⟨ió⟩ | [jo] | default [jo] · word initial [io] |
| ⟨j⟩ | [h] |  |
| ⟨k⟩ | [k] |  |
| ⟨l⟩ | [l] |  |
| ⟨ll⟩ | [ʎ] |  |
| ⟨m⟩ | [m] |  |
| ⟨n⟩ | [n] | before consonant [n] [ŋ] · word final [n] [ŋ] |
| ⟨o⟩ | [o] [ɔ] |  |
| ⟨oi⟩ | [oi̯] | before vowel [oj] · default [oi̯] |
| ⟨ou⟩ | [ou̯] |  |
| ⟨p⟩ | [p] |  |
| ⟨q⟩ | [k] |  |
| ⟨qu⟩ | [k] | before a [kw] · before o [kw] · before u [kw] · default [k] |
| ⟨r⟩ | [ɾ] | before consonant [ɾ] · intervocalic [ɾ] · word final [ɾ] · word initial [r] |
| ⟨rr⟩ | [r] |  |
| ⟨s⟩ | [s] | before consonant [h] · intervocalic [z] |
| ⟨ss⟩ | [s] |  |
| ⟨t⟩ | [t] |  |
| ⟨tx⟩ | [tʃ] |  |
| ⟨u⟩ | [u] |  |
| ⟨ua⟩ | [wa] |  |
| ⟨uai⟩ | [wai̯] |  |
| ⟨ue⟩ | [we] |  |
| ⟨uei⟩ | [wei̯] |  |
| ⟨ueu⟩ | [weu̯] |  |
| ⟨ui⟩ | [wi] |  |
| ⟨uo⟩ | [wo] |  |
| ⟨uu⟩ | [u̯u] | before vowel [uw] · default [uu] · word final [u̯u] |
| ⟨uá⟩ | [wa] | default [wa] · word initial [ua] |
| ⟨uái⟩ | [wai̯] |  |
| ⟨ué⟩ | [we] | default [we] · word initial [ue] |
| ⟨uó⟩ | [wo] | default [wo] · word initial [uo] |
| ⟨v⟩ | [b] | intervocalic [β] |
| ⟨w⟩ | [w] |  |
| ⟨x⟩ | [h] | before consonant [s] |
| ⟨y⟩ | [ʝ] [i] | before vowel [ʝ] · default [i] |
| ⟨z⟩ | [ð] |  |
| ⟨á⟩ | [a] |  |
| ⟨ái⟩ | [ai̯] |  |
| ⟨áu⟩ | [au̯] |  |
| ⟨ç⟩ | [θ] |  |
| ⟨é⟩ | [e] |  |
| ⟨éi⟩ | [ei̯] |  |
| ⟨éu⟩ | [eu̯] |  |
| ⟨í⟩ | [i] |  |
| ⟨ñ⟩ | [ɲ] |  |
| ⟨ó⟩ | [o] |  |
| ⟨ói⟩ | [oi̯] |  |
| ⟨óu⟩ | [ou̯] |  |
| ⟨ú⟩ | [u] |  |
| ⟨ü⟩ | [w] |  |
| ⟨üei⟩ | [wei̯] |  |
| ⟨ý⟩ | [i] |  |

Stress falls on the penult by default. A written ⟨á⟩ ⟨é⟩ ⟨í⟩ ⟨ó⟩ ⟨ú⟩ marks the stressed vowel. These endings take final stress: ⟨-r⟩ ⟨-l⟩ ⟨-d⟩ ⟨-z⟩ ⟨-j⟩ ⟨-x⟩ ⟨-k⟩ ⟨-f⟩ ⟨-t⟩ ⟨-c⟩ ⟨-b⟩ ⟨-p⟩ ⟨-g⟩ ⟨-m⟩ ⟨-ión⟩ ⟨-ad⟩ ⟨-or⟩ ⟨-al⟩ ⟨-ay⟩ ⟨-ey⟩ ⟨-oy⟩ ⟨-uy⟩ ⟨-ai⟩ ⟨-ei⟩ ⟨-oi⟩ ⟨-au⟩ ⟨-eu⟩ ⟨-ou⟩ ⟨-ais⟩ ⟨-eis⟩ ⟨-ois⟩ ⟨-aus⟩ ⟨-eus⟩ ⟨-ous⟩. These endings take the penult: ⟨-n⟩ ⟨-s⟩ ⟨-ns⟩.

Whole-word exceptions (1): ⟨i⟩ [i].
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 10 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

| Rule | Change | Example | Cited |
|:--|:--|:--|:--|
| `ES_TRILL_AFTER_CORONAL` | /ɾ/ → [r], after [n] [l] [s] | ⟨alrededor⟩ [alreðeˈðoɾ] | Navarro Tomás 1977, Hualde 2005, Quilis 1993 |
| `ES_NASAL_LABIAL` | /n/ → [m], before [b] [β] [p] [m] | ⟨inmaculada⟩ [immakuˈlaða] | Navarro Tomás 1977, Hualde 2005, Quilis 1993 |
| `ES_NASAL_VELAR` | /n/ → [ŋ], in the coda, before [k] [ɡ] [ɣ] [x] [w] | ⟨cinco⟩ [θíŋko] | Navarro Tomás 1918 |
| `ES_SPIRANT_B` | /b/ → [β], after [a] [e] [i] [o] [u] [ɛ] [ɔ] [æ] and 28 more | - | Navarro Tomás 1918 |
| `ES_SPIRANT_D` | /d/ → [ð], after [a] [e] [i] [o] [u] [ɛ] [ɔ] [æ] and 26 more | - | Navarro Tomás 1918 |
| `ES_SPIRANT_G` | /ɡ/ → [ɣ], after [a] [e] [i] [o] [u] [ɛ] [ɔ] [æ] and 28 more | - | Navarro Tomás 1918 |
| `EXT_TRILL_AFTER_ASPIRATED_S` | /ɾ/ → [r], after [h], after ⟨s⟩ | - | - |
| `EXT_FINAL_U_LAX` | /u/ → [ʊ], word-finally, unstressed | ⟨aptu⟩ [ˈaʰt̪ʰʊ] | - |
| `EXT_FINAL_IU_LAX` | /ju/ → [jʊ], word-finally, unstressed | - | - |
| `EXT_FINAL_I_LAX` | /i/ → [ɪ], word-finally, unstressed | - | - |

The spec applies 7 rules across a word boundary. The contexts are regular expressions on the IPA of the two words.

| Rule | End of word | Start of next word | Change | Example | Cited |
|:--|:--|:--|:--|:--|:--|
| `ES_EXT_SPIRANT_B` | `[^mnŋɲ̃]$` | `^([ˈˌ]?)b` | right [β] | - | Navarro Tomás 1918 |
| `ES_EXT_SPIRANT_D` | `[^mnŋɲ̃lʎ]$` | `^([ˈˌ]?)d` | right [ð] | - | Navarro Tomás 1918 |
| `ES_EXT_SPIRANT_G` | `[^mnŋɲ̃]$` | `^([ˈˌ]?)ɡ` | right [ɣ] | - | Navarro Tomás 1918 |
| `ES_EXT_FINAL_N_LABIAL` | `[nŋ]$` | `^[ˈˌ]?[pbβm]` | left [m] | ⟨un buen baile⟩ [um bwem baile] | Navarro Tomás 1918, Lipski 2011, Lipski 1986 |
| `ES_EXT_FINAL_N_CORONAL` | `[nŋ]$` | `^[ˈˌ]?[tdðθszlɾrnɲʎʝʃʒf]` | left [n] | - | Navarro Tomás 1918, Lipski 2011, Lipski 1986 |
| `ES_EXT_FINAL_N_VELAR` | `[nŋ]$` | `^[ˈˌ]?[kɡɣxw]` | left [ŋ] | ⟨en casa⟩ [eŋ kása] | Navarro Tomás 1918, Lipski 2011, Lipski 1986 |
| `EXT_S_VOICED_BETWEEN_VOWELS` | `s$` | `^[ˈˌ]?[aeiouɛɔ]` | left [z] | - | - |

The spec switches off 1 inherited rules: `ES_S_VOICING`.
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "ext")`. They are engine output, not reference transcriptions.

No example words are chosen for this page yet.
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

No downstream repository of the TigreGotico organisation covers this spec. The [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons) package ships no lexicon for it.
<!-- atlas:related end -->

---
[← Ewondo](ewo.md) · [Home](../index.md) · [Extremaduran Spanish →](es-ES-x-extremad.md)
