# Maltese (`mt`)

<!-- agent-hint
covers: what the `mt` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/mt.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/ar.md`, `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
Maltese is a Central Semitic language, written in the Latin script. Glottolog places it in Malta. The `mt` spec is at the research tier. It cites 5 sources and has 2 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `mt` |
| ISO 639-3 | [mlt](https://iso639-3.sil.org/code/mlt), Maltese |
| Glottolog | [malt1254](https://glottolog.org/resource/languoid/id/malt1254), Maltese |
| Wikidata | [Q9166](https://www.wikidata.org/wiki/Q9166) |
| Wikipedia | [Maltese language](https://en.wikipedia.org/wiki/Maltese_language) |
| Family | [Afro-Asiatic](by-family.md#afro-asiatic) > [Semitic > Central Semitic](by-family.md#afro-asiatic--semitic--central-semitic) |
| Region | [Eurasia](by-region.md#eurasia) > [Malta](by-region.md#malta) |
| Script | [Latin](by-script.md#latin) (alphabet) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Attested | from 1400, living |
| Parent | [Arabic](ar.md) `ar` |
| Explorer | [`mt` in the data explorer](https://tigregotico.github.io/orthography2ipa/#mt) |
| Spec file | [`mt.json`](../../orthography2ipa/data/mt.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> Maltese, the only Semitic language written in the Latin script and official EU language. Evolved from Siculo-Arabic. Digraph għ represents pharyngeal fricative, h is silent. Ċ and ġ are retroflex-palatal affricates. Extensive lexical borrowing from Sicilian/Italian and English.

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. It cites 5 works, from 2001 to 2024. [Sources](#sources) lists them. The spec file writes all 30 spellings of its letter table itself.

The [spec file](../../orthography2ipa/data/mt.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

No spec names `mt` as its parent.
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 5 works. 3 of them have a DOI or a URL. The spec file holds a note on what 3 of them support.

1. <a id="src-sciriha2024"></a>Sciriha, L. (2024). *Maltese: The Maltese language in education in Malta (Mercator Regional Dossier, 2nd ed.)*. Mercator European Research Centre. [mercator-research.eu](https://www.mercator-research.eu/regional-dossiers/maltese-malta/)
2. <a id="src-fabri2001"></a>Fabri, R. (2001). *Definiteness marking and the structure of the NP in Maltese*. Verbum 23(2), 153-. Cited: 153-. [um.edu.mt](https://www.um.edu.mt/library/oar/bitstream/123456789/57007/1/Definiteness_Marking_and_the_Structure_of_the_NP_in_Maltese.pdf)
3. <a id="src-wiki-mt"></a>Wikipedia contributors (2024). *Maltese language*.
4. <a id="src-wiki-mt-phon"></a>Wikipedia contributors (2024). *Maltese phonology*.
5. <a id="src-lucas_ceplo2020"></a>Lucas, Christopher, Čéplö, Slavomír (2020). *Maltese. In Lucas & Manfredi (eds.), Arabic and Contact-Induced Change, 265-302*. Language Science Press (open access). Cited: 269-273. [langsci-press.org](https://langsci-press.org/catalog/view/235/1815/1840-1)
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

Every row of the board that scores this spec. PER is the phoneme error rate against the dataset. A gold row is human work, a silver row is a language model's label, and a generated row is the output of another tool. Only a row marked as gating can promote or block the spec. The [dataset catalogue](../evaluation/datasets.md) describes each set.

| Dataset | Row tag | Class | Provenance | Licence | Words | PER | Gates |
|:--|:--|:--|:--|:--|--:|--:|:--|
| `wikipron` ([CUNY-CL/wikipron](https://github.com/CUNY-CL/wikipron)) | `mt` | gold | crowd-scraped | Wiktionary terms: CC BY-SA and GFDL | 15836 | 0.2314 | yes |
| `vox_communis` ([fdemelo/vox-communis-parallel-g2p](https://huggingface.co/datasets/fdemelo/vox-communis-parallel-g2p)) | `mt` | generated | epitran-derived | CC0 1.0 | 8399 | 0.3056 | no |
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 62 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Alveolar | Postalveolar | Palatal | Velar | Pharyngeal | Glottal |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b bː p pː |  | d dː t tː |  |  | k kː ɡ ɡː |  | ʔ ʔː |
| Affricate |  |  | ts | dʒ tʃ |  |  |  |  |
| Nasal | m mː |  | n nː |  |  |  |  |  |
| Trill |  |  | r rː |  |  |  |  |  |
| Fricative |  | f fː v vː | s sː z zː | ʃ ʃː ʒː |  |  | ħ ħː ʕ ʕː |  |
| Approximant |  |  |  |  | j jː |  |  |  |
| Lateral approximant |  |  | l lː |  |  |  |  |  |

| Vowels | Front | Central | Back |
|:--|:-:|:-:|:-:|
| Close | i iː |  | u uː |
| Near-close | ɪ ɪː |  | ʊ ʊː |
| Close-mid | e eː |  | o oː |
| Mid |  | ə əː |  |
| Open | a aː |  | ɑ ɑː |

Sequences that the spec writes as one unit: [w] [wː].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨a⟩ | [a] |  |
| ⟨b⟩ | [b] |  |
| ⟨d⟩ | [d] |  |
| ⟨e⟩ | [e] |  |
| ⟨f⟩ | [f] |  |
| ⟨g⟩ | [ɡ] |  |
| ⟨għ⟩ | [ʕ] |  |
| ⟨h⟩ | ∅ |  |
| ⟨i⟩ | [ɪ] |  |
| ⟨ie⟩ | [ɪə] |  |
| ⟨j⟩ | [j] |  |
| ⟨k⟩ | [k] |  |
| ⟨l⟩ | [l] |  |
| ⟨m⟩ | [m] |  |
| ⟨n⟩ | [n] |  |
| ⟨o⟩ | [o] |  |
| ⟨p⟩ | [p] |  |
| ⟨q⟩ | [ʔ] |  |
| ⟨r⟩ | [r] |  |
| ⟨s⟩ | [s] |  |
| ⟨t⟩ | [t] |  |
| ⟨u⟩ | [u] |  |
| ⟨v⟩ | [v] |  |
| ⟨w⟩ | [w] |  |
| ⟨x⟩ | [ʃ] |  |
| ⟨z⟩ | [ts] |  |
| ⟨ċ⟩ | [tʃ] |  |
| ⟨ġ⟩ | [dʒ] |  |
| ⟨ħ⟩ | [ħ] |  |
| ⟨ż⟩ | [z] |  |

The spec declares no stress rule.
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
| `AR_SUN_ARTICLE` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_ARTICLE_EMPHATIC` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_GEMINATE_TA` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_GEMINATE_THA` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_GEMINATE_DAL` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_GEMINATE_DHAL` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_GEMINATE_RA` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_GEMINATE_ZAY` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_GEMINATE_SIN` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_GEMINATE_SHIN` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_GEMINATE_SAD` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_GEMINATE_DAD` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_GEMINATE_TAH` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_GEMINATE_ZAH` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
| `AR_SUN_GEMINATE_NUN` | /al/ → [al], spelled ⟨ال⟩ | - | [Sciriha 2024](#src-sciriha2024), [Fabri 2001](#src-fabri2001) |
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
| `AR_EMPH_BACK_AL_AFTER` | /al/ → [al] | - | [Sciriha 2024](#src-sciriha2024) |
| `AR_GLIDE_YA_BEFORE_GEMINATE` | /iː/ → [ij], before [iː] | ⟨مِصْرِيّ⟩ [misˤrijj] | Ryding 2005 |
| `AR_GLIDE_YA_GEMINATE_COPY` | /iː/ → [j], after [iː], spelled ⟨ي⟩ | ⟨مِصْرِيّ⟩ [misˤrijj] | Ryding 2005 |
| `AR_GLIDE_YA_CONSONANTAL` | /iː/ → [ij], before [j] [ja] [ji] [ju] [jaː] [jiː] [juː] | ⟨ـِيّ⟩ [-ijj] | Watson 2002, Ryding 2005 |
| `AR_GLIDE_YA_BEFORE_VOWELLED_YA` | /iː/ → [ij], before ⟨ِي⟩ | - | - |
| `AR_LONG_I_AFTER_VOWELLED_GLIDE` | /j/ → [ː], after [ji] [wi], spelled ⟨ي⟩ | ⟨طَوِيل⟩ [tˤawiːl] | - |
| `AR_LONG_U_AFTER_VOWELLED_GLIDE` | /w/ → [ː], after [ju] [wu], spelled ⟨و⟩ | ⟨دَاوُود⟩ [daːwuːd] | - |
| `AR_GLIDE_WAW_CONSONANTAL` | /uː/ → [uw], before [w] [wa] [wi] [wu] [waː] [wiː] [wuː] | ⟨أُبُوَّة⟩ [ʔubuwwa] | - |

The spec applies 1 rules across a word boundary. The contexts are regular expressions on the IPA of the two words.

| Rule | End of word | Start of next word | Change | Example | Cited |
|:--|:--|:--|:--|:--|:--|
| `AR_HAMZAT_WASL_ARTICLE` | `[aiueoɑæə]ː?$` | `^[aɑ](?=[^aeiouɑɐæɪʊəɛɔː])` | right ∅ | - | Ryding 2005 |
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "mt")`. They are engine output, not reference transcriptions.

No example words are chosen for this page yet.
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

No downstream repository of the TigreGotico organisation covers this spec. The [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons) package ships no lexicon for it.
<!-- atlas:related end -->

---
[← Malecite-Passamaquoddy](pqm.md) · [Home](../index.md) · [Manchu →](mnc.md)
