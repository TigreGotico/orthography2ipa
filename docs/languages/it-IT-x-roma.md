# Romanesco (`it-IT-x-roma`)

<!-- agent-hint
covers: what the `it-IT-x-roma` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/it-IT-x-roma.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/it-IT.md`, `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
Romanesco is an Italo-Romance variety, written in the Latin script. Its code names Italy. The `it-IT-x-roma` spec is at the research tier. It cites 5 sources and has 0 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `it-IT-x-roma` |
| ISO 639-3 | [ita](https://iso639-3.sil.org/code/ita), Italian |
| Wikidata | [Q1231625](https://www.wikidata.org/wiki/Q1231625) |
| Wikipedia | [Romanesco dialect](https://en.wikipedia.org/wiki/Romanesco_dialect) |
| Family | [Indo-European](by-family.md#indo-european) > [Italic > Romance > Italo-Romance](by-family.md#indo-european--italic--romance--italo-romance) |
| Region | [Eurasia](by-region.md#eurasia) > [Italy](by-region.md#italy) |
| Script | [Latin](by-script.md#latin) (alphabet) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Attested | from 1400, living |
| Parent | [Italian](it-IT.md) `it-IT` |
| Explorer | [`it-IT-x-roma` in the data explorer](https://tigregotico.github.io/orthography2ipa/#it-IT-x-roma) |
| Spec file | [`it-IT-x-roma.json`](../../orthography2ipa/data/it-IT-x-roma.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> Romanesco (Roman dialect). Central Italian of Rome and Lazio. Historically distinct from Tuscan, but re-Tuscanised from the 15th century onward due to the Papal court. Key features: (1) NO gorgia. (2) Rhotacism: /l/ → [r] before consonants (alto → [ˈarto]). (3) -ND- → [nː], -MB- → [mː].

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. No board row scores it yet, so the measured gold of that tier is still missing. It cites 5 works, from 1988 to 2026. [Sources](#sources) lists them. The spec file writes no spelling of its own. It takes all 80 from [Italian](it-IT.md) `it-IT`.

The [spec file](../../orthography2ipa/data/it-IT-x-roma.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

No spec names `it-IT-x-roma` as its parent.
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 5 works. 0 of them have a DOI or a URL. The spec file holds a note on what 2 of them support.

1. <a id="src-canepari2026"></a>Canepari, L. (2026). *Dizionario di pronuncia italiana neutra (DìPIn)*. Canipa. Cited: 94-103.
2. <a id="src-maiden_parry1997"></a>Maiden, M. & Parry, M. (eds.) (1997). *The Dialects of Italy*. Routledge.
3. <a id="src-loporcaro2009"></a>Loporcaro, M. (2009). *Profilo linguistico dei dialetti italiani*. Laterza.
4. <a id="src-lepschy_lepschy1988"></a>Lepschy, A.L. & Lepschy, G. (1988). *The Italian Language Today*. Hutchinson.
5. <a id="src-bertinetto_loporcaro2005"></a>Bertinetto, P.M. & Loporcaro, M. (2005). *The sound pattern of Standard Italian, as compared with the varieties spoken in Florence, Milan and Rome*. Journal of the International Phonetic Association. Cited: 131-151.
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

No dataset on the board scores this spec. See the [dataset catalogue](../evaluation/datasets.md).
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 50 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Alveolar | Postalveolar | Palatal | Velar |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b bː p pː |  | d dː t tː |  |  | k kː ɡ ɡː |
| Affricate |  |  | dz dːz ts tːs | dʒ dːʒ tʃ tːʃ |  |  |
| Nasal | m mː | ɱ | n nʲ nː |  | ɲ | ŋ |
| Trill |  |  | r rː |  |  |  |
| Tap |  |  | ɾ |  |  |  |
| Fricative |  | f fː v | s sː z | ʃ |  |  |
| Approximant |  |  |  |  | j |  |
| Lateral approximant |  |  | l lː |  | ʎ |  |

| Vowels | Front | Back |
|:--|:-:|:-:|
| Close | i | u |
| Close-mid | e | o |
| Open-mid | ɛ | ɔ |
| Open | a |  |

Sequences that the spec writes as one unit: [w].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨a⟩ | [a] |  |
| ⟨ai⟩ | [aj] |  |
| ⟨au⟩ | [aw] |  |
| ⟨b⟩ | [b] |  |
| ⟨bb⟩ | [bː] |  |
| ⟨c⟩ | [k] [tʃ] | before e [tʃ] · before i [tʃ] · default [k] |
| ⟨cc⟩ | [kː] [tːʃ] | before e [tːʃ] · before i [tːʃ] · default [kː] |
| ⟨cci⟩ | [tːʃ] [tːʃi] | before vowel [tːʃ] · default [tːʃi] |
| ⟨ch⟩ | [k] |  |
| ⟨ci⟩ | [tʃ] [tʃi] | before vowel [tʃ] · default [tʃi] |
| ⟨d⟩ | [d] |  |
| ⟨dd⟩ | [dː] |  |
| ⟨e⟩ | [e] [ɛ] |  |
| ⟨ei⟩ | [ej] |  |
| ⟨eu⟩ | [ew] |  |
| ⟨f⟩ | [f] |  |
| ⟨ff⟩ | [fː] |  |
| ⟨g⟩ | [ɡ] [dʒ] | before e [dʒ] · before i [dʒ] · default [ɡ] |
| ⟨gg⟩ | [ɡː] [dːʒ] | before e [dːʒ] · before i [dːʒ] · default [ɡː] |
| ⟨ggi⟩ | [dːʒ] [dːʒi] | before vowel [dːʒ] · default [dːʒi] |
| ⟨gh⟩ | [ɡ] |  |
| ⟨gi⟩ | [dʒ] [dʒi] | before vowel [dʒ] · default [dʒi] |
| ⟨gl⟩ | [ʎ] [ɡl] | before i [ʎ] · default [ɡl] · word initial [ɡl] |
| ⟨gli⟩ | [ʎ] [ʎi] | before vowel [ʎ] · default [ʎi] · word initial [ɡli] |
| ⟨gn⟩ | [ɲ] |  |
| ⟨gu⟩ | [ɡw] | before vowel [ɡw] |
| ⟨h⟩ | ∅ |  |
| ⟨i⟩ | [i] |  |
| ⟨ia⟩ | [ja] |  |
| ⟨ie⟩ | [je] |  |
| ⟨io⟩ | [jo] |  |
| ⟨iu⟩ | [ju] |  |
| ⟨iè⟩ | [jɛ] |  |
| ⟨ié⟩ | [je] |  |
| ⟨iò⟩ | [jɔ] |  |
| ⟨ió⟩ | [jo] |  |
| ⟨iù⟩ | [ju] |  |
| ⟨iú⟩ | [ju] |  |
| ⟨j⟩ | [j] |  |
| ⟨k⟩ | [k] |  |
| ⟨l⟩ | [l] |  |
| ⟨ll⟩ | [lː] |  |
| ⟨m⟩ | [m] |  |
| ⟨mm⟩ | [mː] |  |
| ⟨n⟩ | [n] |  |
| ⟨nn⟩ | [nː] |  |
| ⟨o⟩ | [o] [ɔ] |  |
| ⟨oi⟩ | [oj] |  |
| ⟨p⟩ | [p] |  |
| ⟨pp⟩ | [pː] |  |
| ⟨q⟩ | [k] |  |
| ⟨qu⟩ | [kw] |  |
| ⟨r⟩ | [r] |  |
| ⟨rr⟩ | [rː] |  |
| ⟨s⟩ | [s] [z] | default [s] [z] |
| ⟨sc⟩ | [ʃ] [sk] | before e [ʃ] · before i [ʃ] · default [sk] |
| ⟨sci⟩ | [ʃ] [ʃi] | before vowel [ʃ] · default [ʃi] |
| ⟨ss⟩ | [sː] |  |
| ⟨t⟩ | [t] |  |
| ⟨tt⟩ | [tː] |  |
| ⟨u⟩ | [u] |  |
| ⟨ua⟩ | [wa] |  |
| ⟨ue⟩ | [we] |  |
| ⟨ui⟩ | [uj] |  |
| ⟨uo⟩ | [wo] |  |
| ⟨v⟩ | [v] |  |
| ⟨w⟩ | [v] [w] |  |
| ⟨x⟩ | [ks] |  |
| ⟨y⟩ | [i] [j] |  |
| ⟨z⟩ | [ts] [dz] | default [ts] [dz] |
| ⟨zz⟩ | [tːs] [dːz] |  |
| ⟨à⟩ | [a] |  |
| ⟨è⟩ | [ɛ] |  |
| ⟨é⟩ | [e] |  |
| ⟨ì⟩ | [i] |  |
| ⟨í⟩ | [i] |  |
| ⟨ò⟩ | [ɔ] |  |
| ⟨ó⟩ | [o] |  |
| ⟨ù⟩ | [u] |  |
| ⟨ú⟩ | [u] |  |

Stress falls on the penult by default. A written ⟨à⟩ ⟨è⟩ ⟨é⟩ ⟨ì⟩ ⟨í⟩ ⟨ò⟩ ⟨ó⟩ ⟨ù⟩ ⟨ú⟩ marks the stressed vowel. These endings take final stress: ⟨-ai⟩ ⟨-ei⟩. These endings take the penult: ⟨-giono⟩ ⟨-ziono⟩ ⟨-siono⟩ ⟨-matosi⟩.

Whole-word exceptions (1318): ⟨abiogenesi⟩ [abioˈdʒɛnesi], ⟨abiotica⟩ [abiˈɔtika], ⟨abiotiche⟩ [abiˈɔtike], ⟨abiotici⟩ [abiˈɔtitʃi], ⟨abiotico⟩ [abiˈɔtiko], ⟨acariasi⟩ [akaˈriasi], ⟨acciaieria⟩ [atːʃajeˈria], ⟨account⟩ [aˈkːawnt], ⟨acoria⟩ [akoˈria], ⟨acorie⟩ [akoˈrie], ⟨acrobazia⟩ [akrobatˈtsia], ⟨acuendo⟩ [aˈkwɛndo], ⟨acuente⟩ [aˈkwɛnte], ⟨acuenti⟩ [aˈkwɛnti], ⟨addio⟩ [aˈdːio], ⟨adiaforia⟩ [adiafoˈria], ⟨adiaforie⟩ [adiafoˈrie], ⟨aerea⟩ [aˈɛrea], ⟨aeree⟩ [aˈɛree], ⟨aerei⟩ [aˈɛrej], ⟨aereo⟩ [aˈɛreo], ⟨aerobionte⟩ [aerobiˈonte], ⟨aerobiosi⟩ [aerobiˈɔsi], ⟨afasia⟩ [afaˈsia], ⟨affatica⟩ [afːaˈtika], ⟨affatico⟩ [afːaˈtiko], ⟨affettuosa⟩ [afːetːuˈosa], ⟨affettuose⟩ [afːetːuˈose], ⟨affettuosi⟩ [afːetːuˈosi], ⟨affettuoso⟩ [afːetːuˈoso], and 1288 more in the spec file.
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 90 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

| Rule | Change | Example | Cited |
|:--|:--|:--|:--|
| `IT_GEMINATE_GN_AFTER_CI` | /ɲ/ → [ɲɲ], before a vowel, after ⟨ci⟩ ⟨cci⟩ ⟨gi⟩ ⟨ggi⟩ ⟨sci⟩ ⟨gli⟩ | - | - |
| `IT_GEMINATE_GLI_AFTER_CI` | /ʎ/ → [ʎʎ], before a vowel, after ⟨ci⟩ ⟨cci⟩ ⟨gi⟩ ⟨ggi⟩ ⟨sci⟩ ⟨gli⟩ | - | - |
| `IT_GEMINATE_GLI_SLOT_AFTER_CI` | /ʎ/ → [ʎʎ], before [i], after ⟨ci⟩ ⟨cci⟩ ⟨gi⟩ ⟨ggi⟩ ⟨sci⟩ ⟨gli⟩ | - | - |
| `IT_GEMINATE_SC_AFTER_CI` | /ʃ/ → [ʃʃ], before a vowel, after ⟨ci⟩ ⟨cci⟩ ⟨gi⟩ ⟨ggi⟩ ⟨sci⟩ ⟨gli⟩ | - | - |
| `IT_GEMINATE_SC_SLOT_AFTER_CI` | /ʃi/ → [ʃʃi], after ⟨ci⟩ ⟨cci⟩ ⟨gi⟩ ⟨ggi⟩ ⟨sci⟩ ⟨gli⟩ | - | - |
| `IT_GEMINATE_TS_AFTER_CI` | /ts/ → [tts], before a vowel, spelled ⟨z⟩, after ⟨ci⟩ ⟨cci⟩ ⟨gi⟩ ⟨ggi⟩ ⟨sci⟩ ⟨gli⟩ | - | - |
| `IT_ZZ_VOICED_STEM` | /tːs/ → [dːz], spelled ⟨zz⟩, with more context in the spec | - | - |
| `IT_ZZ_VOICED_FORMS` | /tːs/ → [dːz], spelled ⟨zz⟩, in 14 listed words | - | - |
| `IT_Z_VOICELESS_WORD` | /ts/ → [ts], spelled ⟨z⟩, in 2 listed words | - | - |
| `IT_Z_VOICED_STEM` | /ts/ → [dz], spelled ⟨z⟩, after ⟨n⟩ ⟨r⟩, with more context in the spec | - | - |
| `IT_Z_VOICED_FORMS` | /ts/ → [dz], spelled ⟨z⟩, after ⟨n⟩ ⟨r⟩, in 25 listed words | - | - |
| `IT_Z_VOICED_LONG_STEM` | /ts/ → [ddz], after a vowel, spelled ⟨z⟩, with more context in the spec | - | - |
| `IT_Z_VOICED_LONG_FORMS` | /ts/ → [ddz], after a vowel, spelled ⟨z⟩, in 5 listed words | - | - |
| `IT_S_VOICELESS_STEM` | /z/ → [s], after a vowel, before a vowel, spelled ⟨s⟩, with more context in the spec | - | - |
| `IT_O_CLOSE_HEADWORD` | /o ɔ/ → [o], stressed, spelled ⟨o⟩, in 715 listed words | - | [Canepari 2026](#src-canepari2026) |
| `IT_O_CLOSE_HEADWORD_IO` | /jo/ → [jo], stressed, in 65 listed words | - | - |
| `IT_E_CLOSE_HEADWORD` | /e ɛ/ → [e], stressed, spelled ⟨e⟩, in 1635 listed words | - | [Canepari 2026](#src-canepari2026) |
| `IT_E_CLOSE_HEADWORD_IE` | /je/ → [je], stressed, in 66 listed words | - | - |
| `IT_E_OPEN_HEADWORD` | /e ɛ/ → [ɛ], stressed, spelled ⟨e⟩, in 8836 listed words | - | [Canepari 2026](#src-canepari2026), [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_E_OPEN_HEADWORD_IE` | /je/ → [jɛ], stressed, in 1941 listed words | - | - |
| `IT_E_OPEN_HEADWORD_EI` | /ej/ → [ɛj], stressed, in 1896 listed words | - | - |
| `IT_E_OPEN_HEADWORD_REGIONAL` | /e ɛ/ → [ɛ], stressed, spelled ⟨e⟩, in 367 listed words | - | [Canepari 2026](#src-canepari2026) |
| `IT_E_OPEN_HEADWORD_IE_REGIONAL` | /je/ → [jɛ], stressed, in 118 listed words | - | - |
| `IT_E_OPEN_HEADWORD_EI_REGIONAL` | /ej/ → [ɛj], stressed, in 109 listed words | - | - |
| `IT_O_OPEN_HEADWORD` | /o ɔ/ → [ɔ], stressed, spelled ⟨o⟩, in 8174 listed words | - | [Canepari 2026](#src-canepari2026), [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_O_OPEN_HEADWORD_IO` | /jo/ → [jɔ], stressed, in 2694 listed words | - | - |
| `IT_O_OPEN_HEADWORD_OI` | /oj/ → [ɔj], stressed, in 1592 listed words | - | - |
| `IT_O_OPEN_HEADWORD_REGIONAL` | /o ɔ/ → [ɔ], stressed, spelled ⟨o⟩, in 405 listed words | - | [Canepari 2026](#src-canepari2026) |
| `IT_O_OPEN_HEADWORD_IO_REGIONAL` | /jo/ → [jɔ], stressed, in 70 listed words | - | - |
| `IT_O_OPEN_HEADWORD_OI_REGIONAL` | /oj/ → [ɔj], stressed, in 47 listed words | - | - |
| `IT_E_OPEN_ENDERE` | /e ɛ/ → [ɛ], stressed, spelled ⟨e⟩, before ⟨n⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_E_CLOSE_PLURAL` | /e ɛ/ → [e], stressed, before a consonant, spelled ⟨e⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_O_CLOSE_PLURAL` | /o ɔ/ → [o], stressed, before a consonant, spelled ⟨o⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_E_OPEN_STRONG_PAST` | /e ɛ/ → [ɛ], stressed, spelled ⟨e⟩, in 57 listed words | - | [Canepari 2026](#src-canepari2026) |
| `IT_HIATUS_MONOSYLLABLE_IA` | /ja/ → [ia], before a word boundary, spelled ⟨ia⟩, with more context in the spec | - | [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_HIATUS_MONOSYLLABLE_IE` | /je/ → [ie], before a word boundary, spelled ⟨ie⟩, with more context in the spec | - | [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_HIATUS_MONOSYLLABLE_IO` | /jo/ → [io], before a word boundary, spelled ⟨io⟩, with more context in the spec | - | [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_HIATUS_MONOSYLLABLE_UA` | /wa/ → [ua], before a word boundary, spelled ⟨ua⟩, with more context in the spec | - | [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_HIATUS_MONOSYLLABLE_UE` | /we/ → [ue], before a word boundary, spelled ⟨ue⟩, with more context in the spec | - | [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_HIATUS_MONOSYLLABLE_UO` | /wo/ → [uo], before a word boundary, spelled ⟨uo⟩, with more context in the spec | - | [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_Z_STEMS_TS` | /tːs/ → [tːs], spelled ⟨zz⟩, in 1388 listed words | - | [Canepari 2026](#src-canepari2026) |
| `IT_Z_VOICED_WORD` | /tːs/ → [dːz], spelled ⟨zz⟩, in 521 listed words | - | [Canepari 2026](#src-canepari2026) |
| `IT_Z_VOICED_WORD_SINGLE` | /ts/ → [ddz], spelled ⟨z⟩, in 3 listed words | - | [Canepari 2026](#src-canepari2026) |
| `IT_Z_VOICED_ZANZARA` | /ts/ → [dz], spelled ⟨z⟩, after ⟨n⟩, in 1 listed words | - | [Canepari 2026](#src-canepari2026) |
| `IT_Z_STEMS_TS_VERB` | /tːs/ → [tːs], spelled ⟨zz⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_Z_VOICED_IZZARE` | /tːs/ → [dːz], after [i] [j] [ej] [aj] [uj], spelled ⟨zz⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_Z_VOICED_IZZO` | /tːs/ → [dːz], after [i] [j] [ej] [aj] [uj], spelled ⟨zz⟩, before ⟨a⟩ ⟨o⟩ ⟨i⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_Z_VOICED_ZOO` | /ts/ → [ddz], after a vowel, spelled ⟨z⟩, before ⟨o⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_BIO_HIATUS` | /jo/ → [io], unstressed, spelled ⟨io⟩, after ⟨b⟩, before ⟨l⟩ ⟨g⟩ ⟨c⟩ ⟨ch⟩ ⟨f⟩ ⟨m⟩ ⟨s⟩ ⟨t⟩ and 6 more, with more context in the spec | ⟨bio-⟩ [ˌbio-, ↓ˌbjo-, biˈɔ-] | [Canepari 2026](#src-canepari2026) |
| `IT_INHERENT_GEMINATE_GN` | /ɲ/ → [ɲɲ], after a vowel, before a vowel | ⟨bagno⟩ [baɲɲo] | Krämer 2009 |
| `IT_INHERENT_GEMINATE_GLI` | /ʎ/ → [ʎʎ], after a vowel, before a vowel | ⟨aglio⟩ [aʎʎo] | Krämer 2009 |
| `IT_INHERENT_GEMINATE_SC_BEFORE_I` | /ʃi/ → [ʃʃi], after a vowel | ⟨pesci⟩ [ˈpeʃʃi] | [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_INHERENT_GEMINATE_GLI_FINAL` | /ʎ/ → [ʎʎ], after [a] [e] [ɛ] [i] [o] [ɔ] [u], before [i] | ⟨figli⟩ [ˈfiʎʎi] | [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_INHERENT_GEMINATE_SC` | /ʃ/ → [ʃʃ], after a vowel, before a vowel | ⟨pesce⟩ [peʃʃe] | Krämer 2009 |
| `IT_Z_VOICED_BETWEEN_VOWELS` | /ts/ → [ddz], after a vowel, spelled ⟨z⟩, before ⟨a⟩ ⟨e⟩ ⟨o⟩ ⟨u⟩ ⟨à⟩ ⟨è⟩ ⟨é⟩ ⟨ò⟩ and 10 more, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_INHERENT_GEMINATE_TS` | /ts/ → [tts], after a vowel, before a vowel | ⟨vizio⟩ [vittsjo] | Krämer 2009 |
| `IT_INHERENT_GEMINATE_DZ` | /dz/ → [ddz], after a vowel, before a vowel | - | Krämer 2009 |
| `IT_S_ENCLITIC` | /z/ → [s], spelled ⟨s⟩, after ⟨o⟩, before ⟨i⟩ ⟨e⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_S_ENCLITIC_WORD` | /z/ → [s], spelled ⟨s⟩, before ⟨i⟩, in 42 listed words, with more context in the spec | - | - |
| `IT_S_VOICING_BEFORE_VOICED_C` | /s/ → [z], before [b] [d] [ɡ] [v] [m] [n] [ɲ] [l] and 4 more | ⟨sbagliare⟩ [zbaʎʎare] | [Bertinetto 2005](#src-bertinetto_loporcaro2005), Krämer 2009 |
| `IT_N_ASSIMIL_VELAR` | /n/ → [ŋ], before [k] [ɡ] | ⟨fango⟩ [ˈfaŋɡo] | [Canepari 2026](#src-canepari2026), [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_N_ASSIMIL_LABIODENTAL` | /n/ → [ɱ], before [f] [v] | ⟨anfora⟩ [aɱfora] | [Canepari 2026](#src-canepari2026), [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_N_ASSIMIL_BILABIAL` | /n/ → [m], before [p] [b] | - | [Canepari 2026](#src-canepari2026), [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_N_ASSIMIL_PALATAL` | /n/ → [nʲ], before [tʃ] [dʒ] [ʃ] | ⟨conscio⟩ [ˈkɔnʲʃo] | [Canepari 2026](#src-canepari2026), [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_E_CLOSE_ELL_WORDS` | /e ɛ/ → [e], stressed, in 19 listed words | - | [Canepari 2026](#src-canepari2026) |
| `IT_E_CLOSE_MENT` | /e ɛ/ → [e], stressed, spelled ⟨e⟩, after ⟨m⟩ ⟨mm⟩, before ⟨n⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_E_OPEN_WORD` | /e ɛ/ → [ɛ], stressed, spelled ⟨e⟩, in 10 listed words | - | [Canepari 2026](#src-canepari2026) |
| `IT_O_OPEN_WORD` | /o ɔ/ → [ɔ], stressed, spelled ⟨o⟩, in 7 listed words | - | [Canepari 2026](#src-canepari2026) |
| `IT_JE_OPEN_WORD` | /je/ → [jɛ], stressed, in 1 listed words | - | [Canepari 2026](#src-canepari2026) |
| `IT_E_OPEN_EBBE` | /e ɛ/ → [e], stressed, spelled ⟨e⟩, before ⟨bb⟩, with more context in the spec | ⟨erebbe⟩ [-eˈrɛbbe] | [Canepari 2026](#src-canepari2026) |
| `IT_E_OPEN_EBBERO` | /e ɛ/ → [e], stressed, spelled ⟨e⟩, before ⟨bb⟩, with more context in the spec | ⟨erebbe⟩ [-eˈrɛbbe] | [Canepari 2026](#src-canepari2026) |
| `IT_EI_OPEN_REI` | /ej/ → [ɛj], word-finally, stressed, spelled ⟨ei⟩, after ⟨r⟩ ⟨rr⟩ | - | - |
| `IT_E_OPEN_ELL` | /e ɛ/ → [ɛ], stressed, spelled ⟨e⟩, before ⟨ll⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_E_OPEN_ENZ` | /e ɛ/ → [ɛ], stressed, spelled ⟨e⟩, before ⟨n⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_E_OPEN_ENT` | /e ɛ/ → [ɛ], stressed, spelled ⟨e⟩, before ⟨n⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_E_OPEN_END` | /e ɛ/ → [ɛ], stressed, spelled ⟨e⟩, before ⟨n⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_EW_OPEN` | /ew/ → [ɛw], stressed, spelled ⟨eu⟩ | - | [Canepari 2026](#src-canepari2026) |
| `IT_JE_OPEN` | /je/ → [jɛ], stressed, spelled ⟨ie⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_WO_OPEN` | /wo/ → [wɔ], stressed, spelled ⟨uo⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_E_KEEP_FINAL_C` | /e ɛ/ → [e], stressed, before a consonant, spelled ⟨e⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_O_KEEP_FINAL_C` | /o ɔ/ → [o], stressed, before a consonant, spelled ⟨o⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_E_OPEN_ANTEPENULT` | /e ɛ/ → [ɛ], stressed, before a consonant, spelled ⟨e⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_O_OPEN_ANTEPENULT` | /o ɔ/ → [ɔ], stressed, before a consonant, spelled ⟨o⟩, with more context in the spec | - | [Canepari 2026](#src-canepari2026) |
| `IT_OI_OPEN_OIDE` | /oj/ → [ɔj], stressed, spelled ⟨oi⟩, before ⟨d⟩, with more context in the spec | ⟨tiroide⟩ [tiˈrɔjde] | [Canepari 2026](#src-canepari2026), [Bertinetto 2005](#src-bertinetto_loporcaro2005) |
| `IT_OI_OPEN_OIDI` | /oj/ → [ɔj], stressed, spelled ⟨oi⟩, before ⟨d⟩, with more context in the spec | ⟨tiroidi⟩ [tiˈrɔjdi] | - |
| `IT_O_OPEN_ZOO` | /o ɔ/ → [ɔ], stressed, spelled ⟨o⟩, after ⟨z⟩, before ⟨o⟩, with more context in the spec | ⟨zoo⟩ [-dzˈdzɔo, ↓oo] | [Canepari 2026](#src-canepari2026) |
| `IT_O_OPEN_ORIO` | /o ɔ/ → [ɔ], stressed, spelled ⟨o⟩, before ⟨r⟩, with more context in the spec | ⟨orio⟩ [-ˈɔrjo, ↓o] | [Canepari 2026](#src-canepari2026) |
| `IT_O_OPEN_ORIA` | /o ɔ/ → [ɔ], stressed, spelled ⟨o⟩, before ⟨r⟩, with more context in the spec | ⟨storia⟩ [ˈstɔrja] | Malagoli 1912 |
| `IT_O_OPEN_OSI` | /o ɔ/ → [ɔ], stressed, spelled ⟨o⟩, in 111 listed words | ⟨osi⟩ [-ˈɔzi, ↓-o-, ↓-si] | [Canepari 2026](#src-canepari2026) |
| `IT_JO_OPEN_OSI` | /jo/ → [jɔ], stressed, spelled ⟨io⟩, in 9 listed words | ⟨scoliosi⟩ [skoˈljɔzi] | - |

The spec switches off 1 inherited rules: `IT_S_VOICED_AFTER_CI`.
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "it-IT-x-roma")`. They are engine output, not reference transcriptions.

No example words are chosen for this page yet.
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

No downstream repository of the TigreGotico organisation covers this spec. The [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons) package ships no lexicon for it.
<!-- atlas:related end -->

---
[← Romagnol](rgn.md) · [Home](../index.md) · [Romani →](rom.md)
