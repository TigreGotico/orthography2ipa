# Egyptian Arabic (Cairene) (`arz-EG`)

<!-- agent-hint
covers: what the `arz-EG` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/arz-EG.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/ar-x-mashriqi.md`, `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
Egyptian Arabic (Cairene) is a Central Semitic language, written in the Arabic script. Its code names Egypt. The `arz-EG` spec is at the research tier. It cites 6 sources and has 4 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `arz-EG` |
| Aliases | `ar-EG`, `arz` |
| ISO 639-3 | [arz](https://iso639-3.sil.org/code/arz), Egyptian Arabic |
| Glottolog | [egyp1253](https://glottolog.org/resource/languoid/id/egyp1253), Egyptian Arabic |
| Wikidata | [Q29919](https://www.wikidata.org/wiki/Q29919) |
| Wikipedia | [Egyptian Arabic](https://en.wikipedia.org/wiki/Egyptian_Arabic) |
| Family | [Afro-Asiatic](by-family.md#afro-asiatic) > [Semitic > Central Semitic](by-family.md#afro-asiatic--semitic--central-semitic) |
| Region | [Africa](by-region.md#africa) > [Egypt](by-region.md#egypt) |
| Script | [Arabic](by-script.md#arabic) (abjad) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Attested | from 1400, living |
| Parent | [Proto-Mashriqi Arabic](ar-x-mashriqi.md) `ar-x-mashriqi` |
| Child lects | 3, see [Related lects](#related-lects) |
| Explorer | [`arz-EG` in the data explorer](https://tigregotico.github.io/orthography2ipa/#arz-EG) |
| Spec file | [`arz-EG.json`](../../orthography2ipa/data/arz-EG.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> Egyptian Arabic, Cairene (مصري, the prestige urban koine and most widely understood Arabic dialect via film/TV).

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. It cites 6 works, from 1956 to 2026. 1 of them is a Wikipedia article. [Sources](#sources) lists them. The spec file writes 210 of the 330 spellings of its letter table and takes the other 120 from [Proto-Mashriqi Arabic](ar-x-mashriqi.md) `ar-x-mashriqi`.

The [spec file](../../orthography2ipa/data/arz-EG.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

These specs name `arz-EG` as their parent. They are sorted by country, and a lect with no recorded country comes last.

- [Saʿīdi Arabic (Upper Egyptian)](aec-EG.md) `aec-EG`: Egypt, research tier
- [Eastern Fayyum Arabic](https://tigregotico.github.io/orthography2ipa/#arz-EG-x-fayyum) `arz-EG-x-fayyum`: Egypt, stub tier
- [Eastern Egyptian Bedawi Arabic](avl-EG.md) `avl-EG`: Egypt, research tier
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 6 works. 1 of them have a DOI or a URL. The spec file holds a note on what 5 of them support.

1. <a id="src-watson2002"></a>Watson, J.C.E. (2002). *The Phonology and Morphology of Arabic*. Oxford University Press.
2. <a id="src-mitchell1956"></a>Mitchell, T.F. (1956). *An Introduction to Egyptian Colloquial Arabic*. Oxford University Press.
3. <a id="src-badawi-hinds1986"></a>Badawi, E.S. & Hinds, M. (1986). *A Dictionary of Egyptian Arabic*. Librairie du Liban.
4. <a id="src-abdelmassih1979"></a>Abdel-Massih, E. T., Abdel-Malek, Z. N. and Badawi, E.-S. M. (1979). *A Comprehensive Study of Egyptian Arabic, vol. 3: A Reference Grammar of Egyptian Arabic (preliminary edition)*. Center for Near Eastern and North African Studies, University of Michigan, Ann Arbor. Cited: 83.
5. <a id="src-holes2004"></a>Holes, C. (2004). *Modern Arabic: Structures, Functions, and Varieties*. Georgetown University Press.
6. <a id="src-egyptian_arabic_phonology_wiki"></a>Wikipedia contributors (2026). *Egyptian Arabic phonology*. Wikipedia. [en.wikipedia.org](https://en.wikipedia.org/wiki/Egyptian_Arabic_phonology)
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

Every row of the board that scores this spec. PER is the phoneme error rate against the dataset. A gold row is human work, a silver row is a language model's label, and a generated row is the output of another tool. Only a row marked as gating can promote or block the spec. The [dataset catalogue](../evaluation/datasets.md) describes each set.

| Dataset | Row tag | Class | Provenance | Licence | Words | PER | Gates |
|:--|:--|:--|:--|:--|--:|--:|:--|
| `primary_sources` | `arz-EG` | gold | expert-human | Apache-2.0 (this repository). Each row quotes and cites a published example. | 18 | 0.2267 | no |
| `wikipron` ([CUNY-CL/wikipron](https://github.com/CUNY-CL/wikipron)) | `arz-EG` | gold | crowd-scraped | Wiktionary terms: CC BY-SA and GFDL | 590 | 0.3228 | yes |
| `arabic_tts` | `arz-EG` | silver | llm-corrected | Apache-2.0 (this repository) | 20 | 0.1039 | no |
| `gold20_arabic` ([TigreGotico/arabic-dialects-gold20](https://huggingface.co/datasets/TigreGotico/arabic-dialects-gold20)) | `arz-EG` | silver | llm-corrected | CC BY 4.0 | 20 | 0.1015 | no |
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 46 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Alveolar | Postalveolar | Palatal | Velar | Uvular | Pharyngeal | Glottal |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b p |  | d dˤ t tˤ |  |  | k ɡ | q |  | ʔ |
| Nasal | m |  | n |  |  | ŋ |  |  |  |
| Trill |  |  | r |  |  |  |  |  |  |
| Fricative |  | f v | s sˤ z zˤ | ʃ ʒ |  | x ɣ |  | ħ ʕ | h |
| Approximant |  |  |  |  | j |  |  |  |  |
| Lateral approximant |  |  | l ɫ |  |  |  |  |  |  |

| Vowels | Front | Back |
|:--|:-:|:-:|
| Close | i iː | u uː |
| Near-close | ɪ ɪː | ʊ ʊː |
| Close-mid | eː | oː |
| Near-open | æ |  |
| Open | a aː | ɑ ɑː |

Sequences that the spec writes as one unit: [w].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨ء⟩ | [ʔ] |  |
| ⟨آ⟩ | [ʔaː] |  |
| ⟨أ⟩ | [ʔa] | before vowel [ʔ] · default [ʔa] · word final [ʔ] · word initial [ʔa] |
| ⟨أَ⟩ | [ʔa] |  |
| ⟨أُ⟩ | [ʔu] |  |
| ⟨أُو⟩ | [ʔuː] |  |
| ⟨أْ⟩ | [ʔ] |  |
| ⟨ؤ⟩ | [ʔ] |  |
| ⟨إ⟩ | [ʔi] | before vowel [ʔ] · default [ʔi] |
| ⟨إِ⟩ | [ʔi] |  |
| ⟨إِي⟩ | [ʔiː] |  |
| ⟨إْ⟩ | [ʔ] |  |
| ⟨ئ⟩ | [ʔ] |  |
| ⟨ا⟩ | [ʔ] [aː] | default [aː] [ʔ] · word initial [ʔ] [aː] |
| ⟨ال⟩ | [il] |  |
| ⟨الء⟩ | [ilʔ] |  |
| ⟨الآ⟩ | [ilʔaː] |  |
| ⟨الأ⟩ | [ilʔ] |  |
| ⟨الؤ⟩ | [ilʔ] |  |
| ⟨الإ⟩ | [ilʔ] |  |
| ⟨الئ⟩ | [ilʔ] |  |
| ⟨التت⟩ | [itt] |  |
| ⟨الثث⟩ | [itt] [iss] |  |
| ⟨الح⟩ | [ilħ] |  |
| ⟨الخ⟩ | [ilx] |  |
| ⟨الدد⟩ | [idd] |  |
| ⟨الذذ⟩ | [idd] [izz] |  |
| ⟨الرر⟩ | [irr] |  |
| ⟨الزز⟩ | [izz] |  |
| ⟨السس⟩ | [iss] |  |
| ⟨الشش⟩ | [iʃʃ] |  |
| ⟨الصص⟩ | [isˤsˤ] |  |
| ⟨الضض⟩ | [idˤdˤ] |  |
| ⟨الطط⟩ | [itˤtˤ] |  |
| ⟨الظظ⟩ | [idˤdˤ] [izˤzˤ] |  |
| ⟨الع⟩ | [ilʕ] |  |
| ⟨الغ⟩ | [ilɣ] |  |
| ⟨اللل⟩ | [ill] |  |
| ⟨اللله⟩ | [allaːh] |  |
| ⟨الله⟩ | [allaːh] |  |
| ⟨النن⟩ | [inn] |  |
| ⟨اله⟩ | [ilh] |  |
| ⟨الْء⟩ | [ilʔ] |  |
| ⟨الْآ⟩ | [ilʔaː] |  |
| ⟨الْأ⟩ | [ilʔ] |  |
| ⟨الْؤ⟩ | [ilʔ] |  |
| ⟨الْإ⟩ | [ilʔ] |  |
| ⟨الْئ⟩ | [ilʔ] |  |
| ⟨الْح⟩ | [ilħ] |  |
| ⟨الْخ⟩ | [ilx] |  |
| ⟨الْع⟩ | [ilʕ] |  |
| ⟨الْغ⟩ | [ilɣ] |  |
| ⟨الْه⟩ | [ilh] |  |
| ⟨اً⟩ | [an] |  |
| ⟨اَ⟩ | [a] |  |
| ⟨اَل⟩ | [il] |  |
| ⟨اَلء⟩ | [ilʔ] |  |
| ⟨اَلآ⟩ | [ilʔaː] |  |
| ⟨اَلأ⟩ | [ilʔ] |  |
| ⟨اَلؤ⟩ | [ilʔ] |  |
| ⟨اَلإ⟩ | [ilʔ] |  |
| ⟨اَلئ⟩ | [ilʔ] |  |
| ⟨اَلتت⟩ | [itt] |  |
| ⟨اَلثث⟩ | [itt] [iss] |  |
| ⟨اَلح⟩ | [ilħ] |  |
| ⟨اَلخ⟩ | [ilx] |  |
| ⟨اَلدد⟩ | [idd] |  |
| ⟨اَلذذ⟩ | [idd] [izz] |  |
| ⟨اَلرر⟩ | [irr] |  |
| ⟨اَلزز⟩ | [izz] |  |
| ⟨اَلسس⟩ | [iss] |  |
| ⟨اَلشش⟩ | [iʃʃ] |  |
| ⟨اَلصص⟩ | [isˤsˤ] |  |
| ⟨اَلضض⟩ | [idˤdˤ] |  |
| ⟨اَلطط⟩ | [itˤtˤ] |  |
| ⟨اَلظظ⟩ | [idˤdˤ] [izˤzˤ] |  |
| ⟨اَلع⟩ | [ilʕ] |  |
| ⟨اَلغ⟩ | [ilɣ] |  |
| ⟨اَللل⟩ | [ill] |  |
| ⟨اَلنن⟩ | [inn] |  |
| ⟨اَله⟩ | [ilh] |  |
| ⟨اَلْء⟩ | [ilʔ] |  |
| ⟨اَلْآ⟩ | [ilʔaː] |  |
| ⟨اَلْأ⟩ | [ilʔ] |  |
| ⟨اَلْؤ⟩ | [ilʔ] |  |
| ⟨اَلْإ⟩ | [ilʔ] |  |
| ⟨اَلْئ⟩ | [ilʔ] |  |
| ⟨اَلْح⟩ | [ilħ] |  |
| ⟨اَلْخ⟩ | [ilx] |  |
| ⟨اَلْع⟩ | [ilʕ] |  |
| ⟨اَلْغ⟩ | [ilɣ] |  |
| ⟨اَلْه⟩ | [ilh] |  |
| ⟨اِل⟩ | [il] |  |
| ⟨اِلء⟩ | [ilʔ] |  |
| ⟨اِلآ⟩ | [ilʔaː] |  |
| ⟨اِلأ⟩ | [ilʔ] |  |
| ⟨اِلؤ⟩ | [ilʔ] |  |
| ⟨اِلإ⟩ | [ilʔ] |  |
| ⟨اِلئ⟩ | [ilʔ] |  |
| ⟨اِلتت⟩ | [itt] |  |
| ⟨اِلثث⟩ | [itt] [iss] |  |
| ⟨اِلح⟩ | [ilħ] |  |
| ⟨اِلخ⟩ | [ilx] |  |
| ⟨اِلدد⟩ | [idd] |  |
| ⟨اِلذذ⟩ | [idd] [izz] |  |
| ⟨اِلرر⟩ | [irr] |  |
| ⟨اِلزز⟩ | [izz] |  |
| ⟨اِلسس⟩ | [iss] |  |
| ⟨اِلشش⟩ | [iʃʃ] |  |
| ⟨اِلصص⟩ | [isˤsˤ] |  |
| ⟨اِلضض⟩ | [idˤdˤ] |  |
| ⟨اِلطط⟩ | [itˤtˤ] |  |
| ⟨اِلظظ⟩ | [idˤdˤ] [izˤzˤ] |  |
| ⟨اِلع⟩ | [ilʕ] |  |
| ⟨اِلغ⟩ | [ilɣ] |  |
| ⟨اِللل⟩ | [ill] |  |
| ⟨اِلنن⟩ | [inn] |  |
| ⟨اِله⟩ | [ilh] |  |
| ⟨اِلْء⟩ | [ilʔ] |  |
| ⟨اِلْآ⟩ | [ilʔaː] |  |
| ⟨اِلْأ⟩ | [ilʔ] |  |
| ⟨اِلْؤ⟩ | [ilʔ] |  |
| ⟨اِلْإ⟩ | [ilʔ] |  |
| ⟨اِلْئ⟩ | [ilʔ] |  |
| ⟨اِلْح⟩ | [ilħ] |  |
| ⟨اِلْخ⟩ | [ilx] |  |
| ⟨اِلْع⟩ | [ilʕ] |  |
| ⟨اِلْغ⟩ | [ilɣ] |  |
| ⟨اِلْه⟩ | [ilh] |  |
| ⟨ب⟩ | [b] |  |
| ⟨بِال⟩ | [bil] |  |
| ⟨بِالتت⟩ | [bitt] |  |
| ⟨بِالثث⟩ | [bitt] [biss] |  |
| ⟨بِالدد⟩ | [bidd] |  |
| ⟨بِالذذ⟩ | [bidd] [bizz] |  |
| ⟨بِالرر⟩ | [birr] |  |
| ⟨بِالزز⟩ | [bizz] |  |
| ⟨بِالسس⟩ | [biss] |  |
| ⟨بِالشش⟩ | [biʃʃ] |  |
| ⟨بِالصص⟩ | [bisˤsˤ] |  |
| ⟨بِالضض⟩ | [bidˤdˤ] |  |
| ⟨بِالطط⟩ | [bitˤtˤ] |  |
| ⟨بِالظظ⟩ | [bidˤdˤ] [bizˤzˤ] |  |
| ⟨بِاللل⟩ | [bill] |  |
| ⟨بِالنن⟩ | [binn] |  |
| ⟨بِٱ⟩ | [bi] |  |
| ⟨ة⟩ | [a] [at] | after vowel ∅ · default [a] [at] |
| ⟨ةً⟩ | [tan] |  |
| ⟨ةٌ⟩ | [tun] |  |
| ⟨ةٍ⟩ | [tin] |  |
| ⟨ةَ⟩ | [ta] |  |
| ⟨ةُ⟩ | [tu] |  |
| ⟨ةِ⟩ | [ti] |  |
| ⟨ت⟩ | [t] |  |
| ⟨ث⟩ | [t] [s] |  |
| ⟨ج⟩ | [ɡ] |  |
| ⟨ح⟩ | [ħ] |  |
| ⟨خ⟩ | [x] |  |
| ⟨د⟩ | [d] |  |
| ⟨ذ⟩ | [d] [z] |  |
| ⟨ر⟩ | [r] |  |
| ⟨ز⟩ | [z] |  |
| ⟨س⟩ | [s] |  |
| ⟨ش⟩ | [ʃ] |  |
| ⟨ص⟩ | [sˤ] |  |
| ⟨ض⟩ | [dˤ] |  |
| ⟨ط⟩ | [tˤ] |  |
| ⟨ظ⟩ | [dˤ] [zˤ] |  |
| ⟨ع⟩ | [ʕ] |  |
| ⟨غ⟩ | [ɣ] |  |
| ⟨ـ⟩ | ∅ |  |
| ⟨ف⟩ | [f] |  |
| ⟨فَال⟩ | [fal] |  |
| ⟨فَالتت⟩ | [fatt] |  |
| ⟨فَالثث⟩ | [fatt] [fass] |  |
| ⟨فَالدد⟩ | [fadd] |  |
| ⟨فَالذذ⟩ | [fadd] [fazz] |  |
| ⟨فَالرر⟩ | [farr] |  |
| ⟨فَالزز⟩ | [fazz] |  |
| ⟨فَالسس⟩ | [fass] |  |
| ⟨فَالشش⟩ | [faʃʃ] |  |
| ⟨فَالصص⟩ | [fasˤsˤ] |  |
| ⟨فَالضض⟩ | [fadˤdˤ] |  |
| ⟨فَالطط⟩ | [fatˤtˤ] |  |
| ⟨فَالظظ⟩ | [fadˤdˤ] [fazˤzˤ] |  |
| ⟨فَاللل⟩ | [fall] |  |
| ⟨فَالنن⟩ | [fann] |  |
| ⟨فَٱ⟩ | [fa] |  |
| ⟨ق⟩ | [ʔ] [ɡ] [q] |  |
| ⟨ك⟩ | [k] |  |
| ⟨كَال⟩ | [kal] |  |
| ⟨كَالتت⟩ | [katt] |  |
| ⟨كَالثث⟩ | [katt] [kass] |  |
| ⟨كَالدد⟩ | [kadd] |  |
| ⟨كَالذذ⟩ | [kadd] [kazz] |  |
| ⟨كَالرر⟩ | [karr] |  |
| ⟨كَالزز⟩ | [kazz] |  |
| ⟨كَالسس⟩ | [kass] |  |
| ⟨كَالشش⟩ | [kaʃʃ] |  |
| ⟨كَالصص⟩ | [kasˤsˤ] |  |
| ⟨كَالضض⟩ | [kadˤdˤ] |  |
| ⟨كَالطط⟩ | [katˤtˤ] |  |
| ⟨كَالظظ⟩ | [kadˤdˤ] [kazˤzˤ] |  |
| ⟨كَاللل⟩ | [kall] |  |
| ⟨كَالنن⟩ | [kann] |  |
| ⟨كَٱ⟩ | [ka] |  |
| ⟨ل⟩ | [l] |  |
| ⟨لِل⟩ | [lil] |  |
| ⟨لِلتت⟩ | [litt] |  |
| ⟨لِلثث⟩ | [litt] [liss] |  |
| ⟨لِلدد⟩ | [lidd] |  |
| ⟨لِلذذ⟩ | [lidd] [lizz] |  |
| ⟨لِلرر⟩ | [lirr] |  |
| ⟨لِلزز⟩ | [lizz] |  |
| ⟨لِلسس⟩ | [liss] |  |
| ⟨لِلشش⟩ | [liʃʃ] |  |
| ⟨لِلصص⟩ | [lisˤsˤ] |  |
| ⟨لِلضض⟩ | [lidˤdˤ] |  |
| ⟨لِلطط⟩ | [litˤtˤ] |  |
| ⟨لِلظظ⟩ | [lidˤdˤ] [lizˤzˤ] |  |
| ⟨لِللل⟩ | [lill] |  |
| ⟨لِلنن⟩ | [linn] |  |
| ⟨م⟩ | [m] |  |
| ⟨ن⟩ | [n] |  |
| ⟨ه⟩ | [h] |  |
| ⟨و⟩ | [w] [uː] | after consonant [uː] [oː] [w] · after vowel [w] · default [w] [uː] · word initial [w] |
| ⟨وة⟩ | [wa] [wat] |  |
| ⟨وو⟩ | [ww] |  |
| ⟨وي⟩ | [wiː] [weː] [uːj] |  |
| ⟨وية⟩ | [uːja] [wja] |  |
| ⟨وَ⟩ | [wa] |  |
| ⟨وَا⟩ | [waː] |  |
| ⟨وَال⟩ | [wal] |  |
| ⟨وَالتت⟩ | [watt] |  |
| ⟨وَالثث⟩ | [watt] [wass] |  |
| ⟨وَالدد⟩ | [wadd] |  |
| ⟨وَالذذ⟩ | [wadd] [wazz] |  |
| ⟨وَالرر⟩ | [warr] |  |
| ⟨وَالزز⟩ | [wazz] |  |
| ⟨وَالسس⟩ | [wass] |  |
| ⟨وَالشش⟩ | [waʃʃ] |  |
| ⟨وَالصص⟩ | [wasˤsˤ] |  |
| ⟨وَالضض⟩ | [wadˤdˤ] |  |
| ⟨وَالطط⟩ | [watˤtˤ] |  |
| ⟨وَالظظ⟩ | [wadˤdˤ] [wazˤzˤ] |  |
| ⟨وَاللل⟩ | [wall] |  |
| ⟨وَالنن⟩ | [wann] |  |
| ⟨وَٱ⟩ | [wa] |  |
| ⟨وُ⟩ | [wu] |  |
| ⟨وِال⟩ | [wil] |  |
| ⟨وِالتت⟩ | [witt] |  |
| ⟨وِالثث⟩ | [witt] [wiss] |  |
| ⟨وِالدد⟩ | [widd] |  |
| ⟨وِالذذ⟩ | [widd] [wizz] |  |
| ⟨وِالرر⟩ | [wirr] |  |
| ⟨وِالزز⟩ | [wizz] |  |
| ⟨وِالسس⟩ | [wiss] |  |
| ⟨وِالشش⟩ | [wiʃʃ] |  |
| ⟨وِالصص⟩ | [wisˤsˤ] |  |
| ⟨وِالضض⟩ | [widˤdˤ] |  |
| ⟨وِالطط⟩ | [witˤtˤ] |  |
| ⟨وِالظظ⟩ | [widˤdˤ] [wizˤzˤ] |  |
| ⟨وِاللل⟩ | [will] |  |
| ⟨وِالنن⟩ | [winn] |  |
| ⟨وِٱ⟩ | [wi] |  |
| ⟨ى⟩ | [aː] |  |
| ⟨ىً⟩ | [an] |  |
| ⟨ي⟩ | [j] [iː] | after consonant [iː] [eː] [j] · after vowel [j] · default [j] [iː] · word initial [j] |
| ⟨ية⟩ | [ja] [jat] |  |
| ⟨يو⟩ | [juː] [joː] [iːw] |  |
| ⟨يوة⟩ | [iːwa] [eːwa] [jwa] |  |
| ⟨يي⟩ | [jj] |  |
| ⟨يَ⟩ | [ja] |  |
| ⟨يَا⟩ | [jaː] |  |
| ⟨يِ⟩ | [ji] |  |
| ⟨ً⟩ | [an] |  |
| ⟨ًا⟩ | [an] |  |
| ⟨ًى⟩ | [an] |  |
| ⟨ٌ⟩ | [un] |  |
| ⟨ٍ⟩ | [in] |  |
| ⟨َ⟩ | [a] |  |
| ⟨َا⟩ | [aː] |  |
| ⟨َاي⟩ | [aːj] |  |
| ⟨َة⟩ | [a] | before vowel [at] · default [a] |
| ⟨َو⟩ | [aw] |  |
| ⟨َوو⟩ | [aww] |  |
| ⟨َوَ⟩ | [awa] |  |
| ⟨َوَا⟩ | [awaː] |  |
| ⟨َوُ⟩ | [awu] |  |
| ⟨َوِ⟩ | [awi] |  |
| ⟨َوِيي⟩ | [awijj] |  |
| ⟨َى⟩ | [aː] |  |
| ⟨َي⟩ | [aj] |  |
| ⟨َيي⟩ | [ajj] |  |
| ⟨َيَ⟩ | [aja] |  |
| ⟨َيَا⟩ | [ajaː] |  |
| ⟨َيُ⟩ | [aju] |  |
| ⟨َيِ⟩ | [aji] |  |
| ⟨َيِيي⟩ | [ajijj] |  |
| ⟨َٰ⟩ | [aː] |  |
| ⟨ُ⟩ | [u] |  |
| ⟨ُو⟩ | [uː] |  |
| ⟨ُوا⟩ | [uː] |  |
| ⟨ُوو⟩ | [uww] |  |
| ⟨ُوي⟩ | [uːj] |  |
| ⟨ُوَ⟩ | [uwa] |  |
| ⟨ُوَا⟩ | [uwaː] |  |
| ⟨ِ⟩ | [i] |  |
| ⟨ِي⟩ | [iː] |  |
| ⟨ِيي⟩ | [ijj] |  |
| ⟨ِيَ⟩ | [ija] |  |
| ⟨ِيَا⟩ | [ijaː] |  |
| ⟨ّ⟩ | [ː] |  |
| ⟨ْ⟩ | ∅ |  |
| ⟨ْو⟩ | [w] |  |
| ⟨ْي⟩ | [j] |  |
| ⟨ٰ⟩ | [aː] |  |
| ⟨ٱ⟩ | ∅ | default ∅ |
| ⟨ٱل⟩ | [al] |  |
| ⟨ٱَ⟩ | [a] | default [a] |
| ⟨ٱُ⟩ | [u] | default [u] |
| ⟨ٱِ⟩ | [i] | default [i] |
| ⟨ٲ⟩ | [ʔa] |  |
| ⟨پ⟩ | [p] |  |
| ⟨چ⟩ | [ʒ] |  |
| ⟨ڤ⟩ | [v] |  |
| ⟨ک⟩ | [k] |  |
| ⟨ڪ⟩ | [k] |  |
| ⟨ھ⟩ | [h] |  |
| ⟨ی⟩ | [j] [iː] |  |

Stress falls on the antepenult by default. Stress is sensitive to syllable weight.

Whole-word exceptions (5): ⟨اللله⟩ [alˈlaːh], ⟨الللَه⟩ [alˈlaːh], ⟨الللَٰه⟩ [alˈlaːh], ⟨الللٰه⟩ [alˈlaːh], ⟨ثَانْيَة⟩ [sanja].
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 63 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

| Rule | Change | Example | Cited |
|:--|:--|:--|:--|
| `AR_GLIDE_YA_BEFORE_VOWEL` | /iː/ → [ij], before a vowel, spelled ⟨ِي⟩, with more context in the spec | ⟨أَتْشِيُوت⟩ [ʔatʃijuːt] | - |
| `AR_GLIDE_WAW_BEFORE_VOWEL` | /uː/ → [uw], before a vowel, spelled ⟨ُو⟩, with more context in the spec | ⟨أَحُوَل⟩ [ʔaħuwal] | - |
| `AR_GLIDE_YA_BEFORE_ITS_VOWEL` | /iː/ → [ij], before [aː] | ⟨قِياس⟩ [qijaːs] | - |
| `AR_GLIDE_YA_BEFORE_ALIF_TANWIN` | /iː/ → [ij], before ⟨اً⟩ | ⟨ثَانِياً⟩ [θaːnijan] | - |
| `AR_GLIDE_YA_BEFORE_ARTICLE_KEY` | /iː/ → [ij], spelled ⟨ِي⟩, before ⟨ال⟩ ⟨الء⟩ ⟨الآ⟩ ⟨الأ⟩ ⟨الؤ⟩ ⟨الإ⟩ ⟨الئ⟩ ⟨التت⟩ and 108 more | - | - |
| `AR_SUN_ARTICLE` | /il/ → [i], word-initially, spelled ⟨ال⟩, before ⟨ت⟩ ⟨ث⟩ ⟨د⟩ ⟨ذ⟩ ⟨ر⟩ ⟨ز⟩ ⟨س⟩ ⟨ش⟩ and 1 more, with more context in the spec | - | [Abdel-Massih 1979](#src-abdelmassih1979) |
| `AR_SUN_ARTICLE_EMPHATIC` | /il/ → [i], word-initially, spelled ⟨ال⟩, before ⟨ص⟩ ⟨ض⟩ ⟨ط⟩ ⟨ظ⟩, with more context in the spec | - | [Abdel-Massih 1979](#src-abdelmassih1979) |
| `AR_SUN_GEMINATE_TA` | insert [t] after /t/, spelled ⟨ت⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_THA` | insert [t] after /t/, spelled ⟨ث⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_DAL` | insert [d] after /d/, spelled ⟨د⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_DHAL` | insert [d] after /d/, spelled ⟨ذ⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_RA` | insert [r] after /r/, spelled ⟨ر⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_ZAY` | insert [z] after /z/, spelled ⟨ز⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_SIN` | insert [s] after /s/, spelled ⟨س⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_SHIN` | insert [ʃ] after /ʃ/, spelled ⟨ش⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_SAD` | insert [sˤ] after /sˤ/, spelled ⟨ص⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_DAD` | insert [dˤ] after /dˤ/, spelled ⟨ض⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_TAH` | insert [tˤ] after /tˤ/, spelled ⟨ط⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_ZAH` | insert [dˤ] after /dˤ/, spelled ⟨ظ⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_NUN` | insert [n] after /n/, spelled ⟨ن⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_WASL_EPENTHESIS` | /ʔ/ → [ʔi], word-initially, before a consonant | ⟨اسْأَل⟩ [ʔisʔal] | Ryding 2005 |
| `AR_WASL_ALIF_AFTER_FA_EMPHATIC` | /aː/ → [ɑ], before [sˤ] [dˤ] [ðˤ] [zˤ] [ɮˤ], spelled ⟨َا⟩, after ⟨ف⟩, with more context in the spec | - | - |
| `AR_WASL_ALIF_AFTER_FA_DERIVED` | /aː/ → [a], spelled ⟨َا⟩, after ⟨ف⟩, with more context in the spec | - | Wright 1896 |
| `AR_WASL_ALIF_AFTER_FA_DERIVED_EMPHATIC_T` | /aː/ → [a], before [sˤ] [dˤ] [ðˤ] [zˤ] [ɮˤ], spelled ⟨َا⟩, after ⟨ف⟩, with more context in the spec | ⟨وَاسْطَة⟩ [waːstˤa] | - |
| `AR_WASL_ALIF_AFTER_FA_FORM_VII` | /aː/ → [a], before [n], spelled ⟨َا⟩, after ⟨ف⟩, with more context in the spec | - | Wright 1896 |
| `AR_WASL_ALIF_AFTER_FA_ISM` | /aː/ → [a], before [s], spelled ⟨َا⟩, after ⟨ف⟩, with more context in the spec | - | Wright 1896 |
| `AR_WASL_ALIF_AFTER_FA_IBN` | /aː/ → [a], before [b] [θ], spelled ⟨َا⟩, after ⟨ف⟩, with more context in the spec | - | Wright 1896 |
| `AR_EMPHASIS_SPREAD_A_AFTER` | /a/ → [ɑ], after an emphatic consonant | - | [Watson 2002](#src-watson2002), Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_A_BEFORE` | /a/ → [ɑ], before an emphatic consonant | - | [Watson 2002](#src-watson2002), Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_AA_AFTER` | /aː/ → [ɑː], after an emphatic consonant | - | [Watson 2002](#src-watson2002), Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_AA_BEFORE` | /aː/ → [ɑː], before an emphatic consonant | - | [Watson 2002](#src-watson2002), Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_I_AFTER` | /i/ → [ɪ], after an emphatic consonant | - | [Watson 2002](#src-watson2002), Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_I_BEFORE` | /i/ → [ɪ], before an emphatic consonant | - | [Watson 2002](#src-watson2002), Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_II_AFTER` | /iː/ → [ɪː], after an emphatic consonant | - | [Watson 2002](#src-watson2002), Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_II_BEFORE` | /iː/ → [ɪː], before an emphatic consonant | - | [Watson 2002](#src-watson2002), Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_U_AFTER` | /u/ → [ʊ], after an emphatic consonant | - | [Watson 2002](#src-watson2002), Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_U_BEFORE` | /u/ → [ʊ], before an emphatic consonant | - | [Watson 2002](#src-watson2002), Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_UU_AFTER` | /uː/ → [ʊː], after an emphatic consonant | - | [Watson 2002](#src-watson2002), Davis 1995, Card 1983 |
| `AR_EMPHASIS_SPREAD_UU_BEFORE` | /uː/ → [ʊː], before an emphatic consonant | - | [Watson 2002](#src-watson2002), Davis 1995, Card 1983 |
| `AR_WASL_ALIF_AFTER_WA_DERIVED` | /waː/ → [wa], word-initially, with more context in the spec | - | Wright 1896 |
| `AR_WASL_ALIF_AFTER_WA_DERIVED_EMPHATIC_T` | /waː/ → [wa], word-initially, before [sˤ] [dˤ] [ðˤ] [zˤ] [ɮˤ], with more context in the spec | ⟨وَاسْطَة⟩ [waːstˤa] | - |
| `AR_WASL_ALIF_AFTER_WA_FORM_VII` | /waː/ → [wa], word-initially, before [n], with more context in the spec | - | Wright 1896 |
| `AR_WASL_ALIF_AFTER_WA_ISM` | /waː/ → [wa], word-initially, before [s], with more context in the spec | - | Wright 1896 |
| `AR_WASL_ALIF_AFTER_WA_IBN` | /waː/ → [wa], word-initially, before [b] [θ], with more context in the spec | - | Wright 1896 |
| `AR_ALIF_AL_FARIQA` | /aː/ → ∅, word-finally, spelled ⟨ا⟩, after ⟨ْ⟩ | - | Wright 1896 |
| `AR_EMPH_BACK_A_AFTER` | /a/ → [ɑ], after [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002), [Abdel-Massih 1979](#src-abdelmassih1979), Gairdner 1925 |
| `AR_EMPH_BACK_A_BEFORE` | /a/ → [ɑ], before [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002), [Abdel-Massih 1979](#src-abdelmassih1979), Gairdner 1925 |
| `AR_EMPH_BACK_AA_AFTER` | /aː/ → [ɑː], after [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002), [Abdel-Massih 1979](#src-abdelmassih1979), Gairdner 1925 |
| `AR_EMPH_BACK_AA_BEFORE` | /aː/ → [ɑː], before [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002), [Abdel-Massih 1979](#src-abdelmassih1979), Gairdner 1925 |
| `AR_EMPH_BACK_AL_AFTER` | /al/ → [ɑl], after [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002), [Abdel-Massih 1979](#src-abdelmassih1979), Gairdner 1925 |
| `AR_GLIDE_YA_BEFORE_GEMINATE` | /iː/ → [ij], before [iː] | ⟨مِصْرِيّ⟩ [misˤrijj] | Ryding 2005 |
| `AR_GLIDE_YA_GEMINATE_COPY` | /iː/ → [j], after [iː], spelled ⟨ي⟩ | ⟨مِصْرِيّ⟩ [misˤrijj] | Ryding 2005 |
| `AR_GLIDE_YA_CONSONANTAL` | /iː/ → [ij], before [j] [ja] [ji] [ju] [jaː] [jiː] [juː] | ⟨ـِيّ⟩ [-ijj] | [Watson 2002](#src-watson2002), Ryding 2005 |
| `AR_GLIDE_YA_BEFORE_VOWELLED_YA` | /iː/ → [ij], before ⟨ِي⟩ | - | - |
| `AR_LONG_I_AFTER_VOWELLED_GLIDE` | /j/ → [ː], after [ji] [wi], spelled ⟨ي⟩ | ⟨طَوِيل⟩ [tˤawiːl] | - |
| `AR_LONG_U_AFTER_VOWELLED_GLIDE` | /w/ → [ː], after [ju] [wu], spelled ⟨و⟩ | ⟨دَاوُود⟩ [daːwuːd] | - |
| `AR_GLIDE_WAW_CONSONANTAL` | /uː/ → [uw], before [w] [wa] [wi] [wu] [waː] [wiː] [wuː] | ⟨أُبُوَّة⟩ [ʔubuwwa] | - |
| `AR_EG_EMPH_BACK_A_AFTER` | /a/ → [ɑ], after [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002) |
| `AR_EG_EMPH_BACK_A_BEFORE` | /a/ → [ɑ], before [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002) |
| `AR_EG_EMPH_BACK_AA_AFTER` | /aː/ → [ɑː], after [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002) |
| `AR_EG_EMPH_BACK_AA_BEFORE` | /aː/ → [ɑː], before [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002) |
| `EG_MONO_AY` | /aj/ → [eː] | - | [Watson 2002](#src-watson2002), [Mitchell 1956](#src-mitchell1956), [Badawi 1986](#src-badawi-hinds1986) |
| `EG_MONO_AW` | /aw/ → [oː] | - | [Watson 2002](#src-watson2002), [Mitchell 1956](#src-mitchell1956) |

The spec applies 2 rules across a word boundary. The contexts are regular expressions on the IPA of the two words.

| Rule | End of word | Start of next word | Change | Example | Cited |
|:--|:--|:--|:--|:--|:--|
| `AR_HAMZAT_WASL_ARTICLE` | `[aiueoɑæə]ː?$` | `^[aɑ](?=[^aeiouɑɐæɪʊəɛɔː])` | right ∅ | - | Ryding 2005 |
| `EG_WASL_IL_ARTICLE` | `[aiueoɑæə]ː?$` | `^i(?=l\|[tdrzsʃʒnθð]ˈ?[tdrzsʃʒnθð]\|[tdszð]ˤ)` | right ∅ | - | [Abdel-Massih 1979](#src-abdelmassih1979) |
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "arz-EG")`. They are engine output, not reference transcriptions.

The next table sets the engine output against worked examples printed in a cited source, from the [primary-source gold](../evaluation/datasets.md#primary-source-gold-primary_sources). The rows are spread evenly over that set. The last column says whether the two transcriptions are the same string.

| Spelling | Printed in the source | Engine output | Source, page | Same |
|:--|:--|:--|:--|:--|
| سِمِين | simīn | [siˈmiːn] | Watson 2002, p. 9 | no |
| بَرَّة | baṛṛa | [ˈbarra] | Watson 2002, p. 9 | no |
| الْقُرْآن | il-qurʔān | [ilʔurˈʔaːn] | Watson 2002, p. 17 | no |
| قَرْن | qarn | [ˈʔarn] | Watson 2002, p. 17 | no |
| قَرْيَة | qarya | [ˈʔarja] | Watson 2002, p. 17 | no |
| صُبْيَان | ṣubyān | [sˤʊbˈjaːn] | Watson 2002, p. 274 | no |
| ضَرَب | ḍarab | [ˈdˤɑrab] | Watson 2002, p. 274 | no |
| رَبَط | rabaṭ | [ˈrabɑtˤ] | Watson 2002, p. 274 | no |
| أَبْيَض | abyaḍ | [ˈʔabjɑdˤ] | Watson 2002, p. 274 | no |
| بَصَلَة | baṣala | [ˈbɑsˤɑla] | Watson 2002, p. 274 | no |
| وَالله | waḷḷa | [ˈwallh] | Watson 2002, p. 274 | no |
| طِين | ṭīn | [ˈtˤɪːn] | Watson 2002, p. 274 | no |

Source: Watson, J.C.E. (2002). *The Phonology and Morphology of Arabic*. Oxford University Press (The Phonology of the World's Languages). DOI [10.1093/oso/9780199257591.001.0001](https://doi.org/10.1093/oso/9780199257591.001.0001)
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

| Repository | What it does with this spec |
|:--|:--|
| [arbtok](https://github.com/TigreGotico/arbtok) | Arabic text to IPA, with tashkeel restoration that knows the dialect. |
<!-- atlas:related end -->

---
[← Eastern Saudi (Sharqiyya) Arabic](afb-SA-x-sharqiya.md) · [Home](../index.md) · [Emilian–Romagnol →](eml.md)
