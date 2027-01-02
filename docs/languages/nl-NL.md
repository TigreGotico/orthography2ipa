# Dutch (`nl-NL`)

<!-- agent-hint
covers: what the `nl-NL` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/nl-NL.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
Dutch is a West Germanic language, written in the Latin script. Its code names Netherlands. The `nl-NL` spec is at the research tier. It cites 32 sources and has 4 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `nl-NL` |
| Aliases | `nl`, `nld` |
| ISO 639-3 | [nld](https://iso639-3.sil.org/code/nld), Dutch |
| Glottolog | [dutc1256](https://glottolog.org/resource/languoid/id/dutc1256), Dutch |
| Wikidata | [Q7411](https://www.wikidata.org/wiki/Q7411) |
| Wikipedia | [Dutch language](https://en.wikipedia.org/wiki/Dutch_language) |
| Family | [Indo-European](by-family.md#indo-european) > [Germanic > Northwest Germanic > West Germanic](by-family.md#indo-european--germanic--northwest-germanic--west-germanic) |
| Region | [Eurasia](by-region.md#eurasia) > [Netherlands](by-region.md#netherlands) |
| Script | [Latin](by-script.md#latin) (alphabet) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Attested | from 1500, living |
| Parent | [West Germanic](https://tigregotico.github.io/orthography2ipa/#x-clade-west2793) `x-clade-west2793` |
| Child lects | 6, see [Related lects](#related-lects) |
| Explorer | [`nl-NL` in the data explorer](https://tigregotico.github.io/orthography2ipa/#nl-NL) |
| Spec file | [`nl-NL.json`](../../orthography2ipa/data/nl-NL.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> Standard Dutch (ABN / Algemeen Nederlands). ⟨g⟩ and ⟨ch⟩ are the voiceless uvular [χ].

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. It cites 32 works, from 1980 to 2026. [Sources](#sources) lists them. The spec file writes all 135 spellings of its letter table itself.

The [spec file](../../orthography2ipa/data/nl-NL.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

These specs name `nl-NL` as their parent. They are sorted by country, and a lect with no recorded country comes last.

- [Belgian Dutch (Flemish)](https://tigregotico.github.io/orthography2ipa/#nl-BE) `nl-BE`: Belgium, skeleton tier
- [West Flemish](https://tigregotico.github.io/orthography2ipa/#vls) `vls`: Belgium, France, Netherlands, stub tier
- [Afrikaans](af.md) `af`: Botswana, Mozambique, Namibia, South Africa, Zambia, Zimbabwe, research tier
- [Groningen Standard Dutch (Netherlands)](https://tigregotico.github.io/orthography2ipa/#nl-NL-x-groninge) `nl-NL-x-groninge`: Netherlands, skeleton tier
- [Limburg Standard Dutch (Netherlands)](https://tigregotico.github.io/orthography2ipa/#nl-NL-x-limburg) `nl-NL-x-limburg`: Netherlands, skeleton tier
- [Polder Dutch (Netherlands)](https://tigregotico.github.io/orthography2ipa/#nl-NL-x-polder) `nl-NL-x-polder`: Netherlands, skeleton tier
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 32 works. 29 of them have a DOI or a URL. The spec file holds a note on what 14 of them support.

1. <a id="src-gussenhoven1999"></a>Gussenhoven, C. (1999). *Dutch*. Cambridge University Press.
2. <a id="src-vdHulst_ritter1999"></a>van der Hulst, H. & Ritter, N.A. (eds.) (1999). *The Syllable: Views and Facts*. Mouton de Gruyter.
3. <a id="src-paardekooper1987"></a>Paardekooper, P.C. (1987). *ABN-uitspraakgids*. Heideland-Orbis. Cited: VIII, X, XV, XVIII, 11, 12, 35-41, 45, 49, 57-60, 66, 72, 87, 154, 155, 158, 164, 169, 181, 192, 207. [dbnl.org](https://www.dbnl.org/tekst/paar001abnu01_01/)
4. <a id="src-zonneveld_trommelen1980"></a>Zonneveld, W. & Trommelen, M. (1980). *Egg, onion, ouch! On the representation of Dutch diphthongs*. Martinus Nijhoff. Cited: 265-292. [dbnl.org](https://www.dbnl.org/tekst/zonn004eggo01_01/zonn004eggo01_01_0001.php)
5. <a id="src-gussenhoven1992"></a>Gussenhoven, C. (1992). *Dutch*. Journal of the International Phonetic Association. Cited: 45-47. [doi.org](https://doi.org/10.1017/S002510030000459X)
6. <a id="src-verhoeven2005"></a>Verhoeven, J. (2005). *Belgian Standard Dutch*. Journal of the International Phonetic Association. Cited: 243-247. [doi.org](https://doi.org/10.1017/S0025100305002173)
7. <a id="src-verhoeven_hageman2007"></a>Verhoeven, J. & Hageman, G. (2007). *De verstemlozing van fricatieven in Vlaanderen*. Nederlandse Taalkunde. Cited: 138-151.
8. <a id="src-trommelen_zonneveld1989"></a>Trommelen, M. & Zonneveld, W. (1989). *Klemtoon en metrische fonologie*. Dick Coutinho, Muiderberg. Cited: 131-138. [dbnl.org](https://www.dbnl.org/tekst/trom001klem01_01/)
9. <a id="src-dewulf2003"></a>De Wulf, C. (2003). *Procope van de h-*. Taal en Tongval. Cited: 216-231. [journal-archive.aup.nl](https://www.journal-archive.aup.nl/taal-en-tongval/jrg_2003_vol_55_-_procope_van_de_h-.pdf)
10. <a id="src-trommelen_zonneveld1992"></a>Trommelen, M. & Zonneveld, W. (1992). *Schappelijke woorden*. De Nieuwe Taalgids 85. Cited: 115. [dbnl.org](https://www.dbnl.org/tekst/_taa008199201_01/_taa008199201_01_0013.php)
11. <a id="src-taalunie2016"></a>Nederlandse Taalunie, Commissie Spelling (2016). *Technische Handleiding: Regels voor de officiële spelling van het Nederlands*. Nederlandse Taalunie. Cited: 119. [woordenlijst.org](https://woordenlijst.org/img/Technische_Handleiding.pdf)
12. <a id="src-ans_palat"></a>Algemene Nederlandse Spraakkunst (2020). *Palatalisatie (§1.5.2.5)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-16007636571270191)
13. <a id="src-ans_reductie"></a>Algemene Nederlandse Spraakkunst (2020). *Klinkerreductie (§1.5.1.2)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-16007631932865359)
14. <a id="src-ans_morfemen"></a>Algemene Nederlandse Spraakkunst (2020). *Fonologische eigenschappen van grammaticale morfemen (§1.2.5.1)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-15923931507886422)
15. <a id="src-ans_lettergreep"></a>Algemene Nederlandse Spraakkunst (2020). *Lettergreepverdeling (§1.2.1.3)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-15923926166525044)
16. <a id="src-ans_aanzet"></a>Algemene Nederlandse Spraakkunst (2020). *De aanzet van een lettergreep (§1.2.1.1)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-15923925578631224)
17. <a id="src-ans_stem"></a>Algemene Nederlandse Spraakkunst (2020). *Assimilatie van stem in obstruentclusters (§1.3.2)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-15989593125626851)
18. <a id="src-ans_stemvar"></a>Algemene Nederlandse Spraakkunst (2020). *Assimilatie van stem (§1.5.2.1)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-16007634862125968)
19. <a id="src-ans_plaats"></a>Algemene Nederlandse Spraakkunst (2020). *Assimilatie van articulatieplaats (§1.5.2.2)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-16007635433147268)
20. <a id="src-ans_leen"></a>Algemene Nederlandse Spraakkunst (2020). *De uitspraak van leenwoorden (§1.1.2.1.7)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-16043942069723545)
21. <a id="src-ans_klem"></a>Algemene Nederlandse Spraakkunst (2020). *Woorden met klemtoondragende suffixen (§1.6.4.2)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-15995718746310255)
22. <a id="src-ans_flexie"></a>Algemene Nederlandse Spraakkunst (2020). *Klemtoon en flexie (§1.6.2)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-15995717283273699)
23. <a id="src-ans_samen"></a>Algemene Nederlandse Spraakkunst (2020). *De klemtoon in nominale samenstellingen (§1.6.5.1)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-15995720719747231)
24. <a id="src-ans_neutraal"></a>Algemene Nederlandse Spraakkunst (2020). *Woorden met klemtoonneutrale suffixen (§1.6.4.1)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-15995718358902782)
25. <a id="src-ans_klemschuif"></a>Algemene Nederlandse Spraakkunst (2020). *Woorden met klemtoonverschuivende suffixen (§1.6.4.3)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-15995719311119976)
26. <a id="src-ans_bijw"></a>Algemene Nederlandse Spraakkunst (2020). *Klemtoon in samengestelde voorzetsels en bijwoorden (§1.6.5.4)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-15995721933056423)
27. <a id="src-int2023"></a>Instituut voor de Nederlandse Taal (2023). *Dutch IPA data (ipa-dict, nl)*. open-dict-data. [github.com](https://github.com/open-dict-data/ipa-dict/blob/master/data/nl.txt)
28. <a id="src-ans_n_deletie"></a>Algemene Nederlandse Spraakkunst (2020). *Deletie van n (§1.5.2.7)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-16007638836670862)
29. <a id="src-stroop2017"></a>Stroop, J. (2017). *‘Wij zeggen gewoon van Uitrecht’*. Neerlandistiek. [neerlandistiek.nl](https://neerlandistiek.nl/2017/08/wij-zeggen-gewoon-van-uitrecht)
30. <a id="src-enwiktionary_nl"></a>Wiktionary contributors (2026). *Wiktionary, the free dictionary: Dutch entries*. Wikimedia Foundation. [en.wiktionary.org](https://en.wiktionary.org/wiki/Category:Dutch_numerals)
31. <a id="src-nlwiktionary"></a>Wiktionary contributors (2026). *WikiWoordenboek*. Wikimedia Foundation. [nl.wiktionary.org](https://nl.wiktionary.org/wiki/honderdacht)
32. <a id="src-ans_klemtoon_telwoorden"></a>Algemene Nederlandse Spraakkunst (2020). *Klemtoon in samengestelde telwoorden (§1.6.5.5)*. Instituut voor de Nederlandse Taal. [e-ans.ivdnt.org](https://e-ans.ivdnt.org/topics/pid/topic-15995722296708807)
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

Every row of the board that scores this spec. PER is the phoneme error rate against the dataset. A gold row is human work, a silver row is a language model's label, and a generated row is the output of another tool. Only a row marked as gating can promote or block the spec. The [dataset catalogue](../evaluation/datasets.md) describes each set.

| Dataset | Row tag | Class | Provenance | Licence | Words | PER | Gates |
|:--|:--|:--|:--|:--|--:|--:|:--|
| `wikipron` ([CUNY-CL/wikipron](https://github.com/CUNY-CL/wikipron)) | `nl-NL` | gold | crowd-scraped | Wiktionary terms: CC BY-SA and GFDL | 45872 | 0.1575 | yes |
| `ipadict` ([open-dict-data/ipa-dict](https://github.com/open-dict-data/ipa-dict)) | `nl-NL` | generated | machine-generated | MIT, each file its own | 117869 | 0.2186 | yes |
| `ipa_childes` ([fdemelo/ipa-childes-split](https://huggingface.co/datasets/fdemelo/ipa-childes-split)) | `nl-NL` | generated | espeak-derived | CC BY 4.0 | 8108 | 0.2500 | no |
| `vox_communis` ([fdemelo/vox-communis-parallel-g2p](https://huggingface.co/datasets/fdemelo/vox-communis-parallel-g2p)) | `nl-NL` | generated | epitran-derived | CC0 1.0 | 25905 | 0.3807 | no |
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 61 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Alveolar | Postalveolar | Palatal | Velar | Uvular | Glottal |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b p |  | d t |  |  | k ɡ |  |  |
| Affricate |  |  | ts | tʃ |  |  |  |  |
| Nasal | m |  | n |  |  | ŋ |  |  |
| Trill |  |  | r |  |  |  | ʀ |  |
| Tap |  |  | ɾ |  |  |  |  |  |
| Fricative | β̞ | f v | s z | ʃ ʒ |  | x ɣ | ʁ χ | h ɦ |
| Approximant |  | ʋ | ɹ |  | j |  |  |  |
| Lateral approximant |  |  | l ɫ |  |  |  |  |  |

| Vowels | Front | Central | Back |
|:--|:-:|:-:|:-:|
| Close | i iː i̞ y yː |  | u uː |
| Near-close | ɪ ʏ |  |  |
| Close-mid | e eː ø øː |  | o oː |
| Mid |  | ə |  |
| Open-mid | œ œː ɛ ɛː |  | ɔ ʌ |
| Open | aː |  | ɑ ɒː |

Sequences that the spec writes as one unit: [eᵊ] [oᵊ] [w] [øᵊ].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨a⟩ | [ɑ] | default [ɑ] · open syllable [aː] |
| ⟨aa⟩ | [aː] |  |
| ⟨aai⟩ | [aːi] | before vowel [aːj] · default [aːi] |
| ⟨aauw⟩ | [ɑu] |  |
| ⟨ai⟩ | [aːi] |  |
| ⟨au⟩ | [ɑu] |  |
| ⟨auw⟩ | [ɑu] |  |
| ⟨b⟩ | [b] | default [b] · word final [p] |
| ⟨berg⟩ | [bɛɹχ] |  |
| ⟨brecht⟩ | [brɛχt] |  |
| ⟨c⟩ | [k] [s] | before e [s] · before i [s] · default [k] |
| ⟨ch⟩ | [χ] |  |
| ⟨d⟩ | [d] | default [d] · word final [t] |
| ⟨e⟩ | [ɛ] [ə] | default [ɛ] [ə] · first pretonic [eː] · nucleus stem closed [ɛ] · nucleus stem open [eː] · nucleus stressed closed [ɛ] · nucleus stressed open [eː] · posttonic [ə] · pretonic [eː] |
| ⟨eau⟩ | [oː] |  |
| ⟨ee⟩ | [eː] |  |
| ⟨eeuw⟩ | [eːu] | before vowel [eːʋ] · default [eːu] |
| ⟨ei⟩ | [ɛi] |  |
| ⟨eij⟩ | [ɛi] |  |
| ⟨eu⟩ | [øː] |  |
| ⟨eé⟩ | [eː] |  |
| ⟨f⟩ | [f] |  |
| ⟨g⟩ | [ɣ] [x] | default [χ] · word final [χ] |
| ⟨h⟩ | [ɦ] | default [ɦ] · word initial [ɦ] |
| ⟨i⟩ | [ɪ] | default [ɪ] · open syllable [i] |
| ⟨ie⟩ | [i] |  |
| ⟨ieu⟩ | [jøː] |  |
| ⟨ieuw⟩ | [iu] | before vowel [iʋ] · default [iu] |
| ⟨ij⟩ | [ɛi] |  |
| ⟨isch⟩ | [is] |  |
| ⟨j⟩ | [j] |  |
| ⟨k⟩ | [k] |  |
| ⟨kerk⟩ | [kɛɹk] |  |
| ⟨l⟩ | [l] |  |
| ⟨m⟩ | [m] |  |
| ⟨n⟩ | [n] |  |
| ⟨ng⟩ | [ŋ] |  |
| ⟨nk⟩ | [ŋk] |  |
| ⟨o⟩ | [ɔ] | default [ɔ] · open syllable [oː] |
| ⟨oe⟩ | [u] |  |
| ⟨oei⟩ | [ui] | before vowel [uj] · default [ui] |
| ⟨oi⟩ | [ɔi] |  |
| ⟨oo⟩ | [oː] |  |
| ⟨ooi⟩ | [oːi] | before vowel [oːj] · default [oːi] |
| ⟨ou⟩ | [ɑu] |  |
| ⟨ouw⟩ | [ɑu] |  |
| ⟨p⟩ | [p] |  |
| ⟨ph⟩ | [f] |  |
| ⟨q⟩ | [k] |  |
| ⟨qu⟩ | [kʋ] |  |
| ⟨r⟩ | [r] [ʁ] |  |
| ⟨s⟩ | [s] |  |
| ⟨sj⟩ | [ʃ] |  |
| ⟨t⟩ | [t] |  |
| ⟨th⟩ | [t] |  |
| ⟨u⟩ | [ʏ] | default [ʏ] · open syllable [y] |
| ⟨ui⟩ | [œy] |  |
| ⟨uij⟩ | [œy] |  |
| ⟨uu⟩ | [y] |  |
| ⟨uw⟩ | [yu] | before vowel [yʋ] · default [yu] |
| ⟨uy⟩ | [œy] |  |
| ⟨v⟩ | [v] [f] | default [v] · word final [f] |
| ⟨veld⟩ | [vɛld] [vɛlt] | default [vɛld] · word final [vɛlt] |
| ⟨w⟩ | [ʋ] |  |
| ⟨x⟩ | [ks] |  |
| ⟨y⟩ | [i] [j] [ei̞] |  |
| ⟨z⟩ | [z] [s] | default [z] · word final [s] |
| ⟨à⟩ | [ɑ] | default [ɑ] · open syllable [aː] |
| ⟨á⟩ | [ɑ] | default [ɑ] · open syllable [aː] |
| ⟨áa⟩ | [aː] |  |
| ⟨áai⟩ | [aːi] | before vowel [aːj] · default [aːi] |
| ⟨áu⟩ | [ɑu] |  |
| ⟨áuw⟩ | [ɑu] |  |
| ⟨áá⟩ | [aː] |  |
| ⟨áái⟩ | [aːi] | before vowel [aːj] · default [aːi] |
| ⟨ááuw⟩ | [ɑu] |  |
| ⟨áí⟩ | [aːi] |  |
| ⟨áú⟩ | [ɑu] |  |
| ⟨áúw⟩ | [ɑu] |  |
| ⟨â⟩ | [ɑ] | default [ɑ] · open syllable [aː] |
| ⟨ã⟩ | [ɑ] | default [ɑ] · open syllable [aː] |
| ⟨ä⟩ | [ɛ] | default [ɛ] · open syllable [eː] |
| ⟨å⟩ | [ɔ] | default [ɔ] · open syllable [oː] |
| ⟨ç⟩ | [s] |  |
| ⟨è⟩ | [ɛ] |  |
| ⟨é⟩ | [eː] | closed syllable [ɛ] · default [eː] |
| ⟨ée⟩ | [eː] |  |
| ⟨éi⟩ | [ɛi] |  |
| ⟨éáu⟩ | [oː] |  |
| ⟨éé⟩ | [eː] |  |
| ⟨ééuw⟩ | [eːu] | before vowel [eːʋ] · default [eːu] |
| ⟨éí⟩ | [ɛi] |  |
| ⟨éú⟩ | [øː] |  |
| ⟨ê⟩ | [ɛ] |  |
| ⟨ë⟩ | [ə] | default [ə] · nucleus stressed closed [ɛ] · nucleus stressed open [eː] |
| ⟨ëe⟩ | [eː] |  |
| ⟨ëi⟩ | [ɛi] |  |
| ⟨ì⟩ | [ɪ] | default [ɪ] · open syllable [i] |
| ⟨í⟩ | [ɪ] | default [ɪ] · open syllable [i] |
| ⟨íe⟩ | [i] |  |
| ⟨íj⟩ | [ɛi] |  |
| ⟨íé⟩ | [i] |  |
| ⟨íéu⟩ | [jøː] |  |
| ⟨íéuw⟩ | [iu] | before vowel [iʋ] · default [iu] |
| ⟨î⟩ | [ɪ] | default [ɪ] · open syllable [i] |
| ⟨ï⟩ | [ɪ] | default [ɪ] · open syllable [i] |
| ⟨ïe⟩ | [i] |  |
| ⟨ñ⟩ | [nj] |  |
| ⟨ò⟩ | [ɔ] | default [ɔ] · open syllable [oː] |
| ⟨ó⟩ | [ɔ] | default [ɔ] · open syllable [oː] |
| ⟨óe⟩ | [u] |  |
| ⟨óei⟩ | [ui] | before vowel [uj] · default [ui] |
| ⟨óo⟩ | [oː] |  |
| ⟨óoi⟩ | [oːi] | before vowel [oːj] · default [oːi] |
| ⟨óu⟩ | [ɑu] |  |
| ⟨óuw⟩ | [ɑu] |  |
| ⟨óé⟩ | [u] |  |
| ⟨óéi⟩ | [ui] | before vowel [uj] · default [ui] |
| ⟨óí⟩ | [ɔi] |  |
| ⟨óó⟩ | [oː] |  |
| ⟨óói⟩ | [oːi] | before vowel [oːj] · default [oːi] |
| ⟨óú⟩ | [ɑu] |  |
| ⟨óúw⟩ | [ɑu] |  |
| ⟨ô⟩ | [ɔ] | default [ɔ] · open syllable [oː] |
| ⟨ö⟩ | [ɔ] | default [ɔ] · open syllable [oː] |
| ⟨ø⟩ | [øː] |  |
| ⟨ù⟩ | [ʏ] | default [ʏ] · open syllable [y] |
| ⟨ú⟩ | [ʏ] | default [ʏ] · open syllable [y] |
| ⟨úi⟩ | [œy] |  |
| ⟨úu⟩ | [y] |  |
| ⟨úw⟩ | [yu] | before vowel [yʋ] · default [yu] |
| ⟨úí⟩ | [œy] |  |
| ⟨úú⟩ | [y] |  |
| ⟨û⟩ | [ʏ] | default [ʏ] · open syllable [y] |
| ⟨ü⟩ | [y] | default [ʏ] · open syllable [y] |

Stress falls on the first syllable by default. A written ⟨á⟩ ⟨é⟩ ⟨í⟩ ⟨ó⟩ ⟨ú⟩ marks the stressed vowel. These endings take final stress: ⟨-ment⟩ ⟨-dent⟩ ⟨-cent⟩ ⟨-sent⟩ ⟨-lent⟩ ⟨-tent⟩ ⟨-rent⟩ ⟨-nent⟩ ⟨-ïënt⟩ ⟨-uent⟩ ⟨-teit⟩ ⟨-oneel⟩ ⟨-ieel⟩ ⟨-ueel⟩ ⟨-ineel⟩ ⟨-siek⟩ ⟨-tiek⟩ ⟨-riek⟩ ⟨-niek⟩ ⟨-liek⟩ ⟨-diek⟩ ⟨-miek⟩ ⟨-giek⟩ ⟨-hiek⟩ ⟨-fiek⟩ ⟨-muziek⟩ ⟨-tief⟩ ⟨-sief⟩ ⟨-chief⟩ ⟨-arief⟩ ⟨-cief⟩ ⟨-caal⟩ ⟨-saal⟩ ⟨-gaal⟩ ⟨-faal⟩ ⟨-naal⟩ ⟨-iaal⟩ ⟨-raal⟩ ⟨-daal⟩ ⟨-eaal⟩ ⟨-ormaal⟩ ⟨-imaal⟩ ⟨-etaal⟩ ⟨-utaal⟩ ⟨-otaal⟩ ⟨-ntaal⟩ ⟨-ikaal⟩ ⟨-okaal⟩ ⟨-air⟩ ⟨-teur⟩ ⟨-seur⟩ ⟨-neur⟩ ⟨-lleur⟩ ⟨-ieur⟩ ⟨-cheur⟩ ⟨-ffeur⟩ ⟨-sadeur⟩ ⟨-udeur⟩ ⟨-ceur⟩ ⟨-iaat⟩ ⟨-oraat⟩ ⟨-uraat⟩ ⟨-araat⟩ ⟨-iraat⟩ ⟨-eraat⟩ ⟨-craat⟩ ⟨-ivaat⟩ ⟨-ikaat⟩ ⟨-ocaat⟩ ⟨-ldaat⟩ ⟨-idaat⟩ ⟨-anaat⟩ ⟨-enaat⟩ ⟨-inaat⟩ ⟨-onaat⟩ ⟨-imaat⟩ ⟨-ormaat⟩ ⟨-ultaat⟩ ⟨-ulaat⟩ ⟨-olaat⟩ ⟨-opaat⟩ ⟨-skaat⟩ ⟨-logie⟩ ⟨-grafie⟩ ⟨-nomie⟩ ⟨-loog⟩ ⟨-graaf⟩ ⟨-theek⟩ ⟨-foon⟩ ⟨-steem⟩ ⟨-czeem⟩ ⟨-iadeem⟩ ⟨-tiel⟩ ⟨-biel⟩ ⟨-ciel⟩ ⟨-riel⟩ ⟨-miel⟩ ⟨-eniel⟩ ⟨-fiel⟩ ⟨-siel⟩ ⟨-giel⟩ ⟨-ieus⟩ ⟨-nuut⟩ ⟨-tuut⟩ ⟨-kruut⟩ ⟨-cuut⟩ ⟨-puut⟩ ⟨-luut⟩ ⟨-buut⟩ ⟨-oir⟩ ⟨-tant⟩ ⟨-sant⟩ ⟨-nant⟩ ⟨-iant⟩ ⟨-gant⟩ ⟨-mant⟩ ⟨-cant⟩ ⟨-vant⟩ ⟨-eant⟩ ⟨-rant⟩ ⟨-alant⟩ ⟨-dant⟩ ⟨-ikant⟩ ⟨-erij⟩ ⟨-eerd⟩ ⟨-teres⟩ ⟨-verlies⟩ ⟨-advies⟩ ⟨-servies⟩ ⟨-ëel⟩ ⟨-ëet⟩ ⟨-ënt⟩ ⟨-ïef⟩ ⟨-ïek⟩ ⟨-ïst⟩ ⟨-ëert⟩ ⟨-ëerd⟩ ⟨-trie⟩ ⟨-opie⟩ ⟨-omie⟩ ⟨-anie⟩ ⟨-cratie⟩ ⟨-thie⟩ ⟨-fonie⟩ ⟨-obie⟩ ⟨-amie⟩ ⟨-psie⟩ ⟨-hemie⟩ ⟨-ypie⟩ ⟨-ofie⟩ ⟨-odie⟩ ⟨-rchie⟩ ⟨-filie⟩ ⟨-rapie⟩ ⟨-nesie⟩ ⟨-ymie⟩ ⟨-genie⟩ ⟨-agie⟩ ⟨-ynie⟩ ⟨-tterie⟩ ⟨-sserie⟩ ⟨-pedie⟩ ⟨-rmie⟩ ⟨-eert⟩ ⟨-foor⟩ ⟨-ndoor⟩ ⟨-emin⟩ ⟨-agent⟩ ⟨-igent⟩ ⟨-rgent⟩ ⟨-nist⟩ ⟨-list⟩ ⟨-rist⟩ ⟨-tist⟩ ⟨-dist⟩ ⟨-sist⟩ ⟨-hist⟩ ⟨-cist⟩ ⟨-yist⟩ ⟨-guist⟩ ⟨-alist⟩ ⟨-imist⟩ ⟨-emist⟩ ⟨-omist⟩ ⟨-ivist⟩ ⟨-ervist⟩ ⟨-ogist⟩ ⟨-ergie⟩ ⟨-urgie⟩ ⟨-lerie⟩ ⟨-rkent⟩ ⟨-obeer⟩ ⟨-teer⟩ ⟨-seer⟩ ⟨-teurs⟩ ⟨-neer⟩ ⟨-ceer⟩ ⟨-reer⟩ ⟨-niem⟩ ⟨-nteel⟩ ⟨-rnij⟩ ⟨-ieer⟩ ⟨-irs⟩ ⟨-udeer⟩ ⟨-creet⟩ ⟨-joen⟩ ⟨-onoom⟩ ⟨-oscoop⟩ ⟨-uleer⟩ ⟨-ueer⟩ ⟨-ndeer⟩ ⟨-tants⟩ ⟨-seurs⟩ ⟨-sants⟩ ⟨-oleer⟩ ⟨-neurs⟩ ⟨-egeer⟩ ⟨-ormeer⟩ ⟨-arkeer⟩ ⟨-geen⟩ ⟨-enin⟩ ⟨-enier⟩ ⟨-ents⟩ ⟨-olet⟩ ⟨-eins⟩ ⟨-enop⟩ ⟨-ureel⟩ ⟨-niers⟩ ⟨-neens⟩ ⟨-liers⟩ ⟨-enuit⟩ ⟨-ciers⟩ ⟨-sier⟩ ⟨-arch⟩ ⟨-onet⟩ ⟨-orheen⟩ ⟨-serveer⟩ ⟨-ceaan⟩ ⟨-fiaan⟩ ⟨-giaan⟩ ⟨-hiaan⟩ ⟨-icaan⟩ ⟨-itaan⟩ ⟨-liaan⟩ ⟨-rdiaan⟩ ⟨-riaan⟩ ⟨-rtiaan⟩ ⟨-scaan⟩ ⟨-siaan⟩ ⟨-caans⟩ ⟨-daans⟩ ⟨-iaans⟩ ⟨-jaans⟩ ⟨-kkaans⟩ ⟨-laans⟩ ⟨-maans⟩ ⟨-paans⟩ ⟨-raans⟩ ⟨-taans⟩ ⟨-ubaans⟩ ⟨-vaans⟩ ⟨-zaans⟩ ⟨-afrikaans⟩ ⟨-xikaans⟩ ⟨-afrikaan⟩ ⟨-xikaan⟩ ⟨-anees⟩ ⟨-amees⟩ ⟨-enees⟩ ⟨-kinees⟩ ⟨-linees⟩ ⟨-nnees⟩ ⟨-olees⟩ ⟨-onees⟩ ⟨-uinees⟩ ⟨-ceens⟩ ⟨-meens⟩. These endings take the penult: ⟨-atoren⟩ ⟨-ssoren⟩ ⟨-itoren⟩ ⟨-utoren⟩ ⟨-ktronen⟩ ⟨-eutronen⟩ ⟨-ie⟩ ⟨-ties⟩ ⟨-sies⟩ ⟨-isch⟩ ⟨-isme⟩ ⟨-ator⟩ ⟨-aine⟩ ⟨-cine⟩ ⟨-dine⟩ ⟨-eine⟩ ⟨-fine⟩ ⟨-gine⟩ ⟨-pine⟩ ⟨-rine⟩ ⟨-sine⟩ ⟨-xine⟩ ⟨-ade⟩ ⟨-ose⟩ ⟨-ette⟩ ⟨-esse⟩ ⟨-itis⟩ ⟨-aire⟩ ⟨-asme⟩ ⟨-abel⟩ ⟨-ibel⟩ ⟨-zaam⟩ ⟨-ijzelf⟩ ⟨-iseren⟩ ⟨-ceren⟩ ⟨-neren⟩ ⟨-seren⟩ ⟨-ueren⟩ ⟨-lleren⟩ ⟨-rreren⟩ ⟨-ireren⟩ ⟨-ureren⟩ ⟨-oreren⟩ ⟨-treren⟩ ⟨-rteren⟩ ⟨-cteren⟩ ⟨-ificeren⟩ ⟨-fieren⟩ ⟨-nieren⟩ ⟨-lieren⟩ ⟨-ideren⟩ ⟨-oleren⟩ ⟨-quieren⟩ ⟨-queren⟩ ⟨-gneren⟩ ⟨-teerde⟩ ⟨-iseerd⟩ ⟨-tbaar⟩ ⟨-kbaar⟩ ⟨-mbaar⟩ ⟨-pbaar⟩ ⟨-sbaar⟩ ⟨-fbaar⟩ ⟨-dbaar⟩ ⟨-aalbaar⟩ ⟨-oelbaar⟩ ⟨-telbaar⟩ ⟨-ulbaar⟩ ⟨-eerbaar⟩ ⟨-oorbaar⟩ ⟨-uurbaar⟩ ⟨-voerbaar⟩ ⟨-agbaar⟩ ⟨-aagbaar⟩ ⟨-uigbaar⟩ ⟨-oogbaar⟩ ⟨-eegbaar⟩ ⟨-sering⟩ ⟨-rdig⟩ ⟨-stig⟩ ⟨-oedig⟩ ⟨-atig⟩ ⟨-nnig⟩ ⟨-artig⟩ ⟨-illig⟩ ⟨-ldig⟩ ⟨-dadig⟩ ⟨-oelig⟩ ⟨-ttig⟩ ⟨-urlijk⟩ ⟨-eglijk⟩ ⟨-zichtig⟩ ⟨-lering⟩ ⟨-cering⟩ ⟨-ëren⟩ ⟨-ënten⟩ ⟨-ïsme⟩ ⟨-reren⟩ ⟨-uleren⟩ ⟨-ileren⟩ ⟨-cieren⟩ ⟨-aferen⟩ ⟨-aleren⟩ ⟨-oderen⟩ ⟨-atteren⟩ ⟨-ormeren⟩ ⟨-ogeren⟩ ⟨-eerde⟩ ⟨-eerden⟩ ⟨-wekkend⟩ ⟨-menteren⟩ ⟨-mitteren⟩ ⟨-tiveren⟩ ⟨-cuteren⟩ ⟨-sisteren⟩ ⟨-senteren⟩ ⟨-rigeren⟩ ⟨-vesteren⟩ ⟨-testeren⟩ ⟨-sorberen⟩ ⟨-penderen⟩ ⟨-oteren⟩ ⟨-arderen⟩ ⟨-arkeren⟩ ⟨-opereren⟩ ⟨-cepteren⟩ ⟨-proberen⟩ ⟨-ngbaar⟩ ⟨-wbaar⟩ ⟨-oonbaar⟩ ⟨-ooflijk⟩ ⟨-kage⟩ ⟨-iage⟩ ⟨-otage⟩ ⟨-flage⟩ ⟨-urage⟩ ⟨-arage⟩ ⟨-agage⟩ ⟨-ssage⟩ ⟨-etage⟩ ⟨-nage⟩ ⟨-ntage⟩ ⟨-llage⟩ ⟨-gage⟩ ⟨-citeren⟩ ⟨-fiteren⟩ ⟨-riteren⟩ ⟨-siteren⟩ ⟨-miteren⟩ ⟨-biteren⟩ ⟨-diteren⟩ ⟨-niteren⟩ ⟨-viteren⟩ ⟨-tuderen⟩ ⟨-cluderen⟩ ⟨-luderen⟩ ⟨-rauderen⟩ ⟨-nuderen⟩ ⟨-wezig⟩ ⟨-ducten⟩ ⟨-tember⟩ ⟨-vember⟩ ⟨-cember⟩ ⟨-ulteren⟩ ⟨-erijen⟩ ⟨-uchtig⟩ ⟨-ieme⟩ ⟨-rakels⟩ ⟨-takels⟩ ⟨-bakels⟩ ⟨-nakels⟩ ⟨-iakels⟩ ⟨-rkenbaar⟩ ⟨-winbaar⟩ ⟨-dienbaar⟩ ⟨-eenbaar⟩ ⟨-staanbaar⟩ ⟨-tieken⟩ ⟨-tieven⟩ ⟨-nces⟩ ⟨-handig⟩ ⟨-ires⟩ ⟨-tente⟩ ⟨-ators⟩ ⟨-ologen⟩ ⟨-ioenen⟩ ⟨-keurig⟩ ⟨-ture⟩ ⟨-cale⟩ ⟨-rakel⟩ ⟨-takel⟩ ⟨-bakel⟩ ⟨-nakel⟩ ⟨-iakel⟩ ⟨-ressen⟩ ⟨-nisten⟩ ⟨-ance⟩ ⟨-ieuze⟩ ⟨-dente⟩ ⟨-ntele⟩ ⟨-cure⟩ ⟨-nente⟩ ⟨-imale⟩ ⟨-theken⟩ ⟨-nieken⟩ ⟨-eralen⟩ ⟨-craten⟩ ⟨-identen⟩ ⟨-andalen⟩ ⟨-liere⟩ ⟨-mente⟩ ⟨-lente⟩ ⟨-cente⟩ ⟨-tisten⟩ ⟨-santen⟩ ⟨-lieken⟩ ⟨-ueuze⟩ ⟨-tuten⟩ ⟨-uleuze⟩ ⟨-tielen⟩ ⟨-teinen⟩ ⟨-sieten⟩ ⟨-rmonen⟩ ⟨-mieten⟩ ⟨-manten⟩ ⟨-ivoren⟩ ⟨-inelen⟩ ⟨-histen⟩ ⟨-fielen⟩ ⟨-dieten⟩ ⟨-cisten⟩ ⟨-orieten⟩ ⟨-oire⟩ ⟨-joenen⟩ ⟨-presteren⟩ ⟨-rresteren⟩ ⟨-hanteren⟩ ⟨-planteren⟩ ⟨-nervaren⟩ ⟨-zikanten⟩ ⟨-paraderen⟩ ⟨-egraderen⟩ ⟨-ndermijnen⟩ ⟨-scenten⟩ ⟨-facturen⟩ ⟨-alisten⟩ ⟨-elisten⟩ ⟨-llisten⟩ ⟨-olisten⟩ ⟨-ulisten⟩ ⟨-amenten⟩ ⟨-rdementen⟩ ⟨-igementen⟩ ⟨-zelementen⟩ ⟨-plementen⟩ ⟨-enementen⟩ ⟨-rementen⟩ ⟨-issementen⟩ ⟨-rtementen⟩ ⟨-limenten⟩ ⟨-rtimenten⟩ ⟨-sumenten⟩ ⟨-aranten⟩ ⟨-eranten⟩ ⟨-granten⟩ ⟨-iranten⟩ ⟨-iltranten⟩ ⟨-onstranten⟩ ⟨-guranten⟩ ⟨-trering⟩ ⟨-serveren⟩ ⟨-itanten⟩ ⟨-ontanten⟩ ⟨-ptanten⟩ ⟨-estanten⟩ ⟨-utanten⟩ ⟨-iciteiten⟩ ⟨-diteiten⟩ ⟨-liteiten⟩ ⟨-miteiten⟩ ⟨-niteiten⟩ ⟨-riteiten⟩ ⟨-ositeiten⟩ ⟨-rsiteiten⟩ ⟨-titeiten⟩ ⟨-uiteiten⟩ ⟨-siviteiten⟩ ⟨-atenten⟩ ⟨-ittenten⟩ ⟨-ateuren⟩ ⟨-iteuren⟩ ⟨-oteuren⟩ ⟨-satijnen⟩ ⟨-ntijnen⟩ ⟨-rtijnen⟩ ⟨-stijnen⟩ ⟨-dozijnen⟩ ⟨-rozijnen⟩ ⟨-onairen⟩ ⟨-tairen⟩ ⟨-berale⟩ ⟨-ederale⟩ ⟨-nerale⟩ ⟨-terale⟩ ⟨-likanen⟩ ⟨-rikanen⟩ ⟨-lkanen⟩ ⟨-rkanen⟩ ⟨-ormele⟩ ⟨-bundig⟩ ⟨-dkundig⟩ ⟨-kkundig⟩ ⟨-lkundig⟩ ⟨-rkundig⟩ ⟨-skundig⟩ ⟨-tkundig⟩ ⟨-cades⟩ ⟨-iades⟩ ⟨-kkades⟩ ⟨-apades⟩ ⟨-sades⟩ ⟨-eages⟩ ⟨-kages⟩ ⟨-alages⟩ ⟨-sonages⟩ ⟨-arages⟩ ⟨-etages⟩ ⟨-otages⟩ ⟨-ficante⟩ ⟨-dante⟩ ⟨-fante⟩ ⟨-gante⟩ ⟨-iante⟩ ⟨-jante⟩ ⟨-kante⟩ ⟨-lante⟩ ⟨-mante⟩ ⟨-nante⟩ ⟨-rante⟩ ⟨-sante⟩ ⟨-itante⟩ ⟨-ntante⟩ ⟨-estante⟩ ⟨-utante⟩ ⟨-vante⟩ ⟨-edies⟩ ⟨-rieure⟩ ⟨-lleure⟩ ⟨-neure⟩ ⟨-ateure⟩ ⟨-iteure⟩ ⟨-oteure⟩ ⟨-ueure⟩ ⟨-legale⟩ ⟨-ubieke⟩ ⟨-iodieke⟩ ⟨-ifieke⟩ ⟨-rgieke⟩ ⟨-athieke⟩ ⟨-holieke⟩ ⟨-plieke⟩ ⟨-anieke⟩ ⟨-unieke⟩ ⟨-erieke⟩ ⟨-ntrieke⟩ ⟨-sieke⟩ ⟨-atieke⟩ ⟨-ntieke⟩ ⟨-ptieke⟩ ⟨-istieke⟩ ⟨-ystieke⟩ ⟨-biele⟩ ⟨-ciele⟩ ⟨-mofiele⟩ ⟨-giele⟩ ⟨-eniele⟩ ⟨-riele⟩ ⟨-ssiele⟩ ⟨-tiele⟩ ⟨-viele⟩ ⟨-sieve⟩ ⟨-atieve⟩ ⟨-ctieve⟩ ⟨-itieve⟩ ⟨-ntieve⟩ ⟨-ptieve⟩ ⟨-rtieve⟩ ⟨-stieve⟩ ⟨-utieve⟩ ⟨-ciste⟩ ⟨-diste⟩ ⟨-heiste⟩ ⟨-histe⟩ ⟨-ealiste⟩ ⟨-maliste⟩ ⟨-onaliste⟩ ⟨-raliste⟩ ⟨-taliste⟩ ⟨-ualiste⟩ ⟨-eliste⟩ ⟨-lliste⟩ ⟨-oliste⟩ ⟨-uliste⟩ ⟨-miste⟩ ⟨-niste⟩ ⟨-riste⟩ ⟨-siste⟩ ⟨-tiste⟩ ⟨-juiste⟩ ⟨-iviste⟩ ⟨-banale⟩ ⟨-enale⟩ ⟨-inale⟩ ⟨-nnale⟩ ⟨-onale⟩ ⟨-inele⟩ ⟨-ionele⟩ ⟨-morele⟩ ⟨-urele⟩ ⟨-price⟩ ⟨-atrice⟩ ⟨-lectrice⟩ ⟨-rectrice⟩ ⟨-basale⟩ ⟨-rsale⟩ ⟨-ssale⟩ ⟨-fatale⟩ ⟨-enatale⟩ ⟨-oetale⟩ ⟨-gitale⟩ ⟨-nitale⟩ ⟨-vitale⟩ ⟨-mentale⟩ ⟨-inentale⟩ ⟨-rontale⟩ ⟨-zontale⟩ ⟨-otale⟩ ⟨-utale⟩ ⟨-hures⟩ ⟨-pures⟩ ⟨-sures⟩ ⟨-tures⟩ ⟨-hete⟩ ⟨-iete⟩ ⟨-plete⟩ ⟨-rete⟩ ⟨-lerering⟩ ⟨-grering⟩ ⟨-orering⟩ ⟨-xiste⟩ ⟨-grafiste⟩ ⟨-bleren⟩ ⟨-iberen⟩ ⟨-iperen⟩ ⟨-lameren⟩ ⟨-ocheren⟩ ⟨-rieren⟩ ⟨-rimeren⟩ ⟨-umeren⟩ ⟨-xeren⟩ ⟨-yeren⟩ ⟨-onering⟩ ⟨-tivering⟩ ⟨-daanse⟩ ⟨-iaanse⟩ ⟨-kaanse⟩ ⟨-maanse⟩ ⟨-ianen⟩ ⟨-ropese⟩ ⟨-inese⟩ ⟨-enese⟩ ⟨-tese⟩ ⟨-nezen⟩.

Whole-word exceptions (43): ⟨'k⟩ [ək], ⟨'m⟩ [əm], ⟨'n⟩ [ən], ⟨'r⟩ [ər], ⟨'s⟩ [əs], ⟨'t⟩ [ət], ⟨bevel⟩ [bəˈvɛl], ⟨controle⟩ [kɔnˈtrɒːlə], ⟨d'r⟩ [dər], ⟨da's⟩ [dɑs], ⟨de⟩ [də], ⟨een⟩ [ən], ⟨email⟩ [eiˈmɑj], ⟨gestel⟩ [χəˈstɛl], ⟨gezel⟩ [χəˈzɛl], ⟨gezwel⟩ [χəˈzʋɛl], ⟨het⟩ [ət], ⟨je⟩ [jə], ⟨m'n⟩ [mən], ⟨me⟩ [mə], ⟨miljoen⟩ [məlˈjun], ⟨mislopen⟩ [ˈmɪsloupən], ⟨nogal⟩ [nɔˈχɑl], ⟨onderdruk⟩ [ˈɔndəɹdrʏk], ⟨onderdrukken⟩ [ˈɔndəɹdrʏkən], ⟨ongelijk⟩ [ˈɔŋχəlɛik], ⟨overkomen⟩ [ouvəɹˈkoumən], ⟨overleg⟩ [ouvəɹˈlɛχ], ⟨overleggen⟩ [ouvəɹˈlɛχən], ⟨overstromen⟩ [ˈouvəɹstroumən], and 13 more in the spec file.

Grammatical endings: ⟨-air⟩ [ɛːɹ], ⟨-aire⟩ [ɛːrə], ⟨-ctie⟩ [ksi], ⟨-cties⟩ [ksis], ⟨-ntie⟩ [nsi], ⟨-nties⟩ [nsis], ⟨-ptie⟩ [psi], ⟨-pties⟩ [psis], ⟨-stie⟩ [sti], ⟨-sties⟩ [stis], ⟨-tie⟩ [tsi], ⟨-ties⟩ [tsis].
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 303 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

| Rule | Change | Example | Cited |
|:--|:--|:--|:--|
| `NL_TI_AFTER_S` | /t/ → [t], spelled ⟨t⟩, after ⟨s⟩, before ⟨i⟩ ⟨ie⟩, with more context in the spec | - | - |
| `NL_TI_AFTER_R` | /t/ → [ts], spelled ⟨t⟩, after ⟨r⟩, before ⟨i⟩ ⟨ie⟩, with more context in the spec | - | - |
| `NL_CI_AFTER_S` | /s k/ → [s], spelled ⟨c⟩, after ⟨s⟩, before ⟨i⟩ ⟨ie⟩, with more context in the spec | - | - |
| `NL_TI_VOWEL_AFTER_S_R` | /ɪ i/ → [i], spelled ⟨i⟩ ⟨ie⟩, after ⟨t⟩, before ⟨a⟩ ⟨aa⟩ ⟨e⟩ ⟨ë⟩, with more context in the spec | - | - |
| `NL_CI_VOWEL_AFTER_S` | /ɪ i/ → [i], spelled ⟨i⟩ ⟨ie⟩, after ⟨c⟩, before ⟨a⟩ ⟨aa⟩ ⟨e⟩ ⟨ë⟩, with more context in the spec | - | - |
| `NL_CI_SH_A` | /s k/ → [ʃ], spelled ⟨c⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_TI_SH_A` | /t/ → [ʃ], after a consonant, spelled ⟨t⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_TI_TSH_A` | /t/ → [tʃ], after a vowel, spelled ⟨t⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_CI_SH_IEE` | /s k/ → [ʃ], spelled ⟨c⟩, before ⟨ie⟩, with more context in the spec | - | - |
| `NL_TI_SH_IEE` | /t/ → [ʃ], after a consonant, spelled ⟨t⟩, before ⟨ie⟩, with more context in the spec | - | - |
| `NL_TI_TSH_IEE` | /t/ → [tʃ], after a vowel, spelled ⟨t⟩, before ⟨ie⟩, with more context in the spec | - | - |
| `NL_CI_SH_IER` | /s k/ → [ʃ], pretonic, spelled ⟨c⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_TI_SH_IER` | /t/ → [ʃ], pretonic, after a consonant, spelled ⟨t⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_TI_TSH_IER` | /t/ → [tʃ], pretonic, after a vowel, spelled ⟨t⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_CI_SH_AT` | /s k/ → [ʃ], pretonic, spelled ⟨c⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_TI_SH_AT` | /t/ → [ʃ], pretonic, after a consonant, spelled ⟨t⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_TI_TSH_AT` | /t/ → [tʃ], pretonic, after a vowel, spelled ⟨t⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_TI_SH_IEN` | /t/ → [ʃ], pretonic, after a vowel, spelled ⟨t⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_CTI_GLIDE_A` | /ɪ i/ → ∅, spelled ⟨i⟩, after ⟨c⟩ ⟨t⟩, before ⟨a⟩ ⟨aa⟩ ⟨ë⟩, with more context in the spec | - | - |
| `NL_CTI_GLIDE_IEE` | /ɪ i/ → ∅, spelled ⟨ie⟩, after ⟨c⟩ ⟨t⟩, before ⟨e⟩, with more context in the spec | - | - |
| `NL_CTI_GLIDE_IER` | /ɪ i/ → ∅, pretonic, spelled ⟨i⟩, after ⟨c⟩ ⟨t⟩, before ⟨ë⟩, with more context in the spec | - | - |
| `NL_CTI_GLIDE_AT` | /ɪ i/ → ∅, pretonic, spelled ⟨i⟩, after ⟨c⟩ ⟨t⟩, before ⟨a⟩, with more context in the spec | - | - |
| `NL_IELE_TENSE` | /ə eː ɛ/ → [ei], spelled ⟨ë⟩, after ⟨i⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_IEE_BEFORE_R` | /ɛ ə eː/ → [eᵊ], spelled ⟨e⟩, after ⟨ie⟩, before ⟨r⟩ | - | Taalunie 2016 |
| `NL_IEE_TENSE` | /ɛ ə eː/ → [ei], spelled ⟨e⟩, after ⟨ie⟩, before ⟨l⟩ ⟨t⟩ | - | Taalunie 2016 |
| `NL_C_BEFORE_Y` | /k/ → [s], spelled ⟨c⟩, before ⟨y⟩, with more context in the spec | ⟨cynisch⟩ [ˈsiː.niːs] | - |
| `NL_TENSE_E_BEFORE_R_Y` | /eː/ → [eᵊ], spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | [Gussenhoven 1992](#src-gussenhoven1992) |
| `NL_TE_ME_DE_SCHWA` | /eː ɛ/ → [ə], unstressed, after a consonant, spelled ⟨e⟩, in 30 listed words, with more context in the spec | - | - |
| `NL_PRECIES_SCHWA` | /eː/ → [ə], unstressed, spelled ⟨e⟩, in 6 listed words | - | - |
| `NL_ALLE_HELE_SCHWA` | /eː/ → [ə], unstressed, spelled ⟨e⟩, after ⟨l⟩, in 3 listed words | - | - |
| `NL_ER_ADVERB` | /eː/ → [ɛ], spelled ⟨e⟩, in 15 listed words | - | - |
| `NL_MEDIAL_E_SCHWA_ON_BEK` | /eː/ → [ə], pretonic, spelled ⟨e⟩, after ⟨b⟩, before ⟨k⟩ ⟨a⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_IN_GEWELD` | /eː/ → [ɛ], pretonic, spelled ⟨e⟩, after ⟨w⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_IN_ONEVEN` | /eː/ → [ei], pretonic, spelled ⟨e⟩, after ⟨n⟩, before ⟨v⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_IN_GEDENK` | /eː/ → [ɛ], pretonic, spelled ⟨e⟩, after ⟨d⟩, before ⟨nk⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_SCHWA_MEDE` | /eː/ → [ə], pretonic, spelled ⟨e⟩, after ⟨d⟩, before ⟨p⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_IN_TELEFOON` | /eː/ → [ei], pretonic, spelled ⟨e⟩, after ⟨t⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_BEFORE_NSIE` | /eː/ → [ɛ], pretonic, spelled ⟨e⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_BEFORE_TT` | /eː/ → [ɛ], pretonic, spelled ⟨e⟩, before ⟨t⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_IN_VERSI` | /eː/ → [ɛ], pretonic, spelled ⟨e⟩, after ⟨v⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_IN_REKEN` | /eː/ → [ei], pretonic, spelled ⟨e⟩, after ⟨r⟩, before ⟨k⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_IN_REG` | /eː/ → [ei], pretonic, spelled ⟨e⟩, after ⟨r⟩, before ⟨g⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_IN_REF_RES` | /eː/ → [ei], pretonic, spelled ⟨e⟩, after ⟨r⟩, before ⟨f⟩ ⟨p⟩ ⟨s⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_IN_GEDE` | /eː/ → [ei], pretonic, spelled ⟨e⟩, after ⟨d⟩, before ⟨f⟩ ⟨p⟩ ⟨t⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_IN_EXPERIMENT` | /eː/ → [ei], pretonic, spelled ⟨e⟩, after ⟨p⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_IN_GENER` | /eː/ → [ei], pretonic, spelled ⟨e⟩, after ⟨g⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_IN_PENS` | /eː/ → [ɛ], pretonic, spelled ⟨e⟩, after ⟨p⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_IN_PRESTATIE` | /eː/ → [ɛ], pretonic, spelled ⟨e⟩, after ⟨r⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VC_LAX_CLUSTER` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨c⟩ ⟨k⟩ ⟨p⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VC_LAX_NT` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VC_LAX_SS` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VC_LAX_CH_X` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨ch⟩ ⟨x⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VC_LAX_RG_RCH` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VC_LAX_RGIE` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VC_LAX_ST` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, after ⟨r⟩ ⟨v⟩ ⟨t⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VC_TENSE_R_I_V` | /eː/ → [eᵊ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VC_TENSE_R_IEU` | /eː/ → [eᵊ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VC_SCHWA` | /eː/ → [ə], pretonic, after a consonant, before a consonant, spelled ⟨e⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VCC_LAX_CLUSTER` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨c⟩ ⟨k⟩ ⟨p⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VCC_LAX_NT` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VCC_LAX_SS` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VCC_LAX_CH_X` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨ch⟩ ⟨x⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VCC_LAX_RG_RCH` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VCC_LAX_RGIE` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VCC_LAX_ST` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, after ⟨r⟩ ⟨v⟩ ⟨t⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VCC_TENSE_R_I_V` | /eː/ → [eᵊ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VCC_TENSE_R_IEU` | /eː/ → [eᵊ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_VCC_SCHWA` | /eː/ → [ə], pretonic, after a consonant, before a consonant, spelled ⟨e⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_CCC_LAX_CLUSTER` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨c⟩ ⟨k⟩ ⟨p⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_CCC_LAX_NT` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_CCC_LAX_SS` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_CCC_LAX_CH_X` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨ch⟩ ⟨x⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_CCC_LAX_RG_RCH` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_CCC_LAX_RGIE` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_CCC_LAX_ST` | /eː/ → [ɛ], pretonic, after a consonant, spelled ⟨e⟩, after ⟨r⟩ ⟨v⟩ ⟨t⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_CCC_TENSE_R_I_V` | /eː/ → [eᵊ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_CCC_TENSE_R_IEU` | /eː/ → [eᵊ], pretonic, after a consonant, spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_CCC_SCHWA` | /eː/ → [ə], pretonic, after a consonant, before a consonant, spelled ⟨e⟩, with more context in the spec | - | - |
| `NL_MEDIAL_E_AFTER_GLIDE_SCHWA` | /eː/ → [ə], pretonic, spelled ⟨e⟩, after ⟨ouw⟩ ⟨auw⟩ ⟨uw⟩ ⟨ieuw⟩ ⟨eeuw⟩ ⟨aai⟩ ⟨ooi⟩ ⟨oei⟩, before ⟨r⟩ | - | - |
| `NL_TERUG_SCHWA` | /eː ɛ ə/ → [ə], spelled ⟨e⟩, after ⟨t⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_PREFIX_E_SCHWA` | /eː/ → [ə], unstressed, before a consonant, spelled ⟨e⟩, after ⟨b⟩ ⟨g⟩ ⟨ng⟩, with more context in the spec | - | - |
| `NL_PREFIX_E_SCHWA_CLUSTER` | /eː/ → [ə], unstressed, spelled ⟨e⟩, after ⟨b⟩ ⟨g⟩ ⟨ng⟩, before ⟨c⟩ ⟨s⟩ ⟨sch⟩ ⟨v⟩ ⟨b⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ and 8 more, with more context in the spec | - | - |
| `NL_PREFIX_E_SCHWA_VOWEL` | /eː/ → [ə], unstressed, before a vowel, spelled ⟨e⟩, after ⟨b⟩ ⟨g⟩, with more context in the spec | - | - |
| `NL_PREFIX_E_SCHWA_BERG` | /eː/ → [ə], unstressed, spelled ⟨e⟩, after ⟨b⟩ ⟨g⟩, before ⟨berg⟩ ⟨veld⟩, with more context in the spec | - | - |
| `NL_VER_SCHWA` | /eː/ → [ə], unstressed, spelled ⟨e⟩, after ⟨v⟩, before ⟨r⟩ | - | - |
| `NL_PRETONIC_E_BEFORE_LIQUID_ONSET` | /eː/ → [ei], unstressed, spelled ⟨e⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨p⟩ ⟨t⟩, with more context in the spec | - | - |
| `NL_PRETONIC_E_CLOSED` | /eː/ → [ɛ], unstressed, before a consonant, spelled ⟨e⟩, before ⟨l⟩ ⟨m⟩ ⟨n⟩ ⟨r⟩ ⟨s⟩ ⟨k⟩ ⟨c⟩ ⟨p⟩ and 10 more, with more context in the spec | ⟨elkaar⟩ [ɛlˈkaːɹ] | - |
| `NL_PRETONIC_E_BEFORE_NG` | /eː/ → [ɛ], spelled ⟨e⟩, before ⟨ng⟩ ⟨nk⟩ ⟨x⟩ ⟨ch⟩ | - | - |
| `NL_NUMERAL_EN_SCHWA` | /eː ɛ ə/ → [ə], spelled ⟨e⟩ ⟨ë⟩, before ⟨n⟩ ⟨nn⟩, with more context in the spec | - | - |
| `NL_NUMERAL_ZES` | /eː ə ɛ/ → [ɛ], spelled ⟨e⟩, after ⟨z⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_NUMERAL_DERTIG` | /ə/ → [ɛ], spelled ⟨e⟩, after ⟨d⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_NUMERAL_DERDE` | /ə/ → [ɛ], spelled ⟨e⟩, after ⟨d⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_NUMERAL_ELF` | /ə/ → [ɛ], spelled ⟨e⟩, after ⟨d⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_NUMERAL_ZESTIG` | /z/ → [s], spelled ⟨z⟩, after ⟨n⟩, before ⟨e⟩, with more context in the spec | - | - |
| `NL_NUMERAL_HONDERD` | /d/ → [t], spelled ⟨d⟩, after ⟨r⟩, with more context in the spec | - | - |
| `NL_NUMERAL_EN_HONDERD` | /n/ → [n], spelled ⟨n⟩, after ⟨e⟩, before ⟨h⟩, with more context in the spec | - | - |
| `NL_FULL_E_EN_GELD_SCHWA` | /ə/ → [ə], posttonic, spelled ⟨e⟩, before ⟨ng⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_CH_X` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨ch⟩ ⟨x⟩ ⟨sj⟩ | - | - |
| `NL_FULL_E_BEFORE_FINAL_NG_NK` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨ng⟩ ⟨nk⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_NG_NK_E` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨ng⟩ ⟨nk⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_DOUBLE_B` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨b⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_DOUBLE_D` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨d⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_DOUBLE_F` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨f⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_DOUBLE_G` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨g⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_DOUBLE_K` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨k⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_DOUBLE_P` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨p⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_DOUBLE_T` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨t⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_DOUBLE_L` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_DOUBLE_M` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨m⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_DOUBLE_N` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_DOUBLE_S` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_FINAL_CONSONANT` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨k⟩ ⟨g⟩ ⟨d⟩ ⟨f⟩ ⟨p⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_FINAL_CLUSTER_R` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_FINAL_CLUSTER_L` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_FINAL_CLUSTER_S` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_FINAL_CLUSTER_C` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨c⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_GEVEN` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨g⟩ ⟨ng⟩, before ⟨v⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_VERB_STEM` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨b⟩ ⟨r⟩ ⟨l⟩ ⟨m⟩ ⟨n⟩ ⟨t⟩ ⟨k⟩ ⟨w⟩ and 10 more, before ⟨k⟩ ⟨d⟩ ⟨g⟩ ⟨z⟩ ⟨t⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_LEVEREN` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨l⟩, before ⟨v⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_NG_NK_SUFFIX` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨ng⟩ ⟨nk⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_NKING` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨nk⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_NGING` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨l⟩ ⟨m⟩ ⟨r⟩, before ⟨ng⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_VERB_STEM_V` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨b⟩ ⟨r⟩ ⟨l⟩ ⟨m⟩ ⟨n⟩ ⟨t⟩ ⟨k⟩ ⟨w⟩ and 10 more, before ⟨v⟩, with more context in the spec | - | - |
| `NL_HER_IN_LAX` | /eː/ → [ɛ], spelled ⟨e⟩, after ⟨h⟩, in 8 listed words | - | - |
| `NL_OP_LAX_BEFORE_VOWEL` | /oː/ → [ɔ], word-initially, spelled ⟨o⟩, before ⟨p⟩, in 7 listed words | - | - |
| `NL_FULL_E_IN_NEMEN` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨n⟩, before ⟨m⟩, with more context in the spec | - | - |
| `NL_P_H_AFTER_LONG_VOWEL` | /f/ → [pɦ], spelled ⟨ph⟩, after ⟨aa⟩ ⟨ee⟩ ⟨oo⟩ ⟨uu⟩ ⟨ie⟩ ⟨oe⟩ ⟨eu⟩ ⟨ui⟩ and 2 more | - | - |
| `NL_OP_H` | /f/ → [pɦ], spelled ⟨ph⟩, after ⟨o⟩, with more context in the spec | - | - |
| `NL_OP_LAX_BEFORE_H` | /oː/ → [ɔ], word-initially, spelled ⟨o⟩, before ⟨ph⟩ | - | - |
| `NL_FULL_E_KET` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨k⟩ ⟨qu⟩, before ⟨t⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_FINAL_T` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨è⟩ ⟨ê⟩ ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨h⟩ and 20 more, before ⟨t⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_FINAL_NT` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨v⟩ ⟨ng⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_FINAL_NT_CC` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨k⟩ ⟨p⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_STOP_PAIR` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨c⟩ ⟨p⟩ ⟨k⟩ ⟨g⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_TS_DS` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨t⟩ ⟨d⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_WERK_WERP` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨w⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_MERK` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨m⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_STERVEN` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨t⟩ ⟨w⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_FINAL_CES` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨c⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_FINAL_RES` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨r⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_MES` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨m⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_MES_LONG` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨m⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_FLES` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨l⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_WEL` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨c⟩ ⟨w⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_SPEL` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨p⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_SPELBAAR` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨p⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_STEL` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨t⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_GESTELD` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨t⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_GELD` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨g⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_NGELD` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨ng⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_BEVEL` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨v⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_FINAL_RT` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨c⟩ ⟨l⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_MODEL` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨d⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_STEM_ING` | /ə/ → [ei], posttonic, spelled ⟨e⟩, before ⟨v⟩ ⟨g⟩ ⟨k⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_DELEN` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨d⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_LEDIG` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨l⟩, before ⟨d⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_METING` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨m⟩, before ⟨t⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_ENIG` | /ə/ → [ei], posttonic, spelled ⟨e⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_WEZIG` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨w⟩, before ⟨z⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_CENTRUM` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨c⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_STUDENT` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨d⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_REGEL` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨r⟩, before ⟨g⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_WERELD` | /ə/ → [eᵊ], posttonic, spelled ⟨e⟩, after ⟨w⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_STELSEL` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨t⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_FINAL_CE` | /ə/ → [ei], posttonic, spelled ⟨e⟩, before ⟨d⟩ ⟨g⟩ ⟨s⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_TERREIN` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨t⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_SPELEN` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨p⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_LEREN` | /ə/ → [eᵊ], posttonic, spelled ⟨e⟩, after ⟨l⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_LERAAR` | /ə/ → [eᵊ], posttonic, spelled ⟨e⟩, after ⟨l⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_LEPEL` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨l⟩, before ⟨p⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_SNELHEID` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨n⟩, before ⟨l⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_MP` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨m⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_VEST` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨v⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_VENSTER` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨v⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_SCHERM` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨ch⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_SCHEMA` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨ch⟩, before ⟨m⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_SSO` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_ZENDEN` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨z⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_PROBLEMEN` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨l⟩, before ⟨m⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_HEMD` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨h⟩, before ⟨m⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_HELD` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨h⟩, before ⟨l⟩ ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_ENERGIE` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨n⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_RESERVE` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨s⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_BEFORE_RS` | /ə/ → [ɛ], posttonic, spelled ⟨e⟩, after ⟨p⟩ ⟨v⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_FULL_E_IN_VIDEO` | /ə/ → [ei], posttonic, spelled ⟨e⟩, after ⟨d⟩, before ⟨o⟩, with more context in the spec | - | - |
| `NL_LIJK_INITIAL` | /ɛi/ → [ɛi], spelled ⟨ij⟩, after ⟨l⟩, before ⟨k⟩, with more context in the spec | - | - |
| `NL_GELIJK` | /ɛi/ → [ɛi], spelled ⟨ij⟩, in 31 listed words | - | - |
| `NL_LIJK_INITIAL_OPEN` | /aːi/ → [aːi], spelled ⟨ij⟩, after ⟨l⟩, before ⟨k⟩, with more context in the spec | - | - |
| `NL_GELIJK_OPEN` | /aːi/ → [aːi], spelled ⟨ij⟩, in 31 listed words | - | - |
| `NL_S_BEFORE_ING` | /s/ → [s], spelled ⟨s⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_FINAL_ES_TENSE` | /ɛ eː/ → [ei], spelled ⟨é⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_LOAN_S_Z_FINAL_E` | /s/ → [z], spelled ⟨s⟩, after ⟨a⟩ ⟨e⟩ ⟨o⟩ ⟨u⟩ ⟨y⟩ ⟨eu⟩ ⟨oe⟩ ⟨ui⟩, before ⟨e⟩, with more context in the spec | - | - |
| `NL_LAX_A_BEFORE_VELD` | /aː/ → [ɑ], spelled ⟨a⟩, before ⟨g⟩ ⟨k⟩ ⟨t⟩ ⟨d⟩, with more context in the spec | - | - |
| `NL_LAX_A_BEFORE_S_CLUSTER` | /aː/ → [ɑ], spelled ⟨a⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_LAX_A_BEFORE_CH_X` | /aː/ → [ɑ], spelled ⟨a⟩, before ⟨ch⟩ ⟨x⟩ ⟨sch⟩ ⟨sj⟩ | - | - |
| `NL_LAX_A_BEFORE_K_W` | /aː/ → [ɑ], after a consonant, spelled ⟨a⟩, before ⟨k⟩, with more context in the spec | - | - |
| `NL_LAX_O_BEFORE_S_CLUSTER` | /oː/ → [ɔ], spelled ⟨o⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_LAX_O_BEFORE_CH_X` | /oː/ → [ɔ], spelled ⟨o⟩, before ⟨ch⟩ ⟨x⟩ ⟨sch⟩ ⟨sj⟩ | - | - |
| `NL_LAX_I_BEFORE_S_CLUSTER` | /i/ → [ɪ], spelled ⟨i⟩ ⟨ï⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_LAX_I_BEFORE_CH_X` | /i/ → [ɪ], spelled ⟨i⟩, before ⟨ch⟩ ⟨x⟩ ⟨sch⟩ ⟨sj⟩ | - | - |
| `NL_LAX_I_BEFORE_K_W` | /i/ → [ɪ], after a consonant, spelled ⟨i⟩, before ⟨k⟩, with more context in the spec | - | - |
| `NL_LAX_U_BEFORE_S_CLUSTER` | /y/ → [ʏ], spelled ⟨u⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_LAX_U_BEFORE_CH_X` | /y/ → [ʏ], spelled ⟨u⟩, before ⟨ch⟩ ⟨x⟩ ⟨sch⟩ ⟨sj⟩ | - | - |
| `NL_LAX_U_BEFORE_K_W` | /y/ → [ʏ], after a consonant, spelled ⟨u⟩, before ⟨k⟩, with more context in the spec | - | - |
| `NL_LAX_E_BEFORE_S_CLUSTER` | /eː/ → [ɛ], spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_LAX_E_BEFORE_CH_X` | /eː/ → [ɛ], spelled ⟨e⟩, before ⟨ch⟩ ⟨x⟩ ⟨sch⟩ ⟨sj⟩ | - | - |
| `NL_OP_LAX` | /oː/ → [ɔ], word-initially, spelled ⟨o⟩, before ⟨p⟩, with more context in the spec | - | - |
| `NL_ON_LAX` | /oː/ → [ɔ], word-initially, spelled ⟨o⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_IN_LAX` | /i/ → [ɪ], word-initially, spelled ⟨i⟩, before ⟨n⟩, with more context in the spec | - | - |
| `NL_AF_LAX_BEFORE_R` | /aː/ → [ɑ], word-initially, spelled ⟨a⟩, before ⟨f⟩, with more context in the spec | - | - |
| `NL_AF_LAX` | /aː/ → [ɑ], word-initially, spelled ⟨a⟩, before ⟨f⟩, with more context in the spec | - | - |
| `NL_VAN_LAX` | /aː/ → [ɑ], spelled ⟨a⟩, after ⟨v⟩, in 7 listed words | - | - |
| `NL_AD_LAX` | /aː/ → [ɑ], spelled ⟨a⟩, before ⟨d⟩, with more context in the spec | - | - |
| `NL_WEG_LAX` | /eː/ → [ɛ], spelled ⟨e⟩, after ⟨w⟩, before ⟨g⟩, with more context in the spec | - | - |
| `NL_LAX_E_BEFORE_T_W` | /eː/ → [ɛ], after a consonant, spelled ⟨e⟩, before ⟨t⟩, with more context in the spec | - | - |
| `NL_IG_SCHWA_FINAL` | /ɪ i/ → [ə], unstressed, after a consonant, spelled ⟨i⟩, before ⟨g⟩, with more context in the spec | ⟨prachtig⟩ [ˈprɑχtəχ] | - |
| `NL_IG_SCHWA_BEFORE_ING` | /ɪ i/ → [ə], posttonic, after a consonant, spelled ⟨i⟩, before ⟨g⟩, with more context in the spec | - | - |
| `NL_IG_SCHWA_INFLECTED` | /ɪ i/ → [ə], unstressed, after a consonant, spelled ⟨i⟩, before ⟨g⟩, with more context in the spec | ⟨prachtig⟩ [ˈprɑχtəχ] | - |
| `NL_TIO_AFTER_S` | /t/ → [t], after [s], before ⟨i⟩, with more context in the spec | - | - |
| `NL_TIO_AFTER_CONSONANT` | /t/ → [ʃ], after a consonant, spelled ⟨t⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_TIO_AFTER_VOWEL` | /t/ → [tʃ], after a vowel, spelled ⟨t⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_TIO_GLIDE` | /ɪ i/ → ∅, spelled ⟨i⟩, after ⟨t⟩, before ⟨o⟩ | - | - |
| `NL_ON_G_BOUNDARY` | /ŋ/ → [ŋχ], before a vowel, spelled ⟨ng⟩, after ⟨o⟩, with more context in the spec | - | - |
| `NL_IN_GE_BOUNDARY` | /ŋ/ → [ŋχ], spelled ⟨ng⟩, after ⟨i⟩, before ⟨e⟩ ⟨a⟩ ⟨aa⟩, with more context in the spec | - | - |
| `NL_NG_BEFORE_R` | /ŋ/ → [ŋχ], spelled ⟨ng⟩, after ⟨aa⟩ ⟨o⟩ ⟨oo⟩ ⟨ee⟩ ⟨ui⟩, before ⟨r⟩ | - | - |
| `NL_EEN_G_BOUNDARY` | /ŋ/ → [ŋχ], spelled ⟨ng⟩, after ⟨ee⟩, before ⟨a⟩ ⟨aa⟩ ⟨o⟩ ⟨oe⟩ ⟨oo⟩ ⟨ie⟩ ⟨ee⟩ ⟨u⟩ and 3 more, with more context in the spec | - | - |
| `NL_EN_G_BOUNDARY` | /ŋ/ → [χ], after [ə] [eː], spelled ⟨ng⟩, after ⟨e⟩, before ⟨a⟩ ⟨aa⟩ ⟨o⟩ ⟨oe⟩ ⟨oo⟩ ⟨ie⟩ ⟨ee⟩ ⟨u⟩ and 3 more, with more context in the spec | - | - |
| `NL_ENG_G_FULL_VOWEL` | /ŋ/ → [ŋχ], after [ɛ], spelled ⟨ng⟩, after ⟨e⟩, before ⟨a⟩ ⟨aa⟩ ⟨o⟩ ⟨oe⟩ ⟨oo⟩ ⟨ie⟩ ⟨ee⟩ ⟨u⟩ and 3 more, with more context in the spec | - | - |
| `NL_EN_GE_BOUNDARY` | /ŋ/ → [χ], after [ə] [eː], spelled ⟨ng⟩, after ⟨e⟩, before ⟨e⟩, with more context in the spec | - | - |
| `NL_EN_GI_BOUNDARY` | /ŋ/ → [χ], after [ə] [eː], spelled ⟨ng⟩, after ⟨e⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_EN_GING_BOUNDARY` | /ŋ/ → [χ], after [ə] [eː], spelled ⟨ng⟩, after ⟨e⟩, before ⟨i⟩, with more context in the spec | - | - |
| `NL_EN_GELD_BOUNDARY` | /ŋ/ → [χ], after [ə] [eː], spelled ⟨ng⟩, after ⟨e⟩, before ⟨e⟩, with more context in the spec | - | - |
| `NL_NG_BEFORE_R_INITIAL` | /ŋ/ → [ŋχ], spelled ⟨ng⟩, before ⟨r⟩, with more context in the spec | - | - |
| `NL_NG_EEN_GOOIEN` | /ŋ/ → [ŋχ], spelled ⟨ng⟩, after ⟨ee⟩, before ⟨ooi⟩ | - | - |
| `NL_UY_BEFORE_VOWEL` | /œy/ → [yj], spelled ⟨uy⟩, before ⟨a⟩ ⟨o⟩ ⟨u⟩ ⟨è⟩ ⟨é⟩ | - | - |
| `NL_AAN_G_BOUNDARY` | /ŋ/ → [ŋχ], before a vowel, spelled ⟨ng⟩, after ⟨aa⟩ ⟨áa⟩ ⟨áá⟩, with more context in the spec | - | - |
| `NL_LINKING_EN_NUMERAL` | /n/ → [n], spelled ⟨n⟩, after ⟨e⟩, before ⟨v⟩, with more context in the spec | - | - |
| `NL_LINKING_EN` | /n/ → ∅, after [ə], spelled ⟨n⟩, after ⟨e⟩, before ⟨b⟩ ⟨f⟩ ⟨h⟩ ⟨j⟩ ⟨l⟩ ⟨m⟩ ⟨p⟩ ⟨pp⟩ and 5 more | ⟨regen-pak⟩ [reɣəpɑk] | - |
| `NL_LINKING_EN_PRETONIC_C` | /n/ → ∅, pretonic, after [eː], spelled ⟨n⟩, after ⟨e⟩, before ⟨b⟩ ⟨f⟩ ⟨h⟩ ⟨j⟩ ⟨l⟩ ⟨m⟩ ⟨p⟩ ⟨pp⟩ and 5 more, with more context in the spec | ⟨openbaar⟩ [opəba:r] | - |
| `NL_LINKING_EN_PRETONIC_V` | /n/ → ∅, pretonic, after [eː], spelled ⟨n⟩, after ⟨e⟩, before ⟨b⟩ ⟨f⟩ ⟨h⟩ ⟨j⟩ ⟨l⟩ ⟨m⟩ ⟨p⟩ ⟨pp⟩ and 5 more, with more context in the spec | ⟨openbaar⟩ [opəba:r] | - |
| `NL_LINKING_EN_S` | /n/ → ∅, after [ə], spelled ⟨n⟩, after ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_LINKING_EN_STR` | /n/ → ∅, after [ə], spelled ⟨n⟩, after ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `NL_LINKING_EN_T` | /n/ → ∅, after [ə], spelled ⟨n⟩, after ⟨e⟩, before ⟨t⟩, with more context in the spec | - | - |
| `NL_N_LABIAL_ASSIMILATION` | /n/ → [m], before [p] [b], after ⟨a⟩ ⟨i⟩ ⟨o⟩ ⟨u⟩ ⟨aa⟩ ⟨ee⟩ ⟨ie⟩ ⟨oo⟩ and 80 more | - | - |
| `NL_N_VELAR_ASSIMILATION` | /n/ → [ŋ], before [k], after ⟨a⟩ ⟨i⟩ ⟨o⟩ ⟨u⟩ ⟨aa⟩ ⟨ee⟩ ⟨ie⟩ ⟨oo⟩ and 79 more | - | - |
| `NL_PSA_V` | /v/ → [f], after [p] [b] [t] [d] [k] [f] [v] [s] and 5 more, spelled ⟨v⟩ ⟨veld⟩ | - | - |
| `NL_PSA_Z` | /z/ → [s], before a vowel, after [p] [b] [t] [d] [k] [f] [v] [s] and 4 more, spelled ⟨z⟩ | - | - |
| `NL_PSA_ZW` | /z/ → [s], after [p] [b] [t] [d] [k] [f] [v] [s] and 4 more, spelled ⟨z⟩, before ⟨w⟩ | - | - |
| `NL_RSA_CLUSTER_P` | /p b/ → [b], not word-initially, before a consonant, before [p] [b] [t] [d] [k] [ɡ] [f] [v] and 5 more, with more context in the spec | - | - |
| `NL_RSA_CLUSTER3_P` | /p b/ → [b], not word-initially, before a consonant, before [p] [b] [t] [d] [k] [ɡ] [f] [v] and 5 more, with more context in the spec | - | - |
| `NL_RSA_CLUSTER_T` | /t d/ → [d], not word-initially, before a consonant, before [p] [b] [t] [d] [k] [ɡ] [f] [v] and 5 more, with more context in the spec | - | - |
| `NL_RSA_CLUSTER3_T` | /t d/ → [d], not word-initially, before a consonant, before [p] [b] [t] [d] [k] [ɡ] [f] [v] and 5 more, with more context in the spec | - | - |
| `NL_RSA_CLUSTER_K` | /k/ → [ɡ], not word-initially, before a consonant, before [p] [b] [t] [d] [k] [ɡ] [f] [v] and 5 more, with more context in the spec | - | - |
| `NL_RSA_CLUSTER3_K` | /k/ → [ɡ], not word-initially, before a consonant, before [p] [b] [t] [d] [k] [ɡ] [f] [v] and 5 more, with more context in the spec | - | - |
| `NL_RSA_CLUSTER_F` | /f v/ → [v], not word-initially, before a consonant, before [p] [b] [t] [d] [k] [ɡ] [f] [v] and 5 more, with more context in the spec | - | - |
| `NL_RSA_CLUSTER3_F` | /f v/ → [v], not word-initially, before a consonant, before [p] [b] [t] [d] [k] [ɡ] [f] [v] and 5 more, with more context in the spec | - | - |
| `NL_RSA_CLUSTER_S` | /s z/ → [z], not word-initially, before a consonant, before [p] [b] [t] [d] [k] [ɡ] [f] [v] and 5 more, with more context in the spec | - | - |
| `NL_RSA_CLUSTER3_S` | /s z/ → [z], not word-initially, before a consonant, before [p] [b] [t] [d] [k] [ɡ] [f] [v] and 5 more, with more context in the spec | - | - |
| `NL_RSA_F_AF` | /f/ → [v], spelled ⟨f⟩, before ⟨d⟩, with more context in the spec | - | - |
| `NL_RSA_F_SONORANT` | /f/ → [v], not word-initially, spelled ⟨f⟩, before ⟨d⟩, with more context in the spec | - | - |
| `NL_RSA_F_BLOCKED` | /f/ → [f], before ⟨d⟩, with more context in the spec | - | - |
| `NL_T_H_BOUNDARY` | insert [ɦ] after /t/, spelled ⟨th⟩, after ⟨ch⟩ ⟨s⟩ ⟨f⟩ ⟨p⟩ ⟨k⟩, with more context in the spec | - | - |
| `NL_THEEK` | /t/ → [t], spelled ⟨th⟩, before ⟨ee⟩, with more context in the spec | - | - |
| `NL_T_H_UIT` | insert [ɦ] after /t/, spelled ⟨th⟩, after ⟨ui⟩ | - | - |
| `NL_T_H_ONT` | insert [ɦ] after /t/, spelled ⟨th⟩, after ⟨n⟩, with more context in the spec | - | - |
| `NL_T_HEID` | insert [ɦ] after /t/, not word-initially, spelled ⟨th⟩, with more context in the spec | - | - |
| `NL_SUFFIX_AGE` | /ɣ x χ/ → [ʒ], spelled ⟨g⟩, after ⟨a⟩, before ⟨e⟩, with more context in the spec | - | - |
| `NL_SUFFIX_AGE_PLURAL` | /ɣ x χ/ → [ʒ], spelled ⟨g⟩, after ⟨a⟩, before ⟨e⟩, with more context in the spec | - | - |
| `NL_SH_S_INITIAL` | /s/ → [ʃ], word-initially, spelled ⟨s⟩, before ⟨h⟩ | - | [Gussenhoven 1992](#src-gussenhoven1992) |
| `NL_SH_H_INITIAL` | /ɦ/ → ∅, spelled ⟨h⟩, after ⟨s⟩, with more context in the spec | - | [Gussenhoven 1992](#src-gussenhoven1992) |
| `NL_SH_S_FINAL` | /s/ → [ʃ], spelled ⟨s⟩, before ⟨h⟩, with more context in the spec | - | [Gussenhoven 1992](#src-gussenhoven1992) |
| `NL_SH_H_FINAL` | /ɦ/ → ∅, word-finally, spelled ⟨h⟩, after ⟨s⟩ | - | [Gussenhoven 1992](#src-gussenhoven1992) |
| `NL_SH_S_BEFORE_CONSONANT` | /s/ → [ʃ], spelled ⟨s⟩, before ⟨h⟩, with more context in the spec | ⟨dashboard⟩ [ˈdɛʃ.bɒːrt] | - |
| `NL_SH_H_BEFORE_CONSONANT` | /ɦ/ → ∅, spelled ⟨h⟩, after ⟨s⟩, before ⟨b⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ ⟨n⟩ and 5 more | ⟨dashboard⟩ [ˈdɛʃ.bɒːrt] | - |
| `NL_SH_S_ENGLISH_PART` | /s/ → [ʃ], spelled ⟨s⟩, before ⟨h⟩, with more context in the spec | ⟨talkshow⟩ [ˈtɒːk.ʃoːʋ] | - |
| `NL_SH_H_ENGLISH_PART` | /ɦ/ → ∅, spelled ⟨h⟩, after ⟨s⟩, with more context in the spec | ⟨talkshow⟩ [ˈtɒːk.ʃoːʋ] | - |
| `NL_LOAN_S_Z_BEFORE_I` | /s/ → [z], after a vowel, spelled ⟨s⟩, before ⟨i⟩ ⟨ie⟩ | - | - |
| `NL_LOAN_S_Z_ISE` | /s/ → [z], spelled ⟨s⟩, after ⟨i⟩, before ⟨a⟩ ⟨e⟩ ⟨ee⟩ | - | - |
| `NL_RSA_P` | /p/ → [b], not word-initially, before [b] [d] | - | - |
| `NL_RSA_T` | /t/ → [d], not word-initially, before [b] [d] | - | - |
| `NL_RSA_K` | /k/ → [ɡ], not word-initially, before [b] [d] | - | - |
| `NL_RSA_F` | /f/ → [v], not word-initially, before [b] [d] | - | - |
| `NL_RSA_S` | /s/ → [z], not word-initially, before [b] [d] | - | - |
| `NL_CODA_DEVOICE_G` | /ɣ/ → [x], in the coda, before [t] [k] [s] [f] [p] [x] [χ], spelled ⟨g⟩ | ⟨zeg-t⟩ [zɛxt] | Booij 1995 |
| `NL_UNSTRESSED_TENSE_I_FINAL` | /ɪ/ → [i], word-finally, unstressed, spelled ⟨i⟩ | ⟨Ali⟩ [aːli] | Booij 1995 |
| `NL_UNSTRESSED_TENSE_I_HIATUS` | /ɪ/ → [i], unstressed, before a vowel, spelled ⟨i⟩ | - | Booij 1995 |
| `NL_HIGH_TENSE_LENGTHENING_BEFORE_R_I` | /i/ → [iː], before [r] | ⟨banier⟩ [baːniːr] | [Gussenhoven 1999](#src-gussenhoven1999), Booij 1995 |
| `NL_HIGH_TENSE_LENGTHENING_BEFORE_R_Y` | /y/ → [yː], before [r] | ⟨aanvuren⟩ [aːnvyːrə] | [Gussenhoven 1999](#src-gussenhoven1999), Booij 1995 |
| `NL_A_TREMA_LAX` | /ɛ/ → [ɑ], spelled ⟨ä⟩, after ⟨a⟩ | - | - |
| `NL_A_TREMA_TENSE` | /eː/ → [aː], spelled ⟨ä⟩, after ⟨a⟩ | - | - |
| `NL_MID_TENSE_CENTRING_BEFORE_R_E` | /eː/ → [eᵊ], before [r] | ⟨they are pronounced⟩ [eᵊ, øᵊ, oᵊ] | [Gussenhoven 1992](#src-gussenhoven1992) |
| `NL_MID_TENSE_CENTRING_BEFORE_R_OE` | /øː/ → [øᵊ], before [r] | ⟨they are pronounced⟩ [eᵊ, øᵊ, oᵊ] | [Gussenhoven 1992](#src-gussenhoven1992) |
| `NL_MID_TENSE_CENTRING_BEFORE_R_O` | /oː/ → [oᵊ], before [r] | ⟨they are pronounced⟩ [eᵊ, øᵊ, oᵊ] | [Gussenhoven 1992](#src-gussenhoven1992) |
| `NL_MID_TENSE_CLOSING_DIPHTHONG_E` | /eː/ → [ei] | ⟨beet⟩ [beit] | [Paardekooper 1987](#src-paardekooper1987), [Gussenhoven 1992](#src-gussenhoven1992) |
| `NL_MID_TENSE_CLOSING_DIPHTHONG_OE` | /øː/ → [øy] | ⟨neus⟩ [nøys] | [Paardekooper 1987](#src-paardekooper1987), [Gussenhoven 1992](#src-gussenhoven1992) |
| `NL_MID_TENSE_CLOSING_DIPHTHONG_O` | /oː/ → [ou], with more context in the spec | ⟨boot⟩ [bout] | [Paardekooper 1987](#src-paardekooper1987), [Gussenhoven 1992](#src-gussenhoven1992) |
| `NL_CODA_DEVOICE_B` | /b/ → [p], in the coda, before [t] [k] [s] [f] [p] [x] [χ] [v] and 2 more, spelled ⟨b⟩ | - | [Gussenhoven 1992](#src-gussenhoven1992), Booij 1995 |
| `NL_CODA_DEVOICE_D` | /d/ → [t], in the coda, before [t] [k] [s] [f] [p] [x] [χ] [v] and 3 more, spelled ⟨d⟩ | ⟨raad-sel⟩ [raːtsəl] | [Gussenhoven 1992](#src-gussenhoven1992), Booij 1995 |
| `NL_CODA_DEVOICE_VELD` | /d/ → [t], in the coda, before [t] [k] [s] [f] [p] [x] [χ] [v] and 3 more, spelled ⟨veld⟩ | ⟨veldslag⟩ [ˈvɛltslɑχ] | [Gussenhoven 1992](#src-gussenhoven1992) |
| `NL_CODA_DEVOICE_V` | /v/ → [f], in the coda, before [t] [k] [s] [f] [p] [x] [χ], spelled ⟨v⟩ | - | Booij 1995 |
| `NL_CODA_DEVOICE_Z` | /z/ → [s], in the coda, before [t] [k] [s] [f] [p] [x] [χ], spelled ⟨z⟩ | - | Booij 1995 |
| `NL_CODA_R_APPROXIMANT` | /r/ → [ɹ], not word-initially, in the coda, with more context in the spec | ⟨door⟩ [doᵊɹ] | [Gussenhoven 1992](#src-gussenhoven1992) |
| `NL_LIJK_SCHWA` | /ɛi aːi/ → [ə], unstressed, spelled ⟨ij⟩, after ⟨l⟩, before ⟨k⟩ | - | [Trommelen 1992](#src-trommelen_zonneveld1992) |
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "nl-NL")`. They are engine output, not reference transcriptions.

No example words are chosen for this page yet.
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

No downstream repository of the TigreGotico organisation covers this spec. The [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons) package ships no lexicon for it.
<!-- atlas:related end -->

---
[← Dungan](dng.md) · [Home](../index.md) · [Dzongkha →](dz.md)
