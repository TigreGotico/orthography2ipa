# A Fala of San Martín de Trevejo (mañegu) (`fax-x-manhegu`)

<!-- agent-hint
covers: what the `fax-x-manhegu` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/fax-x-manhegu.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/fax.md`, `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
A Fala of San Martín de Trevejo (mañegu) is an Ibero-Romance variety, written in the Latin script. Glottolog places it in Portugal and Spain. The `fax-x-manhegu` spec is at the research tier. It cites 2 sources and has 0 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `fax-x-manhegu` |
| ISO 639-3 | [fax](https://iso639-3.sil.org/code/fax), Fala |
| Glottolog | [fala1241](https://glottolog.org/resource/languoid/id/fala1241), Fala |
| Wikidata | [Q300402](https://www.wikidata.org/wiki/Q300402) |
| Wikipedia | [Fala language](https://en.wikipedia.org/wiki/Fala_language) |
| Family | [Indo-European](by-family.md#indo-european) > [Italic > Romance > Ibero-Romance](by-family.md#indo-european--italic--romance--ibero-romance) |
| Region | [Eurasia](by-region.md#eurasia) > [Portugal](by-region.md#portugal), [Spain](by-region.md#spain) |
| Script | [Latin](by-script.md#latin) (alphabet) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Parent | [A Fala (Xalimego)](fax.md) `fax` |
| Explorer | [`fax-x-manhegu` in the data explorer](https://tigregotico.github.io/orthography2ipa/#fax-x-manhegu) |
| Spec file | [`fax-x-manhegu.json`](../../orthography2ipa/data/fax-x-manhegu.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> Mañegu, the Fala of San Martín de Trevejo. The spec inherits fax, which reads the orthography as lagarteiru and mañegu, and states the one San Martín difference that the spelling shows: a voiced prepalatal fricative after ⟨n⟩ is the africate [dʒ] (naranjéira [naɾanˈdʒejɾa]) (Carrasco González 2024, pp. 102-103, §7.3).

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. No board row scores it yet, so the measured gold of that tier is still missing. It cites 2 works, from 2018 to 2024. [Sources](#sources) lists them. The spec file writes no spelling of its own. It takes all 73 from [A Fala (Xalimego)](fax.md) `fax`.

The [spec file](../../orthography2ipa/data/fax-x-manhegu.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

No spec names `fax-x-manhegu` as its parent.
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 2 works. 2 of them have a DOI or a URL. The spec file holds a note on what each work supports.

1. <a id="src-grupo_xalima_tesoro"></a>Grupo de Estudo d'A Fala (Grupo Xálima) (2018). *A Fala de Xálima: valverdeiru, lagarteiru, manhegu. Un tesoro luso-extremeño*. Alcántara 87, Diputación de Cáceres. Cited: 31-58. [archivo.dip-caceres.es](https://archivo.dip-caceres.es/wp-content/uploads/2024/01/05-087-02.pdf)
2. <a id="src-carrasco_gonzalez2024"></a>Carrasco González, J. M. (2024). *Propuesta ortográfica de la Universidad de Extremadura para la fala*. Limite 18, 99-105. Cited: 99-105. [doi.org](https://doi.org/10.17398/1888-4067.18.99)
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

No dataset on the board scores this spec. See the [dataset catalogue](../evaluation/datasets.md).
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 38 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Dental | Alveolar | Postalveolar | Palatal | Velar | Uvular |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b p |  |  | d t |  |  | k ɡ |  |
| Affricate |  |  |  |  | dʒ tʃ |  |  |  |
| Nasal | m |  |  | n |  | ɲ | ŋ |  |
| Trill |  |  |  | r |  |  |  |  |
| Tap |  |  |  | ɾ |  |  |  |  |
| Fricative | β | f | ð θ | s z | ʃ ʒ | ʝ | ɣ | χ |
| Approximant |  |  |  |  |  | j |  |  |
| Lateral approximant |  |  |  | l |  | ʎ |  |  |

| Vowels | Front | Central | Back |
|:--|:-:|:-:|:-:|
| Close | i |  | u |
| Close-mid | e |  | o õ |
| Near-open |  | ɐ |  |
| Open | a ã |  |  |

Sequences that the spec writes as one unit: [w] [w̃].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨a⟩ | [a] [ɐ] |  |
| ⟨ai⟩ | [aj] |  |
| ⟨au⟩ | [aw] |  |
| ⟨b⟩ | [b] | default [b] · intervocalic [β] |
| ⟨c⟩ | [k] [θ] | before e [θ] · before i [θ] |
| ⟨ch⟩ | [tʃ] |  |
| ⟨d⟩ | [d] | default [d] · intervocalic [ð] |
| ⟨dz⟩ | [d] | default [d] · intervocalic [ð] |
| ⟨e⟩ | [e] |  |
| ⟨ei⟩ | [ej] |  |
| ⟨eu⟩ | [ew] |  |
| ⟨f⟩ | [f] |  |
| ⟨g⟩ | [ɡ] [ʒ] | before e [ʒ] · before i [ʒ] · default [ɡ] · intervocalic [ɣ] |
| ⟨gh⟩ | [χ] |  |
| ⟨gu⟩ | [ɡ] | before a [ɡw] · before e [ɡ] · before i [ɡ] · before o [ɡw] · default [ɡ] |
| ⟨h⟩ | ∅ |  |
| ⟨i⟩ | [i] |  |
| ⟨ia⟩ | [ja] |  |
| ⟨iai⟩ | [jaj] |  |
| ⟨iau⟩ | [jaw] |  |
| ⟨ie⟩ | [je] |  |
| ⟨iei⟩ | [jej] |  |
| ⟨io⟩ | [jo] |  |
| ⟨iu⟩ | [iw] |  |
| ⟨ié⟩ | [je] |  |
| ⟨iéi⟩ | [jej] |  |
| ⟨j⟩ | [ʒ] |  |
| ⟨jh⟩ | [χ] |  |
| ⟨k⟩ | [k] |  |
| ⟨l⟩ | [l] |  |
| ⟨lh⟩ | [ʎ] |  |
| ⟨ll⟩ | [ʎ] |  |
| ⟨m⟩ | [m] |  |
| ⟨n⟩ | [n] |  |
| ⟨nh⟩ | [ŋ] |  |
| ⟨o⟩ | [o] |  |
| ⟨oi⟩ | [oj] |  |
| ⟨ou⟩ | [ow] |  |
| ⟨p⟩ | [p] |  |
| ⟨q⟩ | [k] |  |
| ⟨qu⟩ | [k] |  |
| ⟨r⟩ | [ɾ] | before consonant [ɾ] · intervocalic [ɾ] · onset [ɾ] · word final [ɾ] · word initial [r] |
| ⟨rr⟩ | [r] |  |
| ⟨s⟩ | [s] | default [s] · intervocalic [z] |
| ⟨ss⟩ | [s] |  |
| ⟨t⟩ | [t] |  |
| ⟨u⟩ | [u] |  |
| ⟨ua⟩ | [wa] |  |
| ⟨uai⟩ | [waj] |  |
| ⟨ue⟩ | [we] |  |
| ⟨ui⟩ | [uj] |  |
| ⟨uo⟩ | [wo] |  |
| ⟨ué⟩ | [we] |  |
| ⟨uéi⟩ | [wej] |  |
| ⟨v⟩ | [b] |  |
| ⟨x⟩ | [ʃ] |  |
| ⟨y⟩ | [ʝ] |  |
| ⟨z⟩ | [θ] |  |
| ⟨á⟩ | [a] |  |
| ⟨ã⟩ | [ã] |  |
| ⟨ão⟩ | [ãw̃] |  |
| ⟨ç⟩ | [θ] |  |
| ⟨é⟩ | [e] |  |
| ⟨éi⟩ | [ej] |  |
| ⟨éu⟩ | [ew] |  |
| ⟨ê⟩ | [e] |  |
| ⟨í⟩ | [i] |  |
| ⟨ñ⟩ | [ɲ] |  |
| ⟨ó⟩ | [o] |  |
| ⟨ói⟩ | [oj] |  |
| ⟨ô⟩ | [o] |  |
| ⟨õ⟩ | [õ] |  |
| ⟨ú⟩ | [u] |  |

Stress falls on the penult by default. A written ⟨á⟩ ⟨é⟩ ⟨í⟩ ⟨ó⟩ ⟨ú⟩ marks the stressed vowel. These endings take final stress: ⟨-r⟩ ⟨-l⟩ ⟨-d⟩ ⟨-z⟩ ⟨-j⟩ ⟨-x⟩ ⟨-k⟩ ⟨-f⟩ ⟨-t⟩ ⟨-c⟩ ⟨-b⟩ ⟨-p⟩ ⟨-g⟩ ⟨-m⟩ ⟨-ã⟩ ⟨-õ⟩ ⟨-ãs⟩ ⟨-õs⟩ ⟨-ai⟩ ⟨-au⟩ ⟨-ais⟩ ⟨-aus⟩. These endings take the penult: ⟨-n⟩ ⟨-s⟩ ⟨-ns⟩.
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 13 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

| Rule | Change | Example | Cited |
|:--|:--|:--|:--|
| `GL_STOP_AFTER_NASAL` | /β/ → [b], after a coda nasal | ⟨ambos⟩ [ˈambos] | Regueira 2010, Freixeiro Mato 1998, Xove 2002 |
| `GL_STOP_AFTER_NASAL_D` | /ð/ → [d], after a coda nasal | - | Regueira 2010 |
| `GL_STOP_AFTER_NASAL_G` | /ɣ/ → [ɡ], after a coda nasal | ⟨tango⟩ [ˈtaŋɡo] | Regueira 2010, Freixeiro Mato 1998 |
| `GL_NASAL_VELAR` | /n/ → [ŋ], before [k] [ɡ] [ɣ] [x] | ⟨Angumil⟩ [aŋɡuˈmil] | Regueira 2010, Freixeiro Mato 1998, Xove 2002 |
| `GL_NASAL_LABIAL` | /n/ → [m], before [p] [b] [β] [m] | ⟨benvida⟩ [bemˈbiða] | Regueira 2010, Freixeiro Mato 1998 |
| `GL_NASAL_FINAL_NS` | /n/ → [ŋ], before [s], with more context in the spec | ⟨Bertamiráns⟩ [beɾtamiˈɾaŋs] | Regueira 2010, Freixeiro Mato 1998 |
| `GL_TRILL_AFTER_L_N_S` | /ɾ/ → [r], after [l] [n] [s] [ŋ] | ⟨alroto⟩ [alˈroto] | Freixeiro Mato 1998, Xove 2002 |
| `GL_STOP_BEFORE_IDENTICAL_B` | /β/ → [b], before [β] | - | Regueira 2010, Freixeiro Mato 1998 |
| `GL_STOP_BEFORE_IDENTICAL_D` | /ð/ → [d], before [ð] | - | Regueira 2010, Freixeiro Mato 1998 |
| `GL_STOP_BEFORE_IDENTICAL_G` | /ɣ/ → [ɡ], before [ɣ] | - | Regueira 2010, Freixeiro Mato 1998 |
| `FAX_ORAL_A_BEFORE_PLURAL_S` | /ã/ → [a], before [s], with more context in the spec | - | [Grupo 2018](#src-grupo_xalima_tesoro) |
| `FAX_ORAL_O_BEFORE_PLURAL_S` | /õ/ → [o], before [s], with more context in the spec | - | [Grupo 2018](#src-grupo_xalima_tesoro) |
| `FAX_AFFRICATE_AFTER_N` | /ʒ/ → [dʒ], after [n] | ⟨naranjéira⟩ [naɾanˈdʒejɾa] | [Carrasco 2024](#src-carrasco_gonzalez2024) |

The spec switches off 2 inherited rules: `GL_OPEN_O`, `GL_RAISE_O_BEFORE_NASAL`.
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "fax-x-manhegu")`. They are engine output, not reference transcriptions.

No example words are chosen for this page yet.
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

No downstream repository of the TigreGotico organisation covers this spec. The [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons) package ships no lexicon for it.
<!-- atlas:related end -->

---
[← A Fala of Eljas](fax-x-lagart.md) · [Home](../index.md) · [A Fala of Valverde del Fresno →](fax-x-valverd.md)
