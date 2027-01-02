# Northern Catalan (Rossellonès) (`ca-x-nord`)

<!-- agent-hint
covers: what the `ca-x-nord` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/ca-x-nord.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
Northern Catalan (Rossellonès) is a Romance variety, written in the Latin script. Glottolog places it in the Eurasia macroarea. The `ca-x-nord` spec is at the research tier. It cites 9 sources and has 0 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `ca-x-nord` |
| ISO 639-3 | [cat](https://iso639-3.sil.org/code/cat), Catalan |
| Glottolog | [ross1234](https://glottolog.org/resource/languoid/id/ross1234), Rossellonès |
| Wikidata | [Q3175284](https://www.wikidata.org/wiki/Q3175284) |
| Wikipedia | [Northern Catalan](https://en.wikipedia.org/wiki/Northern_Catalan) |
| Family | [Indo-European](by-family.md#indo-european) > [Italic > Romance](by-family.md#indo-european--italic--romance) |
| Region | [Eurasia](by-region.md#eurasia) |
| Script | [Latin](by-script.md#latin) (alphabet) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Attested | from 1300, living |
| Ancestor | [Old Catalan](https://tigregotico.github.io/orthography2ipa/#ca-x-medieval) `ca-x-medieval` |
| Explorer | [`ca-x-nord` in the data explorer](https://tigregotico.github.io/orthography2ipa/#ca-x-nord) |
| Spec file | [`ca-x-nord.json`](../../orthography2ipa/data/ca-x-nord.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> NORTHERN CATALAN (rossellonès/septentrional), Pyrénées-Orientales, France. Eastern block, descending from Old Catalan (ca-x-medieval) rather than from the Barcelona standard.

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. No board row scores it yet, so the measured gold of that tier is still missing. It cites 9 works, from 1982 to 2026. 2 of them are Wikipedia articles. [Sources](#sources) lists them. The spec file writes 5 of the 51 spellings of its letter table and takes the other 46 from [Old Catalan](https://tigregotico.github.io/orthography2ipa/#ca-x-medieval) `ca-x-medieval`.

The [spec file](../../orthography2ipa/data/ca-x-nord.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

No spec names `ca-x-nord` as its parent.
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 9 works. 4 of them have a DOI or a URL. The spec file holds a note on what each work supports.

1. <a id="src-wheeler2005"></a>Wheeler, M. W. (2005). *The Phonology of Catalan*. Oxford University Press. [global.oup.com](https://global.oup.com/academic/product/the-phonology-of-catalan-9780199258147)
2. <a id="src-badia_i_margarit1994"></a>Badia i Margarit, A. M. (1994). *Gramàtica de la llengua catalana: descriptiva, normativa, diatòpica, diacrònica*. Enciclopèdia Catalana.
3. <a id="src-veny1982"></a>Veny, J. (1982). *Els parlars catalans: síntesi de dialectologia*. Editorial Moll.
4. <a id="src-recasens1996"></a>Recasens, D. (1996). *Fonètica descriptiva del català: assaig de caracterització de la pronúncia del vocalisme i consonantisme del català al segle XX*. Institut d'Estudis Catalans.
5. <a id="src-iec2016"></a>Institut d'Estudis Catalans (2016). *Gramàtica de la llengua catalana*. Institut d'Estudis Catalans. [giec.iec.cat](https://giec.iec.cat/)
6. <a id="src-ladefoged_maddieson1996"></a>Ladefoged, P. & Maddieson, I. (1996). *The Sounds of the World's Languages*. Blackwell.
7. <a id="src-wikipedia_catalan_phonology"></a>Wikipedia contributors (2026). *Catalan phonology (Wikipedia)*. Wikipedia. [en.wikipedia.org](https://en.wikipedia.org/wiki/Catalan_phonology)
8. <a id="src-wikipedia_catalan_dialects"></a>Wikipedia contributors (2026). *Catalan dialects (Wikipedia)*. Wikipedia. [en.wikipedia.org](https://en.wikipedia.org/wiki/Catalan_dialects)
9. <a id="src-bonet_lloret1998"></a>Bonet, E. & Lloret, M.-R. (1998). *Fonologia catalana*. Ariel.
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

No dataset on the board scores this spec. See the [dataset catalogue](../evaluation/datasets.md).
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 42 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Dental | Alveolar | Postalveolar | Palatal | Velar | Uvular |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b p |  |  | d t |  |  | k ɡ |  |
| Affricate |  |  |  | dz ts | dʒ tʃ |  |  |  |
| Nasal | m | ɱ |  | n |  | ɲ | ŋ |  |
| Trill |  |  |  | r |  |  |  |  |
| Tap |  |  |  | ɾ |  |  |  |  |
| Fricative | β | f v | ð | s z | ʃ ʒ |  | ɣ | ʁ |
| Approximant |  |  |  |  |  | j |  |  |
| Lateral approximant |  |  |  | l lː ɫ ɫː |  | ʎ |  |  |

| Vowels | Front | Central | Back |
|:--|:-:|:-:|:-:|
| Close | i |  | u |
| Close-mid | e |  | o |
| Mid |  | ə |  |
| Open-mid | ɛ |  | ɔ |
| Open | a |  |  |

Sequences that the spec writes as one unit: [w].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨'⟩ | ∅ |  |
| ⟨a⟩ | [a] [ə] | default [a] · nucleus unstressed [ə] |
| ⟨b⟩ | [b] |  |
| ⟨c⟩ | [k] [s] | before front vowel [s] · default [k] |
| ⟨d⟩ | [d] |  |
| ⟨e⟩ | [e] [ɛ] [ə] | default [ɛ] [e] · nucleus unstressed [ə] |
| ⟨f⟩ | [f] |  |
| ⟨g⟩ | [ɡ] [ʒ] | before front vowel [ʒ] · default [ɡ] |
| ⟨gu⟩ | [ɡ] [ɡw] | before front vowel [ɡ] · before vowel [ɡw] · default [ɡu] |
| ⟨h⟩ | ∅ |  |
| ⟨i⟩ | [i] [j] | after vowel [j] · default [i] |
| ⟨ix⟩ | [ʃ] |  |
| ⟨j⟩ | [ʒ] |  |
| ⟨k⟩ | [k] |  |
| ⟨l⟩ | [l] | before consonant [l] [ɫ] · onset [l] · word final [l] [ɫ] |
| ⟨ll⟩ | [ʎ] |  |
| ⟨l·l⟩ | [lː] [ɫː] |  |
| ⟨m⟩ | [m] |  |
| ⟨n⟩ | [n] |  |
| ⟨ny⟩ | [ɲ] |  |
| ⟨o⟩ | [o] [ɔ] [u] | default [ɔ] [o] · nucleus unstressed [u] |
| ⟨p⟩ | [p] |  |
| ⟨q⟩ | [k] |  |
| ⟨qu⟩ | [k] [kw] | before front vowel [k] · before vowel [kw] · default [ku] |
| ⟨r⟩ | [ɾ] [r] | before vowel [ɾ] · default [r] · intervocalic [ɾ] · word final ∅ · word initial [r] |
| ⟨rr⟩ | [r] |  |
| ⟨rs⟩ | [rs] [s] | default [rs] · word final [s] |
| ⟨s⟩ | [s] [z] | default [s] · intervocalic [z] |
| ⟨ss⟩ | [s] |  |
| ⟨t⟩ | [t] |  |
| ⟨tg⟩ | [dʒ] |  |
| ⟨tj⟩ | [dʒ] |  |
| ⟨tx⟩ | [tʃ] |  |
| ⟨tz⟩ | [dz] |  |
| ⟨u⟩ | [u] [w] | after vowel [w] · default [u] |
| ⟨v⟩ | [b] |  |
| ⟨w⟩ | [w] |  |
| ⟨x⟩ | [ʃ] [ks] | before consonant [ks] · default [ʃ] · intervocalic [ks] |
| ⟨y⟩ | [j] | after vowel [j] · before vowel [j] · default ∅ |
| ⟨z⟩ | [z] |  |
| ⟨à⟩ | [a] |  |
| ⟨ç⟩ | [s] |  |
| ⟨è⟩ | [ɛ] |  |
| ⟨é⟩ | [e] |  |
| ⟨í⟩ | [i] |  |
| ⟨ï⟩ | [i] |  |
| ⟨ò⟩ | [ɔ] |  |
| ⟨ó⟩ | [o] |  |
| ⟨ú⟩ | [u] |  |
| ⟨ü⟩ | [u] [w] | after consonant [w] · default [u] |
| ⟨’⟩ | ∅ |  |

Stress falls on the penult by default. A written ⟨à⟩ ⟨è⟩ ⟨é⟩ ⟨í⟩ ⟨ò⟩ ⟨ó⟩ ⟨ú⟩ marks the stressed vowel. These endings take final stress: ⟨-r⟩ ⟨-l⟩ ⟨-t⟩ ⟨-d⟩ ⟨-p⟩ ⟨-b⟩ ⟨-c⟩ ⟨-k⟩ ⟨-g⟩ ⟨-m⟩ ⟨-f⟩ ⟨-x⟩ ⟨-j⟩ ⟨-ç⟩ ⟨-z⟩ ⟨-ig⟩ ⟨-ll⟩ ⟨-ns⟩ ⟨-rs⟩ ⟨-ls⟩ ⟨-ts⟩ ⟨-ps⟩ ⟨-cs⟩ ⟨-ms⟩ ⟨-ds⟩ ⟨-bs⟩ ⟨-gs⟩ ⟨-fs⟩ ⟨-nts⟩ ⟨-lts⟩ ⟨-rts⟩ ⟨-sts⟩ ⟨-ncs⟩ ⟨-igs⟩ ⟨-tzs⟩ ⟨-ig⟩ ⟨-rn⟩ ⟨-rm⟩ ⟨-ai⟩ ⟨-au⟩ ⟨-ei⟩ ⟨-eu⟩ ⟨-iu⟩ ⟨-oi⟩ ⟨-ou⟩ ⟨-ny⟩ ⟨-nys⟩. These endings take the penult: ⟨-as⟩ ⟨-es⟩ ⟨-is⟩ ⟨-os⟩ ⟨-us⟩ ⟨-en⟩ ⟨-in⟩.

Whole-word exceptions (65): ⟨a⟩ [ə], ⟨al⟩ [əl], ⟨als⟩ [əls], ⟨amb⟩ [əm], ⟨amor⟩ [əmo], ⟨car⟩ [kar], ⟨carrer⟩ [kəre], ⟨carrers⟩ [kəres], ⟨clar⟩ [klar], ⟨cor⟩ [kɔr], ⟨cotxe⟩ [kotʃə], ⟨d⟩ [d], ⟨de⟩ [də], ⟨del⟩ [dəl], ⟨dels⟩ [dəls], ⟨dos⟩ [dos], ⟨dur⟩ [dur], ⟨el⟩ [əl], ⟨els⟩ [əls], ⟨el·la⟩ [ɛɫːə], ⟨em⟩ [əm], ⟨en⟩ [ən], ⟨ens⟩ [əns], ⟨es⟩ [əs], ⟨et⟩ [ət], ⟨far⟩ [far], ⟨gener⟩ [ʒəne], ⟨gos⟩ [ɡos], ⟨hi⟩ [i], ⟨ho⟩ [u], and 35 more in the spec file.
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 34 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

| Rule | Change | Example | Cited |
|:--|:--|:--|:--|
| `CA_TRILL_AFTER_NLS` | /ɾ/ → [r], after [l] [ɫ] [n] [s] [z] | ⟨honra⟩ [ˈonra] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_FINAL_IG_AFFRICATE` | /ɡ/ → [tʃ], word-finally, after [i] [j] | ⟨vaig⟩ [ˈbatʃ] | [Wheeler 2005](#src-wheeler2005) |
| `CA_FINAL_IG_GLIDE_ABSORB` | /j/ → ∅, before [ɡ], spelled ⟨i⟩ | ⟨vaig⟩ [ˈbatʃ] | [Wheeler 2005](#src-wheeler2005) |
| `CA_CLUSTER_T_FINAL` | /t d/ → ∅, word-finally, after [n] [l] [ɫ] | ⟨camp⟩ [ˈkam] | [Wheeler 2005](#src-wheeler2005), [Veny 1982](#src-veny1982), Recasens 1993 |
| `CA_CLUSTER_P_FINAL` | /p b/ → ∅, word-finally, after [m] | ⟨camp⟩ [ˈkam] | [Wheeler 2005](#src-wheeler2005), [Veny 1982](#src-veny1982), Recasens 1993 |
| `CA_CLUSTER_K_FINAL` | /k ɡ/ → ∅, word-finally, after [n] [ŋ] | ⟨camp⟩ [ˈkam] | [Wheeler 2005](#src-wheeler2005), [Veny 1982](#src-veny1982), Recasens 1993 |
| `CA_CLUSTER_T_PLURAL` | /t d/ → ∅, after [n] [l] [ɫ], before [s] | ⟨importants⟩ [impuɾˈtans] | [Wheeler 2005](#src-wheeler2005), [Veny 1982](#src-veny1982), Recasens 1993 |
| `CA_CLUSTER_P_PLURAL` | /p b/ → ∅, after [m], before [s] | ⟨importants⟩ [impuɾˈtans] | [Wheeler 2005](#src-wheeler2005), [Veny 1982](#src-veny1982), Recasens 1993 |
| `CA_CLUSTER_K_PLURAL` | /k ɡ/ → ∅, after [n] [ŋ], before [s] | ⟨importants⟩ [impuɾˈtans] | [Wheeler 2005](#src-wheeler2005), [Veny 1982](#src-veny1982), Recasens 1993 |
| `CA_DEVOICE_B` | /b/ → [p], word-finally | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_DEVOICE_D` | /d/ → [t], word-finally | ⟨fred⟩ [ˈfɾet] | [Wheeler 2005](#src-wheeler2005) |
| `CA_DEVOICE_G` | /ɡ/ → [k], word-finally | - | [Wheeler 2005](#src-wheeler2005) |
| `CA_DEVOICE_Z` | /z/ → [s], word-finally | - | [Wheeler 2005](#src-wheeler2005) |
| `CA_DEVOICE_ZH` | /ʒ/ → [ʃ], word-finally | - | [Wheeler 2005](#src-wheeler2005) |
| `CA_DEVOICE_V` | /v/ → [f], word-finally | - | [Wheeler 2005](#src-wheeler2005) |
| `CA_DEVOICE_DZH` | /dʒ/ → [tʃ], word-finally | ⟨mig⟩ [ˈmitʃ] | [Wheeler 2005](#src-wheeler2005) |
| `CA_DEVOICE_DZ` | /dz/ → [ts], word-finally | - | [Wheeler 2005](#src-wheeler2005) |
| `CA_NASAL_LABIAL` | /n/ → [m], before [p] [b] [m] | ⟨pare⟩ [umˈpaɾe] | [Wheeler 2005](#src-wheeler2005), [Bonet 1998](#src-bonet_lloret1998), Recasens 1993 |
| `CA_NASAL_LABIODENTAL` | /n m/ → [ɱ], before [f] [v] | ⟨enfadar⟩ [əɱfəˈða] | [Wheeler 2005](#src-wheeler2005), [Bonet 1998](#src-bonet_lloret1998), Recasens 1993 |
| `CA_NASAL_VELAR` | /n/ → [ŋ], before [k] [ɡ] | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_NASAL_PALATAL` | /n/ → [ɲ], before [ʃ] [ʒ] [tʃ] [dʒ] [ʎ] | ⟨àngel⟩ [ˈaɲʒəl] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_GEMINATE_BL` | /b/ → [b], before [l] [ɫ] | ⟨poble⟩ [ˈpɔbːlə] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_GEMINATE_GL` | /ɡ/ → [ɡ], before [l] [ɫ] | ⟨regla⟩ [ˈreɡːlə] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_SPIRANT_B` | /b/ → [β], after a vowel | ⟨roba⟩ [ˈrɔβə] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_SPIRANT_D` | /d/ → [ð], after a vowel | ⟨cada⟩ [ˈkaðə] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_SPIRANT_G` | /ɡ/ → [ɣ], after a vowel | ⟨pagar⟩ [pəˈɣa] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_SPIRANT_GW` | /ɡw/ → [ɣw], after a vowel | ⟨aigua⟩ [ˈajɣwə] | - |
| `CA_SPIRANT_GU` | /ɡu/ → [ɣu], after a vowel | ⟨recorregut⟩ [rəkurəˈɣut] | - |
| `CA_SPIRANT_B_CONT` | /b/ → [β], after [ɾ] [r] [l] [ɫ] [s] [z] [ʃ] [ʒ] and 15 more | ⟨arbres⟩ [ˈaɾβɾəs] | [Wheeler 2005](#src-wheeler2005) |
| `CA_SPIRANT_G_CONT` | /ɡ/ → [ɣ], after [ɾ] [r] [l] [ɫ] [s] [z] [ʃ] [ʒ] and 15 more | - | [Wheeler 2005](#src-wheeler2005) |
| `CA_SPIRANT_GW_CONT` | /ɡw/ → [ɣw], after [ɾ] [r] [l] [ɫ] [s] [z] [ʃ] [ʒ] and 15 more | - | [Wheeler 2005](#src-wheeler2005) |
| `CA_SPIRANT_GU_CONT` | /ɡu/ → [ɣu], after [ɾ] [r] [l] [ɫ] [s] [z] [ʃ] [ʒ] and 15 more | - | [Wheeler 2005](#src-wheeler2005) |
| `CA_SPIRANT_D_CONT` | /d/ → [ð], after [ɾ] [r] [s] [z] [ʃ] [ʒ] [f] [v] and 5 more | - | [Wheeler 2005](#src-wheeler2005) |
| `CA_X_GZ` | /ks/ → [ɡz], after a front vowel, before a vowel, spelled ⟨x⟩ | ⟨exercici⟩ [əɡzərˈsisi] | [Wheeler 2005](#src-wheeler2005) |

The spec applies 27 rules across a word boundary. The contexts are regular expressions on the IPA of the two words.

| Rule | End of word | Start of next word | Change | Example | Cited |
|:--|:--|:--|:--|:--|:--|
| `CA_CLUSTER_PRECONS_T` | `([nlɫ])t$` | `^[ˈˌ]?[pbtdkɡfvszʃʒmnɲŋlʎɫɾrβðɣ]` | left ∅ | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_CLUSTER_PRECONS_P` | `(m)p$` | `^[ˈˌ]?[pbtdkɡfvszʃʒmnɲŋlʎɫɾrβðɣ]` | left ∅ | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_CLUSTER_PRECONS_K` | `([nŋ])k$` | `^[ˈˌ]?[pbtdkɡfvszʃʒmnɲŋlʎɫɾrβðɣ]` | left ∅ | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_FINAL_PS_VOICING` | `ps$` | `^[ˈˌ]?[aeiouəɛɔɐbdɡβðɣvzʒmnɲŋlʎɫɾrjw]` | left [bz] | ⟨cops havíem⟩ [ˈkɔbz əˈβiəm] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_FINAL_TS_VOICING` | `ts$` | `^[ˈˌ]?[aeiouəɛɔɐbdɡβðɣvzʒmnɲŋlʎɫɾrjw]` | left [dz] | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_FINAL_KS_VOICING` | `ks$` | `^[ˈˌ]?[aeiouəɛɔɐbdɡβðɣvzʒmnɲŋlʎɫɾrjw]` | left [ɡz] | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_FINAL_S_VOICING` | `s$` | `^[ˈˌ]?[aeiouəɛɔɐbdɡβðɣvzʒmnɲŋlʎɫɾrjw]` | left [z] | ⟨els amics⟩ [əlz əˈmiks] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_FINAL_TSH_VOICING` | `tʃ$` | `^[ˈˌ]?[aeiouəɛɔɐbdɡβðɣvzʒmnɲŋlʎɫɾrjw]` | left [dʒ] | ⟨vaig obrir⟩ [ˈbadʒ uˈβɾi] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_FINAL_SH_VOICING` | `ʃ$` | `^[ˈˌ]?[aeiouəɛɔɐbdɡβðɣvzʒmnɲŋlʎɫɾrjw]` | left [ʒ] | ⟨vaig obrir⟩ [ˈbadʒ uˈβɾi] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_FINAL_T_VOICING` | `t$` | `^[ˈˌ]?[bdɡβðɣvzʒmnɲŋlʎɫɾrjw]` | left [d] | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_FINAL_P_VOICING` | `p$` | `^[ˈˌ]?[bdɡβðɣvzʒmnɲŋlʎɫɾrjw]` | left [b] | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_FINAL_K_VOICING` | `k$` | `^[ˈˌ]?[bdɡβðɣvzʒmnɲŋlʎɫɾrjw]` | left [ɡ] | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_FINAL_F_VOICING` | `f$` | `^[ˈˌ]?[bdɡβðɣvzʒmnɲŋlʎɫɾrjw]` | left [v] | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_EXT_SPIRANT_B` | `[aeiouəɛɔiuwjszʃʒfvβðɣɾrlɫ]$` | `^([ˈˌ]?)b` | right [β] | ⟨es va⟩ [əz ˈβa] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_EXT_SPIRANT_G` | `[aeiouəɛɔiuwjszʃʒfvβðɣɾrlɫ]$` | `^([ˈˌ]?)ɡ` | right [ɣ] | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_EXT_SPIRANT_D` | `[aeiouəɛɔiuwjszʃʒfvβðɣɾr]$` | `^([ˈˌ]?)d(?!ʒ)` | right [ð] | ⟨de decidir⟩ [ðə ðəsiˈði] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_EXT_NASAL_LABIAL` | `n$` | `^[ˈˌ]?[pbmf]` | left [m] | ⟨un peu⟩ [um ˈpɛw] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_EXT_NASAL_VELAR` | `n$` | `^[ˈˌ]?[kɡ]` | left [ŋ] | ⟨un gat⟩ [uŋ ˈɡat] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_EXT_NASAL_PALATAL` | `n$` | `^[ˈˌ]?(?:ʃ\|ʒ\|tʃ\|dʒ\|ʎ)` | left [ɲ] | ⟨en Xile⟩ [əɲ ˈʃilə] | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_DEGEM_S` | `[ˈˌ]?s$` | `^[ˈˌ]?s` | left ∅ | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_DEGEM_SH` | `[ˈˌ]?ʃ$` | `^[ˈˌ]?ʃ` | left ∅ | - | [Wheeler 2005](#src-wheeler2005), Recasens 1993 |
| `CA_ELIDE_FINAL_SCHWA` | `^(.*[aeiouəɛɔɐ].*[^ˈˌjw])ə$` | `^(?:[ˈˌ][aeiouəɛɔɐ]\|[aeoəɛɔɐ])` | left ∅ | - | [Wheeler 2005](#src-wheeler2005), [Bonet 1998](#src-bonet_lloret1998) |
| `CA_ELIDE_INITIAL_VOWEL` | `[aeiouɛɔɐ]$` | `^[aeoəɛɔɐ](?=.*[aeiouəɛɔɐ])` | right ∅ | ⟨va anar⟩ [ˈba ˈna] | [Wheeler 2005](#src-wheeler2005), [Bonet 1998](#src-bonet_lloret1998) |
| `CA_HIATUS_GLIDE_I` | `[aeiouəɛɔɐ]$` | `^i` | right [j] | ⟨pollastre i⟩ [puˈʎastɾə j] | [Wheeler 2005](#src-wheeler2005), [Bonet 1998](#src-bonet_lloret1998) |
| `CA_HIATUS_GLIDE_U` | `[aeiouəɛɔɐ]$` | `^u(?=.)` | right [w] | ⟨beure un⟩ [ˈbɛwɾə wn] | [Wheeler 2005](#src-wheeler2005), [Bonet 1998](#src-bonet_lloret1998) |
| `CA_CLITIC_GLIDE_I_BEFORE_VOWEL` | `^i$` | `^[ˈˌ]?[aeiouəɛɔɐ]` | left [j] | ⟨hi havia⟩ [j əˈβiə] | [Wheeler 2005](#src-wheeler2005), [Bonet 1998](#src-bonet_lloret1998), IEC 2016 |
| `CA_QUE_ELISION` | `^kə$` | `^[ˈˌ]?[aeiouəɛɔɐ]` | left [k] | ⟨que havien⟩ [k əˈβiən] | [Wheeler 2005](#src-wheeler2005), [Bonet 1998](#src-bonet_lloret1998), IEC 2016 |
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "ca-x-nord")`. They are engine output, not reference transcriptions.

No example words are chosen for this page yet.
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

No downstream repository of the TigreGotico organisation covers this spec. The [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons) package ships no lexicon for it.
<!-- atlas:related end -->

---
[← North-Western Catalan](ca-x-occident.md) · [Home](../index.md) · [Northern Najdi Arabic →](ars-SA-x-shamali.md)
