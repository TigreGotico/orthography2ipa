# Iraqi Arabic (Baghdad / gilit) (`acm-IQ`)

<!-- agent-hint
covers: what the `acm-IQ` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/acm-IQ.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/ar-x-mashriqi.md`, `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
Iraqi Arabic (Baghdad / gilit) is a Central Semitic language, written in the Arabic script. Its code names Iraq. The `acm-IQ` spec is at the research tier. It cites 6 sources and has 4 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `acm-IQ` |
| Aliases | `acm`, `ar-IQ` |
| ISO 639-3 | [acm](https://iso639-3.sil.org/code/acm), Mesopotamian Arabic |
| Glottolog | [meso1252](https://glottolog.org/resource/languoid/id/meso1252), Gilit Mesopotamian Arabic |
| Wikidata | [Q56232](https://www.wikidata.org/wiki/Q56232) |
| Wikipedia | [Iraqi Arabic](https://en.wikipedia.org/wiki/Iraqi_Arabic) |
| Family | [Afro-Asiatic](by-family.md#afro-asiatic) > [Semitic > Central Semitic](by-family.md#afro-asiatic--semitic--central-semitic) |
| Region | [Eurasia](by-region.md#eurasia) > [Iraq](by-region.md#iraq) |
| Script | [Arabic](by-script.md#arabic) (abjad) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Attested | from 1400, living |
| Parent | [Proto-Mashriqi Arabic](ar-x-mashriqi.md) `ar-x-mashriqi` |
| Child lects | 2, see [Related lects](#related-lects) |
| Explorer | [`acm-IQ` in the data explorer](https://tigregotico.github.io/orthography2ipa/#acm-IQ) |
| Spec file | [`acm-IQ.json`](../../orthography2ipa/data/acm-IQ.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> Iraqi Arabic, Baghdad Muslim / southern 'gilit' variety (the sedentary koine of Muslim Baghdad, Bedouin-type in origin). The gilit/qeltu split is the defining Mesopotamian isogloss, named after the reflex of the word 'I said': Muslim Baghdad gilit vs Mosul/Jewish/Christian qeltu (Blanc 1964, §2, §3.26).

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. It cites 6 works, from 1963 to 2025. [Sources](#sources) lists them. The spec file writes 37 of the 260 spellings of its letter table and takes the other 223 from [Proto-Mashriqi Arabic](ar-x-mashriqi.md) `ar-x-mashriqi`.

The [spec file](../../orthography2ipa/data/acm-IQ.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

These specs name `acm-IQ` as their parent. They are sorted by country, and a lect with no recorded country comes last.

- [Judeo-Iraqi Arabic](https://tigregotico.github.io/orthography2ipa/#yhd) `yhd`: India, Iraq, Israel, United Kingdom, stub tier
- [Iraqi Arabic (Northern / qəltu)](ar-IQ-x-qeltu.md) `ar-IQ-x-qeltu`: Iraq, research tier
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 6 works. 2 of them have a DOI or a URL. The spec file holds a note on what each work supports.

1. <a id="src-alrashed2025"></a>Alrashed, A. (2025). *The Phonemic Status of Affricates in Qassimi Arabic*. International Journal of Linguistics Studies 5(5). Cited: 24. [doi.org](https://doi.org/10.32996/ijls.2025.5.5.3)
2. <a id="src-blanc1964"></a>Blanc, H. (1964). *Communal Dialects in Baghdad*. Harvard University Press (Harvard Middle Eastern Monographs X). Cited: 25-28.
3. <a id="src-jasim2020"></a>Jasim, M. (2020). *Tafxiːm in the vowels of Muslawi Qəltu and Baghdadi Gilit dialects of Arabic (PhD thesis)*. Newcastle University. [theses.ncl.ac.uk](https://theses.ncl.ac.uk/jspui/bitstream/10443/4899/1/Jasim%20M%202020.pdf)
4. <a id="src-watson2002"></a>Watson, J.C.E. (2002). *The Phonology and Morphology of Arabic*. Oxford University Press.
5. <a id="src-holes2004"></a>Holes, C. (2004). *Modern Arabic: Structures, Functions, and Varieties*. Georgetown University Press.
6. <a id="src-erwin1963"></a>Erwin, W.M. (1963). *A Short Reference Grammar of Iraqi Arabic*. Georgetown University Press.
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

Every row of the board that scores this spec. PER is the phoneme error rate against the dataset. A gold row is human work, a silver row is a language model's label, and a generated row is the output of another tool. Only a row marked as gating can promote or block the spec. The [dataset catalogue](../evaluation/datasets.md) describes each set.

| Dataset | Row tag | Class | Provenance | Licence | Words | PER | Gates |
|:--|:--|:--|:--|:--|--:|--:|:--|
| `primary_sources` | `acm-IQ` | gold | expert-human | Apache-2.0 (this repository). Each row quotes and cites a published example. | 12 | 0.2907 | no |
| `wikipron` ([CUNY-CL/wikipron](https://github.com/CUNY-CL/wikipron)) | `acm` | gold | crowd-scraped | Wiktionary terms: CC BY-SA and GFDL | 97 | 0.3666 | yes |
| `arabic_tts` | `acm-IQ` | silver | llm-corrected | Apache-2.0 (this repository) | 20 | 0.0728 | no |
| `gold20_arabic` ([TigreGotico/arabic-dialects-gold20](https://huggingface.co/datasets/TigreGotico/arabic-dialects-gold20)) | `acm-IQ` | silver | llm-corrected | CC BY 4.0 | 20 | 0.0719 | no |
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 50 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Dental | Alveolar | Postalveolar | Palatal | Velar | Pharyngeal | Glottal |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b p |  |  | d dˤ t tˤ |  |  | k ɡ |  | ʔ |
| Affricate |  |  |  |  | dʒ tʃ |  |  |  |  |
| Nasal | m |  |  | n |  |  | ŋ |  |  |
| Trill |  |  |  | r |  |  |  |  |  |
| Fricative |  | f v | ð ðˤ θ | s sˤ z | ʃ ʒ |  | x ɣ | ħ ʕ | h |
| Approximant |  |  |  |  |  | j |  |  |  |
| Lateral approximant |  |  |  | l ɫ |  |  |  |  |  |

| Vowels | Front | Back |
|:--|:-:|:-:|
| Close | i iː | u uː |
| Near-close | ɪ ɪː | ʊ ʊː |
| Close-mid | e eː | o oː |
| Open | a aː | ɑ ɑː |

Sequences that the spec writes as one unit: [w].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨e⟩ | [e] |  |
| ⟨o⟩ | [o] |  |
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
| ⟨ال⟩ | [al] [a] |  |
| ⟨التت⟩ | [att] |  |
| ⟨الثث⟩ | [aθθ] |  |
| ⟨الدد⟩ | [add] |  |
| ⟨الذذ⟩ | [aðð] |  |
| ⟨الرر⟩ | [arr] |  |
| ⟨الزز⟩ | [azz] |  |
| ⟨السس⟩ | [ass] |  |
| ⟨الشش⟩ | [aʃʃ] |  |
| ⟨الصص⟩ | [asˤsˤ] |  |
| ⟨الضض⟩ | [adˤdˤ] |  |
| ⟨الطط⟩ | [atˤtˤ] |  |
| ⟨الظظ⟩ | [aðˤðˤ] |  |
| ⟨اللل⟩ | [all] |  |
| ⟨اللله⟩ | [allaːh] |  |
| ⟨الله⟩ | [allaːh] |  |
| ⟨النن⟩ | [ann] |  |
| ⟨اً⟩ | [an] |  |
| ⟨اَ⟩ | [a] |  |
| ⟨اَل⟩ | [al] |  |
| ⟨اَلتت⟩ | [att] |  |
| ⟨اَلثث⟩ | [aθθ] |  |
| ⟨اَلدد⟩ | [add] |  |
| ⟨اَلذذ⟩ | [aðð] |  |
| ⟨اَلرر⟩ | [arr] |  |
| ⟨اَلزز⟩ | [azz] |  |
| ⟨اَلسس⟩ | [ass] |  |
| ⟨اَلشش⟩ | [aʃʃ] |  |
| ⟨اَلصص⟩ | [asˤsˤ] |  |
| ⟨اَلضض⟩ | [adˤdˤ] |  |
| ⟨اَلطط⟩ | [atˤtˤ] |  |
| ⟨اَلظظ⟩ | [aðˤðˤ] |  |
| ⟨اَللل⟩ | [all] |  |
| ⟨اَلنن⟩ | [ann] |  |
| ⟨اِل⟩ | [il] |  |
| ⟨اِلتت⟩ | [itt] |  |
| ⟨اِلثث⟩ | [iθθ] |  |
| ⟨اِلدد⟩ | [idd] |  |
| ⟨اِلذذ⟩ | [iðð] |  |
| ⟨اِلرر⟩ | [irr] |  |
| ⟨اِلزز⟩ | [izz] |  |
| ⟨اِلسس⟩ | [iss] |  |
| ⟨اِلشش⟩ | [iʃʃ] |  |
| ⟨اِلصص⟩ | [isˤsˤ] |  |
| ⟨اِلضض⟩ | [idˤdˤ] |  |
| ⟨اِلطط⟩ | [itˤtˤ] |  |
| ⟨اِلظظ⟩ | [iðˤðˤ] |  |
| ⟨اِللل⟩ | [ill] |  |
| ⟨اِلنن⟩ | [inn] |  |
| ⟨ب⟩ | [b] |  |
| ⟨بِال⟩ | [bil] |  |
| ⟨بِالتت⟩ | [bitt] |  |
| ⟨بِالثث⟩ | [biθθ] |  |
| ⟨بِالدد⟩ | [bidd] |  |
| ⟨بِالذذ⟩ | [biðð] |  |
| ⟨بِالرر⟩ | [birr] |  |
| ⟨بِالزز⟩ | [bizz] |  |
| ⟨بِالسس⟩ | [biss] |  |
| ⟨بِالشش⟩ | [biʃʃ] |  |
| ⟨بِالصص⟩ | [bisˤsˤ] |  |
| ⟨بِالضض⟩ | [bidˤdˤ] |  |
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
| ⟨ث⟩ | [θ] |  |
| ⟨ج⟩ | [dʒ] |  |
| ⟨ح⟩ | [ħ] |  |
| ⟨خ⟩ | [x] |  |
| ⟨د⟩ | [d] |  |
| ⟨ذ⟩ | [ð] |  |
| ⟨ر⟩ | [r] |  |
| ⟨ز⟩ | [z] |  |
| ⟨س⟩ | [s] |  |
| ⟨ش⟩ | [ʃ] |  |
| ⟨ص⟩ | [sˤ] |  |
| ⟨ض⟩ | [dˤ] |  |
| ⟨ط⟩ | [tˤ] |  |
| ⟨ظ⟩ | [ðˤ] |  |
| ⟨ع⟩ | [ʕ] |  |
| ⟨غ⟩ | [ɣ] |  |
| ⟨ـ⟩ | ∅ |  |
| ⟨ف⟩ | [f] |  |
| ⟨فَال⟩ | [fal] |  |
| ⟨فَالتت⟩ | [fatt] |  |
| ⟨فَالثث⟩ | [faθθ] |  |
| ⟨فَالدد⟩ | [fadd] |  |
| ⟨فَالذذ⟩ | [faðð] |  |
| ⟨فَالرر⟩ | [farr] |  |
| ⟨فَالزز⟩ | [fazz] |  |
| ⟨فَالسس⟩ | [fass] |  |
| ⟨فَالشش⟩ | [faʃʃ] |  |
| ⟨فَالصص⟩ | [fasˤsˤ] |  |
| ⟨فَالضض⟩ | [fadˤdˤ] |  |
| ⟨فَالطط⟩ | [fatˤtˤ] |  |
| ⟨فَالظظ⟩ | [faðˤðˤ] |  |
| ⟨فَاللل⟩ | [fall] |  |
| ⟨فَالنن⟩ | [fann] |  |
| ⟨فَٱ⟩ | [fa] |  |
| ⟨ق⟩ | [ɡ] |  |
| ⟨ك⟩ | [k] |  |
| ⟨كَال⟩ | [kal] |  |
| ⟨كَالتت⟩ | [katt] |  |
| ⟨كَالثث⟩ | [kaθθ] |  |
| ⟨كَالدد⟩ | [kadd] |  |
| ⟨كَالذذ⟩ | [kaðð] |  |
| ⟨كَالرر⟩ | [karr] |  |
| ⟨كَالزز⟩ | [kazz] |  |
| ⟨كَالسس⟩ | [kass] |  |
| ⟨كَالشش⟩ | [kaʃʃ] |  |
| ⟨كَالصص⟩ | [kasˤsˤ] |  |
| ⟨كَالضض⟩ | [kadˤdˤ] |  |
| ⟨كَالطط⟩ | [katˤtˤ] |  |
| ⟨كَالظظ⟩ | [kaðˤðˤ] |  |
| ⟨كَاللل⟩ | [kall] |  |
| ⟨كَالنن⟩ | [kann] |  |
| ⟨كَٱ⟩ | [ka] |  |
| ⟨ل⟩ | [l] |  |
| ⟨لِل⟩ | [lil] |  |
| ⟨لِلتت⟩ | [litt] |  |
| ⟨لِلثث⟩ | [liθθ] |  |
| ⟨لِلدد⟩ | [lidd] |  |
| ⟨لِلذذ⟩ | [liðð] |  |
| ⟨لِلرر⟩ | [lirr] |  |
| ⟨لِلزز⟩ | [lizz] |  |
| ⟨لِلسس⟩ | [liss] |  |
| ⟨لِلشش⟩ | [liʃʃ] |  |
| ⟨لِلصص⟩ | [lisˤsˤ] |  |
| ⟨لِلضض⟩ | [lidˤdˤ] |  |
| ⟨لِلطط⟩ | [litˤtˤ] |  |
| ⟨لِلظظ⟩ | [liðˤðˤ] |  |
| ⟨لِللل⟩ | [lill] |  |
| ⟨لِلنن⟩ | [linn] |  |
| ⟨م⟩ | [m] |  |
| ⟨ن⟩ | [n] |  |
| ⟨ه⟩ | [h] |  |
| ⟨و⟩ | [w] [uː] | default [w] [uː] · word final [uː] [w] |
| ⟨وو⟩ | [ww] |  |
| ⟨وَ⟩ | [wa] |  |
| ⟨وَا⟩ | [waː] |  |
| ⟨وَال⟩ | [wal] |  |
| ⟨وَالتت⟩ | [watt] |  |
| ⟨وَالثث⟩ | [waθθ] |  |
| ⟨وَالدد⟩ | [wadd] |  |
| ⟨وَالذذ⟩ | [waðð] |  |
| ⟨وَالرر⟩ | [warr] |  |
| ⟨وَالزز⟩ | [wazz] |  |
| ⟨وَالسس⟩ | [wass] |  |
| ⟨وَالشش⟩ | [waʃʃ] |  |
| ⟨وَالصص⟩ | [wasˤsˤ] |  |
| ⟨وَالضض⟩ | [wadˤdˤ] |  |
| ⟨وَالطط⟩ | [watˤtˤ] |  |
| ⟨وَالظظ⟩ | [waðˤðˤ] |  |
| ⟨وَاللل⟩ | [wall] |  |
| ⟨وَالنن⟩ | [wann] |  |
| ⟨وَٱ⟩ | [wa] |  |
| ⟨وُ⟩ | [wu] |  |
| ⟨وِال⟩ | [wil] |  |
| ⟨وِالتت⟩ | [witt] |  |
| ⟨وِالثث⟩ | [wiθθ] |  |
| ⟨وِالدد⟩ | [widd] |  |
| ⟨وِالذذ⟩ | [wiðð] |  |
| ⟨وِالرر⟩ | [wirr] |  |
| ⟨وِالزز⟩ | [wizz] |  |
| ⟨وِالسس⟩ | [wiss] |  |
| ⟨وِالشش⟩ | [wiʃʃ] |  |
| ⟨وِالصص⟩ | [wisˤsˤ] |  |
| ⟨وِالضض⟩ | [widˤdˤ] |  |
| ⟨وِالطط⟩ | [witˤtˤ] |  |
| ⟨وِالظظ⟩ | [wiðˤðˤ] |  |
| ⟨وِاللل⟩ | [will] |  |
| ⟨وِالنن⟩ | [winn] |  |
| ⟨وِٱ⟩ | [wi] |  |
| ⟨ى⟩ | [aː] |  |
| ⟨ىً⟩ | [an] |  |
| ⟨ي⟩ | [j] [iː] | default [j] [iː] · word final [iː] [j] |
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
| ⟨َو⟩ | [oː] [aw] |  |
| ⟨َوو⟩ | [aww] |  |
| ⟨َوَ⟩ | [awa] |  |
| ⟨َوَا⟩ | [awaː] |  |
| ⟨َوُ⟩ | [awu] |  |
| ⟨َوِ⟩ | [awi] |  |
| ⟨َى⟩ | [aː] |  |
| ⟨َي⟩ | [eː] [aj] |  |
| ⟨َيي⟩ | [ajj] |  |
| ⟨َيَ⟩ | [aja] |  |
| ⟨َيَا⟩ | [ajaː] |  |
| ⟨َيُ⟩ | [aju] |  |
| ⟨َيِ⟩ | [aji] |  |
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
| ⟨ژ⟩ | [ʒ] |  |
| ⟨ڤ⟩ | [v] |  |
| ⟨ک⟩ | [k] |  |
| ⟨ڪ⟩ | [k] |  |
| ⟨گ⟩ | [ɡ] |  |
| ⟨ھ⟩ | [h] |  |
| ⟨ی⟩ | [j] [iː] |  |

Stress falls on the antepenult by default. Stress is sensitive to syllable weight.

Whole-word exceptions (1): ⟨كِيلُو⟩ [kiːluː].
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 67 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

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
| `AR_EMPH_BACK_A_AFTER` | /a/ → [ɑ], after [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002), Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `AR_EMPH_BACK_A_BEFORE` | /a/ → [ɑ], before [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002), Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `AR_EMPH_BACK_AA_AFTER` | /aː/ → [ɑː], after [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002), Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `AR_EMPH_BACK_AA_BEFORE` | /aː/ → [ɑː], before [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002), Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `AR_EMPH_BACK_AL_AFTER` | /al/ → [ɑl], after [tˤ] [dˤ] [sˤ] [ðˤ] [zˤ] | - | [Watson 2002](#src-watson2002), Gairdner 1925, Abdel-Massih, Abdel-Malek and Badawi 1979 |
| `AR_GLIDE_YA_BEFORE_GEMINATE` | /iː/ → [ij], before [iː] | ⟨مِصْرِيّ⟩ [misˤrijj] | Ryding 2005 |
| `AR_GLIDE_YA_GEMINATE_COPY` | /iː/ → [j], after [iː], spelled ⟨ي⟩ | ⟨مِصْرِيّ⟩ [misˤrijj] | Ryding 2005 |
| `AR_GLIDE_YA_CONSONANTAL` | /iː/ → [ij], before [j] [ja] [ji] [ju] [jaː] [jiː] [juː] | ⟨ـِيّ⟩ [-ijj] | [Watson 2002](#src-watson2002), Ryding 2005 |
| `AR_GLIDE_YA_BEFORE_VOWELLED_YA` | /iː/ → [ij], before ⟨ِي⟩ | - | - |
| `AR_LONG_I_AFTER_VOWELLED_GLIDE` | /j/ → [ː], after [ji] [wi], spelled ⟨ي⟩ | ⟨طَوِيل⟩ [tˤawiːl] | - |
| `AR_LONG_U_AFTER_VOWELLED_GLIDE` | /w/ → [ː], after [ju] [wu], spelled ⟨و⟩ | ⟨دَاوُود⟩ [daːwuːd] | - |
| `AR_GLIDE_WAW_CONSONANTAL` | /uː/ → [uw], before [w] [wa] [wi] [wu] [waː] [wiː] [wuː] | ⟨أُبُوَّة⟩ [ʔubuwwa] | - |
| `IQ_GILIT_AFFRIC_K_AFTER` | /k/ → [tʃ], after [i] [iː] [j] [e] [eː] | - | [Blanc 1964](#src-blanc1964), [Jasim 2020](#src-jasim2020) |
| `IQ_GILIT_K_STOP_BEFORE_GLIDE` | /k/ → [k], before ⟨ِي⟩, with more context in the spec | ⟨كِيا⟩ [kija] | [Alrashed 2025](#src-alrashed2025) |
| `IQ_GILIT_AFFRIC_K_BEFORE` | /k/ → [tʃ], before [i] [iː] [j] [e] [eː] | - | [Blanc 1964](#src-blanc1964), [Jasim 2020](#src-jasim2020) |
| `IQ_GILIT_AFFRIC_G_AFTER` | /ɡ/ → [dʒ], after [i] [iː] [j] [e] [eː] | ⟨qaf⟩ [dʒ] | [Blanc 1964](#src-blanc1964) |
| `IQ_GILIT_G_STOP_BEFORE_GLIDE` | /ɡ/ → [ɡ], before ⟨ِي⟩, with more context in the spec | ⟨كِيا⟩ [ɡija] | [Alrashed 2025](#src-alrashed2025) |
| `IQ_GILIT_AFFRIC_G_BEFORE` | /ɡ/ → [dʒ], before [i] [iː] [j] [e] [eː] | ⟨qaf⟩ [dʒ] | [Blanc 1964](#src-blanc1964) |
| `IQ_EMPH_A_BEFORE` | /a/ → [ɑ], before [tˤ] [dˤ] [sˤ] [ðˤ] | - | [Blanc 1964](#src-blanc1964), [Jasim 2020](#src-jasim2020) |
| `IQ_EMPH_A_AFTER` | /a/ → [ɑ], after [tˤ] [dˤ] [sˤ] [ðˤ] | - | [Blanc 1964](#src-blanc1964), [Jasim 2020](#src-jasim2020) |
| `IQ_EMPH_AA_BEFORE` | /aː/ → [ɑː], before [tˤ] [dˤ] [sˤ] [ðˤ] | - | [Blanc 1964](#src-blanc1964), [Jasim 2020](#src-jasim2020) |
| `IQ_EMPH_AA_AFTER` | /aː/ → [ɑː], after [tˤ] [dˤ] [sˤ] [ðˤ] | - | [Blanc 1964](#src-blanc1964), [Jasim 2020](#src-jasim2020) |

The spec applies 1 rules across a word boundary. The contexts are regular expressions on the IPA of the two words.

| Rule | End of word | Start of next word | Change | Example | Cited |
|:--|:--|:--|:--|:--|:--|
| `AR_HAMZAT_WASL_ARTICLE` | `[aiueoɑæə]ː?$` | `^[aɑ](?=[^aeiouɑɐæɪʊəɛɔː])` | right ∅ | - | Ryding 2005 |
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "acm-IQ")`. They are engine output, not reference transcriptions.

The next table sets the engine output against worked examples printed in a cited source, from the [primary-source gold](../evaluation/datasets.md#primary-source-gold-primary_sources). The rows are spread evenly over that set. The last column says whether the two transcriptions are the same string.

| Spelling | Printed in the source | Engine output | Source, page | Same |
|:--|:--|:--|:--|:--|
| قَلْب | /qalb/ <[ɡalˤʊb] | [ˈɡalb] | Jasim 2020, p. 24 | no |
| قَال | /qaːl/ < [ɡaːl] | [ˈɡaːl] | Jasim 2020, p. 25 | no |
| كَلْب | /kalb/ < [tʃalib] | [ˈkalb] | Jasim 2020, p. 25 | no |
| كَبِير | /kabiːr/ < [tʃibiːr] | [kaˈbiːr] | Jasim 2020, p. 25 | no |
| سِكِّينَة | /sikkiːna/ < [sitʃtʃiːna] | [sikˈkiːna] | Jasim 2020, p. 25 | no |
| شُبَّاك | /ʃubbaːk/ < /ʃubbaːtʃ/ | [ʃubˈbaːk] | Jasim 2020, p. 25 | no |
| سَمَك | /samak/ < [simaʃ] (p.25), /samak/ < [simatʃ͡] (p.23) | [ˈsamak] | Jasim 2020, p. 25 | no |
| بَصَل | /basˤal/ < [bʊsˤal] | [ˈbɑsˤɑl] | Jasim 2020, p. 25 | no |
| خُبْز | [χʊbʊz] | [ˈxubz] | Jasim 2020, p. 25 | no |
| رَبِيع | [rˤabiːʕ] | [raˈbiːʕ] | Jasim 2020, p. 25 | no |
| بَيت | /bajt/ > /beːt/ | [ˈbeːt] | Jasim 2020, p. 21 | no |
| مَوت | /mawt/ > /mo:t/ | [ˈmoːt] | Jasim 2020, p. 19 | no |

Source: Jasim, M. (2020). *Tafxi:m in the vowels of Muslawi Qəltu and Baghdadi Gilit dialects of Arabic*. PhD thesis, Newcastle University. [theses.ncl.ac.uk](https://theses.ncl.ac.uk/jspui/bitstream/10443/4899/1/Jasim%20M%202020.pdf)
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

| Repository | What it does with this spec |
|:--|:--|
| [arbtok](https://github.com/TigreGotico/arbtok) | Arabic text to IPA, with tashkeel restoration that knows the dialect. |
<!-- atlas:related end -->

---
[← Inuktitut](iu.md) · [Home](../index.md) · [Iraqi Arabic →](ar-IQ-x-qeltu.md)
