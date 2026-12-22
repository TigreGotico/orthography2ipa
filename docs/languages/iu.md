# Inuktitut (`iu`)

<!-- agent-hint
covers: what the `iu` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/iu.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
Inuktitut is an Eskimo-Aleut language, written in the Canadian Aboriginal Syllabics script. Glottolog places it in the Eurasia and North America macroareas. The `iu` spec is at the research tier. It cites 6 sources and has 0 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `iu` |
| ISO 639-3 | [iku](https://iso639-3.sil.org/code/iku), Canadian Inuktut |
| Wikidata | [Q29921](https://www.wikidata.org/wiki/Q29921) |
| Wikipedia | [Inuktitut](https://en.wikipedia.org/wiki/Inuktitut) |
| Family | [Eskimo-Aleut](by-family.md#eskimo-aleut) |
| Region | [Eurasia](by-region.md#several-macroareas), [North America](by-region.md#several-macroareas) |
| Script | [Canadian Aboriginal Syllabics](by-script.md#canadian-aboriginal-syllabics) (abugida) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Parent | [Eskimo-Aleut](https://tigregotico.github.io/orthography2ipa/#x-clade-eski1264) `x-clade-eski1264` |
| Child lects | 2, see [Related lects](#related-lects) |
| Explorer | [`iu` in the data explorer](https://tigregotico.github.io/orthography2ipa/#iu) |
| Spec file | [`iu.json`](../../orthography2ipa/data/iu.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> Inuktitut (ᐃᓄᒃᑎᑐᑦ). INPUT CONTRACT: qaniujaaqpait, Inuktitut syllabics (Unified Canadian Aboriginal Syllabics, U+1400..U+167F, NFC). The Latin orthography qaliujaaqpait (Inuujingajut) is a separate input and is NOT covered by this map.

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. No board row scores it yet, so the measured gold of that tier is still missing. It cites 6 works, from 2024 to 2026. 4 of them are Wikipedia articles. [Sources](#sources) lists them. The spec file writes all 135 spellings of its letter table itself.

The [spec file](../../orthography2ipa/data/iu.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

These specs name `iu` as their parent. They are sorted by country, and a lect with no recorded country comes last.

- [Inuinnaqtun](https://tigregotico.github.io/orthography2ipa/#ikt) `ikt`: Canada, skeleton tier
- [Inuktitut, Eastern Canadian (Latin script)](https://tigregotico.github.io/orthography2ipa/#iu-Latn) `iu-Latn`: Canada, skeleton tier
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 6 works. 6 of them have a DOI or a URL. The spec file holds a note on what 4 of them support.

1. <a id="src-inuktitut_wiki"></a>Wikipedia contributors (2026). *Inuktitut*. Wikipedia. [en.wikipedia.org](https://en.wikipedia.org/wiki/Inuktitut)
2. <a id="src-inuktitut_syllabics_wiki"></a>Wikipedia contributors (2026). *Inuktitut syllabics*. Wikipedia. [en.wikipedia.org](https://en.wikipedia.org/wiki/Inuktitut_syllabics)
3. <a id="src-inuktitut_syllabary_chart_wiki"></a>Wikipedia contributors (2026). *Inuktitut syllabics, the Inuktitut syllabary chart*. Wikipedia. [en.wikipedia.org](https://en.wikipedia.org/wiki/Inuktitut_syllabics)
4. <a id="src-tusaalanga_qaniujaaqpait"></a>Pirurvik Centre (2024). *Inuktut Tusaalanga, Syllabics (qaniujaaqpait)*. Pirurvik. [tusaalanga.ca](https://tusaalanga.ca/node/2506)
5. <a id="src-inuktitut_phonology_wiki"></a>Wikipedia contributors (2026). *Inuktitut, Phonology*. Wikipedia. [en.wikipedia.org](https://en.wikipedia.org/wiki/Inuktitut)
6. <a id="src-unicode_cas_chart_iu"></a>The Unicode Consortium (2024). *Unified Canadian Aboriginal Syllabics (Unicode code chart U+1400..U+167F)*. Unicode Consortium. [unicode.org](https://www.unicode.org/charts/PDF/U1400.pdf)
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

No dataset on the board scores this spec. See the [dataset catalogue](../evaluation/datasets.md).
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 24 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Alveolar | Palatal | Velar | Uvular | Glottal |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b p |  | t |  | k ɡ | q |  |
| Nasal | m |  | n |  | ŋ ŋː |  |  |
| Fricative |  | v | s |  | ɣ | ʁ | h |
| Lateral fricative |  |  | ɬ |  |  |  |  |
| Approximant |  |  |  | j |  |  |  |
| Lateral approximant |  |  | l |  |  |  |  |

| Vowels | Front | Back |
|:--|:-:|:-:|
| Close | i iː | u uː |
| Open | a aː |  |
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨ᐁ⟩ | [ai] |  |
| ⟨ᐃ⟩ | [i] |  |
| ⟨ᐄ⟩ | [iː] |  |
| ⟨ᐅ⟩ | [u] |  |
| ⟨ᐆ⟩ | [uː] |  |
| ⟨ᐊ⟩ | [a] |  |
| ⟨ᐋ⟩ | [aː] |  |
| ⟨ᐯ⟩ | [pai] |  |
| ⟨ᐱ⟩ | [pi] |  |
| ⟨ᐲ⟩ | [piː] |  |
| ⟨ᐳ⟩ | [pu] |  |
| ⟨ᐴ⟩ | [puː] |  |
| ⟨ᐸ⟩ | [pa] |  |
| ⟨ᐹ⟩ | [paː] |  |
| ⟨ᑉ⟩ | [p] |  |
| ⟨ᑌ⟩ | [tai] |  |
| ⟨ᑎ⟩ | [ti] |  |
| ⟨ᑏ⟩ | [tiː] |  |
| ⟨ᑐ⟩ | [tu] |  |
| ⟨ᑑ⟩ | [tuː] |  |
| ⟨ᑕ⟩ | [ta] |  |
| ⟨ᑖ⟩ | [taː] |  |
| ⟨ᑦ⟩ | [t] |  |
| ⟨ᑫ⟩ | [kai] |  |
| ⟨ᑭ⟩ | [ki] |  |
| ⟨ᑮ⟩ | [kiː] |  |
| ⟨ᑯ⟩ | [ku] |  |
| ⟨ᑰ⟩ | [kuː] |  |
| ⟨ᑲ⟩ | [ka] |  |
| ⟨ᑳ⟩ | [kaː] |  |
| ⟨ᒃ⟩ | [k] |  |
| ⟨ᒉ⟩ | [ɡai] [ɣai] |  |
| ⟨ᒋ⟩ | [ɡi] [ɣi] |  |
| ⟨ᒌ⟩ | [ɡiː] [ɣiː] |  |
| ⟨ᒍ⟩ | [ɡu] [ɣu] |  |
| ⟨ᒎ⟩ | [ɡuː] [ɣuː] |  |
| ⟨ᒐ⟩ | [ɡa] [ɣa] |  |
| ⟨ᒑ⟩ | [ɡaː] [ɣaː] |  |
| ⟨ᒡ⟩ | [ɡ] [ɣ] |  |
| ⟨ᒣ⟩ | [mai] |  |
| ⟨ᒥ⟩ | [mi] |  |
| ⟨ᒦ⟩ | [miː] |  |
| ⟨ᒧ⟩ | [mu] |  |
| ⟨ᒨ⟩ | [muː] |  |
| ⟨ᒪ⟩ | [ma] |  |
| ⟨ᒫ⟩ | [maː] |  |
| ⟨ᒻ⟩ | [m] |  |
| ⟨ᓀ⟩ | [nai] |  |
| ⟨ᓂ⟩ | [ni] |  |
| ⟨ᓃ⟩ | [niː] |  |
| ⟨ᓄ⟩ | [nu] |  |
| ⟨ᓅ⟩ | [nuː] |  |
| ⟨ᓇ⟩ | [na] |  |
| ⟨ᓈ⟩ | [naː] |  |
| ⟨ᓐ⟩ | [n] |  |
| ⟨ᓓ⟩ | [lai] |  |
| ⟨ᓕ⟩ | [li] |  |
| ⟨ᓖ⟩ | [liː] |  |
| ⟨ᓗ⟩ | [lu] |  |
| ⟨ᓘ⟩ | [luː] |  |
| ⟨ᓚ⟩ | [la] |  |
| ⟨ᓛ⟩ | [laː] |  |
| ⟨ᓪ⟩ | [l] |  |
| ⟨ᓭ⟩ | [sai] [hai] |  |
| ⟨ᓯ⟩ | [si] [hi] |  |
| ⟨ᓰ⟩ | [siː] [hiː] |  |
| ⟨ᓱ⟩ | [su] [hu] |  |
| ⟨ᓲ⟩ | [suː] [huː] |  |
| ⟨ᓴ⟩ | [sa] [ha] |  |
| ⟨ᓵ⟩ | [saː] [haː] |  |
| ⟨ᔅ⟩ | [s] [h] |  |
| ⟨ᔦ⟩ | [jai] |  |
| ⟨ᔨ⟩ | [ji] |  |
| ⟨ᔩ⟩ | [jiː] |  |
| ⟨ᔪ⟩ | [ju] |  |
| ⟨ᔫ⟩ | [juː] |  |
| ⟨ᔭ⟩ | [ja] |  |
| ⟨ᔮ⟩ | [jaː] |  |
| ⟨ᔾ⟩ | [j] |  |
| ⟨ᕂ⟩ | [ʁai] |  |
| ⟨ᕆ⟩ | [ʁi] |  |
| ⟨ᕇ⟩ | [ʁiː] |  |
| ⟨ᕈ⟩ | [ʁu] |  |
| ⟨ᕉ⟩ | [ʁuː] |  |
| ⟨ᕋ⟩ | [ʁa] |  |
| ⟨ᕌ⟩ | [ʁaː] |  |
| ⟨ᕐ⟩ | [ʁ] |  |
| ⟨ᕓ⟩ | [vai] |  |
| ⟨ᕕ⟩ | [vi] |  |
| ⟨ᕖ⟩ | [viː] |  |
| ⟨ᕗ⟩ | [vu] |  |
| ⟨ᕘ⟩ | [vuː] |  |
| ⟨ᕙ⟩ | [va] |  |
| ⟨ᕚ⟩ | [vaː] |  |
| ⟨ᕝ⟩ | [v] |  |
| ⟨ᕴ⟩ | [hai] |  |
| ⟨ᕵ⟩ | [hi] |  |
| ⟨ᕶ⟩ | [hiː] |  |
| ⟨ᕷ⟩ | [hu] |  |
| ⟨ᕸ⟩ | [huː] |  |
| ⟨ᕹ⟩ | [ha] |  |
| ⟨ᕺ⟩ | [haː] |  |
| ⟨ᕻ⟩ | [h] |  |
| ⟨ᕼ⟩ | [h] |  |
| ⟨ᕿ⟩ | [qi] |  |
| ⟨ᖀ⟩ | [qiː] |  |
| ⟨ᖁ⟩ | [qu] |  |
| ⟨ᖂ⟩ | [quː] |  |
| ⟨ᖃ⟩ | [qa] |  |
| ⟨ᖄ⟩ | [qaː] |  |
| ⟨ᖅ⟩ | [q] |  |
| ⟨ᖏ⟩ | [ŋi] |  |
| ⟨ᖐ⟩ | [ŋiː] |  |
| ⟨ᖑ⟩ | [ŋu] |  |
| ⟨ᖒ⟩ | [ŋuː] |  |
| ⟨ᖓ⟩ | [ŋa] |  |
| ⟨ᖔ⟩ | [ŋaː] |  |
| ⟨ᖕ⟩ | [ŋ] |  |
| ⟨ᖖ⟩ | [ŋː] |  |
| ⟨ᖠ⟩ | [ɬi] |  |
| ⟨ᖡ⟩ | [ɬiː] |  |
| ⟨ᖢ⟩ | [ɬu] |  |
| ⟨ᖣ⟩ | [ɬuː] |  |
| ⟨ᖤ⟩ | [ɬa] |  |
| ⟨ᖥ⟩ | [ɬaː] |  |
| ⟨ᖦ⟩ | [ɬ] |  |
| ⟨ᖯ⟩ | [b] |  |
| ⟨ᙯ⟩ | [qai] |  |
| ⟨ᙰ⟩ | [ŋai] |  |
| ⟨ᙱ⟩ | [ŋːi] |  |
| ⟨ᙲ⟩ | [ŋːiː] |  |
| ⟨ᙳ⟩ | [ŋːu] |  |
| ⟨ᙴ⟩ | [ŋːuː] |  |
| ⟨ᙵ⟩ | [ŋːa] |  |
| ⟨ᙶ⟩ | [ŋːaː] |  |

The spec declares no stress rule.
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec has no allophone rule and no cross-word rule.
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "iu")`. They are engine output, not reference transcriptions.

No example words are chosen for this page yet.
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

No downstream repository of the TigreGotico organisation covers this spec. The [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons) package ships no lexicon for it.
<!-- atlas:related end -->

---
[← Interslavic](isv.md) · [Home](../index.md) · [Iraqi Arabic →](acm-IQ.md)
