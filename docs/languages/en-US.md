# American English (General American) (`en-US`)

<!-- agent-hint
covers: what the `en-US` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/en-US.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/en-GB.md`, `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
American English (General American) is a West Germanic language, written in the Latin script. Its code names United States. The `en-US` spec is at the research tier. It cites 17 sources and has 4 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `en-US` |
| ISO 639-3 | [eng](https://iso639-3.sil.org/code/eng), English |
| Wikidata | [Q7976](https://www.wikidata.org/wiki/Q7976) |
| Wikipedia | [American English](https://en.wikipedia.org/wiki/American_English) |
| Family | [Indo-European](by-family.md#indo-european) > [Germanic > Northwest Germanic > West Germanic](by-family.md#indo-european--germanic--northwest-germanic--west-germanic) |
| Region | [North America](by-region.md#north-america) > [United States](by-region.md#united-states) |
| Script | [Latin](by-script.md#latin) (alphabet) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Attested | from 1500, living |
| Parent | [British English (RP)](en-GB.md) `en-GB` |
| Explorer | [`en-US` in the data explorer](https://tigregotico.github.io/orthography2ipa/#en-US) |
| Spec file | [`en-US.json`](../../orthography2ipa/data/en-US.json) |
<!-- atlas:header end -->

<!-- atlas:overview begin -->
## Overview

The notes of the spec file open with these words:

> General American (GA), reference accent for US media/education. RHOTIC: /r/ preserved in all positions. No TRAP-BATH split (bath words = /æ/). LOT-PALM merger: /ɑ/ for both (written without the length mark, see BROAD BY DECLARATION and the no-length-marks paragraph below).

The spec is at the [research](../specs/quality_tiers.md#research) tier, which asks for a cited description, with stress and a measured gold. It cites 17 works, from 1919 to 2026. 2 of them are Wikipedia articles. [Sources](#sources) lists them. The spec file writes 7 of the 87 spellings of its letter table and takes the other 80 from [British English (RP)](en-GB.md) `en-GB`.

The [spec file](../../orthography2ipa/data/en-US.json) holds the full notes, with the caveats of the spec.
<!-- atlas:overview end -->

<!-- atlas:lects begin -->
## Related lects

No spec names `en-US` as its parent.
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 17 works. 8 of them have a DOI or a URL. The spec file holds a note on what 14 of them support.

1. <a id="src-chomsky_halle1968"></a>Chomsky, N. & Halle, M. (1968). *The Sound Pattern of English*. Harper & Row.
2. <a id="src-wells1982_vol3"></a>Wells, J.C. (1982). *Accents of English, Vol. 3: Beyond the British Isles*. Cambridge University Press.
3. <a id="src-ladefoged1999_ame"></a>Ladefoged, P. (1999). *American English*. Cambridge University Press.
4. <a id="src-ladefoged2011"></a>Ladefoged, P. & Johnson, K. (2011). *A Course in Phonetics (6th ed.)*. Wadsworth.
5. <a id="src-wells2008"></a>Wells, J.C. (2008). *Longman Pronunciation Dictionary (3rd ed.)*. Pearson Longman.
6. <a id="src-kenyon1953"></a>Kenyon, J.S. & Knott, T.A. (1953). *A Pronouncing Dictionary of American English*. G. & C. Merriam.
7. <a id="src-labov2006_anae"></a>Labov, W., Ash, S. & Boberg, C. (2006). *The Atlas of North American English: Phonetics, Phonology and Sound Change*. Mouton de Gruyter.
8. <a id="src-kretzschmar2004"></a>Kretzschmar, W.A. (2004). *Standard American English pronunciation*. Mouton de Gruyter.
9. <a id="src-wp_english_orthography"></a>Wikipedia contributors (2026). *English orthography*. Wikipedia. Cited: Spelling-to-sound correspondences. [en.wikipedia.org](https://en.wikipedia.org/w/index.php?title=English_orthography&oldid=1383244083)
10. <a id="src-oald_online"></a>Oxford University Press (2026). *Oxford Advanced Learner's Dictionary (online), pronunciation entries*. Oxford University Press. Cited: entries be, borrow, by, do, echo, father, follow, go, he, hot, lot, me, my, shadow, she, sky, the, try, we, why, window, yellow. [oxfordlearnersdictionaries.com](https://www.oxfordlearnersdictionaries.com/)
11. <a id="src-cmudict"></a>Carnegie Mellon University (2015). *The CMU Pronouncing Dictionary*. [github.com](https://github.com/cmusphinx/cmudict)
12. <a id="src-wp_general_american"></a>Wikipedia contributors (2026). *General American English, revision 1390231782*. Wikipedia. [en.wikipedia.org](https://en.wikipedia.org/w/index.php?title=General_American_English&oldid=1390231782)
13. <a id="src-kenyon1940"></a>Kenyon, J. S. (1940). *American Pronunciation, 8th edition*. George Wahr, Ann Arbor. [archive.org](https://archive.org/details/americanpronunci00keny)
14. <a id="src-jones1919"></a>Jones, D. (1919). *An English Pronouncing Dictionary*. J. M. Dent & Sons, London and Toronto. [archive.org](https://archive.org/details/englishpronounci00jone_0)
15. <a id="src-britfone301"></a>Llarena, J. (2017). *Britfone, British English pronunciation dictionary, version 3.0.1*. [github.com](https://github.com/JoseLlarena/Britfone)
16. <a id="src-wiktionary_en"></a>Wiktionary contributors (2026). *Wiktionary, the free dictionary: pronunciation sections of the English entries*. Wikimedia Foundation. [en.wiktionary.org](https://en.wiktionary.org/)
17. <a id="src-gimson1989"></a>Gimson, A. C., Ramsaran, S. (rev.) (1989). *An Introduction to the Pronunciation of English*. Edward Arnold, 4th edition.
<!-- atlas:sources end -->

<!-- atlas:datasets begin -->
## Datasets

Every row of the board that scores this spec. PER is the phoneme error rate against the dataset. A gold row is human work, a silver row is a language model's label, and a generated row is the output of another tool. Only a row marked as gating can promote or block the spec. The [dataset catalogue](../evaluation/datasets.md) describes each set.

| Dataset | Row tag | Class | Provenance | Licence | Words | PER | Gates |
|:--|:--|:--|:--|:--|--:|--:|:--|
| `cmudict` ([cmusphinx/cmudict](https://github.com/cmusphinx/cmudict)) | `en-US` | gold | lexicon-derived | BSD-style (CMU) | 126050 | 0.1502 | yes |
| `ipadict` ([open-dict-data/ipa-dict](https://github.com/open-dict-data/ipa-dict)) | `en-US` | gold | lexicon-derived | MIT, each file its own | 125925 | 0.2307 | yes |
| `ipa_babylm` ([phonemetransformers/IPA-BabyLM](https://huggingface.co/datasets/phonemetransformers/IPA-BabyLM)) | `en-US` | generated | espeak-derived | Not stated upstream | 20107 | 0.2479 | no |
| `ipa_childes` ([fdemelo/ipa-childes-split](https://huggingface.co/datasets/fdemelo/ipa-childes-split)) | `en-US` | generated | espeak-derived | CC BY 4.0 | 18054 | 0.1768 | no |
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 70 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Dental | Alveolar | Postalveolar | Palatal | Velar | Glottal |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b b̥ p pʰ p̚ |  |  | d d̥ d̪ t tʰ t̚ |  |  | k kʰ k̚ ɡ ɡ̊ | ʔ |
| Affricate |  |  |  |  | dʒ dʒ̊ tʃ |  |  |  |
| Nasal | m | ɱ |  | n n̪ |  |  | ŋ |  |
| Tap |  |  |  | ɾ |  |  |  |  |
| Fricative |  | f v v̥ | ð θ | s z z̥ | ʃ ʒ ʒ̊ |  |  | h ɦ |
| Approximant |  |  |  | ɹ |  | j |  |  |
| Lateral approximant |  |  |  | l ɫ |  |  |  |  |

| Vowels | Front | Central | Back |
|:--|:-:|:-:|:-:|
| Close | i iː | ʉː | u uː |
| Near-close | ɪ |  | ʊ |
| Close-mid | e |  | o |
| Mid |  | ə |  |
| Open-mid | ɛ | ɜː | ɔ ɔː ʌ |
| Near-open | æ | ɐ |  |
| Open | a |  | ɑ ɑː ɒ |

Sequences that the spec writes as one unit: [w] [w̥] [ɚ] [ɝ] [ɝː] [ʍ].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨a⟩ | [æ] [ɑː] [eɪ] [ə] [ɔː] | before mute e [eɪ] · default [æ] [ɑː] [eɪ] [ə] [ɔː] · nucleus unstressed [ə] · word final [ə] |
| ⟨aa⟩ | [ɑ] |  |
| ⟨ai⟩ | [eɪ] |  |
| ⟨air⟩ | [ɛəɹ] |  |
| ⟨ar⟩ | [ɑːɹ] | nucleus unstressed [əɹ] |
| ⟨are⟩ | [ɛəɹ] |  |
| ⟨au⟩ | [ɔː] [ɑː] [ɒ] | before vowel [aʊ] · default [ɔː] [ɑː] [ɒ] |
| ⟨aw⟩ | [ɔː] | before vowel [əw] · default [ɔː] |
| ⟨ay⟩ | [eɪ] |  |
| ⟨b⟩ | [b] |  |
| ⟨c⟩ | [k] [s] | before e [s] · before i [s] · before y [s] · default [k] |
| ⟨ch⟩ | [tʃ] [k] [ʃ] |  |
| ⟨ck⟩ | [k] |  |
| ⟨d⟩ | [d] |  |
| ⟨dg⟩ | [dʒ] |  |
| ⟨dge⟩ | [dʒ] |  |
| ⟨e⟩ | [ɛ] [iː] [ə] | before mute e [iː] · default [ɛ] [iː] [ə] · nucleus unstressed closed [ə] · word final ∅ |
| ⟨ea⟩ | [iː] [ɛ] |  |
| ⟨ear⟩ | [ɪəɹ] [ɛəɹ] |  |
| ⟨eau⟩ | [juː] [oʊ] |  |
| ⟨ee⟩ | [iː] |  |
| ⟨eer⟩ | [ɪəɹ] |  |
| ⟨ei⟩ | [iː] [eɪ] |  |
| ⟨er⟩ | [ɜːɹ] [əɹ] |  |
| ⟨eu⟩ | [juː] |  |
| ⟨ew⟩ | [juː] [uː] |  |
| ⟨ey⟩ | [iː] [eɪ] |  |
| ⟨f⟩ | [f] |  |
| ⟨g⟩ | [ɡ] [dʒ] | before e [dʒ] [ɡ] · before i [ɡ] [dʒ] · before y [dʒ] · default [ɡ] |
| ⟨gg⟩ | [ɡ] |  |
| ⟨gh⟩ | ∅ [f] [ɡ] |  |
| ⟨gn⟩ | [n] |  |
| ⟨h⟩ | [h] | default [h] · word final ∅ |
| ⟨i⟩ | [ɪ] [iː] [aɪ] | before mute e [aɪ] · before vowel [i] · default [ɪ] [iː] [aɪ] · word final [i] |
| ⟨ie⟩ | [iː] [aɪ] |  |
| ⟨iew⟩ | [juː] |  |
| ⟨igh⟩ | [aɪ] |  |
| ⟨ir⟩ | [ɜːɹ] |  |
| ⟨ire⟩ | [aɪəɹ] |  |
| ⟨j⟩ | [dʒ] |  |
| ⟨k⟩ | [k] |  |
| ⟨kh⟩ | [k] |  |
| ⟨kn⟩ | [n] |  |
| ⟨l⟩ | [l] |  |
| ⟨m⟩ | [m] |  |
| ⟨n⟩ | [n] |  |
| ⟨ng⟩ | [ŋ] [ŋɡ] | before final vowel [ndʒ] · default [ŋ] |
| ⟨o⟩ | [ɒ] [oʊ] [ɔː] [ʌ] [uː] | before mute e [oʊ] · default [ɒ] [oʊ] [ɔː] [ʌ] [uː] · nucleus unstressed [ə] · word final [oʊ] |
| ⟨oa⟩ | [oʊ] |  |
| ⟨oar⟩ | [ɔːɹ] |  |
| ⟨oe⟩ | [oʊ] [uː] |  |
| ⟨oi⟩ | [ɔɪ] |  |
| ⟨oo⟩ | [uː] [ʊ] |  |
| ⟨or⟩ | [ɔːɹ] | nucleus unstressed [əɹ] |
| ⟨ore⟩ | [ɔːɹ] |  |
| ⟨ou⟩ | [aʊ] [ʌ] [uː] |  |
| ⟨ough⟩ | [ɔː] [oʊ] [ʌf] [ɒf] [aʊ] [uː] |  |
| ⟨our⟩ | [aʊəɹ] [ɔːɹ] |  |
| ⟨ow⟩ | [aʊ] [oʊ] |  |
| ⟨oy⟩ | [ɔɪ] |  |
| ⟨p⟩ | [p] |  |
| ⟨ph⟩ | [f] |  |
| ⟨q⟩ | [k] |  |
| ⟨qu⟩ | [kw] |  |
| ⟨r⟩ | [ɹ] |  |
| ⟨rh⟩ | [ɹ] |  |
| ⟨s⟩ | [s] [z] | default [s] · intervocalic [z] · word final [s] [z] · word initial [s] |
| ⟨sc⟩ | [s] | before e [s] · before i [s] · before y [s] · default [sk] |
| ⟨sch⟩ | [sk] |  |
| ⟨sh⟩ | [ʃ] |  |
| ⟨ss⟩ | [s] |  |
| ⟨t⟩ | [t] |  |
| ⟨tch⟩ | [tʃ] |  |
| ⟨th⟩ | [θ] [ð] | default [θ] · intervocalic [ð] · word initial [θ] [ð] |
| ⟨u⟩ | [ʌ] [juː] [uː] [ʊ] | before mute e [juː] [uː] · default [ʌ] [juː] [uː] [ʊ] · nucleus unstressed [ə] · word final [uː] [juː] |
| ⟨ue⟩ | [juː] [uː] |  |
| ⟨ui⟩ | [uː] [ɪ] |  |
| ⟨ur⟩ | [ɜːɹ] |  |
| ⟨ure⟩ | [jʊəɹ] [ʊəɹ] |  |
| ⟨v⟩ | [v] |  |
| ⟨w⟩ | [w] |  |
| ⟨wh⟩ | [w] [ʍ] |  |
| ⟨wr⟩ | [ɹ] |  |
| ⟨x⟩ | [ks] [ɡz] | default [ks] · word initial [z] |
| ⟨y⟩ | [j] [iː] [aɪ] [ɪ] | before final vowel [aɪ] · before mute e [aɪ] · before vowel [j] · default [ɪ] [aɪ] [i] · word final [i] [aɪ] · word initial [j] |
| ⟨z⟩ | [z] |  |
| ⟨é⟩ | [eɪ] |  |

Stress falls on the first syllable by default. These endings take final stress: ⟨-ee⟩ ⟨-eer⟩ ⟨-oon⟩ ⟨-self⟩. These endings take the penult: ⟨-ic⟩ ⟨-ics⟩ ⟨-ion⟩ ⟨-ions⟩ ⟨-cian⟩ ⟨-cians⟩ ⟨-cial⟩ ⟨-tial⟩ ⟨-cious⟩ ⟨-tious⟩ ⟨-cient⟩ ⟨-tient⟩ ⟨-geous⟩ ⟨-gious⟩ ⟨-ade⟩ ⟨-ese⟩ ⟨-ette⟩ ⟨-esque⟩ ⟨-ique⟩ ⟨-selves⟩ ⟨-ever⟩ ⟨-ial⟩ ⟨-ian⟩ ⟨-iant⟩ ⟨-ient⟩ ⟨-ious⟩ ⟨-ium⟩ ⟨-eous⟩ ⟨-ual⟩ ⟨-iac⟩ ⟨-ental⟩ ⟨-ella⟩ ⟨-elli⟩ ⟨-ello⟩ ⟨-etta⟩ ⟨-etti⟩ ⟨-etto⟩ ⟨-illa⟩ ⟨-illo⟩ ⟨-otta⟩ ⟨-otti⟩ ⟨-otto⟩ ⟨-anna⟩ ⟨-enna⟩ ⟨-ana⟩ ⟨-ani⟩ ⟨-ano⟩ ⟨-ina⟩ ⟨-ini⟩ ⟨-ino⟩ ⟨-ona⟩ ⟨-oni⟩ ⟨-ita⟩ ⟨-ito⟩ ⟨-uda⟩ ⟨-ura⟩ ⟨-una⟩ ⟨-uno⟩ ⟨-iva⟩ ⟨-ova⟩ ⟨-ado⟩ ⟨-ero⟩ ⟨-ola⟩ ⟨-ora⟩ ⟨-osa⟩ ⟨-oso⟩ ⟨-ando⟩ ⟨-ardo⟩ ⟨-ondo⟩ ⟨-ucci⟩ ⟨-azzi⟩ ⟨-izzi⟩ ⟨-uzzi⟩ ⟨-anda⟩ ⟨-enda⟩ ⟨-inda⟩ ⟨-enta⟩ ⟨-anta⟩ ⟨-umba⟩ ⟨-asta⟩ ⟨-esta⟩ ⟨-ista⟩ ⟨-osis⟩ ⟨-itis⟩ ⟨-oidal⟩ ⟨-ellas⟩ ⟨-ellos⟩ ⟨-ettas⟩ ⟨-ettos⟩ ⟨-illas⟩ ⟨-illos⟩ ⟨-anas⟩ ⟨-anos⟩ ⟨-inas⟩ ⟨-inos⟩ ⟨-onas⟩ ⟨-itas⟩ ⟨-itos⟩ ⟨-uras⟩ ⟨-ados⟩ ⟨-eros⟩ ⟨-olas⟩ ⟨-oras⟩ ⟨-osas⟩ ⟨-andas⟩ ⟨-endas⟩ ⟨-entals⟩ ⟨-entous⟩ ⟨-ingent⟩ ⟨-ectal⟩ ⟨-ordant⟩ ⟨-urnal⟩ ⟨-endent⟩ ⟨-ustrial⟩ ⟨-erve⟩ ⟨-verge⟩ ⟨-merge⟩ ⟨-ulge⟩ ⟨-olve⟩ ⟨-ounce⟩ ⟨-enza⟩ ⟨-enzo⟩ ⟨-enzi⟩ ⟨-enti⟩ ⟨-ento⟩ ⟨-endi⟩ ⟨-endo⟩ ⟨-ensa⟩ ⟨-enko⟩ ⟨-elski⟩ ⟨-enski⟩ ⟨-elka⟩ ⟨-elko⟩ ⟨-elpha⟩ ⟨-elphi⟩ ⟨-elphia⟩ ⟨-encio⟩ ⟨-entia⟩ ⟨-entio⟩ ⟨-ensia⟩ ⟨-elma⟩ ⟨-elda⟩ ⟨-endron⟩ ⟨-ensil⟩ ⟨-endix⟩ ⟨-endus⟩ ⟨-ensus⟩ ⟨-entment⟩ ⟨-enchment⟩ ⟨-entus⟩.

Whole-word exceptions (6009): ⟨'re⟩ [ɹ], ⟨'ve⟩ [v], ⟨a⟩ [ə], ⟨aah⟩ [ˈɑ], ⟨aargh⟩ [ˈɑɹɡ], ⟨aaron⟩ [ˈɛɹən], ⟨abalone⟩ [æbəˈloʊni], ⟨abbas⟩ [əˈbɑs], ⟨abdominal⟩ [æbˈdɑmənəl], ⟨abduct⟩ [æbˈdʌkt], ⟨abdul⟩ [æbˈdul], ⟨abdullah⟩ [æbˈdʌlə], ⟨abed⟩ [əˈbɛd], ⟨aberdeen⟩ [ˈæbɚdin], ⟨aberdeenshire⟩ [æbɚˈdinʃɚ], ⟨abet⟩ [əˈbɛt], ⟨abhor⟩ [əbˈhɔɹ], ⟨abhorred⟩ [əbˈhɔɹd], ⟨abhorrent⟩ [əbˈhɔɹənt], ⟨abhorring⟩ [əbˈhɔɹɪŋ], ⟨abingdon⟩ [ˈæbɪŋdən], ⟨abject⟩ [ˈæbdʒɛkt], ⟨ably⟩ [ˈeɪbli], ⟨abnormal⟩ [æbˈnɔɹməl], ⟨aboriginal⟩ [æbəˈɹɪdʒənəl], ⟨about⟩ [əˈbaʊt], ⟨above⟩ [əˈbʌv], ⟨abracadabra⟩ [æbɹəkəˈdæbɹə], ⟨abraham⟩ [ˈeɪbɹəhæm], ⟨abrams⟩ [ˈeɪbɹəmz], and 5979 more in the spec file.

Grammatical endings: ⟨-ceable⟩ [səbəl], ⟨-cial⟩ [ʃəl], ⟨-cialism⟩ [ʃəlɪzəm], ⟨-cialist⟩ [ʃəlɪst], ⟨-cialists⟩ [ʃəlɪsts], ⟨-cially⟩ [ʃəli], ⟨-cials⟩ [ʃəlz], ⟨-cian⟩ [ʃən], ⟨-cians⟩ [ʃənz], ⟨-ciation⟩ [ʃieɪʃən], ⟨-ciations⟩ [ʃieɪʃənz], ⟨-cience⟩ [ʃəns], ⟨-cient⟩ [ʃənt], ⟨-ciently⟩ [ʃəntli], ⟨-cients⟩ [ʃənts], ⟨-cion⟩ [ʃən], ⟨-cions⟩ [ʃənz], ⟨-cious⟩ [ʃəs], ⟨-ciously⟩ [ʃəsli], ⟨-ciousness⟩ [ʃəsnəs], ⟨-dgeable⟩ [dʒəbəl], ⟨-dger⟩ [dʒɚ], ⟨-dgers⟩ [dʒɚz], ⟨-geable⟩ [dʒəbəl], ⟨-geous⟩ [dʒəs], ⟨-gion⟩ [dʒən], ⟨-gions⟩ [dʒənz], ⟨-gious⟩ [dʒəs], ⟨-ifiable⟩ [ɪfaɪəbəl], ⟨-ifier⟩ [ɪfaɪɚ], ⟨-ifiers⟩ [ɪfaɪɚz], ⟨-lsion⟩ [lʃən], ⟨-lsional⟩ [lʃənəl], ⟨-lsionally⟩ [lʃənəli], ⟨-lsioned⟩ [lʃənd], ⟨-lsioning⟩ [lʃənɪŋ], ⟨-lsions⟩ [lʃənz], ⟨-nciation⟩ [nsieɪʃən], ⟨-nciations⟩ [nsieɪʃənz], ⟨-ngled⟩ [ŋɡəld], ⟨-ngles⟩ [ŋɡəlz], ⟨-ngling⟩ [ŋɡlɪŋ], ⟨-nsion⟩ [nʃən], ⟨-nsional⟩ [nʃənəl], ⟨-nsionally⟩ [nʃənəli], ⟨-nsioned⟩ [nʃənd], ⟨-nsioning⟩ [nʃənɪŋ], ⟨-nsions⟩ [nʃənz], ⟨-ous⟩ [əs], ⟨-ously⟩ [əsli], ⟨-ousness⟩ [əsnəs], ⟨-ptian⟩ [pʃən], ⟨-ptians⟩ [pʃənz], ⟨-sion⟩ [ʒən], ⟨-sional⟩ [ʒənəl], ⟨-sionally⟩ [ʒənəli], ⟨-sioned⟩ [ʒənd], ⟨-sioning⟩ [ʒənɪŋ], ⟨-sions⟩ [ʒənz], ⟨-ssion⟩ [ʃən], ⟨-ssionable⟩ [ʃənəbəl], ⟨-ssional⟩ [ʃənəl], ⟨-ssionally⟩ [ʃənəli], ⟨-ssionals⟩ [ʃənəlz], ⟨-ssionate⟩ [ʃənət], ⟨-ssionately⟩ [ʃənətli], ⟨-ssioned⟩ [ʃənd], ⟨-ssioner⟩ [ʃənɚ], ⟨-ssioners⟩ [ʃənɚz], ⟨-ssioning⟩ [ʃənɪŋ], ⟨-ssions⟩ [ʃənz], ⟨-ssure⟩ [ʃɚ], ⟨-ssured⟩ [ʃɚd], ⟨-ssures⟩ [ʃɚz], ⟨-stial⟩ [stʃəl], ⟨-stian⟩ [stʃən], ⟨-stians⟩ [stʃənz], ⟨-stion⟩ [stʃən], ⟨-stionable⟩ [stʃənəbəl], ⟨-stional⟩ [stʃənəl], ⟨-stionally⟩ [stʃənəli], ⟨-stioned⟩ [stʃənd], ⟨-stioning⟩ [stʃənɪŋ], ⟨-stions⟩ [stʃənz], ⟨-stious⟩ [stʃəs], ⟨-sure⟩ [ʒɚ], ⟨-sured⟩ [ʒɚd], ⟨-sures⟩ [ʒɚz], ⟨-tial⟩ [ʃəl], ⟨-tially⟩ [ʃəli], ⟨-tials⟩ [ʃəlz], ⟨-tiate⟩ [ʃieɪt], ⟨-tiated⟩ [ʃieɪtɪd], ⟨-tiates⟩ [ʃieɪts], ⟨-tiating⟩ [ʃieɪtɪŋ], ⟨-tiation⟩ [ʃieɪʃən], ⟨-tiations⟩ [ʃieɪʃənz], ⟨-tiator⟩ [ʃieɪtɚ], ⟨-tiators⟩ [ʃieɪtɚz], ⟨-tience⟩ [ʃəns], ⟨-tient⟩ [ʃənt], ⟨-tiently⟩ [ʃəntli], ⟨-tients⟩ [ʃənts], ⟨-tion⟩ [ʃən], ⟨-tionable⟩ [ʃənəbəl], ⟨-tional⟩ [ʃənəl], ⟨-tionally⟩ [ʃənəli], ⟨-tionals⟩ [ʃənəlz], ⟨-tionaries⟩ [ʃənɛɹiz], ⟨-tionary⟩ [ʃənɛɹi], ⟨-tionate⟩ [ʃənət], ⟨-tionately⟩ [ʃənətli], ⟨-tioned⟩ [ʃənd], ⟨-tioner⟩ [ʃənɚ], ⟨-tioners⟩ [ʃənɚz], ⟨-tioning⟩ [ʃənɪŋ], ⟨-tionist⟩ [ʃənɪst], ⟨-tionists⟩ [ʃənɪsts], ⟨-tionless⟩ [ʃənləs], ⟨-tions⟩ [ʃənz], ⟨-tious⟩ [ʃəs], ⟨-tiously⟩ [ʃəsli], ⟨-tiousness⟩ [ʃəsnəs], ⟨-tives⟩ [tɪvz], ⟨-ture⟩ [tʃɚ], ⟨-tured⟩ [tʃɚd], ⟨-tures⟩ [tʃɚz].
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 506 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

| Rule | Change | Example | Cited |
|:--|:--|:--|:--|
| `EN_GB_ER_SECONDARY_NURSE` | /əɹ ɜːɹ/ → [ɝ], secondary, before a consonant, spelled ⟨er⟩, with more context in the spec | - | - |
| `EN_GB_OLT` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨l⟩, with more context in the spec | - | [Gimson 1989](#src-gimson1989) |
| `EN_GB_SERV_SORB_Z` | /s z/ → [z], before a vowel, spelled ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_SIS_S` | /z/ → [s], after a vowel, spelled ⟨s⟩, before ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_SOME_S` | /z/ → [s], spelled ⟨s⟩, before ⟨o⟩, with more context in the spec | - | - |
| `EN_GB_TZ` | /z/ → [s], spelled ⟨z⟩, after ⟨t⟩ | ⟨tz⟩ [ts] | [Gimson 1989](#src-gimson1989) |
| `EN_GB_SES_PLURAL_O` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], spelled ⟨o⟩, before ⟨s⟩, in 4 listed words, with more context in the spec | - | - |
| `EN_GB_SES_PLURAL_S` | /z s/ → [s], spelled ⟨s⟩, before ⟨e⟩, in 11 listed words, with more context in the spec | - | - |
| `EN_GB_SES_PLURAL` | /ɛ iː ə ɪ e / → [i], spelled ⟨e⟩, before ⟨s⟩, in 11 listed words, with more context in the spec | - | - |
| `EN_GB_COMPOUND_E_C` | /ɛ iː ə ɪ i/ → ∅, after a consonant, spelled ⟨e⟩, before ⟨w⟩ ⟨l⟩ ⟨t⟩ ⟨b⟩ ⟨p⟩ ⟨h⟩ ⟨m⟩ ⟨g⟩ and 10 more, with more context in the spec | - | - |
| `EN_GB_COMPOUND_E_S` | /ɛ iː ə ɪ i/ → ∅, after a consonant, spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_COMPOUND_E_S_FINAL` | /ɛ iː ə ɪ i/ → ∅, after a consonant, spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_COMPOUND_E_D` | /ɛ iː ə ɪ i/ → ∅, after a consonant, spelled ⟨e⟩, before ⟨d⟩, with more context in the spec | - | - |
| `EN_GB_COMPOUND_A_2` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, with more context in the spec | - | - |
| `EN_GB_COMPOUND_I_2` | /ɪ iː aɪ i/ → [aɪ], stressed, spelled ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_COMPOUND_O_2` | /ɒ əʊ ə ʌ ɔː ɑ oʊ/ → [oʊ], stressed, spelled ⟨o⟩, with more context in the spec | - | - |
| `EN_GB_EW_IS_W_2` | /juː uː/ → [w], spelled ⟨ew⟩, with more context in the spec | - | - |
| `EN_GB_EYE` | /iː eɪ i/ → [aɪ], spelled ⟨ey⟩, with more context in the spec | - | - |
| `EN_GB_EYE_E` | /ɛ iː ə ɪ i/ → ∅, spelled ⟨e⟩, after ⟨ey⟩, with more context in the spec | - | - |
| `EN_GB_SECOND_S` | /z s/ → [s], not word-finally, spelled ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_FIRST_S_VOICED` | /s z/ → [z], spelled ⟨s⟩, before ⟨d⟩ ⟨m⟩, with more context in the spec | - | - |
| `EN_GB_SECOND_A` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [æ], unstressed, spelled ⟨a⟩, with more context in the spec | - | - |
| `EN_GB_SECOND_A_E` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], unstressed, spelled ⟨a⟩, before ⟨k⟩ ⟨v⟩, with more context in the spec | - | - |
| `EN_GB_SECOND_ALL` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [ɔ], unstressed, spelled ⟨a⟩, with more context in the spec | - | - |
| `EN_GB_SECOND_ASH` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [ɑ], unstressed, spelled ⟨a⟩, with more context in the spec | - | - |
| `EN_GB_SECOND_O` | /ɒ əʊ ə ʌ ɔː ɑ oʊ/ → [ɑ], unstressed, spelled ⟨o⟩, with more context in the spec | - | - |
| `EN_GB_SECOND_ONG` | /ɒ əʊ ə ʌ ɔː ɑ oʊ/ → [ɔ], unstressed, spelled ⟨o⟩, with more context in the spec | - | - |
| `EN_GB_SECOND_U` | /ʌ juː uː ʊ ə/ → [ʌ], unstressed, spelled ⟨u⟩, with more context in the spec | - | - |
| `EN_GB_SECOND_E` | /ɛ iː ə ɪ i/ → [ɛ], unstressed, spelled ⟨e⟩, before ⟨ng⟩ ⟨n⟩, with more context in the spec | - | - |
| `EN_GB_SECOND_I` | /ɪ iː aɪ i/ → [aɪ], unstressed, spelled ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_SECOND_OR` | /ɔːɹ əɹ/ → [ɔɹ], unstressed, before a consonant, spelled ⟨or⟩, with more context in the spec | - | - |
| `EN_GB_SECOND_WORK` | /ɔːɹ əɹ/ → [ɝ], unstressed, before a consonant, spelled ⟨or⟩, with more context in the spec | - | - |
| `EN_GB_SECOND_AR` | /ɑːɹ əɹ ɔːɹ/ → [ɑɹ], unstressed, spelled ⟨ar⟩, with more context in the spec | - | - |
| `EN_GB_RE_FINAL` | /ɹ/ → [ɚ], spelled ⟨r⟩, after ⟨b⟩ ⟨c⟩ ⟨g⟩ ⟨t⟩ ⟨th⟩ ⟨v⟩ ⟨ch⟩, before ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_RES_FINAL` | /ɹ/ → [ɚ], spelled ⟨r⟩, after ⟨b⟩ ⟨c⟩ ⟨g⟩ ⟨t⟩ ⟨th⟩ ⟨v⟩ ⟨ch⟩, before ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_ETTES` | /ɛ ə iː/ → ∅, after a consonant, spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_GEOUS_E` | /ɛ ə iː/ → ∅, spelled ⟨e⟩, after ⟨g⟩, before ⟨ou⟩, with more context in the spec | - | - |
| `EN_GB_EOUS_E` | /ɛ ə iː/ → [i], after a consonant, spelled ⟨e⟩, before ⟨ou⟩, with more context in the spec | - | - |
| `EN_GB_RES_MUTE_E` | /ɛ iː ə ɪ i/ → ∅, spelled ⟨e⟩, after ⟨r⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_A_RE` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨g⟩ ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_E_RE` | /ɛ iː ə ɪ i/ → [i], spelled ⟨e⟩, before ⟨b⟩ ⟨c⟩ ⟨g⟩ ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_LITRE` | /ɪ iː aɪ i/ → [i], spelled ⟨i⟩, before ⟨b⟩ ⟨c⟩ ⟨g⟩ ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_I_RE` | /ɪ iː aɪ i/ → [aɪ], spelled ⟨i⟩, before ⟨b⟩ ⟨c⟩ ⟨g⟩ ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_O_RE` | /ɒ əʊ ə ʌ ɔː ɑ oʊ/ → [oʊ], spelled ⟨o⟩, before ⟨b⟩ ⟨c⟩ ⟨g⟩ ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_IEST` | /iː aɪ i/ → [iə], spelled ⟨ie⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_GEON` | /ɒ əʊ ə ʌ ɔː ɑ oʊ/ → ∅, spelled ⟨o⟩, after ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_YER_Y` | /j i aɪ ɪ iː/ → [aɪ], spelled ⟨y⟩, before ⟨er⟩, with more context in the spec | - | - |
| `EN_GB_YER_ER` | /ɜːɹ əɹ/ → [ɚ], spelled ⟨er⟩, after ⟨y⟩, with more context in the spec | - | - |
| `EN_GB_UING` | /uː ɪ juː/ → [uɪ], spelled ⟨ui⟩, before ⟨ng⟩, in 10 listed words, with more context in the spec | - | - |
| `EN_GB_SUADE` | /ʌ juː uː ʊ ə/ → [w], spelled ⟨u⟩, after ⟨s⟩ ⟨ss⟩, before ⟨a⟩, with more context in the spec | - | - |
| `EN_GB_SUADE_A` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], spelled ⟨a⟩, after ⟨u⟩, with more context in the spec | - | - |
| `EN_GB_ED_ADJECTIVE` | /ɛ iː ə ɪ i/ → [ə], spelled ⟨e⟩, before ⟨d⟩, in 15 listed words | - | - |
| `EN_GB_ED_ADJECTIVE_D` | /d/ → [d], spelled ⟨d⟩, after ⟨e⟩, in 8 listed words | - | - |
| `EN_GB_MUTE_E_MENT` | /ɛ iː ə ɪ i/ → ∅, after a consonant, spelled ⟨e⟩, before ⟨m⟩, with more context in the spec | - | - |
| `EN_GB_MUTE_E_LESS` | /ɛ iː ə ɪ i/ → ∅, after a consonant, spelled ⟨e⟩, before ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_MUTE_E_FUL` | /ɛ iː ə ɪ i/ → ∅, after a consonant, spelled ⟨e⟩, before ⟨f⟩, with more context in the spec | - | - |
| `EN_GB_OVER_PREFIX` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], word-initially, unstressed, spelled ⟨o⟩, before ⟨v⟩, with more context in the spec | - | - |
| `EN_GB_SUPER_PREFIX` | /ʌ juː uː ʊ ə ju u/ → [u], unstressed, spelled ⟨u⟩, after ⟨s⟩, before ⟨p⟩, with more context in the spec | - | - |
| `EN_GB_S_PLURAL_A` | /s z/ → [z], word-finally, spelled ⟨s⟩, in 59 listed words | - | - |
| `EN_GB_S_PLURAL_O` | /s z/ → [z], word-finally, spelled ⟨s⟩, in 61 listed words | - | - |
| `EN_GB_O_PLURAL` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], spelled ⟨o⟩, before ⟨s⟩, in 61 listed words, with more context in the spec | - | - |
| `EN_GB_LVES` | /ɪ ɛ ə iː i e/ → ∅, spelled ⟨e⟩, after ⟨v⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_QUES` | /kw/ → [k], spelled ⟨qu⟩, before ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_GUES` | /juː uː ju u/ → ∅, spelled ⟨ue⟩, after ⟨g⟩, before ⟨s⟩ ⟨d⟩, with more context in the spec | - | - |
| `EN_GB_GUING` | /uː ɪ juː/ → [ɪ], spelled ⟨ui⟩, after ⟨g⟩, with more context in the spec | - | - |
| `EN_GB_OGUE_LOT` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [ɔ], spelled ⟨o⟩, before ⟨g⟩, with more context in the spec | - | - |
| `EN_GB_ORED` | /ɔːɹ ɔːr əɹ/ → [ɚ], spelled ⟨ore⟩, before ⟨d⟩, with more context in the spec | - | - |
| `EN_GB_S_US_ES` | /s z/ → [s], spelled ⟨s⟩, before ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_BUSES_U` | /ʌ juː uː ʊ ə ju u/ → [ʌ], spelled ⟨u⟩, before ⟨s⟩, in 3 listed words | - | - |
| `EN_GB_MEASUR_S` | /s z/ → [ʒ], spelled ⟨s⟩, before ⟨u⟩ ⟨ur⟩ ⟨ure⟩, with more context in the spec | - | - |
| `EN_GB_MEASUREMENT` | /jʊəɹ ʊəɹ jʊɹ ʊɹ/ → [ɚ], spelled ⟨ure⟩, with more context in the spec | - | - |
| `EN_GB_IER_RS` | /ɹ/ → [ɚ], spelled ⟨r⟩, after ⟨ie⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_SMOOTHLY` | /ð θ/ → [ð], spelled ⟨th⟩, with more context in the spec | - | - |
| `EN_GB_VEYOR` | /iː eɪ i/ → [eɪ], spelled ⟨ey⟩, with more context in the spec | - | - |
| `EN_GB_EI_FACE` | /iː eɪ i/ → [eɪ], spelled ⟨ei⟩, with more context in the spec | - | - |
| `EN_GB_Y_PRICE_STEMS` | /ɪ aɪ i iː j/ → [aɪ], spelled ⟨y⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 11 more, with more context in the spec | - | - |
| `EN_GB_I_PRICE_C` | /ɪ iː aɪ i ə j/ → [aɪ], spelled ⟨i⟩, before ⟨c⟩, with more context in the spec | - | - |
| `EN_GB_I_PRICE_D` | /ɪ iː aɪ i ə j/ → [aɪ], spelled ⟨i⟩, before ⟨d⟩, with more context in the spec | - | - |
| `EN_GB_I_PRICE_S` | /ɪ iː aɪ i ə j/ → [aɪ], spelled ⟨i⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_I_PRICE_Z` | /ɪ iː aɪ i ə j/ → [aɪ], spelled ⟨i⟩, before ⟨z⟩, with more context in the spec | - | - |
| `EN_GB_I_PRICE_N` | /ɪ iː aɪ i ə j/ → [aɪ], spelled ⟨i⟩, before ⟨n⟩, with more context in the spec | - | - |
| `EN_GB_I_PRICE_G` | /ɪ iː aɪ i ə j/ → [aɪ], spelled ⟨i⟩, before ⟨g⟩ ⟨gn⟩, with more context in the spec | - | - |
| `EN_GB_I_PRICE_B` | /ɪ iː aɪ i ə j/ → [aɪ], spelled ⟨i⟩, before ⟨b⟩, with more context in the spec | - | - |
| `EN_GB_I_PRICE_V` | /ɪ iː aɪ i ə j/ → [aɪ], spelled ⟨i⟩, before ⟨v⟩, with more context in the spec | - | - |
| `EN_GB_I_PRICE_L` | /ɪ iː aɪ i ə j/ → [aɪ], spelled ⟨i⟩, before ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_I_PRICE_K` | /ɪ iː aɪ i ə j/ → [aɪ], spelled ⟨i⟩, before ⟨k⟩, with more context in the spec | - | - |
| `EN_GB_I_PRICE_T` | /ɪ iː aɪ i ə j/ → [aɪ], spelled ⟨i⟩, before ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_I_HIATUS_STEMS` | /ɪ iː aɪ i ə j/ → [aɪ], before a vowel, spelled ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_A_FULL_PRETONIC` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [æ], unstressed, spelled ⟨a⟩, before ⟨n⟩ ⟨m⟩ ⟨g⟩ ⟨gn⟩ ⟨l⟩ ⟨c⟩ ⟨th⟩ ⟨p⟩, with more context in the spec | - | - |
| `EN_GB_AR_FULL_PRETONIC` | /ɑːɹ əɹ/ → [ɑɹ], unstressed, before a consonant, spelled ⟨ar⟩, with more context in the spec | - | - |
| `EN_GB_AR_FULL` | /ɑːɹ əɹ/ → [ɑɹ], unstressed, spelled ⟨ar⟩, with more context in the spec | - | - |
| `EN_GB_OR_FULL_PRETONIC` | /ɔːɹ əɹ/ → [ɔɹ], unstressed, before a consonant, spelled ⟨or⟩, with more context in the spec | - | - |
| `EN_GB_WORD_NURSE` | /ɔːɹ əɹ/ → [ɝ], unstressed, spelled ⟨or⟩, with more context in the spec | - | - |
| `EN_GB_BATH_COMPOUND` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [æ], unstressed, spelled ⟨a⟩, before ⟨f⟩ ⟨s⟩ ⟨n⟩ ⟨ph⟩ ⟨ss⟩, with more context in the spec | - | - |
| `EN_GB_A_FULL_COMPOUND` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [æ], unstressed, spelled ⟨a⟩, before ⟨c⟩ ⟨ck⟩ ⟨g⟩ ⟨m⟩ ⟨n⟩ ⟨p⟩ ⟨d⟩ ⟨ss⟩, with more context in the spec | - | - |
| `EN_GB_A_FACE_COMPOUND` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], spelled ⟨a⟩, before ⟨s⟩ ⟨g⟩ ⟨v⟩ ⟨d⟩ ⟨t⟩ ⟨c⟩, with more context in the spec | - | [Jones 1919](#src-jones1919) |
| `EN_GB_O_LOT_COMPOUND` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [ɑ], unstressed, spelled ⟨o⟩, before ⟨p⟩ ⟨ck⟩ ⟨k⟩ ⟨ng⟩ ⟨n⟩ ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_O_GOAT_COMPOUND` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], unstressed, spelled ⟨o⟩, before ⟨p⟩ ⟨t⟩ ⟨m⟩ ⟨b⟩ ⟨n⟩ ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_O_GOAT_STEMS` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], spelled ⟨o⟩, before ⟨l⟩ ⟨th⟩ ⟨s⟩ ⟨n⟩ ⟨c⟩ ⟨v⟩ ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_U_STRUT_COMPOUND` | /ʌ juː uː ʊ ə ju u/ → [ʌ], unstressed, spelled ⟨u⟩, with more context in the spec | - | - |
| `EN_GB_U_TUTE` | /ʌ juː uː ʊ ə ju u/ → [u], spelled ⟨u⟩, before ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_U_JU_LONG` | /ʌ juː uː ʊ ə ju u/ → [ju], spelled ⟨u⟩, before ⟨t⟩ ⟨s⟩ ⟨g⟩ ⟨n⟩, with more context in the spec | - | - |
| `EN_GB_U_JU_SHORT` | /ʌ juː uː ʊ ə ju u/ → [jə], unstressed, spelled ⟨u⟩, with more context in the spec | - | - |
| `EN_GB_U_BEFORE_A` | /ʌ juː uː ʊ ə ju u/ → [ju], unstressed, spelled ⟨u⟩, before ⟨a⟩, with more context in the spec | - | - |
| `EN_GB_NG_EST` | /ŋ ŋɡ/ → [ŋɡ], spelled ⟨ng⟩, with more context in the spec | - | - |
| `EN_GB_NG_STEM` | /ŋ ŋɡ/ → [ŋɡ], spelled ⟨ng⟩, before ⟨a⟩ ⟨o⟩ ⟨u⟩ ⟨l⟩ ⟨oo⟩, with more context in the spec | - | - |
| `EN_GB_OW_GOAT` | /aʊ/ → [oʊ], spelled ⟨ow⟩, with more context in the spec | - | - |
| `EN_GB_S_SON` | /z/ → [s], before a vowel, spelled ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_S_AFTER_R` | /z/ → [s], before a vowel, spelled ⟨s⟩, after ⟨er⟩ ⟨ar⟩ ⟨or⟩ ⟨ur⟩ ⟨ear⟩ ⟨our⟩ ⟨ir⟩ ⟨oar⟩ and 1 more, with more context in the spec | - | - |
| `EN_GB_S_VOICELESS_STEMS` | /z/ → [s], spelled ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_EI_PRICE` | /iː eɪ i/ → [aɪ], spelled ⟨ei⟩, with more context in the spec | - | - |
| `EN_GB_N_BEFORE_K` | /n/ → [ŋ], spelled ⟨n⟩, before ⟨c⟩ ⟨ck⟩ ⟨qu⟩, with more context in the spec | - | - |
| `EN_GB_NG_UI` | /ŋ ŋɡ/ → [ŋɡ], spelled ⟨ng⟩, before ⟨ui⟩, with more context in the spec | ⟨ngui⟩ [ŋɡwɪ] | - |
| `EN_GB_NGUI_W` | /uː ɪ juː/ → [wɪ], spelled ⟨ui⟩, after ⟨ng⟩, with more context in the spec | ⟨ngui⟩ [ŋɡwɪ] | - |
| `EN_GB_UI_HIATUS` | /uː ɪ juː/ → [uɪ], spelled ⟨ui⟩, with more context in the spec | - | - |
| `EN_GB_UI_HIATUS_JU` | /uː ɪ juː/ → [juɪ], spelled ⟨ui⟩, with more context in the spec | - | - |
| `EN_GB_UI_HIATUS_YOD` | /uː ɪ juː/ → [uɪ], spelled ⟨ui⟩, with more context in the spec | - | - |
| `EN_GB_OA_BROAD` | /əʊ oʊ/ → [ɔ], spelled ⟨oa⟩, with more context in the spec | - | - |
| `EN_GB_AGUE` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], spelled ⟨a⟩, before ⟨g⟩, with more context in the spec | - | - |
| `EN_GB_OGUE` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], spelled ⟨o⟩, before ⟨g⟩, with more context in the spec | - | - |
| `EN_GB_IGUE` | /ɪ iː aɪ i ə j/ → [i], spelled ⟨i⟩, before ⟨g⟩, with more context in the spec | - | - |
| `EN_GB_AL_THOUGHT` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [ɔ], spelled ⟨a⟩, before ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_IZING` | /ɪ iː aɪ i ə j/ → [aɪ], spelled ⟨i⟩, before ⟨z⟩ ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_IZATION` | /ɪ iː aɪ i ə j/ → [ɪ], spelled ⟨i⟩, before ⟨z⟩ ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_Y_FINAL_PRICE` | /ɪ aɪ i iː j/ → [aɪ], word-finally, spelled ⟨y⟩, with more context in the spec | - | - |
| `EN_GB_ITE_KIT` | /ɪ iː aɪ i ə j/ → [ɪ], spelled ⟨i⟩, before ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_A_FACE_ST` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], spelled ⟨a⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_A_FACE_STOP_R` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨d⟩ ⟨b⟩ ⟨t⟩ ⟨c⟩ ⟨p⟩ ⟨g⟩, with more context in the spec | - | - |
| `EN_GB_A_FACE_STEMS` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨v⟩ ⟨p⟩ ⟨l⟩ ⟨b⟩ ⟨d⟩ ⟨c⟩ ⟨n⟩ ⟨f⟩ and 2 more, with more context in the spec | - | - |
| `EN_GB_IA_WEAK` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [ə], spelled ⟨a⟩, after ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_O_GOAT_NAMES` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨m⟩ ⟨s⟩ ⟨l⟩ ⟨n⟩ ⟨v⟩ ⟨g⟩ ⟨t⟩ ⟨b⟩ and 1 more, with more context in the spec | - | - |
| `EN_GB_EW_IS_W` | /juː uː/ → [w], spelled ⟨ew⟩, with more context in the spec | - | - |
| `EN_GB_EWR_MUTE` | /juː uː/ → ∅, spelled ⟨ew⟩, with more context in the spec | - | - |
| `EN_GB_H_SOMEWHAT` | /h / → ∅, spelled ⟨h⟩, with more context in the spec | - | - |
| `EN_GB_O_GOAT_COCONUT` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], spelled ⟨o⟩, before ⟨c⟩, with more context in the spec | - | - |
| `EN_GB_O_GOAT_PROTOCOL` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], spelled ⟨o⟩, before ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_SM_Z` | /s z/ → [z], after a vowel, spelled ⟨s⟩, before ⟨m⟩, with more context in the spec | - | [Jones 1919](#src-jones1919) |
| `EN_GB_SMS_Z` | /s z/ → [z], after a vowel, spelled ⟨s⟩, before ⟨m⟩, with more context in the spec | - | [Jones 1919](#src-jones1919) |
| `EN_GB_SYLLABIC_SM` | /m/ → [əm], before a word boundary, spelled ⟨m⟩, after ⟨s⟩, with more context in the spec | - | [Jones 1919](#src-jones1919) |
| `EN_GB_SYLLABIC_SMS` | /m/ → [əm], spelled ⟨m⟩, after ⟨s⟩, before ⟨s⟩, with more context in the spec | - | [Jones 1919](#src-jones1919) |
| `EN_GB_E_SECONDARY_STRESS` | /ɛ ɪ ə/ → [ɛ], secondary, before a consonant, spelled ⟨e⟩, with more context in the spec | ⟨definition⟩ [ˌdɛfɪˈnɪʃən] | [Jones 1919](#src-jones1919) |
| `EN_GB_ER_SECONDARY_STRESS` | /əɹ ɜːɹ/ → [ɛɹ], secondary, before a vowel, spelled ⟨er⟩ | - | - |
| `EN_GB_LOSER` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [u], spelled ⟨o⟩, in 21 listed words | - | - |
| `EN_GB_OPEN_A_WORDS` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 9 more, with more context in the spec | - | - |
| `EN_GB_OPEN_E_WORDS` | /ɛ iː ə ɪ i/ → [i], stressed, spelled ⟨e⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 9 more, with more context in the spec | - | - |
| `EN_GB_OPEN_I_WORDS` | /ɪ iː aɪ i/ → [aɪ], stressed, spelled ⟨i⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_O_WORDS` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 13 more, with more context in the spec | - | - |
| `EN_GB_OPEN_U_WORDS` | /ʌ juː uː ʊ ə ju u/ → [ju], stressed, spelled ⟨u⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_U_CORONAL` | /ʌ juː uː ʊ ə ju u/ → [u], stressed, spelled ⟨u⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_GOAT_BEFORE_ST` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], spelled ⟨o⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_OLK_GOAT` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], spelled ⟨o⟩, before ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_OLK_SILENT_L` | /l/ → ∅, spelled ⟨l⟩, before ⟨k⟩, with more context in the spec | - | - |
| `EN_GB_GH_INITIAL` | /ɡ  f/ → [ɡ], word-initially, spelled ⟨gh⟩ | - | - |
| `EN_GB_GUA_GUARD` | /ʌ juː uː w ʊ ə/ → ∅, spelled ⟨u⟩, after ⟨g⟩, before ⟨ar⟩, with more context in the spec | - | - |
| `EN_GB_GUARANTEE_AR` | /ɑːɹ æɹ/ → [æɹ], spelled ⟨ar⟩, with more context in the spec | - | - |
| `EN_GB_MUTE_E_SUFFIX` | /ɛ iː ə ɪ i/ → ∅, after a consonant, spelled ⟨e⟩, before ⟨f⟩ ⟨l⟩ ⟨m⟩ ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_A_SUFFIX` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_I_SUFFIX` | /ɪ iː aɪ i/ → [aɪ], stressed, spelled ⟨i⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_O_SUFFIX` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_U_SUFFIX` | /ʌ juː uː ʊ ə ju u/ → [ju], stressed, spelled ⟨u⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_MUTE_E_NESS` | /ɛ iː ə ɪ i/ → ∅, after a consonant, spelled ⟨e⟩, before ⟨n⟩, with more context in the spec | - | - |
| `EN_GB_AI_UNSTRESSED` | /eɪ ɛ/ → [ə], unstressed, spelled ⟨ai⟩, before ⟨n⟩, with more context in the spec | - | - |
| `EN_GB_UR_UNSTRESSED_PRECONS` | /ɜːɹ/ → [ɚ], unstressed, before a consonant, spelled ⟨ur⟩, with more context in the spec | - | - |
| `EN_GB_UR_UNSTRESSED_FINAL` | /ɜːɹ/ → [ɚ], word-finally, unstressed, spelled ⟨ur⟩ | - | - |
| `EN_GB_BURY` | /ɜːɹ ʌɹ/ → [ɛɹ], before a vowel, spelled ⟨ur⟩, with more context in the spec | - | - |
| `EN_GB_UR_UNSTRESSED_T` | /t/ → [tʃ], spelled ⟨t⟩, before ⟨ur⟩, with more context in the spec | - | - |
| `EN_GB_UR_UNSTRESSED_PREVOCALIC` | /ɜːɹ/ → [əɹ], unstressed, before a vowel, spelled ⟨ur⟩ | - | - |
| `EN_GB_UR_CURE_AFTER_R` | /ɜːɹ/ → [ʊɹ], stressed, before a vowel, spelled ⟨ur⟩, after ⟨r⟩ ⟨j⟩ ⟨l⟩ ⟨s⟩ ⟨pl⟩, with more context in the spec | - | - |
| `EN_GB_UR_CURE` | /ɜːɹ/ → [jʊɹ], stressed, before a vowel, spelled ⟨ur⟩, with more context in the spec | - | - |
| `EN_GB_AR_SQUARE` | /ɑːɹ æɹ/ → [ɛɹ], stressed, before a vowel, spelled ⟨ar⟩, with more context in the spec | - | - |
| `EN_GB_ARE_SQUARE` | /ɑːɹ æɹ/ → [ɛɹ], stressed, before a vowel, spelled ⟨ar⟩, with more context in the spec | - | - |
| `EN_GB_ER_NEAR` | /əɹ ɜːɹ ɛɹ/ → [ɪɹ], stressed, before a vowel, spelled ⟨er⟩, with more context in the spec | - | - |
| `EN_GB_UL_JU` | /ʌ juː uː ʊ ə ju u/ → [jə], unstressed, after [p] [b] [k] [ɡ] [m] [f] [v], spelled ⟨u⟩, before ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_IE_UNSTRESSED_N` | /iː aɪ i/ → [iə], unstressed, spelled ⟨ie⟩, before ⟨n⟩, with more context in the spec | - | - |
| `EN_GB_EVERY_E_NED` | /ɛ iː ə ɪ i/ → [ə], unstressed, spelled ⟨e⟩, before ⟨n⟩, with more context in the spec | - | - |
| `EN_GB_LET_IT` | /ɛ iː ə ɪ i/ → [ə], unstressed, spelled ⟨e⟩, before ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_LET_ITS` | /ɛ iː ə ɪ i/ → [ə], unstressed, spelled ⟨e⟩, before ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_ATE_VERB` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], unstressed, spelled ⟨a⟩, before ⟨t⟩ ⟨te⟩, with more context in the spec | - | - |
| `EN_GB_ATES_VERB` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], unstressed, spelled ⟨a⟩, before ⟨t⟩ ⟨te⟩, with more context in the spec | - | - |
| `EN_GB_ATING_VERB` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], unstressed, spelled ⟨a⟩, before ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_OR_FULL` | /ɔːɹ əɹ/ → [ɔɹ], unstressed, before a consonant, spelled ⟨or⟩, with more context in the spec | - | - |
| `EN_GB_PHONE_O` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], unstressed, spelled ⟨o⟩, before ⟨n⟩ ⟨d⟩, with more context in the spec | - | - |
| `EN_GB_TAKE_A` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], unstressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_NGE_ES` | /ŋ ŋɡ/ → [ndʒ], spelled ⟨ng⟩, before ⟨e⟩ ⟨i⟩ ⟨el⟩ ⟨ele⟩, with more context in the spec | - | - |
| `EN_GB_ANGE_ES` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨ng⟩, with more context in the spec | - | - |
| `EN_GB_IX_KIT` | /ɪ iː aɪ i/ → [ɪ], spelled ⟨i⟩, before ⟨x⟩, with more context in the spec | - | - |
| `EN_GB_CIED_T` | /d/ → [t], word-finally, before a word boundary, spelled ⟨d⟩, with more context in the spec | - | - |
| `EN_GB_RELEASED_T` | /d/ → [t], spelled ⟨d⟩, in 3 listed words | - | - |
| `EN_GB_TH_THOMAS` | /θ ð/ → [t], spelled ⟨th⟩, with more context in the spec | - | - |
| `EN_GB_TH_SWEETHEART` | /θ ð/ → [th], spelled ⟨th⟩, with more context in the spec | - | - |
| `EN_GB_ISLAND_S` | /s z/ → ∅, spelled ⟨s⟩, before ⟨l⟩ ⟨le⟩, in 8 listed words | - | - |
| `EN_GB_AISLE_AI` | /eɪ/ → [aɪ], spelled ⟨ai⟩, with more context in the spec | - | - |
| `EN_GB_ISLAND_I` | /ɪ iː aɪ i/ → [aɪ], spelled ⟨i⟩, in 8 listed words | - | - |
| `EN_GB_CHRIST_I` | /ɪ iː aɪ i/ → [aɪ], spelled ⟨i⟩, in 2 listed words | - | - |
| `EN_GB_AH_FINAL` | /æ ə ɑː eɪ/ → [ɑ], spelled ⟨a⟩, in 8 listed words | - | - |
| `EN_GB_OU_GOOSE_WORDS` | /aʊ ʌ uː ʊ/ → [u], spelled ⟨ou⟩, in 3 listed words | - | - |
| `EN_GB_OU_GOAT_SOUL` | /aʊ ʌ uː ʊ/ → [oʊ], spelled ⟨ou⟩, with more context in the spec | - | - |
| `EN_GB_ERED` | /əɹ ɜːɹ/ → [ɚ], unstressed, spelled ⟨er⟩ ⟨or⟩ ⟨ur⟩, before ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_EARED` | /ɪəɹ/ → [ɪɹ], spelled ⟨ear⟩ ⟨eer⟩, before ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_ARED` | /ɛəɹ/ → [ɛɹ], spelled ⟨are⟩ ⟨air⟩, before ⟨d⟩ ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_IFY` | /i iː aɪ ɪ j/ → [aɪ], word-finally, spelled ⟨y⟩, after ⟨f⟩, with more context in the spec | - | - |
| `EN_GB_Y_PRICE_FINAL` | /i iː aɪ ɪ j/ → [aɪ], spelled ⟨y⟩, in 15 listed words | - | - |
| `EN_GB_IES_IFY` | /i iː aɪ/ → [aɪ], spelled ⟨ie⟩, after ⟨f⟩, before ⟨s⟩ ⟨d⟩, with more context in the spec | - | - |
| `EN_GB_IES_PRICE` | /i iː aɪ/ → [aɪ], spelled ⟨ie⟩, in 30 listed words | - | - |
| `EN_GB_E_SECONDARY` | /ɛ ɪ ə/ → [ɛ], before a consonant, spelled ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_E_SECONDARY_INITIAL` | /ɛ ɪ ə/ → [ɛ], word-initially, spelled ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_E_PREFIX` | /ɛ ə/ → [ɪ], unstressed, before a consonant, spelled ⟨e⟩, after ⟨r⟩ ⟨d⟩ ⟨b⟩, with more context in the spec | - | - |
| `EN_GB_COMPOUND_E` | /ɛ iː ə ɪ i/ → ∅, after a consonant, spelled ⟨e⟩, before ⟨w⟩ ⟨l⟩ ⟨t⟩ ⟨b⟩ ⟨p⟩ ⟨h⟩ ⟨d⟩ ⟨m⟩ and 17 more, with more context in the spec | - | - |
| `EN_GB_SOME` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [ʌ], spelled ⟨o⟩, with more context in the spec | - | - |
| `EN_GB_COMPOUND_O` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, with more context in the spec | - | - |
| `EN_GB_COMPOUND_A` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, with more context in the spec | - | - |
| `EN_GB_COMPOUND_I` | /ɪ iː aɪ i/ → [aɪ], spelled ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_KNESS_N` | /n/ → [kn], after any letter, spelled ⟨kn⟩, with more context in the spec | - | - |
| `EN_GB_S_SEDIAL` | /z/ → [s], spelled ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_KEN_A` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], spelled ⟨a⟩, before ⟨n⟩ ⟨m⟩, with more context in the spec | - | - |
| `EN_GB_AGED` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [ɪ], unstressed, spelled ⟨a⟩, before ⟨g⟩, with more context in the spec | - | - |
| `EN_GB_CLOSING` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], spelled ⟨o⟩, with more context in the spec | - | - |
| `EN_GB_PUT` | /ʌ juː uː ʊ ə ju u/ → [ʊ], spelled ⟨u⟩, in 7 listed words | - | - |
| `EN_GB_UN_PREFIX` | /ə ʌ/ → [ʌ], word-initially, unstressed, spelled ⟨u⟩, before ⟨n⟩ ⟨p⟩ ⟨kn⟩, with more context in the spec | - | - |
| `EN_GB_IVER_LIVER` | /ɪ iː aɪ i/ → [ɪ], stressed, spelled ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_ITED` | /ɪ iː aɪ i/ → [ɪ], unstressed, spelled ⟨i⟩, before ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_ISES_WEAK` | /ɪ iː aɪ i/ → [ɪ], unstressed, spelled ⟨i⟩, before ⟨c⟩ ⟨s⟩ ⟨v⟩, with more context in the spec | - | - |
| `EN_GB_PROMISE` | /ɪ iː aɪ i/ → [ɪ], spelled ⟨i⟩, before ⟨s⟩, in 6 listed words | - | - |
| `EN_GB_INE_WEAK` | /ɪ iː aɪ i/ → [ɪ], unstressed, spelled ⟨i⟩, before ⟨n⟩, in 2 listed words | - | - |
| `EN_GB_BOMBS` | /b/ → ∅, spelled ⟨b⟩, after ⟨m⟩, with more context in the spec | - | - |
| `EN_GB_DAMNED` | /n/ → ∅, spelled ⟨n⟩, after ⟨m⟩, with more context in the spec | - | - |
| `EN_GB_EX_CHECKED` | /ɛ iː ə ɪ i/ → [ɛ], spelled ⟨e⟩, before ⟨x⟩, with more context in the spec | - | - |
| `EN_GB_OX_CHECKED` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [ɑ], spelled ⟨o⟩, before ⟨x⟩, with more context in the spec | - | - |
| `EN_GB_AX_CHECKED` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [æ], spelled ⟨a⟩, before ⟨x⟩, with more context in the spec | - | - |
| `EN_GB_XES` | /ɛ iː ə ɪ i/ → [ɪ], spelled ⟨e⟩, after ⟨x⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_XES_S` | /s/ → [z], word-finally, spelled ⟨s⟩, after ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_DGES` | /dʒ/ → [dʒɪ], spelled ⟨dge⟩, with more context in the spec | - | - |
| `EN_GB_DGES_S` | /s/ → [z], word-finally, spelled ⟨s⟩, after ⟨dge⟩ | - | - |
| `EN_GB_U_JU_M` | /ʌ juː uː ʊ ə ju u/ → [jə], unstressed, after [k] [ɡ], spelled ⟨u⟩, before ⟨m⟩, with more context in the spec | - | - |
| `EN_GB_U_FULL` | /ʌ juː uː ʊ ə ju u/ → [ju], unstressed, spelled ⟨u⟩, before ⟨d⟩ ⟨m⟩ ⟨n⟩ ⟨t⟩ ⟨c⟩, with more context in the spec | - | - |
| `EN_GB_U_FULL_CORONAL` | /ʌ juː uː ʊ ə ju u/ → [u], unstressed, spelled ⟨u⟩, before ⟨d⟩ ⟨m⟩ ⟨n⟩ ⟨t⟩ ⟨c⟩, with more context in the spec | - | - |
| `EN_GB_U_FULL_L` | /ʌ juː uː ʊ ə ju u/ → [u], unstressed, spelled ⟨u⟩, before ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_A_BEFORE_SIVE` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_E_BEFORE_SIVE` | /ɛ iː ə ɪ i/ → [i], stressed, spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_I_BEFORE_SIVE` | /ɪ iː aɪ i ə/ → [aɪ], stressed, spelled ⟨i⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_O_BEFORE_SIVE` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_U_BEFORE_SIVE` | /ʌ juː uː ʊ ə ju u/ → [ju], stressed, spelled ⟨u⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_LU_CLUSTER` | /ʌ juː uː ʊ ə ju u/ → [u], stressed, after [l], spelled ⟨u⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_SIVE_S` | /z/ → [s], after a vowel, spelled ⟨s⟩, before ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_LU_INITIAL` | /juː/ → [u], stressed, after [l], with more context in the spec | - | - |
| `EN_GB_WORK` | /ɔːɹ əɹ/ → [ɝ], before a consonant, spelled ⟨or⟩, after ⟨w⟩, with more context in the spec | - | - |
| `EN_GB_E_FULL` | /ɛ iː ə ɪ i/ → [ɛ], unstressed, spelled ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_A_FULL` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [æ], unstressed, before a consonant, spelled ⟨a⟩, with more context in the spec | - | - |
| `EN_GB_O_FULL` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [ɑ], unstressed, spelled ⟨o⟩, with more context in the spec | - | - |
| `EN_GB_U_FULL_STRUT` | /ʌ juː uː ʊ ə ju u/ → [ʌ], unstressed, spelled ⟨u⟩, with more context in the spec | - | - |
| `EN_GB_RECORD_OR` | /ɔːɹ əɹ/ → [ɔɹ], unstressed, before a consonant, spelled ⟨or⟩, with more context in the spec | - | - |
| `EN_GB_OLL_GOAT` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], spelled ⟨o⟩, before ⟨ll⟩ ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_IR_PRICE` | /ɜːɹ ɪɹ/ → [aɪɹ], before a vowel, spelled ⟨ir⟩, with more context in the spec | - | - |
| `EN_GB_LU_OPEN` | /ʌ juː uː ʊ ə ju u/ → [u], stressed, after [l], spelled ⟨u⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_QUARTER` | /ɑːɹ ɔːɹ əɹ/ → [ɔɹ], before a consonant, spelled ⟨ar⟩, with more context in the spec | - | - |
| `EN_GB_ES_SIBILANT` | /ɛ iː ə ɪ i/ → [ɪ], spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_TH_VOICELESS` | /ð θ/ → [θ], spelled ⟨th⟩, with more context in the spec | - | - |
| `EN_GB_FASHION_I` | /ɪ iː aɪ i j/ → ∅, spelled ⟨i⟩, before ⟨o⟩, with more context in the spec | - | - |
| `EN_GB_IER_IE` | /iː aɪ i/ → [i], unstressed, after a consonant, spelled ⟨ie⟩, before ⟨r⟩, with more context in the spec | - | - |
| `EN_GB_IER_R` | /ɹ/ → [ɚ], word-finally, spelled ⟨r⟩, after ⟨ie⟩, with more context in the spec | - | - |
| `EN_GB_OUND_WOUND` | /aʊ uː ʌ/ → [u], spelled ⟨ou⟩, in 3 listed words | - | - |
| `EN_GB_AGE_UNSTRESSED` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [ɪ], unstressed, spelled ⟨a⟩, before ⟨g⟩, with more context in the spec | - | - |
| `EN_GB_AGES_UNSTRESSED` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [ɪ], unstressed, spelled ⟨a⟩, before ⟨g⟩, with more context in the spec | - | - |
| `EN_GB_ELY_MUTE_E` | /ɛ iː ə ɪ i/ → ∅, after a consonant, spelled ⟨e⟩, before ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_A_ELY` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_I_ELY` | /ɪ iː aɪ i/ → [aɪ], stressed, spelled ⟨i⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_O_ELY` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_E_ELY` | /ɛ iː ə ɪ/ → [i], stressed, spelled ⟨e⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_U_ELY` | /ʌ juː uː ʊ ə ju u/ → [ju], stressed, spelled ⟨u⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_UN_BEFORE_VOWEL` | /ʌ juː uː ʊ ə ju u/ → [ʌ], word-initially, spelled ⟨u⟩, before ⟨n⟩, with more context in the spec | - | - |
| `EN_GB_UNI_INITIAL` | /ʌ juː uː ʊ ə ju u/ → [ju], word-initially, spelled ⟨u⟩, before ⟨n⟩, with more context in the spec | - | - |
| `EN_GB_MARRIAGE_I` | /ɪ iː aɪ i i j/ → ∅, spelled ⟨i⟩, before ⟨a⟩, with more context in the spec | - | - |
| `EN_GB_HEIR` | /iː eɪ aɪ/ → [ɛ], spelled ⟨ei⟩, with more context in the spec | - | - |
| `EN_GB_IQUE_I` | /ɪ iː aɪ i/ → [i], spelled ⟨i⟩, before ⟨qu⟩, with more context in the spec | - | - |
| `EN_GB_QUE_FINAL` | /kw/ → [k], spelled ⟨qu⟩, before ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_OUR_NORTH` | /aʊəɹ ʊəɹ/ → [ɔɹ], before a consonant, spelled ⟨our⟩, with more context in the spec | - | - |
| `EN_GB_OUR_NORTH_FINAL` | /aʊəɹ ʊəɹ/ → [ɔɹ], word-finally, spelled ⟨our⟩, with more context in the spec | - | - |
| `EN_GB_OUR_NORTH_PREVOCALIC` | /aʊəɹ ʊəɹ/ → [ɔɹ], before a vowel, spelled ⟨our⟩, with more context in the spec | - | - |
| `EN_GB_EAR_SQUARE_PREVOCALIC` | /ɪəɹ ɛəɹ/ → [ɛɹ], before a vowel, spelled ⟨ear⟩, with more context in the spec | - | - |
| `EN_GB_EAR_SQUARE` | /ɪəɹ ɛəɹ/ → [ɛɹ], spelled ⟨ear⟩, with more context in the spec | - | - |
| `EN_GB_IGN_PRICE` | /ɪ iː aɪ i/ → [aɪ], spelled ⟨i⟩, before ⟨gn⟩, with more context in the spec | - | - |
| `EN_GB_AUGH_BATH` | /ɔː ɑː ɒ/ → [æ], spelled ⟨au⟩, with more context in the spec | - | - |
| `EN_GB_AUGH_F` | /ɡ  f/ → [f], spelled ⟨gh⟩, with more context in the spec | - | - |
| `EN_GB_OUGH_STRUT` | /ɔː əʊ uː aʊ ʌf ɒf/ → [ʌf], spelled ⟨ough⟩, with more context in the spec | - | - |
| `EN_GB_CH_K` | /tʃ ʃ/ → [k], spelled ⟨ch⟩, with more context in the spec | - | - |
| `EN_GB_IE_FINAL_HAPPY` | /iː aɪ/ → [i], word-finally, unstressed, spelled ⟨ie⟩ | - | - |
| `EN_GB_EE_FINAL_HAPPY` | /iː/ → [i], word-finally, unstressed, spelled ⟨ee⟩ | - | - |
| `EN_GB_ICE_UNSTRESSED` | /aɪ/ → [ɪ], unstressed, spelled ⟨i⟩, before ⟨c⟩ ⟨v⟩, with more context in the spec | - | - |
| `EN_GB_OVE_GOOSE` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [u], stressed, spelled ⟨o⟩, before ⟨v⟩, with more context in the spec | - | - |
| `EN_GB_SILENT_B_BT` | /b/ → ∅, spelled ⟨b⟩, before ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_SILENT_H_INITIAL` | /h/ → ∅, word-initially, spelled ⟨h⟩, with more context in the spec | - | - |
| `EN_GB_ER_BEFORE_IV` | /əɹ ɜːɹ/ → [ɪɹ], stressed, before [i], spelled ⟨er⟩, before ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_AR_BEFORE_IV` | /ɑːɹ/ → [ɛɹ], stressed, spelled ⟨ar⟩, before ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_OR_BEFORE_IV` | /ɔːɹ/ → [ɔɹ], stressed, spelled ⟨or⟩, before ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_X_GZ_BEFORE_H` | /ks/ → [ɡz], spelled ⟨x⟩, with more context in the spec | ⟨xh⟩ [ɡz] | - |
| `EN_GB_H_SILENT_AFTER_X` | /h/ → ∅, spelled ⟨h⟩, after ⟨x⟩, with more context in the spec | - | - |
| `EN_GB_X_GZ` | /ks/ → [ɡz], before a vowel, spelled ⟨x⟩, after ⟨e⟩, with more context in the spec | ⟨ex⟩ [ɡz] | - |
| `EN_GB_GN_MEDIAL` | /n/ → [ɡn], after a vowel, before a vowel, spelled ⟨gn⟩, with more context in the spec | - | - |
| `EN_GB_SUAL` | /s z/ → [ʒ], after a vowel, spelled ⟨s⟩, before ⟨u⟩ ⟨ua⟩, with more context in the spec | - | - |
| `EN_GB_D_GRADUAL` | /d/ → [dʒ], spelled ⟨d⟩, before ⟨u⟩ ⟨ua⟩, with more context in the spec | - | - |
| `EN_GB_T_ACTUAL` | /t/ → [tʃ], spelled ⟨t⟩, before ⟨u⟩ ⟨ua⟩, with more context in the spec | - | - |
| `EN_GB_X_SEXUAL` | /ks/ → [kʃ], spelled ⟨x⟩, with more context in the spec | - | - |
| `EN_GB_IOUS_AFTER_X` | /ɪ iː aɪ i i j/ → ∅, spelled ⟨i⟩, after ⟨x⟩, before ⟨ou⟩, with more context in the spec | - | - |
| `EN_GB_GU_AFTER_NG` | /ʌ juː uː ʊ ə ju u/ → [ɡw], before a vowel, spelled ⟨u⟩, after ⟨ng⟩, with more context in the spec | - | - |
| `EN_GB_U_BEFORE_AL` | /ʌ juː uː ʊ ə ju u/ → [u], unstressed, spelled ⟨u⟩, before ⟨a⟩, with more context in the spec | - | - |
| `EN_GB_G_SOFT_BEFORE_I` | /ɡ/ → [dʒ], spelled ⟨g⟩, before ⟨i⟩ ⟨y⟩ ⟨ie⟩ ⟨ir⟩ ⟨igh⟩ ⟨ia⟩ ⟨io⟩, with more context in the spec | - | - |
| `EN_GB_NGINE` | /ŋ ŋɡ/ → [ndʒ], spelled ⟨ng⟩, before ⟨i⟩ ⟨y⟩ ⟨ie⟩ ⟨ia⟩, with more context in the spec | - | - |
| `EN_GB_INE_UNSTRESSED` | /aɪ iː/ → [ɪ], unstressed, spelled ⟨i⟩, before ⟨n⟩, with more context in the spec | - | - |
| `EN_GB_I_HIATUS` | /ɪ iː aɪ i j/ → [aɪ], stressed, before a vowel, spelled ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_IE_HIATUS` | /iː aɪ i/ → [aɪə], stressed, spelled ⟨ie⟩, with more context in the spec | - | - |
| `EN_GB_A_AFTER_I_HIATUS` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [ə], spelled ⟨a⟩, after ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_O_AFTER_I_HIATUS` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [ə], spelled ⟨o⟩, after ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_I_E_FLEECE` | /ɪ aɪ iː/ → [i], spelled ⟨i⟩, before ⟨n⟩ ⟨c⟩ ⟨t⟩ ⟨m⟩ ⟨g⟩ ⟨gu⟩, with more context in the spec | - | - |
| `EN_GB_CH_SH` | /tʃ k/ → [ʃ], spelled ⟨ch⟩, with more context in the spec | - | - |
| `EN_GB_A_BEFORE_CIV` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | [Chomsky 1968](#src-chomsky_halle1968) |
| `EN_GB_O_BEFORE_CIV` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_E_BEFORE_CIV` | /ɛ iː ə ɪ/ → [i], stressed, spelled ⟨e⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_WAR` | /ɑːɹ/ → [ɔɹ], stressed, before a consonant, after [w] [kw], spelled ⟨ar⟩, with more context in the spec | - | - |
| `EN_GB_WAR_FINAL` | /ɑːɹ/ → [ɔɹ], word-finally, stressed, after [w] [kw], spelled ⟨ar⟩ | - | - |
| `EN_GB_ALM` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [ɑ], spelled ⟨a⟩, before ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_ALM_SILENT_L` | /l/ → ∅, spelled ⟨l⟩, after ⟨a⟩, before ⟨m⟩, with more context in the spec | - | - |
| `EN_GB_ALF_SILENT_L` | /l/ → ∅, spelled ⟨l⟩, after ⟨a⟩, with more context in the spec | - | - |
| `EN_GB_FATHER` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [ɑ], spelled ⟨a⟩, before ⟨th⟩, with more context in the spec | - | - |
| `EN_GB_U_FOOT` | /ʌ juː uː ʊ ə ju u/ → [ʊ], stressed, spelled ⟨u⟩, with more context in the spec | - | - |
| `EN_GB_E_UNSTRESSED_INITIAL` | /ɛ/ → [ɪ], word-initially, unstressed, spelled ⟨e⟩ | - | - |
| `EN_GB_E_POSTTONIC_WEAK` | /ɛ/ → [ə], posttonic, spelled ⟨e⟩, before ⟨n⟩ ⟨nc⟩ ⟨l⟩ ⟨ll⟩, with more context in the spec | - | - |
| `EN_GB_E_UNSTRESSED_OPEN` | /ɛ/ → [ɪ], unstressed, before a consonant, spelled ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_NCT` | /n/ → [ŋ], spelled ⟨n⟩, before ⟨c⟩, with more context in the spec | - | - |
| `EN_GB_NCLE` | /n/ → [ŋ], spelled ⟨n⟩, before ⟨c⟩, with more context in the spec | - | - |
| `EN_GB_UY_U` | /ʌ juː uː ʊ ə ju u w/ → ∅, spelled ⟨u⟩, before ⟨y⟩, with more context in the spec | - | - |
| `EN_GB_UY_Y` | /j i iː ɪ aɪ/ → [aɪ], spelled ⟨y⟩, after ⟨u⟩, with more context in the spec | ⟨uy⟩ [aɪ] | - |
| `EN_GB_NGED` | /ŋ/ → [ndʒ], spelled ⟨ng⟩, before ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_NGE_BEFORE_ED` | /æ/ → [eɪ], spelled ⟨a⟩, before ⟨ng⟩, with more context in the spec | - | - |
| `EN_GB_G_HARD_GET` | /dʒ/ → [ɡ], spelled ⟨g⟩, before ⟨e⟩ ⟨er⟩ ⟨ear⟩ ⟨ee⟩, with more context in the spec | - | - |
| `EN_GB_NG_FINGER` | /ŋ/ → [ŋɡ], spelled ⟨ng⟩, before ⟨er⟩, with more context in the spec | - | - |
| `EN_GB_BUSY` | /ʌ juː uː ʊ ə ju u/ → [ɪ], spelled ⟨u⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_BUILD` | /uː uːɪ juːɪ ɪ/ → [ɪ], spelled ⟨ui⟩, with more context in the spec | - | - |
| `EN_GB_FLOOD` | /uː ʊ/ → [ʌ], spelled ⟨oo⟩, with more context in the spec | - | - |
| `EN_GB_FRIEND` | /iː aɪ/ → [ɛ], spelled ⟨ie⟩, with more context in the spec | - | - |
| `EN_GB_WOMAN` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [ʊ], spelled ⟨o⟩, after ⟨w⟩, with more context in the spec | - | - |
| `EN_GB_WOMEN` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [ɪ], spelled ⟨o⟩, after ⟨w⟩, with more context in the spec | - | - |
| `EN_GB_SON` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [ʌ], spelled ⟨o⟩, in 8 listed words | - | - |
| `EN_GB_OPEN_U_TION` | /ʌ juː uː ʊ ə ju u/ → [u], stressed, spelled ⟨u⟩, with more context in the spec | - | - |
| `EN_GB_FOREIGN_I_PRICE` | /ɪ iː aɪ i ə/ → [aɪ], stressed, spelled ⟨i⟩, before ⟨l⟩ ⟨v⟩ ⟨z⟩ ⟨n⟩ ⟨d⟩ ⟨c⟩, with more context in the spec | - | - |
| `EN_GB_FOREIGN_A_FACE` | /æ ɑː eɪ ə ɔː ɑ ɔ ɒ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨l⟩ ⟨t⟩ ⟨c⟩, with more context in the spec | - | - |
| `EN_GB_FOREIGN_O` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_FOREIGN_I` | /ɪ iː aɪ i ə/ → [i], stressed, spelled ⟨i⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | ⟨with⟩ [i:] | [Gimson 1989](#src-gimson1989) |
| `EN_GB_FOREIGN_A` | /æ ɑː eɪ ə ɔː ɑ ɔ ɒ/ → [ɑ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | [Gimson 1989](#src-gimson1989), Jones 1969 |
| `EN_GB_FOREIGN_A_A` | /æ ɑː eɪ ə ɔː ɑ ɔ ɒ/ → [ɑ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 5 more, with more context in the spec | - | [Gimson 1989](#src-gimson1989), Jones 1969 |
| `EN_GB_FOREIGN_O_PLURAL` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_FOREIGN_I_PLURAL` | /ɪ iː aɪ i ə/ → [i], stressed, spelled ⟨i⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | ⟨with⟩ [i:] | [Gimson 1989](#src-gimson1989) |
| `EN_GB_FOREIGN_A_PLURAL` | /æ ɑː eɪ ə ɔː ɑ ɔ ɒ/ → [ɑ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | [Gimson 1989](#src-gimson1989), Jones 1969 |
| `EN_GB_FOREIGN_A_A_PLURAL` | /æ ɑː eɪ ə ɔː ɑ ɔ ɒ/ → [ɑ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 5 more, with more context in the spec | - | [Gimson 1989](#src-gimson1989), Jones 1969 |
| `EN_GB_FOREIGN_OSIS` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_FOREIGN_ITIS` | /ɪ iː aɪ i ə/ → [aɪ], stressed, spelled ⟨i⟩, before ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_U_AFTER_R` | /ʌ/ → [u], stressed, after [ɹ] [dʒ] [tʃ] [ʃ] [j] [s] [t] [d] and 4 more, spelled ⟨u⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 7 more, with more context in the spec | - | - |
| `EN_GB_OPEN_U` | /ʌ/ → [ju], stressed, spelled ⟨u⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 7 more, with more context in the spec | - | - |
| `EN_GB_SURE` | /s/ → [ʃ], word-initially, spelled ⟨s⟩, before ⟨u⟩ ⟨ure⟩ ⟨ur⟩, with more context in the spec | - | - |
| `EN_GB_TRUTH` | /ʌ/ → [u], spelled ⟨u⟩, before ⟨th⟩, with more context in the spec | - | - |
| `EN_GB_PS_INITIAL` | /p/ → ∅, word-initially, spelled ⟨p⟩, before ⟨n⟩ ⟨s⟩ ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_A_TION` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_A_STEMS` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_O_TION` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_U_FUSION` | /ʌ juː uː ʊ ə ju u/ → [ju], stressed, spelled ⟨u⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_E_TION` | /ɛ iː ə ɪ/ → [iː], stressed, spelled ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_NGER` | /ŋ ŋɡ/ → [ndʒ], spelled ⟨ng⟩, before ⟨er⟩, with more context in the spec | - | - |
| `EN_GB_NGER_A` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], spelled ⟨a⟩, before ⟨ng⟩, with more context in the spec | - | - |
| `EN_GB_ER_STRESSED_PRECONS` | /əɹ/ → [ɝ], stressed, before a consonant, spelled ⟨er⟩, with more context in the spec | - | - |
| `EN_GB_ER_STRESSED_FINAL` | /əɹ/ → [ɝ], word-finally, stressed, spelled ⟨er⟩ | - | - |
| `EN_GB_ER_UNSTRESSED_PRECONS` | /ɜːɹ/ → [ɚ], unstressed, before a consonant, spelled ⟨er⟩, with more context in the spec | - | - |
| `EN_GB_ER_UNSTRESSED_FINAL` | /ɜːɹ/ → [ɚ], word-finally, unstressed, spelled ⟨er⟩ | - | - |
| `EN_GB_ER_UNSTRESSED_PREVOCALIC` | /əɹ ɜːɹ/ → [əɹ], unstressed, before a vowel, spelled ⟨er⟩, with more context in the spec | - | - |
| `EN_GB_WOR` | /ɔːɹ əɹ/ → [ɝ], stressed, before a consonant, spelled ⟨or⟩, after ⟨w⟩, with more context in the spec | - | - |
| `EN_GB_EAR_INITIAL` | /ɪəɹ ɛəɹ/ → [ɝ], word-initially, spelled ⟨ear⟩, before ⟨n⟩ ⟨l⟩ ⟨th⟩, with more context in the spec | - | - |
| `EN_GB_EAR_STEMS` | /ɪəɹ ɛəɹ/ → [ɝ], spelled ⟨ear⟩, with more context in the spec | - | - |
| `EN_GB_EAR_HEART` | /ɪəɹ ɛəɹ/ → [ɑɹ], spelled ⟨ear⟩, with more context in the spec | - | - |
| `EN_GB_EA_DRESS` | /iː ɛ i/ → [ɛ], spelled ⟨ea⟩, with more context in the spec | - | - |
| `EN_GB_EA_FACE` | /iː ɛ i/ → [eɪ], spelled ⟨ea⟩, with more context in the spec | - | - |
| `EN_GB_UE_FINAL_AFTER_G` | /juː uː/ → ∅, word-finally, spelled ⟨ue⟩, after ⟨g⟩, with more context in the spec | - | - |
| `EN_GB_GUE_DRESS` | /juː uː/ → [ɛ], spelled ⟨ue⟩, after ⟨g⟩, with more context in the spec | - | - |
| `EN_GB_GUI_PRICE` | /uː ɪ/ → [aɪ], spelled ⟨ui⟩, after ⟨g⟩, with more context in the spec | - | - |
| `EN_GB_GUI_KIT` | /uː ɪ/ → [ɪ], spelled ⟨ui⟩, after ⟨g⟩, with more context in the spec | - | - |
| `EN_GB_USING_AFTER_R` | /ʌ juː uː ʊ ə ju u/ → [u], stressed, after [ɹ] [dʒ] [tʃ] [ʃ], spelled ⟨u⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_YOD_AFTER_R` | /juː/ → [u], after [ɹ] [dʒ] [tʃ] [ʃ] [ʒ] [j], with more context in the spec | - | - |
| `EN_GB_YOD_AFTER_CLUSTER_L` | /juː/ → [u], after [l], with more context in the spec | - | - |
| `EN_GB_WHO` | /w ʍ/ → [h], spelled ⟨wh⟩, before ⟨o⟩ ⟨ore⟩ ⟨oe⟩, with more context in the spec | - | - |
| `EN_GB_SILENT_T` | /t/ → ∅, spelled ⟨t⟩, after ⟨s⟩ ⟨f⟩, before ⟨l⟩ ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_MN_FINAL` | /n/ → ∅, word-finally, spelled ⟨n⟩, after ⟨m⟩ | - | - |
| `EN_GB_MB_FINAL` | /b/ → ∅, word-finally, spelled ⟨b⟩, after ⟨m⟩ | - | - |
| `EN_GB_OMB_GOOSE` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [u], spelled ⟨o⟩, before ⟨m⟩, with more context in the spec | - | - |
| `EN_GB_OMB_GOAT` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], spelled ⟨o⟩, in 6 listed words | - | - |
| `EN_GB_IMB_PRICE` | /ɪ iː aɪ i/ → [aɪ], spelled ⟨i⟩, before ⟨m⟩ ⟨mb⟩, with more context in the spec | - | - |
| `EN_GB_CLOSED_RIVER` | /ɪ iː aɪ i/ → [ɪ], stressed, spelled ⟨i⟩, in 16 listed words | - | - |
| `EN_GB_O_STRUT_STRESSED` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [ʌ], stressed, spelled ⟨o⟩, with more context in the spec | - | - |
| `EN_GB_O_STRUT` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [ʌ], spelled ⟨o⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_A_ING` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_A_Y` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_A_ER` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_I_ING` | /ɪ iː aɪ i/ → [aɪ], stressed, spelled ⟨i⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_I_ER` | /ɪ iː aɪ i/ → [aɪ], stressed, spelled ⟨i⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_O_ING` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_O_Y` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_O_ER` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_U_ING` | /ʌ juː uː ʊ ə ju u/ → [ju], stressed, spelled ⟨u⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_A_IES` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OPEN_O_IES` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨l⟩ ⟨m⟩ and 6 more, with more context in the spec | - | - |
| `EN_GB_OU_STRUT` | /aʊ ʌ uː/ → [ʌ], spelled ⟨ou⟩, with more context in the spec | - | - |
| `EN_GB_OU_GOOSE` | /aʊ ʌ uː/ → [u], spelled ⟨ou⟩, with more context in the spec | - | - |
| `EN_GB_OPEN_A_LE` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨p⟩ ⟨t⟩ and 1 more, with more context in the spec | - | - |
| `EN_GB_OPEN_I_LE` | /ɪ iː aɪ i/ → [aɪ], stressed, spelled ⟨i⟩, before ⟨b⟩ ⟨c⟩ ⟨d⟩ ⟨f⟩ ⟨g⟩ ⟨k⟩ ⟨p⟩ ⟨t⟩, with more context in the spec | - | - |
| `EN_GB_SYLLABIC_LE` | /l/ → [əl], after a consonant, spelled ⟨l⟩, after ⟨b⟩ ⟨c⟩ ⟨ch⟩ ⟨ck⟩ ⟨d⟩ ⟨dg⟩ ⟨f⟩ ⟨g⟩ and 31 more, before ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_SYLLABIC_LES` | /l/ → [əl], after a consonant, spelled ⟨l⟩, after ⟨b⟩ ⟨c⟩ ⟨ch⟩ ⟨ck⟩ ⟨d⟩ ⟨dg⟩ ⟨f⟩ ⟨g⟩ and 31 more, before ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_IE_FINAL_MONOSYLLABLE` | /aɪ iː i/ → [aɪ], word-finally, spelled ⟨ie⟩, with more context in the spec | - | - |
| `EN_GB_IES_IED_MONOSYLLABLE` | /aɪ iː i/ → [aɪ], spelled ⟨ie⟩, before ⟨s⟩ ⟨d⟩, with more context in the spec | - | - |
| `EN_GB_EY_FINAL_MONOSYLLABLE` | /iː eɪ i/ → [eɪ], word-finally, spelled ⟨ey⟩, with more context in the spec | - | - |
| `EN_GB_EY_FINAL_UNSTRESSED` | /iː/ → [i], word-finally, unstressed, spelled ⟨ey⟩ | - | - |
| `EN_GB_LES_SILENT_E` | /ɛ ə iː i/ → ∅, spelled ⟨e⟩, after ⟨l⟩, before ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_SYLLABIC_LED` | /l/ → [əl], after a consonant, spelled ⟨l⟩, after ⟨b⟩ ⟨c⟩ ⟨ch⟩ ⟨ck⟩ ⟨d⟩ ⟨dg⟩ ⟨f⟩ ⟨g⟩ and 31 more, before ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_WORR` | /ɔːɹ/ → [ʌ], spelled ⟨or⟩, with more context in the spec | - | - |
| `EN_GB_OR_Y` | /ɔːɹ/ → [ɔɹ], stressed, spelled ⟨or⟩, before ⟨y⟩, with more context in the spec | - | - |
| `EN_GB_OR_ING` | /ɔːɹ/ → [ɔɹ], stressed, spelled ⟨or⟩, before ⟨i⟩, with more context in the spec | - | - |
| `EN_GB_OR_IES` | /ɔːɹ/ → [ɔɹ], stressed, spelled ⟨or⟩, before ⟨ie⟩, with more context in the spec | - | - |
| `EN_GB_IES_UNSTRESSED` | /aɪ iː/ → [i], unstressed, spelled ⟨ie⟩, before ⟨s⟩ ⟨d⟩, with more context in the spec | - | - |
| `EN_GB_S_BEFORE_E_STEMS` | /z/ → [s], spelled ⟨s⟩, before ⟨e⟩, with more context in the spec | - | - |
| `EN_GB_OOR` | /uː ʊ/ → [ɔ], spelled ⟨oo⟩, before ⟨r⟩, with more context in the spec | - | - |
| `EN_GB_YING_PRICE` | /j i iː ɪ aɪ/ → [aɪ], spelled ⟨y⟩, with more context in the spec | - | - |
| `EN_GB_YING_HAPPY` | /j/ → [i], after a consonant, spelled ⟨y⟩, with more context in the spec | - | - |
| `EN_GB_SILENT_W` | /w/ → ∅, spelled ⟨w⟩, after ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_N_BEFORE_VELAR` | /n/ → [ŋ], spelled ⟨n⟩, before ⟨k⟩ ⟨ck⟩ ⟨x⟩, with more context in the spec | - | - |
| `EN_GB_NGLE` | /ŋ/ → [ŋɡ], spelled ⟨ng⟩, before ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_NGR` | /ŋ/ → [ŋɡ], spelled ⟨ng⟩, before ⟨r⟩, with more context in the spec | - | - |
| `EN_GB_OO_BEFORE_K` | /uː u/ → [ʊ], spelled ⟨oo⟩, before ⟨k⟩, with more context in the spec | - | - |
| `EN_GB_OOD` | /uː u/ → [ʊ], spelled ⟨oo⟩, before ⟨d⟩, with more context in the spec | - | - |
| `EN_GB_OOT_OOL` | /uː u/ → [ʊ], spelled ⟨oo⟩, before ⟨t⟩ ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_IND` | /ɪ iː aɪ i/ → [aɪ], spelled ⟨i⟩, before ⟨n⟩, with more context in the spec | - | - |
| `EN_GB_ILD` | /ɪ iː aɪ i/ → [aɪ], spelled ⟨i⟩, before ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_FINAL_S_VOICING_AFTER_TENSE_VOWEL` | /s/ → [z], word-finally, before a word boundary, after [eɪ] [aɪ] [ɔɪ] [əʊ] [oʊ] [aʊ] [iː] [uː] and 15 more, spelled ⟨s⟩, with more context in the spec | - | - |
| `EN_GB_S_AFTER_CONSONANT_BEFORE_E` | /z/ → [s], spelled ⟨s⟩, after ⟨r⟩ ⟨l⟩ ⟨n⟩ ⟨p⟩ ⟨ur⟩ ⟨or⟩ ⟨er⟩ ⟨ear⟩ and 4 more, before ⟨e⟩ | - | - |
| `EN_GB_ANGE` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨ng⟩ ⟨n⟩, with more context in the spec | - | - |
| `EN_GB_ASTE` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [eɪ], stressed, spelled ⟨a⟩, before ⟨s⟩ ⟨st⟩, with more context in the spec | - | - |
| `EN_GB_ALL` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [ɔ], spelled ⟨a⟩, before ⟨ll⟩ ⟨l⟩, in 95 listed words | - | - |
| `EN_GB_ALK` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [ɔ], spelled ⟨a⟩, before ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_ALK_SILENT_L` | /l/ → ∅, spelled ⟨l⟩, after ⟨a⟩, before ⟨k⟩, with more context in the spec | - | - |
| `EN_GB_ALT` | /æ ɑː eɪ ə ɔː ɑ ɔ/ → [ɔ], stressed, spelled ⟨a⟩, before ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_OLD` | /ɒ əʊ ɔː ʌ uː oʊ ɑ ɔ ə/ → [oʊ], stressed, spelled ⟨o⟩, before ⟨l⟩, with more context in the spec | - | - |
| `EN_GB_WA` | /æ/ → [ɑ], spelled ⟨a⟩, after ⟨w⟩ ⟨wh⟩ ⟨qu⟩, with more context in the spec | - | - |
| `EN_GB_OW_STEMS` | /aʊ/ → [oʊ], spelled ⟨ow⟩, with more context in the spec | - | - |
| `EN_GB_OW_WORDS` | /aʊ/ → [oʊ], spelled ⟨ow⟩, in 31 listed words | - | - |
| `EN_GB_PREVOCALIC_R_AR_GEMINATE` | /ɑːɹ/ → [æ], spelled ⟨ar⟩, before ⟨r⟩, with more context in the spec | ⟨marry⟩ [ˈmæɹi] | [Wells 1982](#src-wells1982_vol3), Carney 1994 |
| `EN_GB_PREVOCALIC_R_AR` | /ɑːɹ/ → [æɹ], before a vowel, spelled ⟨ar⟩ | ⟨marry⟩ [ˈmæɹi] | [Wells 1982](#src-wells1982_vol3), Carney 1994 |
| `EN_GB_PREVOCALIC_R_ER_GEMINATE` | /əɹ ɜːɹ/ → [ɛ], spelled ⟨er⟩, before ⟨r⟩, with more context in the spec | ⟨merry⟩ [ˈmɛɹi] | [Wells 1982](#src-wells1982_vol3), Carney 1994 |
| `EN_GB_PREVOCALIC_R_ER` | /əɹ ɜːɹ/ → [ɛɹ], before a vowel, spelled ⟨er⟩ | ⟨merry⟩ [ˈmɛɹi] | [Wells 1982](#src-wells1982_vol3), Carney 1994 |
| `EN_GB_PREVOCALIC_R_IR_GEMINATE` | /ɜːɹ/ → [ɪ], spelled ⟨ir⟩, before ⟨r⟩, with more context in the spec | ⟨mirror⟩ [ˈmɪɹə] | [Wells 1982](#src-wells1982_vol3), Carney 1994 |
| `EN_GB_PREVOCALIC_R_IR` | /ɜːɹ/ → [ɪɹ], before a vowel, spelled ⟨ir⟩ | ⟨mirror⟩ [ˈmɪɹə] | [Wells 1982](#src-wells1982_vol3), Carney 1994 |
| `EN_GB_PREVOCALIC_R_UR_GEMINATE` | /ɜːɹ/ → [ʌ], spelled ⟨ur⟩, before ⟨r⟩, with more context in the spec | ⟨hurry⟩ [ˈhʌɹi] | [Wells 1982](#src-wells1982_vol3), Carney 1994 |
| `EN_GB_PREVOCALIC_R_UR` | /ɜːɹ/ → [ʌɹ], before a vowel, spelled ⟨ur⟩ | ⟨hurry⟩ [ˈhʌɹi] | [Wells 1982](#src-wells1982_vol3), Carney 1994 |
| `EN_GB_PREVOCALIC_R_OR_GEMINATE` | /ɔːɹ/ → [ɔ], spelled ⟨or⟩, before ⟨r⟩, with more context in the spec | - | - |
| `EN_GB_PREVOCALIC_R_OR` | /ɔːɹ/ → [ɔɹ], before a vowel, spelled ⟨or⟩ | - | - |
| `EN_GB_ED_EPENTHESIS` | /ɛ ə/ → [ɪ], after [t] [d], spelled ⟨e⟩, before ⟨d⟩, with more context in the spec | - | [Wells 2008](#src-wells2008), Cruttenden 2014 |
| `EN_GB_ED_SYNCOPE_AFTER_V` | /ɛ ə/ → ∅, spelled ⟨e⟩, before ⟨d⟩, with more context in the spec | - | [Wells 2008](#src-wells2008), Cruttenden 2014 |
| `EN_GB_ED_SYNCOPE_AFTER_C` | /ɛ ə/ → ∅, spelled ⟨e⟩, before ⟨d⟩, with more context in the spec | - | [Wells 2008](#src-wells2008), Cruttenden 2014 |
| `EN_GB_ED_DEVOICING` | /d/ → [t], word-finally, spelled ⟨d⟩, after ⟨e⟩, with more context in the spec | - | [Wells 2008](#src-wells2008), Cruttenden 2014 |
| `EN_GB_FINAL_S_VOICING` | /s/ → [z], word-finally, before a word boundary, after [b] [d] [ɡ] [v] [ð] [m] [n] [ŋ] and 2 more, spelled ⟨s⟩ | - | [Wells 2008](#src-wells2008), Cruttenden 2014 |
| `EN_GB_ES_EPENTHESIS` | /ɛ ə iː/ → [ɪ], after [s] [z] [ʃ] [ʒ] [tʃ] [dʒ] [ɡ], spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | [Wells 2008](#src-wells2008), Cruttenden 2014 |
| `EN_GB_ES_SYNCOPE` | /ɛ ə iː/ → ∅, after a consonant, spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | - | [Wells 2008](#src-wells2008), Cruttenden 2014 |
| `EN_GB_ES_VOICING_AFTER_MUTE_E` | /s/ → [z], word-finally, spelled ⟨s⟩, after ⟨e⟩, with more context in the spec | - | [Wells 2008](#src-wells2008), Cruttenden 2014 |
| `EN_GB_ES_VOICING_AFTER_EPENTHESIS` | /s/ → [z], word-finally, spelled ⟨s⟩, after ⟨e⟩, with more context in the spec | - | [Wells 2008](#src-wells2008), Cruttenden 2014 |
| `EN_GB_OING_HIATUS` | /ɔɪ/ → [oʊɪ], spelled ⟨oi⟩, before ⟨ng⟩, with more context in the spec | - | Carney 1994 |
| `EN_GB_FINAL_E_SOLE_VOWEL` | ∅ → [i], word-finally, spelled ⟨e⟩, with more context in the spec | ⟨be⟩ [bi] | [Kenyon 1953](#src-kenyon1953) |
| `EN_GB_FINAL_Y_MONOSYLLABLE` | /i/ → [aɪ], word-finally, spelled ⟨y⟩, with more context in the spec | ⟨my⟩ [maɪ] | [English orthography 2026](#src-wp_english_orthography) |
| `EN_GB_UNSTRESSED_FINAL_OW` | /aʊ/ → [oʊ], word-finally, unstressed, spelled ⟨ow⟩ | - | [Wells 1982](#src-wells1982_vol3) |
| `EN_GB_UNSTRESSED_OW_BEFORE_S` | /aʊ/ → [oʊ], unstressed, spelled ⟨ow⟩, before ⟨s⟩, with more context in the spec | - | [Wells 1982](#src-wells1982_vol3) |
| `EN_GB_UNSTRESSED_OW_BEFORE_ED` | /aʊ/ → [oʊ], unstressed, spelled ⟨ow⟩, before ⟨e⟩, with more context in the spec | - | [Wells 1982](#src-wells1982_vol3) |
| `EN_GB_UNSTRESSED_OW_BEFORE_ING` | /aʊ/ → [oʊ], unstressed, spelled ⟨ow⟩, before ⟨i⟩, with more context in the spec | - | [Wells 1982](#src-wells1982_vol3) |
| `EN_US_HALF_STRESS_ATIVE` | /æ ə eɪ ɑː ɔː ɑ ɔ/ → [eɪ], unstressed, spelled ⟨a⟩, before ⟨t⟩, with more context in the spec | ⟨have⟩ [eɪ] | [Kenyon 1940](#src-kenyon1940) |
| `EN_US_ILE_WEAK` | /aɪ/ → [ə], unstressed, spelled ⟨i⟩, before ⟨l⟩, with more context in the spec | - | [Kenyon 1940](#src-kenyon1940), [Gimson 1989](#src-gimson1989) |
| `EN_US_HALF_STRESS_ORY` | /ɔːɹ əɹ ɔɹ/ → [ɔɹ], unstressed, spelled ⟨or⟩, before ⟨y⟩ ⟨i⟩ ⟨ie⟩ ⟨ies⟩, with more context in the spec | - | [Kenyon 1940](#src-kenyon1940) |
| `EN_US_HALF_STRESS_ORY_O` | /ə ɔː ɒ oʊ ɔ ɑ/ → [ɔ], unstressed, spelled ⟨o⟩, before ⟨r⟩, with more context in the spec | - | [Kenyon 1940](#src-kenyon1940) |
| `EN_US_HALF_STRESS_ARY` | /ɑːɹ əɹ ɛəɹ/ → [ɛɹ], unstressed, spelled ⟨ar⟩, before ⟨y⟩ ⟨i⟩ ⟨ie⟩ ⟨ies⟩, with more context in the spec | - | [Kenyon 1940](#src-kenyon1940) |
| `EN_US_HALF_STRESS_ARY_A` | /æ ə eɪ ɑː ɔː/ → [ɛ], unstressed, spelled ⟨a⟩, before ⟨r⟩, with more context in the spec | - | [Kenyon 1940](#src-kenyon1940) |
| `EN_US_HALF_STRESS_ERY` | /ɜːɹ əɹ ɚ ɝ/ → [ɛɹ], unstressed, spelled ⟨er⟩, before ⟨y⟩ ⟨i⟩ ⟨ie⟩ ⟨ies⟩, with more context in the spec | - | [Kenyon 1940](#src-kenyon1940) |
| `EN_US_HALF_STRESS_MONY` | /ə ɒ oʊ ɔ ɑ/ → [oʊ], unstressed, spelled ⟨o⟩, after ⟨m⟩, before ⟨n⟩, with more context in the spec | - | [Kenyon 1940](#src-kenyon1940) |
| `EN_US_CLOTH_NG` | /ɑ oʊ ɔ ʌ u ɒ əʊ ɔː uː ə/ → [ɔ], spelled ⟨o⟩, before ⟨ng⟩, with more context in the spec | - | - |
| `EN_US_CLOTH_TH` | /ɑ oʊ ɔ ʌ u ɒ əʊ ɔː uː ə/ → [ɔ], spelled ⟨o⟩, before ⟨th⟩, with more context in the spec | - | - |
| `EN_US_CLOTH_F` | /ɑ oʊ ɔ ʌ u ɒ əʊ ɔː uː ə/ → [ɔ], spelled ⟨o⟩, before ⟨ff⟩ ⟨f⟩, with more context in the spec | - | - |
| `EN_US_CLOTH_S` | /ɑ oʊ ɔ ʌ u ɒ əʊ ɔː uː ə/ → [ɔ], spelled ⟨o⟩, before ⟨ss⟩ ⟨s⟩, with more context in the spec | - | - |
| `EN_US_CLOTH_DOG` | /ɑ oʊ ɔ ʌ u ɒ əʊ ɔː uː ə/ → [ɔ], spelled ⟨o⟩, before ⟨g⟩, with more context in the spec | - | - |
| `EN_US_YOD_AFTER_CORONAL` | /juː/ → [u], stressed, after [t] [d] [n] [s] [z] [l] [θ] | - | - |
| `EN_US_NEAR_ONE_VOWEL` | /ɪəɹ/ → [ɪɹ] | - | - |
| `EN_US_SQUARE_ONE_VOWEL` | /ɛəɹ/ → [ɛɹ] | - | - |
| `EN_US_CURE_ONE_VOWEL` | /ʊəɹ/ → [ʊɹ] | - | - |
| `EN_US_CURE_YOD_ONE_VOWEL` | /jʊəɹ/ → [jʊɹ] | - | - |
| `EN_US_ORR_LOT` | /ɔːɹ/ → [ɑ], spelled ⟨or⟩, before ⟨r⟩, with more context in the spec | ⟨orr⟩ [ɑɹ] | - |
| `EN_US_FINAL_S_VOICING_AFTER_TENSE_VOWEL` | /s/ → [z], word-finally, before a word boundary, after [i] [u] [eɪ] [oʊ] [aɪ] [aʊ] [ɔɪ] [ɑ] and 16 more, spelled ⟨s⟩ | ⟨days⟩ [deɪz] | [Wells 1982](#src-wells1982_vol3), [Kenyon 1953](#src-kenyon1953) |
| `EN_US_LOT_PALM_MERGER` | /ɒ/ → [ɑ] | ⟨lot⟩ [lɑːt] | [Wells 1982](#src-wells1982_vol3) |
| `EN_US_NURSE_RCOLOURED` | /ɜːɹ/ → [ɝ] | - | [Wells 1982](#src-wells1982_vol3), [Ladefoged 2011](#src-ladefoged2011), [Kenyon 1953](#src-kenyon1953) |
| `EN_US_LETTER_PREVOCALIC` | /əɹ/ → [əɹ], before a vowel | - | - |
| `EN_US_LETTER_RCOLOURED` | /əɹ/ → [ɚ] | - | [Wells 1982](#src-wells1982_vol3), [Ladefoged 2011](#src-ladefoged2011), [Kenyon 1953](#src-kenyon1953) |
| `EN_US_START_NO_LENGTH` | /ɑːɹ/ → [ɑɹ] | - | [Wells 1982](#src-wells1982_vol3), [Kenyon 1953](#src-kenyon1953), [Labov 2006](#src-labov2006_anae) |
| `EN_US_NORTH_NO_LENGTH` | /ɔːɹ/ → [ɔɹ] | - | [Wells 1982](#src-wells1982_vol3), [Kenyon 1953](#src-kenyon1953), [Labov 2006](#src-labov2006_anae) |
| `EN_US_PALM_NO_LENGTH` | /ɑː/ → [ɑ] | - | [Wells 1982](#src-wells1982_vol3), [Kenyon 1953](#src-kenyon1953), [Labov 2006](#src-labov2006_anae) |
| `EN_US_THOUGHT_NO_LENGTH` | /ɔː/ → [ɔ] | - | [Wells 1982](#src-wells1982_vol3), [Kenyon 1953](#src-kenyon1953), [Labov 2006](#src-labov2006_anae) |
| `EN_US_FLEECE_NO_LENGTH` | /iː/ → [i] | - | [Wells 1982](#src-wells1982_vol3), [Kenyon 1953](#src-kenyon1953), [Labov 2006](#src-labov2006_anae) |
| `EN_US_GOOSE_NO_LENGTH` | /uː/ → [u] | - | [Wells 1982](#src-wells1982_vol3), [Kenyon 1953](#src-kenyon1953), [Labov 2006](#src-labov2006_anae) |
| `EN_US_GOOSE_YOD_NO_LENGTH` | /juː/ → [ju] | - | [Wells 1982](#src-wells1982_vol3), [Kenyon 1953](#src-kenyon1953) |
| `EN_US_NURSE_NO_LENGTH` | /ɜː/ → [ɝ] | - | [Wells 1982](#src-wells1982_vol3), [Kenyon 1953](#src-kenyon1953) |

The spec switches off 23 inherited rules: `EN_GB_BATH`, `EN_GB_NONRHOTIC_AR_PRECONS`, `EN_GB_NONRHOTIC_AR_FINAL`, `EN_GB_NONRHOTIC_NURSE_PRECONS`, `EN_GB_NONRHOTIC_NURSE_FINAL`, `EN_GB_NONRHOTIC_OR_PRECONS`, `EN_GB_NONRHOTIC_OR_FINAL`, `EN_GB_NONRHOTIC_LETTER_PRECONS`, `EN_GB_NONRHOTIC_LETTER_FINAL`, `EN_GB_NONRHOTIC_SQUARE_PRECONS`, `EN_GB_NONRHOTIC_SQUARE_FINAL`, `EN_GB_NONRHOTIC_NEAR_PRECONS`, `EN_GB_NONRHOTIC_NEAR_FINAL`, `EN_GB_NONRHOTIC_CURE_PRECONS`, `EN_GB_NONRHOTIC_CURE_FINAL`, `EN_GB_NONRHOTIC_CURE_J_PRECONS`, `EN_GB_NONRHOTIC_CURE_J_FINAL`, `EN_GB_NONRHOTIC_FIRE_PRECONS`, `EN_GB_NONRHOTIC_FIRE_FINAL`, `EN_GB_NONRHOTIC_HOUR_PRECONS`, `EN_GB_NONRHOTIC_HOUR_FINAL`, `EN_GB_NONRHOTIC_R_PRECONS`, `EN_GB_NONRHOTIC_R_FINAL`.
<!-- atlas:rules end -->

<!-- atlas:examples begin -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "en-US")`. They are engine output, not reference transcriptions.

No example words are chosen for this page yet.
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

No downstream repository of the TigreGotico organisation covers this spec. The [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons) package ships no lexicon for it.
<!-- atlas:related end -->

---
[← Alguerese](ca-x-alguer.md) · [Home](../index.md) · [Amharic →](am.md)
