# Arabic (Buckwalter transliteration) (`ar-Latn-x-buckwalt`)

<!-- agent-hint
covers: what the `ar-Latn-x-buckwalt` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/ar-Latn-x-buckwalt.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/ar.md`, `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
Arabic (Buckwalter transliteration) is a Central Semitic variety, written in the Latin script. Glottolog places it in the Eurasia macroarea. The `ar-Latn-x-buckwalt` spec is at the research tier. It cites 1 source and has 0 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `ar-Latn-x-buckwalt` |
| Aliases | `ar-Latn-buckwalter` |
| Wikipedia | [Buckwalter transliteration](https://en.wikipedia.org/wiki/Buckwalter_transliteration) |
| Family | [Afro-Asiatic](by-family.md#afro-asiatic) > [Semitic > Central Semitic](by-family.md#afro-asiatic--semitic--central-semitic) |
| Region | [Eurasia](by-region.md#eurasia) |
| Script | [Latin](by-script.md#latin) (alphabet) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Parent | [Arabic](ar.md) `ar` |
| Explorer | [`ar-Latn-x-buckwalt` in the data explorer](https://tigregotico.github.io/orthography2ipa/#ar-Latn-x-buckwalt) |
| Spec file | [`ar-Latn-x-buckwalt.json`](../../orthography2ipa/data/ar-Latn-x-buckwalt.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> Buckwalter is NOT an orthography, it is a lossless 1:1 ASCII re-encoding of Arabic letters, devised so Arabic could be handled by ASCII-only tooling. Nobody reads Buckwalter as a language, it is a machine convenience, and it is recorded here as `orthography_kind: transliteration` to say so.

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. No board row scores it yet, so the measured gold of that tier is still missing. It cites 1 work, from 2002. [Sources](#sources) lists them. The spec file writes all 60 spellings of its letter table itself.

The [spec file](../../orthography2ipa/data/ar-Latn-x-buckwalt.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

No spec names `ar-Latn-x-buckwalt` as its parent.
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 1 works. 1 of them have a DOI or a URL. The spec file holds a note on what each work supports.

1. <a id="src-buckwalter2002"></a>Buckwalter, Tim (2002). *Buckwalter Arabic Morphological Analyzer (LDC2002L49)*. Linguistic Data Consortium. [catalog.ldc.upenn.edu](https://catalog.ldc.upenn.edu/LDC2002L49)
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

No dataset on the board scores this spec. See the [dataset catalogue](../evaluation/datasets.md).
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 76 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Dental | Alveolar | Postalveolar | Palatal | Velar | Uvular | Pharyngeal | Glottal |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b bː |  |  | d dː dˤ dˤː t tː tˤ tˤː |  |  | k kː | q qː |  | ʔ ʔː |
| Affricate |  |  |  |  | dʒ |  |  |  |  |  |
| Nasal | m mː |  |  | n nː |  |  | ŋ ŋː |  |  |  |
| Trill |  |  |  | r rː |  |  |  |  |  |  |
| Fricative |  | f fː | ð ðː ðˤ ðˤː θ θː | s sː sˤ sˤː z zː | ʃ ʃː ʒː |  | x xː ɣ ɣː |  | ħ ħː ʕ ʕː | h hː |
| Lateral fricative |  |  |  | ɮˤ ɮˤː |  |  |  |  |  |  |
| Approximant |  |  |  |  |  | j jː |  |  |  |  |
| Lateral approximant |  |  |  | l lː ɫ ɫː |  |  |  |  |  |  |

| Vowels | Front | Back |
|:--|:-:|:-:|
| Close | i iː | u uː |
| Near-close | ɪ ɪː | ʊ ʊː |
| Near-open | æ æː |  |
| Open | a aː | ɑ ɑː |

Sequences that the spec writes as one unit: [w] [wː].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨$⟩ | [ʃ] |  |
| ⟨&⟩ | [ʔ] |  |
| ⟨'⟩ | [ʔ] |  |
| ⟨*⟩ | [ð] |  |
| ⟨<⟩ | [ʔi] | before vowel [ʔ] · default [ʔi] |
| ⟨>⟩ | [ʔa] | before vowel [ʔ] · default [ʔa] |
| ⟨A⟩ | [ʔ] [aː] | default [aː] [ʔ] · word initial [ʔ] [aː] |
| ⟨Aa⟩ | [aː] |  |
| ⟨Al⟩ | [al] [a] |  |
| ⟨D⟩ | [dˤ] |  |
| ⟨E⟩ | [ʕ] |  |
| ⟨F⟩ | [an] |  |
| ⟨H⟩ | [ħ] |  |
| ⟨K⟩ | [in] |  |
| ⟨N⟩ | [un] |  |
| ⟨S⟩ | [sˤ] |  |
| ⟨T⟩ | [tˤ] |  |
| ⟨Y⟩ | [aː] |  |
| ⟨Z⟩ | [ðˤ] |  |
| ⟨a⟩ | [a] |  |
| ⟨aA⟩ | [aː] |  |
| ⟨aY⟩ | [aː] |  |
| ⟨aw⟩ | [aw] |  |
| ⟨ay⟩ | [aj] |  |
| ⟨b⟩ | [b] |  |
| ⟨d⟩ | [d] |  |
| ⟨f⟩ | [f] |  |
| ⟨g⟩ | [ɣ] |  |
| ⟨h⟩ | [h] |  |
| ⟨i⟩ | [i] |  |
| ⟨iy⟩ | [iː] |  |
| ⟨j⟩ | [dʒ] |  |
| ⟨k⟩ | [k] |  |
| ⟨l⟩ | [l] |  |
| ⟨m⟩ | [m] |  |
| ⟨n⟩ | [n] |  |
| ⟨o⟩ | ∅ |  |
| ⟨ow⟩ | [w] |  |
| ⟨oy⟩ | [j] |  |
| ⟨p⟩ | [a] [at] | after vowel ∅ · default [a] [at] |
| ⟨q⟩ | [q] |  |
| ⟨r⟩ | [r] |  |
| ⟨s⟩ | [s] |  |
| ⟨t⟩ | [t] |  |
| ⟨u⟩ | [u] |  |
| ⟨uw⟩ | [uː] |  |
| ⟨v⟩ | [θ] |  |
| ⟨w⟩ | [w] [uː] | default [w] [uː] · word final [uː] [w] |
| ⟨wa⟩ | [wa] |  |
| ⟨waA⟩ | [waː] |  |
| ⟨wu⟩ | [wu] |  |
| ⟨x⟩ | [x] |  |
| ⟨y⟩ | [j] [iː] | default [j] [iː] · word final [iː] [j] |
| ⟨ya⟩ | [ja] |  |
| ⟨yaA⟩ | [jaː] |  |
| ⟨yi⟩ | [ji] |  |
| ⟨z⟩ | [z] |  |
| ⟨|⟩ | [ʔaː] |  |
| ⟨}⟩ | [ʔ] |  |
| ⟨~⟩ | [ː] |  |

Stress falls on the antepenult by default. Stress is sensitive to syllable weight.
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 57 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

| Rule | Change | Example | Cited |
|:--|:--|:--|:--|
| `AR_GLIDE_YA_BEFORE_VOWEL` | /iː/ → [ij], before a vowel, spelled ⟨ِي⟩, with more context in the spec | ⟨أَتْشِيُوت⟩ [ʔatʃijuːt] | - |
| `AR_GLIDE_WAW_BEFORE_VOWEL` | /uː/ → [uw], before a vowel, spelled ⟨ُو⟩, with more context in the spec | ⟨أَحُوَل⟩ [ʔaħuwal] | - |
| `AR_GLIDE_YA_BEFORE_ITS_VOWEL` | /iː/ → [ij], before [aː] | ⟨قِياس⟩ [qijaːs] | - |
| `AR_GLIDE_YA_BEFORE_ALIF_TANWIN` | /iː/ → [ij], before ⟨اً⟩ | ⟨ثَانِياً⟩ [θaːnijan] | - |
| `AR_GLIDE_YA_BEFORE_ARTICLE_KEY` | /iː/ → [ij], spelled ⟨ِي⟩, before ⟨ال⟩ ⟨الء⟩ ⟨الآ⟩ ⟨الأ⟩ ⟨الؤ⟩ ⟨الإ⟩ ⟨الئ⟩ ⟨التت⟩ and 108 more | - | - |
| `AR_SUN_ARTICLE` | /al/ → [a], word-initially, spelled ⟨ال⟩, before ⟨ت⟩ ⟨ث⟩ ⟨د⟩ ⟨ذ⟩ ⟨ر⟩ ⟨ز⟩ ⟨س⟩ ⟨ش⟩ and 1 more, with more context in the spec | - | Wright 1896 |
| `AR_SUN_ARTICLE_EMPHATIC` | /al/ → [ɑ], word-initially, spelled ⟨ال⟩, before ⟨ص⟩ ⟨ض⟩ ⟨ط⟩ ⟨ظ⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_TA` | insert [t] after /t/, spelled ⟨ت⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_THA` | insert [θ] after /θ/, spelled ⟨ث⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_DAL` | insert [d] after /d/, spelled ⟨د⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_DHAL` | insert [ð] after /ð/, spelled ⟨ذ⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_RA` | insert [r] after /r/, spelled ⟨ر⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_ZAY` | insert [z] after /z/, spelled ⟨ز⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_SIN` | insert [s] after /s/, spelled ⟨س⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_SHIN` | insert [ʃ] after /ʃ/, spelled ⟨ش⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_SAD` | insert [sˤ] after /sˤ/, spelled ⟨ص⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_DAD` | insert [dˤ] after /dˤ/, spelled ⟨ض⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_TAH` | insert [tˤ] after /tˤ/, spelled ⟨ط⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_ZAH` | insert [ðˤ] after /ðˤ/, spelled ⟨ظ⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_NUN` | insert [n] after /n/, spelled ⟨ن⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_WASL_EPENTHESIS` | /ʔ/ → [ʔi], word-initially, before a consonant | ⟨اسْأَل⟩ [ʔisʔal] | Ryding 2005 |
| `AR_WASL_ALIF_AFTER_FA_EMPHATIC` | /aː/ → [ɑ], before [sˤ] [dˤ] [ðˤ] [zˤ] [ɮˤ], spelled ⟨َا⟩, after ⟨ف⟩, with more context in the spec | - | - |
| `AR_WASL_ALIF_AFTER_FA_DERIVED` | /aː/ → [a], spelled ⟨َا⟩, after ⟨ف⟩, with more context in the spec | - | Wright 1896 |
| `AR_WASL_ALIF_AFTER_FA_DERIVED_EMPHATIC_T` | /aː/ → [a], before [sˤ] [dˤ] [ðˤ] [zˤ] [ɮˤ], spelled ⟨َا⟩, after ⟨ف⟩, with more context in the spec | ⟨وَاسْطَة⟩ [waːstˤa] | - |
| `AR_WASL_ALIF_AFTER_FA_FORM_VII` | /aː/ → [a], before [n], spelled ⟨َا⟩, after ⟨ف⟩, with more context in the spec | - | Wright 1896 |
| `AR_WASL_ALIF_AFTER_FA_ISM` | /aː/ → [a], before [s], spelled ⟨َا⟩, after ⟨ف⟩, with more context in the spec | - | Wright 1896 |
| `AR_WASL_ALIF_AFTER_FA_IBN` | /aː/ → [a], before [b] [θ], spelled ⟨َا⟩, after ⟨ف⟩, with more context in the spec | - | Wright 1896 |
| `AR_EMPHASIS_SPREAD_A_AFTER` | /a/ → [ɑ], after an emphatic consonant | - | Watson 2002, Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_A_BEFORE` | /a/ → [ɑ], before an emphatic consonant | - | Watson 2002, Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_AA_AFTER` | /aː/ → [ɑː], after an emphatic consonant | - | Watson 2002, Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_AA_BEFORE` | /aː/ → [ɑː], before an emphatic consonant | - | Watson 2002, Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_I_AFTER` | /i/ → [ɪ], after an emphatic consonant | - | Watson 2002, Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_I_BEFORE` | /i/ → [ɪ], before an emphatic consonant | - | Watson 2002, Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_II_AFTER` | /iː/ → [ɪː], after an emphatic consonant | - | Watson 2002, Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_II_BEFORE` | /iː/ → [ɪː], before an emphatic consonant | - | Watson 2002, Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_U_AFTER` | /u/ → [ʊ], after an emphatic consonant | - | Watson 2002, Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_U_BEFORE` | /u/ → [ʊ], before an emphatic consonant | - | Watson 2002, Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_UU_AFTER` | /uː/ → [ʊː], after an emphatic consonant | - | Watson 2002, Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_UU_BEFORE` | /uː/ → [ʊː], before an emphatic consonant | - | Watson 2002, Davis 1995, Card 1983 |
| `AR_WASL_ALIF_AFTER_WA_DERIVED` | /waː/ → [wa], word-initially, with more context in the spec | - | Wright 1896 |
| `AR_WASL_ALIF_AFTER_WA_DERIVED_EMPHATIC_T` | /waː/ → [wa], word-initially, before [sˤ] [dˤ] [ðˤ] [zˤ] [ɮˤ], with more context in the spec | ⟨وَاسْطَة⟩ [waːstˤa] | - |
| `AR_WASL_ALIF_AFTER_WA_FORM_VII` | /waː/ → [wa], word-initially, before [n], with more context in the spec | - | Wright 1896 |
| `AR_WASL_ALIF_AFTER_WA_ISM` | /waː/ → [wa], word-initially, before [s], with more context in the spec | - | Wright 1896 |
| `AR_WASL_ALIF_AFTER_WA_IBN` | /waː/ → [wa], word-initially, before [b] [θ], with more context in the spec | - | Wright 1896 |
| `AR_ALIF_AL_FARIQA` | /aː/ → ∅, word-finally, spelled ⟨ا⟩, after ⟨ْ⟩ | - | Wright 1896 |
| `AR_EMPH_BACK_A_AFTER` | /a/ → [ɑ], after [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | Watson 2002, Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `AR_EMPH_BACK_A_BEFORE` | /a/ → [ɑ], before [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | Watson 2002, Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `AR_EMPH_BACK_AA_AFTER` | /aː/ → [ɑː], after [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | Watson 2002, Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `AR_EMPH_BACK_AA_BEFORE` | /aː/ → [ɑː], before [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | Watson 2002, Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `AR_EMPH_BACK_AL_AFTER` | /al/ → [ɑl], after [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | Watson 2002, Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `AR_GLIDE_YA_BEFORE_GEMINATE` | /iː/ → [ij], before [iː] | ⟨مِصْرِيّ⟩ [misˤrijj] | Ryding 2005 |
| `AR_GLIDE_YA_GEMINATE_COPY` | /iː/ → [j], after [iː], spelled ⟨ي⟩ | ⟨مِصْرِيّ⟩ [misˤrijj] | Ryding 2005 |
| `AR_GLIDE_YA_CONSONANTAL` | /iː/ → [ij], before [j] [ja] [ji] [ju] [jaː] [jiː] [juː] | ⟨ـِيّ⟩ [-ijj] | Watson 2002, Ryding 2005 |
| `AR_GLIDE_YA_BEFORE_VOWELLED_YA` | /iː/ → [ij], before ⟨ِي⟩ | - | - |
| `AR_LONG_I_AFTER_VOWELLED_GLIDE` | /j/ → [ː], after [ji] [wi], spelled ⟨ي⟩ | ⟨طَوِيل⟩ [tˤawiːl] | - |
| `AR_LONG_U_AFTER_VOWELLED_GLIDE` | /w/ → [ː], after [ju] [wu], spelled ⟨و⟩ | ⟨دَاوُود⟩ [daːwuːd] | - |
| `AR_GLIDE_WAW_CONSONANTAL` | /uː/ → [uw], before [w] [wa] [wi] [wu] [waː] [wiː] [wuː] | ⟨أُبُوَّة⟩ [ʔubuwwa] | - |

The spec applies 2 rules across a word boundary. The contexts are regular expressions on the IPA of the two words. A rule may also read the spelling of a word, or its joined spelling, which adds the word before a hyphen.

| Rule | End of word | Start of next word | Change | Example | Cited |
|:--|:--|:--|:--|:--|:--|
| `AR_HAMZAT_WASL_ARTICLE` | `[aiueoɑæə]ː?$` | `^[aɑ](?=[^aeiouɑɐæɪʊəɛɔː])` | right ∅ | - | Ryding 2005 |
| `AR_HAMZAT_WASL_WORD` | `[aiueoɑæə]ː?$` | `^([ˈˌ]?)ʔ[aiuɑ](?=[^aeiouɑɐæɪʊəɛɔː])`, spelled `^(?:ٱ\|ا(?=.*[ً-ْ]))` | right ∅ | - | Wright 1896 |
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "ar-Latn-x-buckwalt")`. They are engine output, not reference transcriptions.

No example words are chosen for this page yet.
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

| Repository | What it does with this spec |
|:--|:--|
| [arbtok](https://github.com/TigreGotico/arbtok) | Arabic text to IPA, with tashkeel restoration that knows the dialect. |
<!-- atlas:related end -->

---
[← Arabic](ar.md) · [Home](../index.md) · [Aragonese →](an.md)
