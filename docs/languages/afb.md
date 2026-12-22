# Proto-Gulf Arabic (`afb`)

<!-- agent-hint
covers: what the `afb` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/afb.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/ar-x-peninsul.md`, `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
Proto-Gulf Arabic is a Central Semitic language, written in the Arabic script. Glottolog places it in 9 countries. The `afb` spec is at the research tier. It cites 13 sources and has 3 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `afb` |
| Aliases | `ar-x-gulf` |
| ISO 639-3 | [afb](https://iso639-3.sil.org/code/afb), Gulf Arabic |
| Glottolog | [gulf1241](https://glottolog.org/resource/languoid/id/gulf1241), Gulf Arabic |
| Wikipedia | [Gulf Arabic](https://en.wikipedia.org/wiki/Gulf_Arabic) |
| Family | [Afro-Asiatic](by-family.md#afro-asiatic) > [Semitic > Central Semitic](by-family.md#afro-asiatic--semitic--central-semitic) |
| Region | [Eurasia](by-region.md#eurasia) > [Bahrain](by-region.md#bahrain), [Iran](by-region.md#iran), [Iraq](by-region.md#iraq), [Kuwait](by-region.md#kuwait), [Oman](by-region.md#oman), [Qatar](by-region.md#qatar), [Saudi Arabia](by-region.md#saudi-arabia), [United Arab Emirates](by-region.md#united-arab-emirates) and 1 more |
| Script | [Arabic](by-script.md#arabic) (abjad) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Attested | from 1400, living |
| Parent | [Proto-Peninsular Arabic](ar-x-peninsul.md) `ar-x-peninsul` |
| Child lects | 5, see [Related lects](#related-lects) |
| Explorer | [`afb` in the data explorer](https://tigregotico.github.io/orthography2ipa/#afb) |
| Spec file | [`afb.json`](../../orthography2ipa/data/afb.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> Proto-Gulf Arabic (Khaleeji), abstract ancestor node for Emirati (afb-AE), Bahraini (afb-BH), Kuwaiti (afb-KW) and Qatari (afb-QA), Omani (acx-OM) is genetically Peninsular and inherits ar-x-peninsul directly.

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. It cites 13 works, from 1970 to 2026. 2 of them are Wikipedia articles. [Sources](#sources) lists them. The spec file writes 52 of the 267 spellings of its letter table and takes the other 215 from [Proto-Peninsular Arabic](ar-x-peninsul.md) `ar-x-peninsul`.

The [spec file](../../orthography2ipa/data/afb.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

These specs name `afb` as their parent. They are sorted by country, and a lect with no recorded country comes last.

- [Bahraini Arabic](afb-BH.md) `afb-BH`: Bahrain, research tier
- [Kuwaiti Arabic](afb-KW.md) `afb-KW`: Kuwait, research tier
- [Qatari Arabic](afb-QA.md) `afb-QA`: Qatar, research tier
- [Eastern Saudi (Sharqiyya) Arabic](afb-SA-x-sharqiya.md) `afb-SA-x-sharqiya`: Saudi Arabia, research tier
- [Emirati Arabic](afb-AE.md) `afb-AE`: United Arab Emirates, research tier
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 13 works. 9 of them have a DOI or a URL. The spec file holds a note on what each work supports.

1. <a id="src-alrashed2025"></a>Alrashed, A. (2025). *The Phonemic Status of Affricates in Qassimi Arabic*. International Journal of Linguistics Studies 5(5). Cited: 24. [doi.org](https://doi.org/10.32996/ijls.2025.5.5.3)
2. <a id="src-alshammari2026"></a>Alshammari, K. K. (2026). *An Optimality-Theoretic Account of Velar Affrication in Northern Najdi Arabic*. Journal of Language Teaching and Research 17(4). Cited: 1333-1341. [doi.org](https://doi.org/10.17507/jltr.1704.19)
3. <a id="src-albalushi2016"></a>Al-Balushi, R. (2016). *Omani Arabic: More than a Dialect*. Macrolinguistics 4(1). Cited: 80-125. [macrolinguistics.nju.edu.cn](https://macrolinguistics.nju.edu.cn/23/17/c27354a467735/page.htm)
4. <a id="src-szreder_derrick2023"></a>Szreder, M. & Derrick, D. (2023). *Phonological conditioning of affricate variability in Emirati Arabic*. Journal of the International Phonetic Association. Cited: 54(1):146-164. [doi.org](https://doi.org/10.1017/S0025100323000166)
5. <a id="src-altaisan2019"></a>Al Taisan, Huda Ahmed (2019). *Uvulars Alternation in Hasawi Arabic: A Harmonic Serialism Approach*. International Journal of Cognitive and Language Sciences 13(9). [doi.org](https://doi.org/10.5281/zenodo.3461938)
6. <a id="src-holes1990"></a>Holes, Clive (1990). *Gulf Arabic*. Routledge (Croom Helm Descriptive Grammars).
7. <a id="src-qafisheh1977"></a>Qafisheh, Hamdi A. (1977). *A Short Reference Grammar of Gulf Arabic*. University of Arizona Press.
8. <a id="src-gulf_arabic_wiki"></a>Wikipedia contributors (2026). *Gulf Arabic*. Wikipedia. [en.wikipedia.org](https://en.wikipedia.org/wiki/Gulf_Arabic)
9. <a id="src-mater_lectionis_wiki"></a>Wikipedia contributors (2026). *Mater lectionis*. Wikipedia. [en.wikipedia.org](https://en.wikipedia.org/wiki/Mater_lectionis)
10. <a id="src-khalifa2016"></a>Khalifa, S., Habash, N., Abdulrahim, D. & Hassan, S. (2016). *A Large Scale Corpus of Gulf Arabic*. Proceedings of the Tenth International Conference on Language Resources and Evaluation (LREC 2016), Portorož, Slovenia. Cited: §3, §4 Orthography Guidelines, Table 3. [arxiv.org](https://arxiv.org/abs/1609.02960)
11. <a id="src-unicode_arabic_chart"></a>The Unicode Consortium (2025). *The Unicode Standard, code chart: Arabic (Range 0600-06FF)*. Unicode, Inc. [unicode.org](https://www.unicode.org/charts/PDF/U0600.pdf)
12. <a id="src-qafisheh1970"></a>Qafisheh, Hamdi A. (1970). *Basic Gulf Arabic Based on Colloquial Abu Dhabi Arabic*. University of Arizona Environmental Research Laboratory, Tucson (ERIC ED 070 357). Cited: 7.
13. <a id="src-feghali2008"></a>Feghali, Habaka J. (2008). *Gulf Arabic: The Dialects of Kuwait, Bahrain, Qatar, UAE, and Oman. Grammar, Dialogues, and Lexicon*. Dunwoody Press. Cited: 64-65.
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

Every row of the board that scores this spec. PER is the phoneme error rate against the dataset. A gold row is human work, a silver row is a language model's label, and a generated row is the output of another tool. Only a row marked as gating can promote or block the spec. The [dataset catalogue](../evaluation/datasets.md) describes each set.

| Dataset | Row tag | Class | Provenance | Licence | Words | PER | Gates |
|:--|:--|:--|:--|:--|--:|--:|:--|
| `wikipron` ([CUNY-CL/wikipron](https://github.com/CUNY-CL/wikipron)) | `afb` | gold | crowd-scraped | Wiktionary terms: CC BY-SA and GFDL | 614 | 0.3764 | yes |
| `arabic_tts` | `afb` | silver | llm-corrected | Apache-2.0 (this repository) | 20 | 0.0638 | no |
| `gold20_arabic` ([TigreGotico/arabic-dialects-gold20](https://huggingface.co/datasets/TigreGotico/arabic-dialects-gold20)) | `afb` | silver | llm-corrected | CC BY 4.0 | 20 | 0.0527 | no |
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 52 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Dental | Alveolar | Postalveolar | Palatal | Velar | Uvular | Pharyngeal | Glottal |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b p |  |  | d dˤ t tˤ |  |  | k ɡ | q |  | ʔ |
| Affricate |  |  |  |  | dʒ tʃ |  |  |  |  |  |
| Nasal | m |  |  | n |  |  | ŋ |  |  |  |
| Trill |  |  |  | r |  |  |  |  |  |  |
| Fricative |  | f v | ð ðˤ θ | s sˤ z | ʃ |  | x ɣ | ʁ χ | ħ ʕ | h |
| Approximant |  |  |  |  |  | j |  |  |  |  |
| Lateral approximant |  |  |  | l ɫ |  |  |  |  |  |  |

| Vowels | Front | Back |
|:--|:-:|:-:|
| Close | i iː | u uː |
| Near-close | ɪ ɪː | ʊ ʊː |
| Close-mid | eː | oː |
| Near-open | æ æː |  |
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
| ⟨ا⟩ | [ʔ] [aː] | default [aː] [ʔ] · word initial [i] [a] |
| ⟨ال⟩ | [al] [a] | default [al] [a] · word initial [al] [il] |
| ⟨التت⟩ | [att] |  |
| ⟨الثث⟩ | [aθθ] [att] |  |
| ⟨الدد⟩ | [add] |  |
| ⟨الذذ⟩ | [aðð] [add] |  |
| ⟨الرر⟩ | [arr] |  |
| ⟨الزز⟩ | [azz] |  |
| ⟨السس⟩ | [ass] |  |
| ⟨الشش⟩ | [aʃʃ] |  |
| ⟨الصص⟩ | [asˤsˤ] |  |
| ⟨الضض⟩ | [aðˤðˤ] [adˤdˤ] |  |
| ⟨الطط⟩ | [atˤtˤ] |  |
| ⟨الظظ⟩ | [aðˤðˤ] |  |
| ⟨اللل⟩ | [all] |  |
| ⟨اللله⟩ | [allaːh] |  |
| ⟨الله⟩ | [allaːh] |  |
| ⟨النن⟩ | [ann] |  |
| ⟨اً⟩ | [an] |  |
| ⟨اَ⟩ | [a] | default [aː] · word initial [a] |
| ⟨اَل⟩ | [al] |  |
| ⟨اَلتت⟩ | [att] |  |
| ⟨اَلثث⟩ | [aθθ] [att] |  |
| ⟨اَلدد⟩ | [add] |  |
| ⟨اَلذذ⟩ | [aðð] [add] |  |
| ⟨اَلرر⟩ | [arr] |  |
| ⟨اَلزز⟩ | [azz] |  |
| ⟨اَلسس⟩ | [ass] |  |
| ⟨اَلشش⟩ | [aʃʃ] |  |
| ⟨اَلصص⟩ | [asˤsˤ] |  |
| ⟨اَلضض⟩ | [aðˤðˤ] [adˤdˤ] |  |
| ⟨اَلطط⟩ | [atˤtˤ] |  |
| ⟨اَلظظ⟩ | [aðˤðˤ] |  |
| ⟨اَللل⟩ | [all] |  |
| ⟨اَلنن⟩ | [ann] |  |
| ⟨اِل⟩ | [il] |  |
| ⟨اِلتت⟩ | [itt] |  |
| ⟨اِلثث⟩ | [iθθ] [itt] |  |
| ⟨اِلدد⟩ | [idd] |  |
| ⟨اِلذذ⟩ | [iðð] [idd] |  |
| ⟨اِلرر⟩ | [irr] |  |
| ⟨اِلزز⟩ | [izz] |  |
| ⟨اِلسس⟩ | [iss] |  |
| ⟨اِلشش⟩ | [iʃʃ] |  |
| ⟨اِلصص⟩ | [isˤsˤ] |  |
| ⟨اِلضض⟩ | [iðˤðˤ] [idˤdˤ] |  |
| ⟨اِلطط⟩ | [itˤtˤ] |  |
| ⟨اِلظظ⟩ | [iðˤðˤ] |  |
| ⟨اِللل⟩ | [ill] |  |
| ⟨اِلنن⟩ | [inn] |  |
| ⟨ب⟩ | [b] |  |
| ⟨بِال⟩ | [bil] |  |
| ⟨بِالتت⟩ | [bitt] |  |
| ⟨بِالثث⟩ | [biθθ] [bitt] |  |
| ⟨بِالدد⟩ | [bidd] |  |
| ⟨بِالذذ⟩ | [biðð] [bidd] |  |
| ⟨بِالرر⟩ | [birr] |  |
| ⟨بِالزز⟩ | [bizz] |  |
| ⟨بِالسس⟩ | [biss] |  |
| ⟨بِالشش⟩ | [biʃʃ] |  |
| ⟨بِالصص⟩ | [bisˤsˤ] |  |
| ⟨بِالضض⟩ | [biðˤðˤ] [bidˤdˤ] |  |
| ⟨بِالطط⟩ | [bitˤtˤ] |  |
| ⟨بِالظظ⟩ | [biðˤðˤ] |  |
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
| ⟨ث⟩ | [θ] [t] |  |
| ⟨ج⟩ | [dʒ] [j] |  |
| ⟨ح⟩ | [ħ] |  |
| ⟨خ⟩ | [χ] |  |
| ⟨د⟩ | [d] |  |
| ⟨ذ⟩ | [ð] [d] |  |
| ⟨ر⟩ | [r] |  |
| ⟨ز⟩ | [z] |  |
| ⟨س⟩ | [s] |  |
| ⟨ش⟩ | [ʃ] |  |
| ⟨ص⟩ | [sˤ] |  |
| ⟨ض⟩ | [ðˤ] [dˤ] |  |
| ⟨ط⟩ | [tˤ] |  |
| ⟨ظ⟩ | [ðˤ] |  |
| ⟨ع⟩ | [ʕ] |  |
| ⟨غ⟩ | [ʁ] |  |
| ⟨ـ⟩ | ∅ |  |
| ⟨ف⟩ | [f] |  |
| ⟨فَال⟩ | [fal] |  |
| ⟨فَالتت⟩ | [fatt] |  |
| ⟨فَالثث⟩ | [faθθ] [fatt] |  |
| ⟨فَالدد⟩ | [fadd] |  |
| ⟨فَالذذ⟩ | [faðð] [fadd] |  |
| ⟨فَالرر⟩ | [farr] |  |
| ⟨فَالزز⟩ | [fazz] |  |
| ⟨فَالسس⟩ | [fass] |  |
| ⟨فَالشش⟩ | [faʃʃ] |  |
| ⟨فَالصص⟩ | [fasˤsˤ] |  |
| ⟨فَالضض⟩ | [faðˤðˤ] [fadˤdˤ] |  |
| ⟨فَالطط⟩ | [fatˤtˤ] |  |
| ⟨فَالظظ⟩ | [faðˤðˤ] |  |
| ⟨فَاللل⟩ | [fall] |  |
| ⟨فَالنن⟩ | [fann] |  |
| ⟨فَٱ⟩ | [fa] |  |
| ⟨ق⟩ | [ɡ] [q] |  |
| ⟨ك⟩ | [k] |  |
| ⟨كَال⟩ | [kal] |  |
| ⟨كَالتت⟩ | [katt] |  |
| ⟨كَالثث⟩ | [kaθθ] [katt] |  |
| ⟨كَالدد⟩ | [kadd] |  |
| ⟨كَالذذ⟩ | [kaðð] [kadd] |  |
| ⟨كَالرر⟩ | [karr] |  |
| ⟨كَالزز⟩ | [kazz] |  |
| ⟨كَالسس⟩ | [kass] |  |
| ⟨كَالشش⟩ | [kaʃʃ] |  |
| ⟨كَالصص⟩ | [kasˤsˤ] |  |
| ⟨كَالضض⟩ | [kaðˤðˤ] [kadˤdˤ] |  |
| ⟨كَالطط⟩ | [katˤtˤ] |  |
| ⟨كَالظظ⟩ | [kaðˤðˤ] |  |
| ⟨كَاللل⟩ | [kall] |  |
| ⟨كَالنن⟩ | [kann] |  |
| ⟨كَٱ⟩ | [ka] |  |
| ⟨ل⟩ | [l] |  |
| ⟨لِل⟩ | [lil] |  |
| ⟨لِلتت⟩ | [litt] |  |
| ⟨لِلثث⟩ | [liθθ] [litt] |  |
| ⟨لِلدد⟩ | [lidd] |  |
| ⟨لِلذذ⟩ | [liðð] [lidd] |  |
| ⟨لِلرر⟩ | [lirr] |  |
| ⟨لِلزز⟩ | [lizz] |  |
| ⟨لِلسس⟩ | [liss] |  |
| ⟨لِلشش⟩ | [liʃʃ] |  |
| ⟨لِلصص⟩ | [lisˤsˤ] |  |
| ⟨لِلضض⟩ | [liðˤðˤ] [lidˤdˤ] |  |
| ⟨لِلطط⟩ | [litˤtˤ] |  |
| ⟨لِلظظ⟩ | [liðˤðˤ] |  |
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
| ⟨وَالثث⟩ | [waθθ] [watt] |  |
| ⟨وَالدد⟩ | [wadd] |  |
| ⟨وَالذذ⟩ | [waðð] [wadd] |  |
| ⟨وَالرر⟩ | [warr] |  |
| ⟨وَالزز⟩ | [wazz] |  |
| ⟨وَالسس⟩ | [wass] |  |
| ⟨وَالشش⟩ | [waʃʃ] |  |
| ⟨وَالصص⟩ | [wasˤsˤ] |  |
| ⟨وَالضض⟩ | [waðˤðˤ] [wadˤdˤ] |  |
| ⟨وَالطط⟩ | [watˤtˤ] |  |
| ⟨وَالظظ⟩ | [waðˤðˤ] |  |
| ⟨وَاللل⟩ | [wall] |  |
| ⟨وَالنن⟩ | [wann] |  |
| ⟨وَيْ⟩ | [weː] |  |
| ⟨وَٱ⟩ | [wa] |  |
| ⟨وُ⟩ | [wu] |  |
| ⟨وِال⟩ | [wil] |  |
| ⟨وِالتت⟩ | [witt] |  |
| ⟨وِالثث⟩ | [wiθθ] [witt] |  |
| ⟨وِالدد⟩ | [widd] |  |
| ⟨وِالذذ⟩ | [wiðð] [widd] |  |
| ⟨وِالرر⟩ | [wirr] |  |
| ⟨وِالزز⟩ | [wizz] |  |
| ⟨وِالسس⟩ | [wiss] |  |
| ⟨وِالشش⟩ | [wiʃʃ] |  |
| ⟨وِالصص⟩ | [wisˤsˤ] |  |
| ⟨وِالضض⟩ | [wiðˤðˤ] [widˤdˤ] |  |
| ⟨وِالطط⟩ | [witˤtˤ] |  |
| ⟨وِالظظ⟩ | [wiðˤðˤ] |  |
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
| ⟨يَوْ⟩ | [joː] |  |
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
| ⟨َو⟩ | [oː] [aw] |  |
| ⟨َوو⟩ | [aww] |  |
| ⟨َوَ⟩ | [awa] |  |
| ⟨َوَا⟩ | [awaː] |  |
| ⟨َوُ⟩ | [awu] |  |
| ⟨َوِ⟩ | [awi] |  |
| ⟨َوِيي⟩ | [awijj] |  |
| ⟨َى⟩ | [aː] |  |
| ⟨َي⟩ | [eː] [aj] |  |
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
| ⟨چ⟩ | [tʃ] |  |
| ⟨ڤ⟩ | [v] |  |
| ⟨ک⟩ | [k] |  |
| ⟨ڪ⟩ | [k] |  |
| ⟨گ⟩ | [ɡ] |  |
| ⟨ھ⟩ | [h] |  |
| ⟨ی⟩ | [j] [iː] |  |

Stress falls on the antepenult by default. Stress is sensitive to syllable weight.

Whole-word exceptions (2): ⟨اللي⟩ [illi], ⟨سَاكِن⟩ [saːkin].
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 65 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

| Rule | Change | Example | Cited |
|:--|:--|:--|:--|
| `AR_GLIDE_YA_BEFORE_VOWEL` | /iː/ → [ij], before a vowel, spelled ⟨ِي⟩, with more context in the spec | ⟨أَتْشِيُوت⟩ [ʔatʃijuːt] | - |
| `AR_GLIDE_WAW_BEFORE_VOWEL` | /uː/ → [uw], before a vowel, spelled ⟨ُو⟩, with more context in the spec | ⟨أَحُوَل⟩ [ʔaħuwal] | - |
| `AR_GLIDE_YA_BEFORE_ITS_VOWEL` | /iː/ → [ij], before [aː] | ⟨قِياس⟩ [qijaːs] | - |
| `AR_GLIDE_YA_BEFORE_ALIF_TANWIN` | /iː/ → [ij], before ⟨اً⟩ | ⟨ثَانِياً⟩ [θaːnijan] | - |
| `AR_GLIDE_YA_BEFORE_ARTICLE_KEY` | /iː/ → [ij], spelled ⟨ِي⟩, before ⟨ال⟩ ⟨الء⟩ ⟨الآ⟩ ⟨الأ⟩ ⟨الؤ⟩ ⟨الإ⟩ ⟨الئ⟩ ⟨التت⟩ and 108 more | - | - |
| `AR_SUN_ARTICLE` | /al/ → [a], word-initially, spelled ⟨ال⟩, before ⟨ت⟩ ⟨ث⟩ ⟨د⟩ ⟨ذ⟩ ⟨ر⟩ ⟨ز⟩ ⟨س⟩ ⟨ش⟩ and 1 more, with more context in the spec | - | [Qafisheh 1970](#src-qafisheh1970), [Feghali 2008](#src-feghali2008) |
| `AR_SUN_ARTICLE_EMPHATIC` | /al/ → [ɑ], word-initially, spelled ⟨ال⟩, before ⟨ص⟩ ⟨ض⟩ ⟨ط⟩ ⟨ظ⟩, with more context in the spec | - | [Qafisheh 1970](#src-qafisheh1970), [Feghali 2008](#src-feghali2008) |
| `AR_SUN_GEMINATE_TA` | insert [t] after /t/, spelled ⟨ت⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_THA` | insert [θ] after /θ/, spelled ⟨ث⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_DAL` | insert [d] after /d/, spelled ⟨د⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_DHAL` | insert [ð] after /ð/, spelled ⟨ذ⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_RA` | insert [r] after /r/, spelled ⟨ر⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_ZAY` | insert [z] after /z/, spelled ⟨ز⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_SIN` | insert [s] after /s/, spelled ⟨س⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_SHIN` | insert [ʃ] after /ʃ/, spelled ⟨ش⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_SAD` | insert [sˤ] after /sˤ/, spelled ⟨ص⟩, after ⟨ال⟩, with more context in the spec | - | - |
| `AR_SUN_GEMINATE_DAD` | insert [ðˤ] after /ðˤ/, spelled ⟨ض⟩, after ⟨ال⟩, with more context in the spec | - | - |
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
| `AR_PEN_EMPH_BACK_A_AFTER` | /a/ → [ɑ], after [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | Watson 2002, Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `AR_PEN_EMPH_BACK_A_BEFORE` | /a/ → [ɑ], before [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | Watson 2002, Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `AR_PEN_EMPH_BACK_AA_AFTER` | /aː/ → [ɑː], after [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | Watson 2002, Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `AR_PEN_EMPH_BACK_AA_BEFORE` | /aː/ → [ɑː], before [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | Watson 2002, Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `GULF_K_STOP_BEFORE_GLIDE` | /k/ → [k], before ⟨ِي⟩, with more context in the spec | ⟨كِيا⟩ [kija] | [Alrashed 2025](#src-alrashed2025) |
| `GULF_K_AFFRICATION` | /k/ → [tʃ], before [i] [iː] | - | [Alshammari 2026](#src-alshammari2026), Mustafawi 2006, Ingham 1994 |
| `GULF_G_STOP_BEFORE_GLIDE` | /ɡ/ → [ɡ], before ⟨ِي⟩, with more context in the spec | ⟨كِيا⟩ [ɡija] | [Alrashed 2025](#src-alrashed2025) |
| `GULF_G_AFFRICATION` | /ɡ/ → [dʒ], before [i] [iː] | - | [Alshammari 2026](#src-alshammari2026), Matar 1969 |

The spec applies 2 rules across a word boundary. The contexts are regular expressions on the IPA of the two words. A rule may also read the spelling of a word, or its joined spelling, which adds the word before a hyphen.

| Rule | End of word | Start of next word | Change | Example | Cited |
|:--|:--|:--|:--|:--|:--|
| `AR_HAMZAT_WASL_ARTICLE` | `[aiueoɑæə]ː?$` | `^[aɑ](?=[^aeiouɑɐæɪʊəɛɔː])` | right ∅ | - | Ryding 2005 |
| `AR_GULF_ARTICLE_I_AFTER_CONSONANT` | `[^aiueoɑæəɪʊɛɔɐː]$` | `^([ˈˌ]?)[aɑ](?=[^aeiouɑɐæɪʊəɛɔː])`, spelled `^ال(?![لً-ْٰ]+ه[ً-ْٰ]*(?:م[ً-ْ]*)?$)` | right [i] | - | [Qafisheh 1970](#src-qafisheh1970), [Feghali 2008](#src-feghali2008) |
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "afb")`. They are engine output, not reference transcriptions.

No example words are chosen for this page yet.
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

| Repository | What it does with this spec |
|:--|:--|
| [arbtok](https://github.com/TigreGotico/arbtok) | Arabic text to IPA, with tashkeel restoration that knows the dialect. |
<!-- atlas:related end -->

---
[← Pontic Greek](pnt.md) · [Home](../index.md) · [Proto-Levantine Arabic →](apc.md)
