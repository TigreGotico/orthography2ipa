# Afrikaans (`af`)

<!-- agent-hint
covers: what the `af` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/af.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/nl-NL.md`, `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
Afrikaans is a West Germanic language, written in the Latin script. Glottolog places it in 6 countries. The `af` spec is at the research tier. It cites 2 sources and has 1 scored dataset.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `af` |
| ISO 639-3 | [afr](https://iso639-3.sil.org/code/afr), Afrikaans |
| Glottolog | [afri1274](https://glottolog.org/resource/languoid/id/afri1274), Afrikaans |
| Wikidata | [Q14196](https://www.wikidata.org/wiki/Q14196) |
| Wikipedia | [Afrikaans](https://en.wikipedia.org/wiki/Afrikaans) |
| Family | [Indo-European](by-family.md#indo-european) > [Germanic > Northwest Germanic > West Germanic](by-family.md#indo-european--germanic--northwest-germanic--west-germanic) |
| Region | [Africa](by-region.md#africa) > [Botswana](by-region.md#botswana), [Mozambique](by-region.md#mozambique), [Namibia](by-region.md#namibia), [South Africa](by-region.md#south-africa), [Zambia](by-region.md#zambia), [Zimbabwe](by-region.md#zimbabwe) |
| Script | [Latin](by-script.md#latin) (alphabet) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Attested | from 1700, living |
| Parent | [Dutch](nl-NL.md) `nl-NL` |
| Explorer | [`af` in the data explorer](https://tigregotico.github.io/orthography2ipa/#af) |
| Spec file | [`af.json`](../../orthography2ipa/data/af.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> Afrikaans (Standard Afrikaans). Descended from 17th-century Dutch of VOC settlers (Cape Colony, established 1652), but its sound system diverged far enough that a Dutch grapheme table is not a usable starting point.

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. It cites 2 works, from 1993 to 2020. [Sources](#sources) lists them. The spec file writes all 66 spellings of its letter table itself.

The [spec file](../../orthography2ipa/data/af.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

No spec names `af` as its parent.
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 2 works. 1 of them have a DOI or a URL. The spec file holds a note on what 1 of them support.

1. <a id="src-donaldson1993"></a>Donaldson, B.C. (1993). *A Grammar of Afrikaans*. Mouton de Gruyter.
2. <a id="src-wissing2020"></a>Wissing, Daan P. (2020). *Afrikaans (Illustrations of the IPA)*. Journal of the International Phonetic Association 50(1), 127-140. Cited: 127-140. [doi.org](https://doi.org/10.1017/S0025100318000269)
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

Every row of the board that scores this spec. PER is the phoneme error rate against the dataset. A gold row is human work, a silver row is a language model's label, and a generated row is the output of another tool. Only a row marked as gating can promote or block the spec. The [dataset catalogue](../evaluation/datasets.md) describes each set.

| Dataset | Row tag | Class | Provenance | Licence | Words | PER | Gates |
|:--|:--|:--|:--|:--|--:|--:|:--|
| `wikipron` ([CUNY-CL/wikipron](https://github.com/CUNY-CL/wikipron)) | `af` | gold | crowd-scraped | Wiktionary terms: CC BY-SA and GFDL | 2076 | 0.1653 | yes |
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 47 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Alveolar | Postalveolar | Palatal | Velar | Uvular | Glottal |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b p |  | d t |  |  | k ɡ |  |  |
| Affricate |  |  |  | dʒ tʃ |  |  |  |  |
| Nasal | m |  | n |  |  | ŋ |  |  |
| Trill |  |  | r |  |  |  | ʀ |  |
| Fricative |  | f v | s | ʃ |  | x ɣ | χ | h ɦ |
| Approximant |  |  |  |  | j |  |  |  |
| Lateral approximant |  |  | l |  |  |  |  |  |

| Vowels | Front | Central | Back |
|:--|:-:|:-:|:-:|
| Close | i iː y |  | u |
| Near-close | ɪ |  |  |
| Close-mid | e eː ø øː |  | o oː |
| Mid |  | ə əː |  |
| Open-mid | œ œː ɛ ɛː |  | ɔ ɔː |
| Open | a aː |  | ɑː |

Sequences that the spec writes as one unit: [w].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨'⟩ | ∅ |  |
| ⟨a⟩ | [a] |  |
| ⟨aa⟩ | [ɑː] |  |
| ⟨aai⟩ | [ɑːi] |  |
| ⟨ai⟩ | [ai] |  |
| ⟨au⟩ | [œu] |  |
| ⟨b⟩ | [b] | default [b] · word final [p] |
| ⟨c⟩ | [k] [s] |  |
| ⟨ch⟩ | [x] |  |
| ⟨d⟩ | [d] | default [d] · word final [t] |
| ⟨e⟩ | [ɛ] [ə] | default [ɛ] [ə] · nucleus unstressed [ə] |
| ⟨eau⟩ | [oː] |  |
| ⟨ee⟩ | [iə] |  |
| ⟨eeu⟩ | [iəu] |  |
| ⟨ei⟩ | [əi] |  |
| ⟨eu⟩ | [yœ] |  |
| ⟨f⟩ | [f] |  |
| ⟨g⟩ | [x] [ɡ] |  |
| ⟨gh⟩ | [ɡ] |  |
| ⟨h⟩ | [ɦ] |  |
| ⟨i⟩ | [ə] [i] |  |
| ⟨ie⟩ | [i] |  |
| ⟨ieu⟩ | [iːø] |  |
| ⟨ij⟩ | [əi] |  |
| ⟨j⟩ | [j] |  |
| ⟨k⟩ | [k] |  |
| ⟨l⟩ | [l] |  |
| ⟨m⟩ | [m] |  |
| ⟨n⟩ | [n] |  |
| ⟨ng⟩ | [ŋ] |  |
| ⟨nk⟩ | [ŋk] |  |
| ⟨o⟩ | [ɔ] |  |
| ⟨oe⟩ | [u] |  |
| ⟨oei⟩ | [ui] |  |
| ⟨oi⟩ | [ɔi] |  |
| ⟨oo⟩ | [uə] |  |
| ⟨ooi⟩ | [uəi] |  |
| ⟨ou⟩ | [œu] |  |
| ⟨p⟩ | [p] |  |
| ⟨ph⟩ | [f] |  |
| ⟨q⟩ | [k] |  |
| ⟨r⟩ | [r] [ʀ] |  |
| ⟨s⟩ | [s] |  |
| ⟨sch⟩ | [sk] |  |
| ⟨sj⟩ | [ʃ] |  |
| ⟨t⟩ | [t] |  |
| ⟨th⟩ | [t] |  |
| ⟨tj⟩ | [ki] |  |
| ⟨tjie⟩ | [ki] |  |
| ⟨u⟩ | [œ] |  |
| ⟨ui⟩ | [œy] |  |
| ⟨uu⟩ | [y] |  |
| ⟨v⟩ | [f] [v] | default [f] [v] · word final [f] |
| ⟨w⟩ | [v] |  |
| ⟨x⟩ | [ks] |  |
| ⟨y⟩ | [əi] |  |
| ⟨z⟩ | [s] | default [s] · word final [s] |
| ⟨è⟩ | [ɛ] |  |
| ⟨é⟩ | [eː] |  |
| ⟨ê⟩ | [ɛː] |  |
| ⟨ë⟩ | [ə] |  |
| ⟨î⟩ | [əː] |  |
| ⟨ï⟩ | [i] |  |
| ⟨ô⟩ | [ɔː] |  |
| ⟨û⟩ | [œː] |  |
| ⟨ü⟩ | [y] |  |

Stress falls on the first syllable by default.

Whole-word exceptions (1): ⟨'n⟩ [ə].
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 8 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

| Rule | Change | Example | Cited |
|:--|:--|:--|:--|
| `NL_CODA_DEVOICE_G` | /ɣ/ → [x], in the coda, before [t] [k] [s] [f] [p] [x] [χ], spelled ⟨g⟩ | ⟨zeg-t⟩ [zɛxt] | Booij 1995 |
| `NL_CODA_DEVOICE_B` | /b/ → [p], in the coda, before [t] [k] [s] [f] [p] [x] [χ], spelled ⟨b⟩ | - | Booij 1995 |
| `NL_CODA_DEVOICE_D` | /d/ → [t], in the coda, before [t] [k] [s] [f] [p] [x] [χ], spelled ⟨d⟩ | ⟨raad-sel⟩ [raːtsəl] | Booij 1995 |
| `NL_CODA_DEVOICE_VELD` | /d/ → [t], in the coda, before [t] [k] [s] [f] [p] [x] [χ], spelled ⟨veld⟩ | ⟨veldslag⟩ [ˈvɛltslɑχ] | Gussenhoven 1992 |
| `NL_CODA_DEVOICE_V` | /v/ → [f], in the coda, before [t] [k] [s] [f] [p] [x] [χ], spelled ⟨v⟩ | - | Booij 1995 |
| `NL_CODA_DEVOICE_Z` | /z/ → [s], in the coda, before [t] [k] [s] [f] [p] [x] [χ], spelled ⟨z⟩ | - | Booij 1995 |
| `NL_QU_FRENCH_K` | /ʋ w/ → ∅, after [k], spelled ⟨qu⟩, in 29 listed words | ⟨pubquiz⟩ [ˈpʏpkʋɪs] | Paardekooper 1987 |
| `NL_LIJK_SCHWA` | /ɛi aːi/ → [ə], unstressed, spelled ⟨ij⟩, after ⟨l⟩, before ⟨k⟩ | - | Trommelen & Zonneveld 1992 |

The spec switches off 300 inherited rules: `NL_C_BEFORE_Y`, `NL_GN_G`, `NL_GN_N`, `NL_EU_GREEK`, `NL_NG_COMPOUND_AAN`, `NL_NG_COMPOUND_GE`, `NL_NG_COMPOUND`, `NL_CH_TSH_COACH`, `NL_CH_TSH_LOAN`, `NL_CH_SH_BEFORE_T`, `NL_CH_TSH_BEFORE_T`, `NL_CH_SH_LOAN`, `NL_CH_SH_AFTER_N_T`, `NL_OU_FRENCH_BEFORE_CH`, `NL_AU_FRENCH_AFTER_CH`, `NL_AU_FRENCH_BEFORE_CH`, `NL_EE_SPEECH`, `NL_OA_COACH`, `NL_CHEQUE_E`, `NL_CHEQUE_U`, `NL_CHEQUE_FINAL`, `NL_CLICHE_I`, `NL_PARACHUTE_A`, `NL_CHE_SILENT_FINAL`, `NL_CHE_SILENT_COMPOUND`, `NL_CHECK_CHEF_E`, `NL_REM_FULL_E`, `NL_LOAN_G_AGE`, `NL_LOAN_G_AGE_FINAL`, `NL_LOAN_G_AGE_STRESSED`, `NL_LOAN_G_AGE_BEFORE_NR`, `NL_LOAN_G_BEFORE_I`, `NL_LOAN_G_GEREN`, `NL_LOAN_G_ZH_WORD`, `NL_TENSE_E_BEFORE_R_Y`, `NL_TE_ME_DE_SCHWA`, `NL_PRECIES_SCHWA`, `NL_ALLE_HELE_SCHWA`, `NL_ER_ADVERB`, `NL_MEDIAL_E_SCHWA_ON_BEK`, `NL_MEDIAL_E_IN_GEWELD`, `NL_MEDIAL_E_IN_ONEVEN`, `NL_MEDIAL_E_IN_GEDENK`, `NL_MEDIAL_E_SCHWA_MEDE`, `NL_MEDIAL_E_IN_TELEFOON`, `NL_MEDIAL_E_BEFORE_NSIE`, `NL_MEDIAL_E_BEFORE_TT`, `NL_MEDIAL_E_IN_VERSI`, `NL_MEDIAL_E_IN_REKEN`, `NL_MEDIAL_E_IN_REG`, `NL_MEDIAL_E_IN_REF_RES`, `NL_MEDIAL_E_IN_GEDE`, `NL_MEDIAL_E_IN_EXPERIMENT`, `NL_MEDIAL_E_IN_GENER`, `NL_MEDIAL_E_IN_PENS`, `NL_MEDIAL_E_IN_PRESTATIE`, `NL_MEDIAL_E_VC_LAX_CLUSTER`, `NL_MEDIAL_E_VC_LAX_NT`, `NL_MEDIAL_E_VC_LAX_SS`, `NL_MEDIAL_E_VC_LAX_CH_X`, `NL_MEDIAL_E_VC_LAX_RG_RCH`, `NL_MEDIAL_E_VC_LAX_RGIE`, `NL_MEDIAL_E_VC_LAX_ST`, `NL_MEDIAL_E_VC_TENSE_R_I_V`, `NL_MEDIAL_E_VC_TENSE_R_IEU`, `NL_MEDIAL_E_VC_SCHWA`, `NL_MEDIAL_E_VCC_LAX_CLUSTER`, `NL_MEDIAL_E_VCC_LAX_NT`, `NL_MEDIAL_E_VCC_LAX_SS`, `NL_MEDIAL_E_VCC_LAX_CH_X`, `NL_MEDIAL_E_VCC_LAX_RG_RCH`, `NL_MEDIAL_E_VCC_LAX_RGIE`, `NL_MEDIAL_E_VCC_LAX_ST`, `NL_MEDIAL_E_VCC_TENSE_R_I_V`, `NL_MEDIAL_E_VCC_TENSE_R_IEU`, `NL_MEDIAL_E_VCC_SCHWA`, `NL_MEDIAL_E_CCC_LAX_CLUSTER`, `NL_MEDIAL_E_CCC_LAX_NT`, `NL_MEDIAL_E_CCC_LAX_SS`, `NL_MEDIAL_E_CCC_LAX_CH_X`, `NL_MEDIAL_E_CCC_LAX_RG_RCH`, `NL_MEDIAL_E_CCC_LAX_RGIE`, `NL_MEDIAL_E_CCC_LAX_ST`, `NL_MEDIAL_E_CCC_TENSE_R_I_V`, `NL_MEDIAL_E_CCC_TENSE_R_IEU`, `NL_MEDIAL_E_CCC_SCHWA`, `NL_MEDIAL_E_AFTER_GLIDE_SCHWA`, `NL_TERUG_SCHWA`, `NL_PREFIX_E_SCHWA`, `NL_PREFIX_E_SCHWA_CLUSTER`, `NL_PREFIX_E_SCHWA_VOWEL`, `NL_PREFIX_E_SCHWA_BERG`, `NL_VER_SCHWA`, `NL_PRETONIC_E_BEFORE_LIQUID_ONSET`, `NL_PRETONIC_E_CLOSED`, `NL_PRETONIC_E_BEFORE_NG`, `NL_FULL_E_EN_GELD_SCHWA`, `NL_FULL_E_BEFORE_CH_X`, `NL_FULL_E_BEFORE_FINAL_NG_NK`, `NL_FULL_E_BEFORE_NG_NK_E`, `NL_FULL_E_BEFORE_DOUBLE_B`, `NL_FULL_E_BEFORE_DOUBLE_D`, `NL_FULL_E_BEFORE_DOUBLE_F`, `NL_FULL_E_BEFORE_DOUBLE_G`, `NL_FULL_E_BEFORE_DOUBLE_K`, `NL_FULL_E_BEFORE_DOUBLE_P`, `NL_FULL_E_BEFORE_DOUBLE_T`, `NL_FULL_E_BEFORE_DOUBLE_L`, `NL_FULL_E_BEFORE_DOUBLE_M`, `NL_FULL_E_BEFORE_DOUBLE_N`, `NL_FULL_E_BEFORE_DOUBLE_S`, `NL_FULL_E_BEFORE_FINAL_CONSONANT`, `NL_FULL_E_BEFORE_FINAL_CLUSTER_R`, `NL_FULL_E_BEFORE_FINAL_CLUSTER_L`, `NL_FULL_E_BEFORE_FINAL_CLUSTER_S`, `NL_FULL_E_BEFORE_FINAL_CLUSTER_C`, `NL_FULL_E_IN_GEVEN`, `NL_FULL_E_IN_VERB_STEM`, `NL_FULL_E_IN_LEVEREN`, `NL_FULL_E_BEFORE_NG_NK_SUFFIX`, `NL_FULL_E_BEFORE_NKING`, `NL_FULL_E_BEFORE_NGING`, `NL_FULL_E_IN_VERB_STEM_V`, `NL_HER_IN_LAX`, `NL_OP_LAX_BEFORE_VOWEL`, `NL_FULL_E_IN_NEMEN`, `NL_OPHELIA_F`, `NL_P_H_AFTER_LONG_VOWEL`, `NL_OP_H`, `NL_OP_LAX_BEFORE_H`, `NL_FULL_E_KET`, `NL_FULL_E_BEFORE_FINAL_T`, `NL_FULL_E_BEFORE_FINAL_NT`, `NL_FULL_E_BEFORE_FINAL_NT_CC`, `NL_FULL_E_BEFORE_STOP_PAIR`, `NL_FULL_E_BEFORE_TS_DS`, `NL_FULL_E_IN_WERK_WERP`, `NL_FULL_E_IN_MERK`, `NL_FULL_E_IN_STERVEN`, `NL_FULL_E_BEFORE_FINAL_CES`, `NL_FULL_E_BEFORE_FINAL_RES`, `NL_FULL_E_IN_MES`, `NL_FULL_E_IN_MES_LONG`, `NL_FULL_E_IN_FLES`, `NL_FULL_E_IN_WEL`, `NL_FULL_E_GOSPEL_SCHWA`, `NL_FULL_E_IN_SPEL`, `NL_FULL_E_IN_SPELBAAR`, `NL_FULL_E_IN_STEL`, `NL_FULL_E_IN_GESTELD`, `NL_FULL_E_IN_GELD`, `NL_FULL_E_IN_NGELD`, `NL_FULL_E_IN_BEVEL`, `NL_FULL_E_BEFORE_FINAL_RT`, `NL_FULL_E_IN_MODEL`, `NL_FULL_E_IN_STEM_ING`, `NL_FULL_E_IN_DELEN`, `NL_FULL_E_IN_LEDIG`, `NL_FULL_E_IN_METING`, `NL_FULL_E_IN_ENIG`, `NL_FULL_E_IN_WEZIG`, `NL_FULL_E_IN_CENTRUM`, `NL_FULL_E_IN_STUDENT`, `NL_FULL_E_IN_REGEL`, `NL_FULL_E_IN_WERELD`, `NL_FULL_E_IN_STELSEL`, `NL_FULL_E_BEFORE_FINAL_CE`, `NL_FULL_E_IN_TERREIN`, `NL_FULL_E_IN_SPELEN`, `NL_FULL_E_IN_LEREN`, `NL_FULL_E_IN_LERAAR`, `NL_FULL_E_IN_LEPEL`, `NL_FULL_E_IN_SNELHEID`, `NL_FULL_E_BEFORE_MP`, `NL_FULL_E_IN_VEST`, `NL_FULL_E_IN_VENSTER`, `NL_FULL_E_IN_SCHERM`, `NL_FULL_E_IN_SCHEMA`, `NL_FULL_E_BEFORE_SSO`, `NL_FULL_E_IN_ZENDEN`, `NL_FULL_E_IN_PROBLEMEN`, `NL_FULL_E_IN_HEMD`, `NL_FULL_E_IN_HELD`, `NL_FULL_E_IN_ENERGIE`, `NL_FULL_E_IN_RESERVE`, `NL_FULL_E_BEFORE_RS`, `NL_FULL_E_IN_ENTWINTIG`, `NL_FULL_E_BEFORE_VOWEL`, `NL_FULL_E_IN_VIDEO`, `NL_TENSE_BEFORE_CLUSTER_I`, `NL_TENSE_BEFORE_CLUSTER_U`, `NL_LIJK_INITIAL`, `NL_GELIJK`, `NL_LIJK_INITIAL_OPEN`, `NL_GELIJK_OPEN`, `NL_S_BEFORE_ING`, `NL_FINAL_ES_TENSE`, `NL_LOAN_S_Z_FINAL_E`, `NL_LAX_A_BEFORE_VELD`, `NL_LAX_A_BEFORE_S_CLUSTER`, `NL_LAX_A_BEFORE_CH_X`, `NL_LAX_A_BEFORE_K_W`, `NL_LAX_O_SCOOP`, `NL_LAX_O_BEFORE_S_CLUSTER`, `NL_LAX_O_BEFORE_CH_X`, `NL_MAIS_A`, `NL_MAIS_GLIDE`, `NL_LAX_I_BEFORE_S_CLUSTER`, `NL_LAX_I_BEFORE_CH_X`, `NL_LAX_I_BEFORE_K_W`, `NL_LAX_U_BEFORE_S_CLUSTER`, `NL_LAX_U_BEFORE_CH_X`, `NL_LAX_U_BEFORE_K_W`, `NL_LAX_E_BEFORE_S_CLUSTER`, `NL_LAX_E_BEFORE_CH_X`, `NL_OP_LAX`, `NL_ON_LAX`, `NL_IN_LAX`, `NL_AF_LAX_BEFORE_R`, `NL_LAX_A_FIRST_PART`, `NL_AF_LAX`, `NL_VAN_LAX`, `NL_AD_LAX`, `NL_WEG_LAX`, `NL_LAX_E_BEFORE_T_W`, `NL_IG_SCHWA_FINAL`, `NL_IG_SCHWA_BEFORE_ING`, `NL_IG_SCHWA_INFLECTED`, `NL_TIO_AFTER_S`, `NL_TIO_AFTER_CONSONANT`, `NL_TIO_AFTER_VOWEL`, `NL_TIO_GLIDE`, `NL_ON_G_BOUNDARY`, `NL_INGENIEUR`, `NL_IN_GE_BOUNDARY`, `NL_NG_BEFORE_R`, `NL_EN_G_BOUNDARY`, `NL_EN_GE_BOUNDARY`, `NL_EN_GI_BOUNDARY`, `NL_EN_GING_BOUNDARY`, `NL_EN_GELD_BOUNDARY`, `NL_NG_BEFORE_R_INITIAL`, `NL_AAN_G_BOUNDARY`, `NL_N_LABIAL_ASSIMILATION`, `NL_N_LABIAL_EN`, `NL_N_VELAR_ASSIMILATION`, `NL_PSA_V`, `NL_PSA_Z`, `NL_PSA_ZW`, `NL_RSA_CLUSTER_P`, `NL_RSA_CLUSTER3_P`, `NL_RSA_CLUSTER_T`, `NL_RSA_CLUSTER3_T`, `NL_RSA_CLUSTER_K`, `NL_RSA_CLUSTER3_K`, `NL_RSA_CLUSTER_F`, `NL_RSA_CLUSTER3_F`, `NL_RSA_CLUSTER_S`, `NL_RSA_CLUSTER3_S`, `NL_RSA_F_AF`, `NL_RSA_F_SONORANT`, `NL_RSA_F_BLOCKED`, `NL_TIE_COMPOUND_AFTER_OBSTRUENT`, `NL_TIE_COMPOUND`, `NL_T_H_BOUNDARY`, `NL_THEEK`, `NL_T_H_STEM`, `NL_T_H_UIT`, `NL_T_H_ONT`, `NL_SH_S_INITIAL`, `NL_SH_H_INITIAL`, `NL_SH_S_FINAL`, `NL_SH_H_FINAL`, `NL_SH_S_BEFORE_CONSONANT`, `NL_SH_H_BEFORE_CONSONANT`, `NL_SH_S_ENGLISH_PART`, `NL_SH_H_ENGLISH_PART`, `NL_LOAN_S_Z_BEFORE_I`, `NL_LOAN_S_Z_ISE`, `NL_RSA_P`, `NL_RSA_T`, `NL_RSA_K`, `NL_RSA_F`, `NL_RSA_S`, `NL_UNSTRESSED_TENSE_I_FINAL`, `NL_UNSTRESSED_TENSE_I_HIATUS`, `NL_HIGH_TENSE_LENGTHENING_BEFORE_R_I`, `NL_HIGH_TENSE_LENGTHENING_BEFORE_R_Y`, `NL_MID_TENSE_CENTRING_BEFORE_R_E`, `NL_MID_TENSE_CENTRING_BEFORE_R_OE`, `NL_MID_TENSE_CENTRING_BEFORE_R_O`, `NL_MID_TENSE_CLOSING_DIPHTHONG_E`, `NL_MID_TENSE_CLOSING_DIPHTHONG_OE`, `NL_MID_TENSE_CLOSING_DIPHTHONG_O`, `NL_CODA_R_APPROXIMANT`, `NL_OPEN_SYLLABLE_A`, `NL_OPEN_SYLLABLE_E`, `NL_OPEN_SYLLABLE_I`, `NL_OPEN_SYLLABLE_O`, `NL_OPEN_SYLLABLE_U`.
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "af")`. They are engine output, not reference transcriptions.

No example words are chosen for this page yet.
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

No downstream repository of the TigreGotico organisation covers this spec. The [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons) package ships no lexicon for it.
<!-- atlas:related end -->

---
[← Afar](aa.md) · [Home](../index.md) · [Ainu →](ain.md)
