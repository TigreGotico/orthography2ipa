# French (`fr-FR`)

<!-- agent-hint
covers: what the `fr-FR` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/fr-FR.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
French is a Gallo-Romance language, written in the Latin script. Its code names France. The `fr-FR` spec is at the research tier. It cites 15 sources and has 3 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `fr-FR` |
| Aliases | `fra` |
| ISO 639-3 | [fra](https://iso639-3.sil.org/code/fra), French |
| Glottolog | [stan1290](https://glottolog.org/resource/languoid/id/stan1290), French |
| Wikidata | [Q150](https://www.wikidata.org/wiki/Q150) |
| Wikipedia | [French language](https://en.wikipedia.org/wiki/French_language) |
| Family | [Indo-European](by-family.md#indo-european) > [Italic > Romance > Gallo-Romance](by-family.md#indo-european--italic--romance--gallo-romance) |
| Region | [Eurasia](by-region.md#eurasia) > [France](by-region.md#france) |
| Script | [Latin](by-script.md#latin) (alphabet) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Attested | from 1300, living |
| Parent | [Gallo-Romance](https://tigregotico.github.io/orthography2ipa/#x-clade-gallorom) `x-clade-gallorom` |
| Child lects | 6, see [Related lects](#related-lects) |
| Explorer | [`fr-FR` in the data explorer](https://tigregotico.github.io/orthography2ipa/#fr-FR) |
| Spec file | [`fr-FR.json`](../../orthography2ipa/data/fr-FR.json) |
<!-- atlas:header end -->

## Overview

The `fr-FR` spec describes Standard Metropolitan French, as spoken in Paris and the north. That is the variety the WikiPron gold transcribes. The registry resolves the bare tag `fr` to this spec. French has a deep orthography, so the 0.25 PER threshold applies to a promotion (see [quality tiers](../specs/quality_tiers.md#the-per-threshold)).

The sources are Fouché (1959), Tranel (1987), Fougeron & Smith (1993), Tranel (1995), Ladefoged & Maddieson (1996), Divay & Vitale (1997) and Walker (2001). The readings of frequent words cite Martinon (1913) by page, with the Larousse online dictionary for ⟨est⟩, ⟨étaient⟩ and ⟨soient⟩.

## Benchmark

The `wikipron` row under the tag `fr` is crowd-scraped, and the `ipadict` row under `fr-FR` is machine-generated. Both can gate a promotion. The `ipa_childes` row is espeak-derived, so it measures agreement with espeak and cannot gate. The scores are on the [scoreboard](../evaluation/generated/scoreboard.md).

## Consonants

### C and G softening

The letter ⟨c⟩ is [s] before ⟨e i y⟩ and [k] elsewhere. The letter ⟨g⟩ is [ʒ] before the same vowels and [ɡ] elsewhere. The letter ⟨ç⟩ is always [s], and ⟨gu⟩ is a grapheme of its own that keeps [ɡ].

| Grapheme | Before ⟨e i y⟩ | Elsewhere | Spec output |
|:---:|:---:|:---:|:---|
| c | s | k | ⟨ceci⟩ `səsi`, ⟨cœur⟩ `kœʁ` |
| g | ʒ | ɡ | ⟨général⟩ `ʒeneʁal`, ⟨gâteau⟩ `ɡɑto` |
| ç | s | s | ⟨ça⟩ `sa` |

### Silent final consonants

Most written word-final consonants are silent when a word stands alone. The spec gives ⟨t d p s x⟩ an empty `word_final` entry in `positional_graphemes`. For ⟨r⟩ the `word_final` entry ranks [ʁ] first and the empty reading second. Monosyllables and loanwords that keep a final consonant, such as ⟨fils⟩ and ⟨bus⟩, are in `word_exceptions`.

Within a word, a single ⟨s⟩ between vowels is [z], so ⟨maison⟩ gives `mɛzɔ̃` and ⟨rose⟩ gives `ʁoz`. The digraph ⟨ss⟩ is always [s], as in ⟨passer⟩ `pase`.

### Doubled consonants

The doubled letters ⟨bb dd ff gg ll mm nn pp rr tt⟩ are graphemes that map to one consonant, the modern French default (Fouché 1959, Tranel 1987). So ⟨Allier⟩ gives `alje`. The grapheme ⟨ill⟩ is longer than ⟨ll⟩, so longest-match tokenisation reads it first. Its default is [ij], as in ⟨fille⟩ `fij`.

A closed set of words keeps ⟨ill⟩ as [il]: ⟨ville⟩, ⟨mille⟩, ⟨tranquille⟩, ⟨tranquillement⟩ and the place name ⟨Lille⟩. These words are in `word_exceptions` (Tranel 1987, §4.3), so ⟨ville⟩ gives `vil`. At the start of a word ⟨ill⟩ is always [il] (`FR_ILL_INITIAL`, Martinon 1913: 270), so ⟨illusion⟩ gives `ilyzjɔ̃`. The spec does not read the other words of these families (⟨village⟩, ⟨million⟩). They need a list of stems, and a spec holds no such list. The French fragment of [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons) reads them, with ⟨baptême⟩, ⟨condamner⟩, ⟨aiguille⟩ and ⟨solennel⟩.

### The endings ⟨-er⟩ and ⟨-ez⟩

The word-final ⟨-er⟩ of infinitives and agent nouns is [e], and so is the second-person plural ⟨-ez⟩ (Fouché 1959, Tranel 1987 §3). The spec states both in `grammatical_endings`, not as graphemes. So ⟨parler⟩ gives `paʁle`, ⟨boulanger⟩ gives `bulɑ̃ʒe` and ⟨chez⟩ gives `ʃe`. The same letters inside a word are ordinary graphemes, as in ⟨personne⟩ `pɛʁsɔn` and ⟨version⟩ `vɛʁsjɔ̃`. The ending still matches behind the plural ⟨-s⟩, so ⟨boulangers⟩ gives `bulɑ̃ʒe`.

A closed set of words keeps /ɛʁ/. It holds ⟨mer fer cher ver hier hiver enfer cancer amer super⟩ and the loanwords in ⟨-er⟩, such as ⟨leader⟩ and ⟨poker⟩. These words and their plurals are in `word_exceptions`, which outranks the endings. So ⟨hiver⟩ gives `ivɛʁ`.

### The ambiguous ending ⟨-ent⟩

The third-person plural ⟨-ent⟩ is silent, as in ⟨parlent⟩ [paʁl]. The ⟨-ent⟩ of nouns and adjectives is [ɑ̃], as in ⟨vent⟩, ⟨dent⟩ and ⟨moment⟩. The spelling does not separate the two. The difference is one of part of speech (Fouché 1959, Tranel 1987 §3, Divay & Vitale 1997), and this library takes no part-of-speech input.

The spec therefore declares the ending as a list of candidates, `"ent": [null, ""]`. The `null` in the first place keeps the rank-1 reading from the grapheme tables, a nasal vowel plus a silent ⟨t⟩. So ⟨vent⟩ gives `vɑ̃`, ⟨moment⟩ gives `mɔmɑ̃` and ⟨parlent⟩ alone gives `paʁlɑ̃`. The silent reading comes second. After the subject clitic ⟨ils⟩ or ⟨elles⟩ the word is the verb, and a sandhi rule makes the ending mute: ⟨ils parlent⟩ gives `il paʁl` (see the section on sandhi that reads the spelling). There `word_candidates`, an oracle@k score or a downstream rescorer that knows the part of speech can reach it. The spec does not declare ⟨-ment⟩ on its own, because it has the same ambiguity: ⟨dorment⟩ is silent and ⟨moment⟩ is not. After ⟨ai⟩ and ⟨oi⟩ the ending is always silent, and a rule reads it so (see the section on readings that the spelling decides).

### Glide formation

Inside a word, an ⟨i⟩ before another vowel letter becomes the glide [j] through the `before_vowel` entry (Tranel 1987, §5 and §6). So ⟨fiacre⟩ gives `fjakʁ`. The digraphs ⟨y⟩, ⟨ien⟩ and ⟨oui⟩ carry [j] or [w] on their own.

Some learned and prefixed words keep the hiatus [iV] in careful speech and in the WikiPron gold. Examples are compounds in ⟨anti-⟩, ⟨bi-⟩ and ⟨archi-⟩, and nouns such as ⟨lion⟩, ⟨ion⟩ and ⟨chiite⟩. Tranel (1987, §5) describes this variation. The rule glides these words too, so ⟨lion⟩ gives `ljɔ̃`. A finer split needs syllable-count or morpheme-boundary knowledge that the spelling does not hold.

The glide does not apply when the next vowel is the last audible slot of the word. The engine marks that slot with the `before_final_vowel` position. So a word-final unmarked ⟨ie⟩ stays [i]: ⟨vie⟩ gives `vi`, ⟨folie⟩ gives `fɔli` and ⟨Algérie⟩ gives `alʒeʁi`. The plural ⟨vies⟩ also gives `vi`, because the silent suffix ⟨s⟩ does not count as more of the word (Tranel 1987, §3).

## Oral vowels

| Grapheme | IPA | Spec output |
|:---:|:---:|:---|
| a | a | ⟨chat⟩ `ʃa` |
| â | ɑ | ⟨pâte⟩ `pɑt` |
| é | e | ⟨été⟩ `ete` |
| è, ê, ë | ɛ | ⟨mère⟩ `mɛʁ` |
| e, word-final | silent | ⟨Adèle⟩ `adɛl` |
| i, î, ï | i | ⟨île⟩ `il` |
| o, word-final | o | ⟨pot⟩ `po` |
| o, elsewhere | ɔ | ⟨sort⟩ `sɔʁ` |
| ô | o | ⟨côte⟩ `kot` |
| u, û | y | ⟨lune⟩ `lyn` |
| ou | u | ⟨tour⟩ `tuʁ` |
| eu, open syllable | ø | ⟨feu⟩ `fø` |
| eu, closed syllable | œ | ⟨peur⟩ `pœʁ` |

The word-final unstressed ⟨e⟩ (e caduc) is silent by default through the `word_final` entry of ⟨e⟩. This matches the modern elision of the mute e. The monosyllabic function words whose only vowel is that ⟨e⟩ keep their schwa through `word_exceptions`: ⟨le de que ce ne se je me te⟩. So ⟨le⟩ gives `lə`.

### Mid-vowel aperture: the loi de position

The three mid-vowel pairs /e ɛ/, /ø œ/ and /o ɔ/ follow the syllable. The close-mid vowel occurs in an open syllable (syllabe libre, no coda) and the open-mid vowel in a closed one (syllabe entravée). Fougeron & Smith (1993) state the law in these terms. Tranel (1987, ch. 3 and 4) and Walker (2001, ch. 3) give it with its limits.

| Pair | Open syllable | Closed syllable |
|:---|:---|:---|
| /ø œ/ | ⟨heureux⟩ `øʁø`, ⟨jeudi⟩ `ʒødi` | ⟨jeune⟩ `ʒœn`, ⟨heure⟩ `œʁ`, ⟨seule⟩ `sœl` |
| /o ɔ/ | ⟨mot⟩ `mo`, ⟨numéro⟩ `nymeʁo` | ⟨bord⟩ `bɔʁ`, ⟨botte⟩ `bɔt` |
| /e ɛ/ | ⟨été⟩ `ete`, ⟨numéro⟩ `nymeʁo` | ⟨sel⟩ `sɛl`, ⟨Abel⟩ `abɛl` |

The law is about a pronounced coda, but the engine has only letters. So it asks a spelling question instead. It removes the graphemes that this spec declares silent at the end of a word, and then looks at how the syllable ends. Two consequences follow, and a reader must know them before trusting an aperture value.

First, a final syllable whose only vowel letter is a mute ⟨e⟩ has no nucleus. The function `positional.merge_nucleusless_final_syllable` joins it to the syllable before it. So ⟨jeune⟩ becomes one syllable, which ends in ⟨n⟩ and is closed, and it gives `ʒœn`. The same applies to ⟨heure⟩, ⟨veuve⟩ `vœv` and ⟨seule⟩.

Second, the strip then runs a second time on the merged string, on letters that are not final in speech. That is why ⟨meute⟩ gives `møt` and ⟨heureuse⟩ gives `øʁøz`. Both strip back to an open syllable because the spec calls final ⟨t⟩ and ⟨s⟩ silent, yet the /t/ and the /z/ are pronounced. The close-mid vowel is right in both words, but for another reason: /z/ keeps the vowel close (see below).

The proxy fails in two places. An obstruent plus liquid coda does not close the syllable for the law, but the engine treats it as closed: ⟨neutre⟩ gives `nœtʁ` and ⟨feutre⟩ gives `fœtʁ`, where the gold has [ø]. A /z/ spelled ⟨z⟩ cannot be stripped, and the `FR_EU_BEFORE_Z` rule exists for that case.

Two rules state the standard exceptions to the law:

| Rule | Effect | Spec output | Source |
|:---|:---|:---|:---|
| `FR_O_BEFORE_Z`, `FR_EU_BEFORE_Z` | /z/ keeps the vowel close in a closed syllable | ⟨chose⟩ `ʃoz`, ⟨Deleuze⟩ `dəløz` | Fouché 1959, Tranel 1987 §3, Walker 2001 ch. 3 |
| `FR_AU_BEFORE_R` | /ʁ/ opens ⟨au⟩, the one systematic exception to ⟨au⟩ = [o] | ⟨Laure⟩ `lɔʁ`, ⟨aurore⟩ `ɔʁɔʁ`, ⟨dinosaure⟩ `dinozɔʁ` | Fouché 1959, Tranel 1987 ch. 3, Walker 2001 ch. 3 |

The ⟨eu⟩ half of the /z/ rule is needed only where ⟨z⟩ spells the /z/. The common ⟨euse⟩ words, such as ⟨heureuse⟩ and ⟨chanteuse⟩, already reach [ø] through the strip. Learned and foreign spellings resist the ⟨au⟩ rule, so ⟨Saurat⟩ and ⟨vaurien⟩ keep [o] in the gold.

### What the spec does not model

The spec does not read ⟨o⟩ from syllable aperture. Open [o] in every open syllable is the southern French pattern (Walker 2001, ch. 3). Standard French keeps [ɔ] in a non-final open syllable, as in ⟨homophone⟩ `ɔmɔfɔn` and ⟨obole⟩ `ɔbɔl`. So ⟨o⟩ keeps the `FR_O_FINAL_OPEN` and `FR_O_BEFORE_Z` rules. A test of the aperture reading raised the PER on the WikiPron gold.

The spec does not read ⟨e⟩ from syllable aperture either. French ⟨e⟩ is [ɛ] in a syllable that the spelling closes, whether or not the coda is pronounced. So ⟨met⟩ and ⟨mets⟩ both give `mɛ`. The rules `FR_E_CLOSED_CLUSTER` and `FR_E_CLOSED_FINAL` state this from the spelling.

The spec does not open ⟨eu⟩ before /ʁ/, as it opens ⟨au⟩. In an open syllable the quality is lexical: ⟨heureux⟩ and ⟨euro⟩ have [ø], but ⟨fleurette⟩ has [œ]. Walker (2001, ch. 3) says the same of non-final syllables.

## Nasal vowels

| Spelling | IPA | Spec output |
|:---:|:---:|:---|
| an, am, en, em | ɑ̃ | ⟨plan⟩ `plɑ̃`, ⟨temps⟩ `tɑ̃` |
| in, im, ain, ein | ɛ̃ | ⟨vin⟩ `vɛ̃`, ⟨pain⟩ `pɛ̃` |
| on, om | ɔ̃ | ⟨bon⟩ `bɔ̃`, ⟨ombre⟩ `ɔ̃bʁ` |
| un, um | œ̃ | ⟨lundi⟩ `lœ̃di`, ⟨brun⟩ `bʁœ̃` |

Most nasal spellings are not graphemes. The rules `FR_NASAL_a`, `FR_NASAL_ə`, `FR_NASAL_i`, `FR_NASAL_ɔ` and `FR_NASAL_y` nasalise a vowel before a nasal consonant in the coda. Then `FR_NASAL_ABSORB` deletes that coda nasal. The digraphs ⟨ain⟩ and ⟨ein⟩ are graphemes with the value [ɛ̃].

Before a vowel in the same word, the nasal consonant is an onset, so no nasal vowel forms. So ⟨amateur⟩ gives `amatœʁ`, ⟨inutile⟩ gives `inytil` and ⟨unanime⟩ gives `ynanim`. For the nasal graphemes ⟨ain aim ein ien oin⟩, the `FR_NASAL_BLOCK_PREVOCALIC_*` rules remove the nasal vowel before a vowel. The `FR_NASAL_BLOCK_GEMINATE_*` rules remove it before ⟨n m nn mm⟩, so ⟨plaine⟩ gives `plɛn` and ⟨chienne⟩ gives `ʃjɛn`.

Many speakers in and around Paris merge /œ̃/ into /ɛ̃/, so ⟨brun⟩ and ⟨brin⟩ sound the same (Fougeron & Smith 1993). Conservative Standard French keeps the contrast. The spec keeps both values as allophones of `œ̃` and does not reduce the inventory, because Fougeron & Smith still treat /œ̃/ as a phoneme for their reference speaker.

## Readings that the spelling decides

Some frequent words read wrong when each letter takes its default value. The spelling still decides each case below, so a rule states it. Martinon (1913) is the source for most of them, read in the [archive.org scan](https://archive.org/details/commentonprononc00martuoft) of the University of Toronto copy. The rule notes in the spec quote each page.

| Rule | Effect | Spec output | Source |
|:---|:---|:---|:---|
| `FR_ENT_MUTE_AFTER_AI_OI` | ⟨ent⟩ after ⟨ai⟩ or ⟨oi⟩ at the end of the word is mute | ⟨étaient⟩ `etɛ`, ⟨soient⟩ `swa` | Martinon 1913: 161; Larousse, s.v. être |
| `FR_E_MUTE_AFTER_SOFT_G` | ⟨e⟩ after ⟨g⟩ or ⟨j⟩ and before a back vowel letter is mute | ⟨pigeon⟩ `piʒɔ̃`, ⟨Jean⟩ `ʒɑ̃` | Martinon 1913: 164, 239 |
| `FR_X_VOICED_*_EX` | ⟨x⟩ of an initial or prefixed ⟨ex⟩ before a vowel or ⟨h⟩ is [ɡz] | ⟨exemple⟩ `ɛɡzɑ̃pl`, ⟨exhiber⟩ `ɛɡzibe` | Martinon 1913: 347-349 |
| `FR_X_Z_ORDINAL` | ⟨x⟩ before ⟨-ième⟩ is [z] | ⟨deuxième⟩ `døzjɛm` | Martinon 1913: 348 |
| `FR_X_K_BEFORE_SIBILANT` | ⟨x⟩ before ⟨c⟩ or ⟨s⟩ that reads [s] is [k] | ⟨excès⟩ `ɛksɛ`, ⟨exception⟩ `ɛksɛpsjɔ̃` | Martinon 1913: 348 |
| `FR_X_S_AFTER_OI` | ⟨x⟩ between ⟨oi⟩ and a vowel is [s] | ⟨soixante⟩ `swasɑ̃t` | Martinon 1913: 347 |
| Entry `est` | The verb ⟨est⟩ is [ɛ], and ⟨c'est⟩ reads it after the clitic | ⟨c'est⟩ `sɛ` | Martinon 1913: 331; Larousse, s.v. être |
| `FR_G_MUTE_BEFORE_T` | ⟨g⟩ before ⟨t⟩ is mute | ⟨vingt⟩ `vɛ̃`, ⟨doigt⟩ `dwa` | Martinon 1913: 236 |
| `FR_G_MUTE_FINAL_AFTER_NASAL` | A final ⟨g⟩ after a nasal spelling is mute | ⟨long⟩ `lɔ̃`, ⟨poing⟩ `pwɛ̃` | Martinon 1913: 236 |
| `FR_C_MUTE_FINAL_AFTER_NASAL` | A final ⟨c⟩ after a nasal spelling is mute; ⟨zinc⟩ and ⟨donc⟩ are entries | ⟨blanc⟩ `blɑ̃`, ⟨franc⟩ `fʁɑ̃` | Martinon 1913: 213-214 |
| `FR_CH_HARD_BEFORE_SONORANT` | ⟨ch⟩ before /l ʁ m n/ is [k] | ⟨chrétien⟩ `kʁetjɛ̃`, ⟨technique⟩ `tɛknik` | Martinon 1913: 226 |
| `FR_P_MUTE_FINAL_MPT` | ⟨p⟩ of a final ⟨-mpt⟩ is mute | ⟨prompt⟩ `pʁɔ̃` | Martinon 1913: 129, 331 |
| `FR_P_MUTE_COMPT` | ⟨p⟩ is mute in the word family of ⟨compter⟩ | ⟨compte⟩ `kɔ̃t`, ⟨comptable⟩ `kɔ̃tabl` | Martinon 1913: 285 |
| `FR_UM_FINAL_*` | A final ⟨um⟩ is [ɔm]; ⟨parfum⟩ is an entry | ⟨forum⟩ `fɔʁɔm`, ⟨album⟩ `albɔm` | Martinon 1913: 123, 130 |
| `FR_ING_FINAL_*` | A final ⟨ing⟩ is [iŋ] | ⟨parking⟩ `paʁkiŋ` | Fougeron & Smith 1993: 74-75; Martinon 1913: 145 |
| `FR_EIL_AFTER_GU`, `FR_GU_BEFORE_TREMA_E`, `FR_IED_CLOSE_MID` | ⟨gueil⟩ is [ɡœj], ⟨guë⟩ is [ɡy], a final ⟨ied⟩ is [je] | ⟨orgueil⟩ `ɔʁɡœj`, ⟨ambiguë⟩ `ɑ̃biɡy`, ⟨pied⟩ `pje` | Martinon 1913: 53, 93, 241 |
| `FR_E_BEFORE_DOUBLED_*`, `FR_E_MUTE_PREFIX_RE_SS` | ⟨e⟩ before a doubled consonant letter is [e] before the last syllable and [ɛ] in it, except in re- before ⟨ss⟩ and in the entries ⟨dessus⟩ and ⟨dessous⟩ | ⟨message⟩ `mesaʒ`, ⟨messe⟩ `mɛs`, ⟨ressembler⟩ `ʁəsɑ̃ble` | Martinon 1913: 59, 151, 171 |
| Grapheme `oê` | ⟨oê⟩ is [wa] | ⟨poêle⟩ `pwal` | Martinon 1913: 62 |
| `FR_HUIT_FINAL_T_SOUNDS`, `FR_NUMERAL_FINAL_X_SOUNDS` and the numeral sandhi | ⟨huit⟩, ⟨six⟩ and ⟨dix⟩ keep their final consonant and drop it before a consonant, with the exceptions below the table. Before a vowel, ⟨six⟩ and ⟨dix⟩ link with [z] and ⟨huit⟩ keeps its [t] | ⟨huit⟩ `ɥit`, ⟨huit jours⟩ `ɥi ʒuʁ`, ⟨six ans⟩ `siz‿ɑ̃`, ⟨huit heures⟩ `ɥit‿œʁ` | Martinon 1913: 328, 345 |
| `FR_DIX_Z_BEFORE_HUIT_NEUF`, `FR_NEUF_V_BEFORE_HEURES` | ⟨dix⟩ links with [z] in 18 and 19; ⟨neuf⟩ links with [v] before ⟨heures⟩ | ⟨dix-huit⟩ `diz ɥit`, ⟨neuf heures⟩ `nœv‿œʁ` | Martinon 1913: 234-235, 346 |

### Sandhi that reads the spelling

Some pairs of words have the same IPA and take different sandhi. ⟨ans⟩ is [ɑ̃], as ⟨en⟩ is, and ⟨vingt-deux⟩ and ⟨quatre-vingt-deux⟩ both end in the pair ⟨vingt⟩ ⟨deux⟩. These rules add a condition on the written form of a word. `left_spelling` and `right_spelling` read the word alone, which a hyphen ends. `left_joined_spelling` and `right_joined_spelling` read the joined spelling, which adds the word before a hyphen: the ⟨vingt⟩ of ⟨quatre-vingt-deux⟩ has the joined spelling `quatre-vingt` ([SCHEMA.md](../../orthography2ipa/data/SCHEMA.md#sandhi-rule-schema)).

| Rule | Effect | Spec output | Source |
|:---|:---|:---|:---|
| `FR_VINGT_T_BEFORE_UNIT`, `FR_VINGT_T_BEFORE_ET_HUIT` | The ⟨t⟩ of ⟨vingt⟩ sounds from 21 to 29, and not from 81 to 89 | ⟨vingt-deux⟩ `vɛ̃t dø`, ⟨vingt et un⟩ `vɛ̃t‿e œ̃`, ⟨quatre-vingt-deux⟩ `katʁə vɛ̃ dø` | Martinon 1913: 253, 329-330, 346 |
| `FR_QUATRE_E_BEFORE_VINGT` | ⟨quatre⟩ keeps its ⟨e⟩ before ⟨vingt⟩ | ⟨quatre-vingts⟩ `katʁə vɛ̃`, ⟨quatre enfants⟩ `katʁ‿ɑ̃fɑ̃` | Martinon 1913: 161; Lexique 3.83 |
| `FR_NEUF_V_BEFORE_ANS`, `FR_NEUF_V_BEFORE_HEURES` | ⟨neuf⟩ links with [v] before ⟨ans⟩ and ⟨heures⟩, read by their spelling | ⟨neuf ans⟩ `nœv‿ɑ̃`, ⟨neuf en tout⟩ `nœf ɑ̃ tu`, ⟨neuf heurts⟩ `nœf œʁ` | Martinon 1913: 234-235, 371 |
| `FR_EST_NOUN_AFTER_COMPASS`, `FR_EST_NOUN_BEFORE_HYPHEN` | ⟨est⟩ in a compass compound is the noun [ɛst]; entries ⟨sud⟩ and ⟨ouest⟩ | ⟨nord-est⟩ `nɔʁ‿ɛst`, ⟨sud-est⟩ `syd‿ɛst`, ⟨est-allemand⟩ `ɛst aləmɑ̃`, ⟨il est là⟩ `il ɛ la` | Martinon 1913: 331, 370; Lexique 3.83 |
| `FR_ENT_MUTE_AFTER_ILS`, `FR_IENT_MUTE_AFTER_ILS` | After ⟨ils⟩ or ⟨elles⟩, a word in ⟨-ent⟩ is the verb and its ending is mute | ⟨ils parlent⟩ `il paʁl`, ⟨ils couvent⟩ `il kuv`, ⟨le couvent⟩ `lə kuvɑ̃` | Martinon 1913: 161 |

Martinon (1913: 330) adds that the ⟨t⟩ of ⟨vingt-deux⟩ voices to [d] before ⟨deux⟩. The spec writes the phoneme, as Lexique 3.83 does with [v5td2]. In Lexique 3.83, 8742 written forms in ⟨-ent⟩ are third-person plural verbs, and 24 of them are also a noun, an adjective or an adverb, such as ⟨couvent⟩, ⟨président⟩, ⟨parent⟩ and ⟨violent⟩. The ⟨-ent⟩ rule reads only the word before, so a clitic in between leaves the ending nasal: ⟨ils les mangent⟩ and ⟨ils ne parlent⟩ keep [ɑ̃].

No noun or adjective ends in ⟨-aient⟩ or ⟨-oient⟩, so this rule needs no part of speech. Bare ⟨-ent⟩ stays ambiguous, as the section on that ending says. After the prefix ⟨in-⟩ the start of the word is too far back for a rule, so ⟨inexact⟩ keeps [ks]. ⟨Hexagone⟩ keeps [ks] too. The letters ⟨mpt⟩ do not decide the ⟨p⟩: ⟨somptueux⟩, ⟨symptôme⟩ and ⟨présomption⟩ keep it. So `FR_P_MUTE_COMPT` names the family's spelling ⟨compt⟩ with `word_contains_grapheme`. The plural ⟨parkings⟩ is out of reach of the rule conditions and keeps the nasal vowel. The ⟨ch⟩ rule and the final ⟨g⟩ rule describe French words. Some loans keep their own reading, with the values of Lexique 3.83. The German loan families ⟨chleuh⟩, ⟨chlinguer⟩ and ⟨chnoque⟩ keep [ʃ] in every form, so the ⟨ch⟩ rule leaves out the words that contain their spellings: ⟨chleuh⟩ `ʃlø`, ⟨chlingues⟩ `ʃlɛ̃ɡ`. The loans with a final ⟨g⟩ are whole-word entries: ⟨gong⟩ `ɡɔ̃ɡ`, ⟨gang⟩ `ɡɑ̃ɡ`, ⟨ginseng⟩ `ʒinsɛŋ`. Martinon (1913: 238) names ⟨rotang⟩, ⟨ginseng⟩ and ⟨gong⟩ among the foreign words with a pronounced final ⟨g⟩. The numeral sandhi keeps the consonant before the name of a month (⟨le huit mai⟩ `lə ɥit me`, ⟨le six avril⟩ `lə sis avʁil`), before a preposition, an article or determiner, a conjunction or a pronoun from a fixed list in the rule (⟨six de mes amis⟩ `sis də me ami`, ⟨six contre un⟩ `sis kɔ̃tʁ‿œ̃`) and in ⟨dix-sept⟩ `dis sɛt`, as Martinon (1913: 328, 345-346) says. It drops the consonant before any other word that begins with a consonant, because it cannot see whether that word is a plural. ⟨dans⟩, ⟨sans⟩, ⟨vers⟩, ⟨sous⟩ and ⟨car⟩ are not in the list: they have the IPA of the plural nouns ⟨dents⟩, ⟨cents⟩, ⟨vers⟩, ⟨sous⟩ and ⟨cars⟩, so ⟨six cents⟩ gives `si sɑ̃`.

## Liaison and elision

Liaison is a cross-word process. A final consonant that is silent elsewhere is pronounced before a word that starts with a vowel. It is obligatory after a determiner and between a subject pronoun and its verb, as in [le.z‿ami] ⟨les amis⟩ and [nu.z‿avɔ̃] ⟨nous avons⟩. It is blocked after the conjunction ⟨et⟩, before an aspirate-h word, and between a singular noun and its adjective.

Tranel (1995) treats liaison and elision in Optimality Theory, with both driven by ONSET: a syllable prefers an onset consonant. A linking consonant and an eliding vowel are floating segments that surface only when the next syllable gains an onset from them. Aspirate-h words, such as ⟨hibou⟩, start with a vowel but block both liaison and elision. They require the word boundary and the syllable boundary to align at the left edge (ALIGN-LEFT outranks ONSET).

Elision needs no rule of its own, but it needs the right unit. Standard spelling writes the elided form with an apostrophe and no space, as in ⟨l'homme⟩. The clitic and its host are one word, so the spec sets `word_internal_apostrophe`. Then ⟨l'homme⟩ gives `lɔm`, ⟨d'accord⟩ gives `dakɔʁ` and ⟨j'ai⟩ gives `ʒe`. The silent-final-letter rules do not apply to the clitic. The tokenizer also reads ⟨qu⟩ before an apostrophe and a vowel as `k`, so ⟨qu'il⟩ gives `kil`. Both ⟨'⟩ and ⟨’⟩ work. A hyphen still separates two words, as in ⟨est-ce⟩ and ⟨rendez-vous⟩. The spec also sets `apostrophe_elision`, so a host that has a `word_exceptions` entry or a lexicon entry keeps it after the clitic: ⟨l'autobus⟩ reads the entry ⟨autobus⟩ `otobys` and gives `lotobys`. The entries ⟨l'est⟩ `lɛst` and ⟨d'est⟩ `dɛst` hold the noun ⟨Est⟩, because the host entry ⟨est⟩ is the verb.

The spec writes the obligatory liaisons in `sandhi_rules`, and two optional ones that Martinon still expects. Those two carry `"obligatory": false`. The flag is a label: the engine writes both. The spec has already silenced the final consonant of the left word, so these rules read its spelling and add the consonant. The link mark follows the consonant, as in ⟨les amis⟩ `lez‿ami`. Martinon (1913) is the source for each rule, and the rule notes in the spec quote the page. The OQLF pages on liaison (2024) are the modern source for the vowel before a linking [n] and for the set phrases.

| Rule | Liaison | Spec output | Source |
|:---|:---|:---|:---|
| `FR_LIAISON_Z_DETERMINER` | [z] after ⟨les des aux ces mes tes ses nos vos leurs quelques quels quelles⟩, not before the numeral ⟨un⟩ | ⟨les amis⟩ `lez‿ami`, ⟨les uns⟩ `lez‿œ̃`, ⟨quels amis⟩ `kɛlz‿ami` | Martinon 1913: 358, 375, OQLF 2024 |
| `FR_LIAISON_Z_PREPOSITION` | [z] after ⟨chez dans dès sans sous⟩ and ⟨très⟩ | ⟨chez elle⟩ `ʃez‿ɛl`, ⟨dans un jour⟩ `dɑ̃z‿œ̃ ʒuʁ` | Martinon 1913: 374 |
| `FR_LIAISON_Z_INDEFINITE` | [z] after ⟨plusieurs certains⟩ before a noun, not before a verb | ⟨certains auteurs⟩ `sɛʁtɛ̃z‿otœʁ`, ⟨certains ont dit⟩ `sɛʁtɛ̃ ɔ̃ di` | Martinon 1913: 375, 376 |
| `FR_LIAISON_Z_NUMERAL` | [z] after ⟨deux trois quatre-vingts cents⟩ | ⟨deux ans⟩ `døz‿ɑ̃`, ⟨vingt-deux ans⟩ `vɛ̃t døz‿ɑ̃` | Martinon 1913: 345, 375, 376 |
| `FR_LIAISON_Z_PRONOUN` | [z] after ⟨nous vous ils elles⟩ before the verb, ⟨en⟩ or ⟨y⟩ | ⟨nous avons⟩ `nuz‿avɔ̃`, ⟨elles y vont⟩ `ɛlz‿i vɔ̃` | Martinon 1913: 376, 379 |
| `FR_LIAISON_T_PROCLITIC`, `FR_LIAISON_T_EST_ONZE` | [t] after ⟨est sont ont tout quand quant dont⟩, and after ⟨est⟩ before ⟨onze⟩ | ⟨il est allé⟩ `il ɛt‿ale`, ⟨tout à fait⟩ `tut‿a fɛ`, ⟨il est onze heures⟩ `il ɛt‿ɔ̃z‿œʁ` | Martinon 1913: 358, 363-367 |
| `FR_LIAISON_T_IMPERFECT` | optional [t] after ⟨était avait serait⟩ and their plurals | ⟨c'était un roi⟩ `setɛt‿œ̃ ʁwa` | Martinon 1913: 363, OQLF 2024 |
| `FR_LIAISON_T_GRAND` | [t] after ⟨grand petit saint second⟩, not before a word that is never a noun | ⟨grand homme⟩ `ɡʁɑ̃t‿ɔm`, ⟨il est grand aussi⟩ `il ɛ ɡʁɑ̃ osi` | Martinon 1913: 365-366 |
| `FR_LIAISON_T_NUMERAL` | [t] after ⟨vingt⟩ and ⟨cent⟩ before a noun | ⟨cent ans⟩ `sɑ̃t‿ɑ̃`, ⟨vingt ans⟩ `vɛ̃t‿ɑ̃`, ⟨cent un⟩ `sɑ̃ œ̃` | Martinon 1913: 253, 358, 365 |
| `FR_LIAISON_N_ARTICLE`, `FR_LIAISON_N_PRONOUN` | [n] after ⟨un aucun mon ton son⟩ and ⟨en on⟩, with the nasal vowel kept | ⟨un ami⟩ `œ̃n‿ami`, ⟨mon ami⟩ `mɔ̃n‿ami`, ⟨on a⟩ `ɔ̃n‿a` | Martinon 1913: 388-391, OQLF 2024 |
| `FR_LIAISON_N_BON` | [n] after ⟨bon⟩, with an oral vowel | ⟨bon anniversaire⟩ `bɔn‿anivɛʁsɛʁ` | Martinon 1913: 387-388, OQLF 2024 |
| `FR_LIAISON_N_ADVERB`, `FR_LIAISON_N_RIEN_BIEN_A` | [n] after ⟨rien bien⟩, with the nasal vowel kept, not before ⟨ici⟩ or ⟨aujourd'hui⟩ | ⟨bien aimable⟩ `bjɛ̃n‿ɛmabl`, ⟨rien à dire⟩ `ʁjɛ̃n‿a diʁ`, ⟨bien ici⟩ `bjɛ̃ isi` | Martinon 1913: 390, OQLF 2024 |
| `FR_LIAISON_N_COMBIEN` | optional [n] after ⟨combien⟩ | ⟨combien attendent⟩ `kɔ̃bjɛ̃n‿atɑ̃dɑ̃` | Martinon 1913: 390 |
| `FR_LIAISON_Z_QUANTITY`, `FR_NO_LIAISON_NEGATIVE_PLUS` | [z] after ⟨plus moins⟩ before the word that they modify, not after the negative ⟨plus⟩ before an infinitive or ⟨aucun⟩ | ⟨plus important⟩ `plyz‿ɛ̃pɔʁtɑ̃`, ⟨je ne veux plus attendre⟩ `ʒə nə vø ply atɑ̃dʁ` | Martinon 1913: 374, OQLF 2024 |
| `FR_LIAISON_Z_PLUS_EN_PLUS`, `FR_LIAISON_T_PETIT_A_PETIT`, `FR_LIAISON_T_COMMENT_ALLEZ` | [z] or [t] inside a set phrase | ⟨de plus en plus⟩ `də plyz‿ɑ̃ ply`, ⟨petit à petit⟩ `pətit‿a pəti`, ⟨comment allez-vous⟩ `kɔmɑ̃t‿ale vu` | Martinon 1913: 366, 374, OQLF 2024 |
| `FR_COMPOUND_T` | [t] across a hyphen before ⟨à au aux⟩. Two names that a hyphen joins do not link | ⟨prêt-à-porter⟩ `pʁɛt‿a pɔʁte`, ⟨pot-au-feu⟩ `pot‿o fø`, ⟨Paris-Amiens⟩ `paʁi amjɛ̃` | Martinon 1913: 367-368, 373 |
| `FR_LIAISON_G_LONG` | [ɡ] after ⟨long⟩ before a noun | ⟨long entretien⟩ `lɔ̃ɡ‿ɑ̃tʁətjɛ̃` | OQLF 2024 |
| `FR_LIAISON_R_PREMIER` | [ʁ] after ⟨premier dernier⟩ before a noun, with the ⟨e⟩ open | ⟨premier enfant⟩ `pʁəmjɛʁ‿ɑ̃fɑ̃` | Martinon 1913: 359 |
| `FR_LIAISON_T_INVERSION`, `FR_ENT_LIAISON_INVERSION` | [t] before an inverted subject after a hyphen | ⟨dit-il⟩ `dit‿il`, ⟨parlent-ils⟩ `paʁlt‿il`, ⟨partent-ils⟩ `paʁt‿il` | Martinon 1913: 161, 364 |
| `FR_LIAISON_Z_BEFORE_Y_EN` | [z] before a hyphenated ⟨y⟩ or ⟨en⟩ | ⟨vas-y⟩ `vaz‿i`, ⟨prends-en⟩ `pʁɑ̃z‿ɑ̃` | Martinon 1913: 373, 379 |

A rule whose joined spelling is an anchored word list leaves out a word joined by a hyphen, where Martinon (1913: 376, 391) has no link: ⟨donne-les à mon père⟩, ⟨ont-ils été⟩ `ɔ̃t‿il ete`, ⟨a-t-on été⟩. The rules leave out a right word that the left word does not lean on: ⟨et⟩ and ⟨ou⟩ (⟨deux et deux⟩), ⟨à⟩, ⟨aussi⟩, ⟨avec⟩ and a subject pronoun after a pronoun (⟨pour vous et pour nous⟩, ⟨chez vous il fait froid⟩), the forms of ⟨avoir⟩ and ⟨être⟩ after the pronoun ⟨plusieurs⟩ or ⟨certains⟩, and the months ⟨avril⟩, ⟨août⟩ and ⟨octobre⟩ after a numeral, ⟨un⟩ and ⟨premier⟩ (Martinon 1913: 345, 376, 390). After ⟨six⟩ and ⟨dix⟩ a function word such as ⟨en⟩, ⟨ou⟩, ⟨avec⟩ or ⟨entre⟩ shows that the numeral is the pronoun, which keeps [s]: ⟨six en tout⟩ gives `sis ɑ̃ tu` and ⟨six ans⟩ gives `siz‿ɑ̃` (OQLF, Prononciation de six et dix; Martinon 1913: 345). The right spelling is the word alone, so the hyphenated numerals of the 1990 spelling behave as the spaced ones: ⟨cent-huit⟩ gives `sɑ̃ ɥit` and ⟨cent-un⟩ gives `sɑ̃ œ̃`. Nothing links after ⟨et⟩. ⟨grand⟩ links before its noun only (Martinon 1913: 365-366). Two words cannot show the noun, so its rule leaves out the right words that are never a noun: conjunctions, prepositions, pronouns and the adverbs that follow a predicative adjective.

No liaison is made before an aspirate-h word. Martinon (1913: 248) calls the ban on elision and liaison before it absolute, and lists the words on pages 251 to 254. The OQLF list of the main aspirate-h words adds others, and Tranel (1995: 1) gives ⟨hibou⟩ and ⟨hache⟩. One rule, `FR_H_ASPIRE_BLOCKS_LINK`, holds the list of stems built from these sources, and it comes before every liaison and enchaînement rule that an aspirate-h word could reach: it takes the left side of the boundary and changes nothing, so no later rule links. The three rules before it, `FR_LIAISON_T_INVERSION`, `FR_LIAISON_Z_BEFORE_Y_EN` and `FR_LIAISON_T_EST_ONZE`, link only before ⟨il⟩, ⟨elle⟩ and ⟨on⟩, before ⟨y⟩ and ⟨en⟩, and before ⟨onze⟩, and none of these has an aspirate h. ⟨les héros⟩ gives `le eʁo` and ⟨les héroïnes⟩ gives `lez‿eʁɔin`. The block has two limits. It reads the spelling of the next word, so it only works when the caller passes spellings: `G2P.transcribe` does, but a caller of `SandhiEngine.apply` that passes none gets the IPA-only rules, which link ⟨cette hache⟩. And the list holds the stems of its sources, not every aspirate-h word, so a word outside it still links (⟨les hulottes⟩, see the known limits). Before an aspirate-h word, ⟨six⟩, ⟨dix⟩ and ⟨huit⟩ take the form they have before a consonant, so ⟨six haricots⟩ gives `si aʁiko`, as the latent consonant of ⟨petit⟩ stays silent before ⟨hibou⟩ in Tranel (1995: 9). The link mark after a pronounced consonant stops too (⟨cette hache⟩ `sɛt aʃ`), because Martinon (1913: 249) hears an arrest after the consonant before an aspirate h. `FR_LINK_BLOCKED_BEFORE_ONZE_OUI` does the same before ⟨onze⟩, ⟨uhlan⟩, a ⟨y⟩ that the next vowel makes a glide, as in ⟨yacht⟩, and a ⟨w⟩, and there too ⟨six⟩, ⟨dix⟩ and ⟨huit⟩ drop their consonant (⟨six yachts⟩ `si iaʃ`, Martinon 1913: 358). `FR_LINK_BLOCKED_BEFORE_HUIT_OUI` stops the link before ⟨oui⟩ and the numeral ⟨huit⟩ and keeps the consonant, as in ⟨six-huit⟩ `sis ɥit`, the musical measure (Martinon 1913: 253, 346, 358). ⟨les yeux⟩ still links. The stem list is a closed class from cited sources, used as a condition of one sandhi rule. It gives no reading of a word, so it is not a lexicon of the kind that [spec_authoring.md](../contributing/spec_authoring.md#supply-a-lexicon-never-bundle-one) keeps out of the wheel.

The rules `FR_LIAISON_Z`, `FR_LIAISON_T`, `FR_LIAISON_N`, `FR_LIAISON_R`, `FR_LIAISON_P` and `FR_ENCHAÎNEMENT` match a final consonant that the spec still pronounces, and add the link mark after it. This is enchaînement, not liaison: ⟨cet homme⟩ gives `sɛt‿ɔm`, and ⟨rouge orange⟩ gives `ʁuʒ‿ɔʁɑ̃ʒ`. These rules read no spelling, so `SandhiEngine.apply` runs them when the caller passes no spellings.

Martinon (1913) calls many other liaisons optional or a matter of style, and the spec does not write them: after ⟨pas⟩, ⟨mais⟩ and ⟨jamais⟩ (374), after ⟨trop⟩ and ⟨beaucoup⟩ (360), after the other verb forms (364), and between a plural noun and its adjective (377, 380). `FR_NO_LIAISON_BEFORE_FUNCTION_WORD` stops the adjectives, the possessives and the adverbs before a word that is never a noun or an adjective, as in ⟨bon et beau⟩ `bɔ̃ e bo`, and `FR_NO_LIAISON_ADJECTIVE_ADVERB` stops the adjectives before ⟨aussi encore alors ici assez⟩.

The spec holds rules and closed classes. A liaison that depends on a word of an open class is data of [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons): the plural adjectives (⟨petits enfants⟩, ⟨vieux amis⟩), the adjectives in ⟨-ain -ein -ien⟩ (⟨certain âge⟩, ⟨plein air⟩), ⟨Moyen Âge⟩, and the compounds with an inner liaison (⟨peut-être⟩, ⟨États-Unis⟩, ⟨guet-apens⟩). Without the lexicon the spec writes these without the link.

The two sources differ on the vowel before a linking [n]. Martinon (1913: 387-388) hears an oral vowel after ⟨bon⟩, after the adjectives in ⟨-ain⟩ and after ⟨mon ton son⟩ (⟨mon ami⟩ [mɔnami]). The OQLF (2024) agrees for ⟨bon⟩ and the adjectives. After ⟨mon ton son⟩ it gives both readings, ⟨mon étui⟩ [mɔnetɥi] and [mɔ̃netɥi], and calls the oral vowel optional. The spec writes the nasal vowel there, which is the vowel of the word alone.

## Digraphs

| Grapheme | IPA | Spec output |
|:---:|:---:|:---|
| ch | ʃ | ⟨chat⟩ `ʃa` |
| gn | ɲ | ⟨vigne⟩ `viɲ` |
| ph | f | ⟨photo⟩ `fɔto` |
| ill | ij | ⟨fille⟩ `fij` |
| oi | wa | ⟨moi⟩ `mwa` |
| ui | ɥi | ⟨nuit⟩ `nɥi` |
| eu | ø or œ | ⟨feu⟩ `fø`, ⟨peur⟩ `pœʁ` |
| bb, dd, ff, gg, ll, mm, nn, pp, rr, tt | one consonant | ⟨Allier⟩ `alje` |

## Regional variants

Five regional specs inherit this spec and state only what a source states. Each spec lists its sources and what it leaves out.

- `fr-BE` (Belgian French): ⟨â⟩ as [aː], ⟨ê⟩ as [ɛː] in a closed final syllable (fête [fɛːt], but fêter [fɛte]), a long vowel before a word-final mute ⟨e⟩ (aimée [ɛmeː], vie [viː]), [w] for the [ɥ] of ⟨ui⟩ (lui [lwi], nuit [nwi]) and vingt as [vɛ̃t].
- `fr-CH` (Swiss French): ⟨â⟩ as [aː], ⟨ê⟩ as [ɛː] in a closed final syllable, the same long vowel before a final mute ⟨e⟩, and vingt as [vɛ̃t].
- `fr-CA` (Laurentian French): affrication of /t d/ before /i y j ɥ/, laxing of /i y u/ in a closed final syllable, long vowels and their diphthongs in the last syllable (père [pai̯ʁ], fête [fai̯t], pâte [pɑu̯t], rose [ʁɔu̯z]), a back [ɒ] for a word-final /a/ (Canada [kanadɒ]), and the nasal vowels [ẽ] and a final [ã].
- `fr-CI` (Ivorian French): ⟨â⟩ as [a].
- `fr-FR-x-midi` (Southern French): a pronounced final schwa (petite [pøtitə]), [ø] for a schwa in the first syllable, the loi de position of the mid vowels (rose [ʁɔzə], lait [le]) and a nasal vowel as an oral vowel plus a nasal appendix (pain [pɛŋ], lampe [lampə]).

The PFC survey reports that in Tournai and Neuchâtel the contrast of ⟨patte⟩ and ⟨pâte⟩ is one of length, not of quality. In `fr-BE` huit takes the `fr-FR` reading with [w] for [ɥ]: [wit] alone and [wi] before a consonant (huit livres [wi livʁ]). Every other French tag with a region, such as `fr-LU`, `fr-SN`, `fr-US` or `fr-150`, reads `fr-FR`, because the cited sources state no difference for it. `fr-FR-x-midi` is a private-use tag and is reached only by that tag. All of them read an elided clitic and its host as one word.

## Stress marks

`fr-FR` and the regional French tags write no stress mark. Fougeron and Smith (1993: 75) state that the word-final stress of French is pre-empted in connected speech by the accent on the final syllable of a group of words, and their transcription of the passage carries no stress marks. A mark per word therefore depends on the phrase, not on the word.

## Known limitations

| Limitation | Spec output | Cause |
|:---|:---|:---|
| An adjective before its noun links only if its rule names it | ⟨petits enfants⟩ `pəti ɑ̃fɑ̃`, ⟨de nombreux amis⟩ `də nɔ̃bʁø ami`, ⟨certain âge⟩ `sɛʁtɛ̃ ɑʒ` | The adjectives are an open class, so they are data of o2i-lexicons |
| A noun that is spelled like a determiner or an adverb links like one | ⟨le son aigu⟩ `lə sɔ̃n‿ɛɡy`, ⟨le bien immobilier⟩ `lə bjɛ̃n‿imɔbilje` | A rule reads two words, and ⟨son aigu⟩ alone can be the noun or the possessive. The OQLF (2024, Contextes de liaisons interdites) forbids the liaison after a singular noun |
| ⟨de temps en temps⟩ has no link | `də tɑ̃ ɑ̃ tɑ̃` | The two words ⟨temps en⟩ are the same in ⟨du temps en famille⟩, where no link is made |
| The negative ⟨plus⟩ links before a word that is not an infinitive or ⟨aucun⟩ | ⟨il n'est plus aimable⟩ `il nɛ plyz‿ɛmabl`, ⟨le plus étranger⟩ `lə ply etʁɑ̃ʒe` | Two words do not show the ⟨ne⟩ of the negation, and an adjective in ⟨-er⟩ is spelled like an infinitive, so it does not link. The OQLF (2024) gives both readings, [plyzo] and [plyo], for ⟨plus au centre⟩ |
| The other optional liaisons are not written, and a rule reads two words | ⟨ils ne parlent⟩ `il nə paʁlɑ̃`, ⟨le tout est de savoir⟩ `lə tut‿ɛ də savwaʁ` | The rules see the left and the right word only, so a clitic in between hides the subject from the verb, and the noun ⟨tout⟩ cannot be told from the pronoun of ⟨tout est fini⟩ (Martinon 1913: 367) |
| A name that holds ⟨à⟩ between hyphens links like a noun | ⟨Pont-à-Mousson⟩ `pɔ̃t‿a musɔ̃` | The engine compares the spelling in lower case, so `FR_COMPOUND_T` reads such a name as it reads ⟨pied-à-terre⟩. Before ⟨en⟩ a name does not link (⟨Nogent-en-Bassigny⟩ `nɔʒɑ̃ ɑ̃ basiɲi`) |
| No stress marks | ⟨chose⟩ `ʃoz` | Analyses differ on whether French has lexical stress (see [Stress marks](#stress-marks)), so this spec has no `stress` block |
| A digit is dropped | ⟨3 minutes⟩ `minyt` | Numbers are not text for this library. The engine drops a character that it cannot map and raises an `UnmappedGraphemeWarning`. Pass `on_unmapped="raise"` to stop instead. Spell the number out first |
| An aspirate-h word outside the list links | ⟨les hulottes⟩ `lez‿ylɔt` | The aspirate-h list holds the stems of Martinon (1913: 248-254) and the OQLF list. The spelling does not mark the aspirate h, so a word that no source lists takes the liaison |

Foreign names, such as ⟨Amsterdam⟩, and acronyms that are read letter by letter are lexical exceptions. A grapheme rule cannot encode them.

<!-- atlas:lects begin -->
## Related lects

These specs name `fr-FR` as their parent. They are sorted by country, and a lect with no recorded country comes last.

- [Belgian French](https://tigregotico.github.io/orthography2ipa/#fr-BE) `fr-BE`: Belgium, skeleton tier
- [Canadian French (Laurentian)](https://tigregotico.github.io/orthography2ipa/#fr-CA) `fr-CA`: Canada, skeleton tier
- [Ivorian French](https://tigregotico.github.io/orthography2ipa/#fr-CI) `fr-CI`: Côte d’Ivoire, skeleton tier
- [Southern French (Midi)](https://tigregotico.github.io/orthography2ipa/#fr-FR-x-midi) `fr-FR-x-midi`: France, skeleton tier
- [Seychellois Creole](crs.md) `crs`: Seychelles, research tier
- [Swiss French (Romandy)](https://tigregotico.github.io/orthography2ipa/#fr-CH) `fr-CH`: Switzerland, skeleton tier
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 15 works. 10 of them have a DOI or a URL. The spec file holds a note on what 12 of them support.

1. <a id="src-fouche1959"></a>Fouché, P. (1959). *Traité de prononciation française*. Klincksieck.
2. <a id="src-divay_vitale1997"></a>Divay, M. & Vitale, A.J. (1997). *Algorithms for grapheme-phoneme translation for English and French: applications for database searches and speech synthesis*. Computational Linguistics 23(4), 495-523. Cited: 495-523.
3. <a id="src-tranel1987"></a>Tranel, B. (1987). *The Sounds of French*. Cambridge University Press.
4. <a id="src-ladefoged_maddieson1996"></a>Ladefoged, P. & Maddieson, I. (1996). *The Sounds of the World's Languages*. Blackwell.
5. <a id="src-fougeron_smith1993"></a>Fougeron, C. & Smith, C.L. (1993). *Illustrations of the IPA: French*. Journal of the International Phonetic Association, 23(2). Cited: 73-76. [cambridge.org](https://www.cambridge.org/core/journals/journal-of-the-international-phonetic-association/article/french/E2BC8B1DD975FE4B272B088B8345B933)
6. <a id="src-tranel1995"></a>Tranel, B. (1995). *French liaison and elision revisited: A unified account within Optimality Theory*. Rutgers Optimality Archive (ROA-15). Cited: 1, 4, 9. [roa.rutgers.edu](https://roa.rutgers.edu/files/15-0594/15-0594-TRANEL-0-0.PDF)
7. <a id="src-walker2001"></a>Walker, D.C. (2001). *French Sound Structure*. University of Calgary Press.
8. <a id="src-new2004"></a>New, B., Pallier, C., Brysbaert, M. & Ferrand, L. (2004). *Lexique 2: A new French lexical database*. Behavior Research Methods, Instruments, & Computers 36(3), 516-524. [lexique.org](http://www.lexique.org)
9. <a id="src-fery2001"></a>Féry, C. (2001). *Markedness, Faithfulness, Vowel Quality and Syllable Structure in French*. Linguistics in Potsdam 15, Rutgers Optimality Archive ROA-474. Cited: 7-8. [roa.rutgers.edu](https://roa.rutgers.edu/files/474-1101/474-1101-FERY-0-0.PDF)
10. <a id="src-martinon1913"></a>Martinon, P. (1913). *Comment on prononce le français : traité complet de prononciation pratique avec les noms propres et les mots étrangers*. Larousse, Paris. Cited: 53, 59, 62, 64, 72, 74, 79, 80, 86, 91, 93, 94, 95, 123, 127, 128, 129, 130, 131, 132, 137, 138, 139, 140, 145, 148, 151, 156, 161, 164, 171, 187, 188, 190, 196, 210, 213, 214, 215, 222, 226, 232, 234, 235, 236, 238, 239, 240, 241, 248, 249, 250, 251, 252, 253, 254, 269, 270, 275, 284, 285, 294, 304, 319, 328, 329, 330, 331, 333, 334, 335, 336, 337, 345, 346, 347, 348, 349, 358, 359, 360, 361, 362, 363, 364, 365, 366, 367, 368, 369, 370, 371, 372, 373, 374, 375, 376, 377, 378, 379, 380, 381, 382, 383, 384, 385, 386, 387, 388, 389, 390, 391. [archive.org](https://archive.org/details/commentonprononc00martuoft)
11. <a id="src-larousse_etre"></a>Éditions Larousse (2026). *Dictionnaire de français, s.v. être (Homonymes des variantes de être)*. Larousse, online edition, read 2026-11-26. [larousse.fr](https://www.larousse.fr/dictionnaires/francais/%C3%AAtre/31549)
12. <a id="src-tlfi"></a>ATILF (CNRS and Université de Lorraine) (2026). *Trésor de la langue française informatisé (TLFi), entries femme, monsieur, second, pays, œil, août, paon, faon, quai, vrai, geai, mai, obtenir, observer, absurde, moine, bonheur, instinct, distinct, succinct, amict, tout, subsister and peut-être, section Prononciation et orthographe*. CNRTL, online edition. [cnrtl.fr](https://www.cnrtl.fr/definition/)
13. <a id="src-oqlf_h_aspire"></a>Office québécois de la langue française (2026). *La prononciation du h aspiré (Banque de dépannage linguistique)*. OQLF, Vitrine linguistique, online edition, read 2026-11-26. [vitrinelinguistique.oqlf.gouv.qc.ca](https://vitrinelinguistique.oqlf.gouv.qc.ca/22203/la-prononciation/prononciation-de-certaines-lettres/la-prononciation-du-h-aspire)
14. <a id="src-oqlf_six_dix"></a>Office québécois de la langue française (2026). *Prononciation de six et dix (Banque de dépannage linguistique)*. OQLF, Vitrine linguistique, online edition, read 2026-11-27. [vitrinelinguistique.oqlf.gouv.qc.ca](https://vitrinelinguistique.oqlf.gouv.qc.ca/23137/la-prononciation/prononciation-des-nombres/prononciation-de-six-et-dix)
15. <a id="src-oqlf_liaison"></a>Office québécois de la langue française (2024). *Banque de dépannage linguistique : Contextes de liaisons obligatoires, Contextes de liaisons facultatives, Contextes de liaisons interdites, Changements phoniques dans les liaisons*. Vitrine linguistique, Office québécois de la langue française. [vitrinelinguistique.oqlf.gouv.qc.ca](https://vitrinelinguistique.oqlf.gouv.qc.ca/23545/la-prononciation/liaisons/changements-phoniques-dans-les-liaisons)
<!-- atlas:sources end -->

### Notes on the sources

The page also draws on the Wikipedia article [French phonology](https://en.wikipedia.org/wiki/French_phonology), which the spec does not cite.

<!-- atlas:datasets begin -->
## Datasets

Every row of the board that scores this spec. PER is the phoneme error rate against the dataset. A gold row is human work, a silver row is a language model's label, and a generated row is the output of another tool. Only a row marked as gating can promote or block the spec. The [dataset catalogue](../evaluation/datasets.md) describes each set.

| Dataset | Row tag | Class | Provenance | Licence | Words | PER | Gates |
|:--|:--|:--|:--|:--|--:|--:|:--|
| `wikipron` ([CUNY-CL/wikipron](https://github.com/CUNY-CL/wikipron)) | `fr` | gold | crowd-scraped | Wiktionary terms: CC BY-SA and GFDL | 85500 | 0.0462 | yes |
| `ipadict` ([open-dict-data/ipa-dict](https://github.com/open-dict-data/ipa-dict)) | `fr-FR` | generated | machine-generated | MIT, each file its own | 245717 | 0.0543 | yes |
| `ipa_childes` ([fdemelo/ipa-childes-split](https://huggingface.co/datasets/fdemelo/ipa-childes-split)) | `fr-FR` | generated | espeak-derived | CC BY 4.0 | 9446 | 0.0728 | no |
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 43 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Alveolar | Postalveolar | Palatal | Velar | Uvular |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b p |  | d t |  |  | k ɡ |  |
| Nasal | m |  | n |  | ɲ | ŋ |  |
| Trill |  |  | r |  |  |  | ʀ |
| Fricative |  | f v | s z | ʃ ʒ |  | ɣ | ʁ χ |
| Approximant |  |  |  |  | j |  |  |
| Lateral approximant |  |  | l |  |  |  |  |

| Vowels | Front | Central | Back |
|:--|:-:|:-:|:-:|
| Close | i y |  | u |
| Close-mid | e ø |  | o |
| Mid |  | ə |  |
| Open-mid | œ œ̃ ɛ ɛ̃ |  | ɔ ɔ̃ |
| Near-open | æ̃ |  |  |
| Open | a |  | ɑ ɑ̃ |

Sequences that the spec writes as one unit: [w] [ɥ] [‿].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨a⟩ | [a] |  |
| ⟨ai⟩ | [ɛ] [e] |  |
| ⟨ail⟩ | [aj] | before vowel [ɛl] · default [aj] · word final [aj] |
| ⟨aill⟩ | [aj] |  |
| ⟨aim⟩ | [ɛ̃] |  |
| ⟨ain⟩ | [ɛ̃] |  |
| ⟨au⟩ | [o] |  |
| ⟨aî⟩ | [ɛ] [e] |  |
| ⟨b⟩ | [b] |  |
| ⟨bb⟩ | [b] |  |
| ⟨c⟩ | [k] [s] | before front vowel [s] · default [k] |
| ⟨cc⟩ | [k] [ks] | before front vowel [ks] · default [k] |
| ⟨ch⟩ | [ʃ] |  |
| ⟨ck⟩ | [k] |  |
| ⟨cqu⟩ | [k] |  |
| ⟨d⟩ | [d] | default [d] · intervocalic cross word [t] · word final ∅ |
| ⟨dd⟩ | [d] |  |
| ⟨e⟩ | [ə] [e] [ɛ] | default [ə] [e] [ɛ] · word final ∅ [ə] |
| ⟨eau⟩ | [o] |  |
| ⟨ei⟩ | [ɛ] |  |
| ⟨eil⟩ | [ɛj] | before vowel [ɛl] · default [ɛj] · word final [ɛj] |
| ⟨eill⟩ | [ɛj] |  |
| ⟨ein⟩ | [ɛ̃] |  |
| ⟨eu⟩ | [ø] [œ] | closed syllable [œ] [ø] · default [ø] [œ] · open syllable [ø] [œ] |
| ⟨euil⟩ | [œj] | before vowel [œl] · default [œj] · word final [œj] |
| ⟨euill⟩ | [œj] |  |
| ⟨eû⟩ | [ø] [œ] |  |
| ⟨f⟩ | [f] |  |
| ⟨ff⟩ | [f] |  |
| ⟨g⟩ | [ɡ] [ʒ] | before front vowel [ʒ] · default [ɡ] |
| ⟨gg⟩ | [ɡ] |  |
| ⟨gn⟩ | [ɲ] |  |
| ⟨gu⟩ | [ɡ] |  |
| ⟨h⟩ | ∅ |  |
| ⟨i⟩ | [i] | before final vowel [i] · before vowel [j] [i] · default [i] |
| ⟨ien⟩ | [jɛ̃] |  |
| ⟨ill⟩ | [ij] [il] |  |
| ⟨j⟩ | [ʒ] |  |
| ⟨k⟩ | [k] |  |
| ⟨kk⟩ | [k] |  |
| ⟨l⟩ | [l] |  |
| ⟨ll⟩ | [l] |  |
| ⟨m⟩ | [m] |  |
| ⟨mm⟩ | [m] |  |
| ⟨n⟩ | [n] |  |
| ⟨nn⟩ | [n] |  |
| ⟨o⟩ | [ɔ] [o] |  |
| ⟨oeil⟩ | [œj] |  |
| ⟨oeill⟩ | [œj] |  |
| ⟨oeu⟩ | [ø] [œ] | closed syllable [œ] [ø] · default [ø] [œ] · open syllable [ø] [œ] |
| ⟨oi⟩ | [wa] |  |
| ⟨oin⟩ | [wɛ̃] |  |
| ⟨ou⟩ | [u] |  |
| ⟨oui⟩ | [wi] |  |
| ⟨ouil⟩ | [uj] | before vowel [ul] · default [uj] · word final [uj] |
| ⟨ouill⟩ | [uj] |  |
| ⟨oê⟩ | [wa] |  |
| ⟨oî⟩ | [wa] |  |
| ⟨où⟩ | [u] |  |
| ⟨oû⟩ | [u] |  |
| ⟨p⟩ | [p] | default [p] · word final ∅ |
| ⟨ph⟩ | [f] |  |
| ⟨pp⟩ | [p] |  |
| ⟨q⟩ | [k] |  |
| ⟨qu⟩ | [k] |  |
| ⟨r⟩ | [ʁ] | default [ʁ] · word final [ʁ] ∅ |
| ⟨rr⟩ | [ʁ] |  |
| ⟨s⟩ | [s] [z] | default [s] · intervocalic [z] · intervocalic cross word [z] · word final ∅ |
| ⟨sc⟩ | [sk] [s] | before front vowel [s] · default [sk] |
| ⟨sch⟩ | [ʃ] |  |
| ⟨ss⟩ | [s] |  |
| ⟨t⟩ | [t] | default [t] · word final ∅ |
| ⟨th⟩ | [t] |  |
| ⟨tt⟩ | [t] |  |
| ⟨u⟩ | [y] |  |
| ⟨ueil⟩ | [œj] | before vowel [œl] · default [œj] · word final [œj] |
| ⟨ueill⟩ | [œj] |  |
| ⟨ui⟩ | [ɥi] |  |
| ⟨uin⟩ | [ɥɛ̃] |  |
| ⟨v⟩ | [v] |  |
| ⟨w⟩ | [w] [v] |  |
| ⟨x⟩ | [ks] [ɡz] | default [ks] · intervocalic cross word [z] · word final ∅ |
| ⟨y⟩ | [i] [j] |  |
| ⟨z⟩ | [z] |  |
| ⟨à⟩ | [a] |  |
| ⟨â⟩ | [ɑ] |  |
| ⟨æ⟩ | [e] |  |
| ⟨ç⟩ | [s] |  |
| ⟨è⟩ | [ɛ] |  |
| ⟨é⟩ | [e] |  |
| ⟨ê⟩ | [ɛ] |  |
| ⟨ë⟩ | [ɛ] |  |
| ⟨î⟩ | [i] |  |
| ⟨ï⟩ | [i] |  |
| ⟨ô⟩ | [o] |  |
| ⟨ù⟩ | [y] |  |
| ⟨û⟩ | [y] |  |
| ⟨ü⟩ | [y] |  |
| ⟨ÿ⟩ | [i] |  |
| ⟨œ⟩ | [e] [ø] |  |
| ⟨œil⟩ | [œj] |  |
| ⟨œill⟩ | [œj] |  |
| ⟨œu⟩ | [ø] [œ] | closed syllable [œ] [ø] · default [ø] [œ] · open syllable [ø] [œ] |

The spec declares no stress rule.

Whole-word exceptions (194): ⟨affenpinscher⟩ [afənpinʃəʁ], ⟨afrikander⟩ [afʁikɑ̃dɛʁ], ⟨afrikaner⟩ [afʁikanɛʁ], ⟨amer⟩ [amɛʁ], ⟨amers⟩ [amɛʁ], ⟨angledozer⟩ [ɑ̃ɡlədozœʁ], ⟨août⟩ [u], ⟨aster⟩ [astɛʁ], ⟨atlas⟩ [atlas], ⟨autobus⟩ [otobys], ⟨bang⟩ [bɑ̃ɡ], ⟨bangs⟩ [bɑ̃ɡ], ⟨blazer⟩ [blazœʁ], ⟨bloomer⟩ [blumœʁ], ⟨boomer⟩ [bumœʁ], ⟨boomerang⟩ [buməʁɑ̃ɡ], ⟨bus⟩ [bys], ⟨bécher⟩ [beʃɛʁ], ⟨cactus⟩ [kaktys], ⟨campus⟩ [kɑ̃pys], ⟨cancer⟩ [kɑ̃sɛʁ], ⟨cancers⟩ [kɑ̃sɛʁ], ⟨casher⟩ [kaʃɛʁ], ⟨cathéter⟩ [katetɛʁ], ⟨ce⟩ [sə], ⟨ces⟩ [se], ⟨cet⟩ [sɛt], ⟨charter⟩ [ʃaʁtɛʁ], ⟨cher⟩ [ʃɛʁ], ⟨chers⟩ [ʃɛʁ], and 164 more in the spec file.

Grammatical endings: ⟨-cratie⟩ [kʁasi], ⟨-emment⟩ [amɑ̃], ⟨-ent⟩ ∅ ∅, ⟨-er⟩ [e], ⟨-ez⟩ [e], ⟨-stion⟩ [stjɔ̃], ⟨-tial⟩ [sjal], ⟨-tiel⟩ [sjɛl], ⟨-tience⟩ [sjɑ̃s], ⟨-tion⟩ [sjɔ̃].
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 105 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

| Rule | Change | Example | Cited |
|:--|:--|:--|:--|
| `FR_NASAL_BLOCK_PREVOCALIC_AIN` | /ɛ̃/ → [ɛn], before a vowel, spelled ⟨ain⟩ | - | [Fouché 1959](#src-fouche1959), [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_AI_SCHWA_FAIRE` | /ɛ/ → [ə], spelled ⟨ai⟩, after ⟨f⟩, before ⟨s⟩, with more context in the spec | ⟨faisons⟩ [fəzɔ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_AI_FINAL_VELAR` | /ɛ/ → [e], before a word boundary, after [k] [ɡ], spelled ⟨ai⟩ | ⟨quai⟩ [ke] | [Martinon 1913](#src-martinon1913) |
| `FR_AI_FINAL_OPEN` | /ɛ/ → [ɛ], after a consonant, before a word boundary, spelled ⟨ai⟩, with more context in the spec | ⟨vrai⟩ [vʁɛ] | [Martinon 1913](#src-martinon1913) |
| `FR_EMM_INITIAL_NASAL` | /ə/ → [ɑ̃], after a word boundary, spelled ⟨e⟩, before ⟨mm⟩ | ⟨emmener⟩ [ɑ̃məne] | [Martinon 1913](#src-martinon1913) |
| `FR_ENN_INITIAL_NASAL` | /ə/ → [ɑ̃], after a word boundary, spelled ⟨e⟩, before ⟨nn⟩, with more context in the spec | ⟨ennui⟩ [ɑ̃nɥi] | [Martinon 1913](#src-martinon1913) |
| `FR_E_BEFORE_NN_MM` | /ə/ → [ɛ], spelled ⟨e⟩, before ⟨nn⟩ ⟨mm⟩ | ⟨ennemi⟩ [ɛnmi] | [Féry 2001](#src-fery2001), [Martinon 1913](#src-martinon1913) |
| `FR_EN_FINAL_AFTER_Y_E` | /ə/ → [ɛ̃], spelled ⟨e⟩, after ⟨y⟩ ⟨oy⟩ ⟨ay⟩ ⟨ey⟩ ⟨uy⟩ ⟨é⟩, before ⟨n⟩, with more context in the spec | ⟨moyen⟩ [mwajɛ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_EN_FINAL_AFTER_Y_E_PLURAL` | /ə/ → [ɛ̃], spelled ⟨e⟩, after ⟨y⟩ ⟨oy⟩ ⟨ay⟩ ⟨ey⟩ ⟨uy⟩ ⟨é⟩, before ⟨n⟩, with more context in the spec | - | [Martinon 1913](#src-martinon1913) |
| `FR_I_AFTER_CLUSTER` | /j/ → [ij], after [l] [ʁ], spelled ⟨i⟩, with more context in the spec | ⟨oublier⟩ [ublije] | [Martinon 1913](#src-martinon1913) |
| `FR_IEN_AFTER_CLUSTER_BEFORE_T_C` | /jɛ̃/ → [ijɑ̃], after [l] [ʁ], spelled ⟨ien⟩, before ⟨t⟩ ⟨c⟩, with more context in the spec | ⟨client⟩ [klijɑ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_IEN_AFTER_CLUSTER` | /jɛ̃/ → [ijɛ̃], before a word boundary, after [l] [ʁ], spelled ⟨ien⟩, with more context in the spec | ⟨Adrien⟩ [adʁijɛ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_IEN_BEFORE_T_C` | /jɛ̃/ → [jɑ̃], spelled ⟨ien⟩, before ⟨t⟩ ⟨c⟩, with more context in the spec | ⟨science⟩ [sjɑ̃s] | [Martinon 1913](#src-martinon1913) |
| `FR_TIEN_BEFORE_T_C` | /jɛ̃/ → [jɑ̃], spelled ⟨ien⟩, before ⟨t⟩ ⟨c⟩, with more context in the spec | ⟨patient⟩ [pasjɑ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_TI_T_AFTER_S` | /t/ → [t], spelled ⟨t⟩, after ⟨s⟩ ⟨x⟩, before ⟨i⟩ ⟨ien⟩ | ⟨questionner⟩ [kɛstjɔne] | [Martinon 1913](#src-martinon1913) |
| `FR_T_SIBILANT_LEARNED` | /t/ → [s], spelled ⟨t⟩, before ⟨i⟩, with more context in the spec | ⟨ambitieux⟩ [ɑ̃bisjø] | [Martinon 1913](#src-martinon1913) |
| `FR_T_SIBILANT_TIEN` | /t/ → [s], spelled ⟨t⟩, after ⟨a⟩ ⟨o⟩ ⟨i⟩ ⟨ï⟩ ⟨p⟩, before ⟨ien⟩ | ⟨patient⟩ [pasjɑ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_TION_SIBILANT` | /t/ → [s], spelled ⟨t⟩, before ⟨i⟩, with more context in the spec | ⟨national⟩ [nasjɔnal] | [Martinon 1913](#src-martinon1913) |
| `FR_B_DEVOICED_BEFORE_S_T` | /b/ → [p], before [s] [t] [sk], spelled ⟨b⟩, with more context in the spec | ⟨absolument⟩ [apsɔlymɑ̃] | - |
| `FR_B_MUTE_FINAL_MB` | /b/ → ∅, before a word boundary, spelled ⟨b⟩, after ⟨m⟩, with more context in the spec | ⟨plomb⟩ [plɔ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_B_MUTE_FINAL_MB_PLURAL` | /b/ → ∅, spelled ⟨b⟩, after ⟨m⟩, before ⟨s⟩, with more context in the spec | - | [Martinon 1913](#src-martinon1913) |
| `FR_ILL_INITIAL` | /ij/ → [il], after a word boundary, spelled ⟨ill⟩ | ⟨illusion⟩ [ilyzjɔ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_MN_ORAL_A` | /a/ → [a], before ⟨m⟩, with more context in the spec | ⟨amnistie⟩ [amnisti] | [Martinon 1913](#src-martinon1913) |
| `FR_MN_ORAL_E` | /ə/ → [ɛ], before ⟨m⟩, with more context in the spec | ⟨indemne⟩ [ɛ̃dɛmn] | [Martinon 1913](#src-martinon1913) |
| `FR_MN_ORAL_I` | /i/ → [i], before ⟨m⟩, with more context in the spec | ⟨hymne⟩ [imn] | [Martinon 1913](#src-martinon1913) |
| `FR_MN_ORAL_O` | /ɔ/ → [ɔ], before ⟨m⟩, with more context in the spec | ⟨calomnie⟩ [kalɔmni] | [Martinon 1913](#src-martinon1913) |
| `FR_MN_ORAL_U` | /y/ → [ɔ], spelled ⟨u⟩, before ⟨m⟩, with more context in the spec | - | [Martinon 1913](#src-martinon1913) |
| `FR_M_MUTE_OMNE` | /m/ → ∅, spelled ⟨m⟩, after ⟨o⟩, before ⟨n⟩, with more context in the spec | ⟨automne⟩ [otɔn] | [Martinon 1913](#src-martinon1913) |
| `FR_M_KEPT_IN_MN` | /m/ → [m], spelled ⟨m⟩, before ⟨n⟩ | ⟨calomnie⟩ [kalɔmni] | [Martinon 1913](#src-martinon1913) |
| `FR_NH_ORAL_I` | /i/ → [i], spelled ⟨i⟩, before ⟨n⟩, with more context in the spec | ⟨inhabituel⟩ [inabityɛl] | [Martinon 1913](#src-martinon1913) |
| `FR_NH_ORAL_O` | /ɔ/ → [ɔ], spelled ⟨o⟩, before ⟨n⟩, with more context in the spec | ⟨bonheur⟩ [bɔnœʁ] | [Martinon 1913](#src-martinon1913) |
| `FR_NH_KEPT` | /n/ → [n], spelled ⟨n⟩, after ⟨i⟩ ⟨o⟩, before ⟨h⟩, with more context in the spec | - | [Martinon 1913](#src-martinon1913) |
| `FR_S_HARD_AFTER_NASAL` | /z/ → [s], spelled ⟨s⟩, after ⟨ain⟩ ⟨aim⟩ ⟨ein⟩ ⟨ien⟩ ⟨oin⟩ | ⟨ainsi⟩ [ɛ̃si] | [Martinon 1913](#src-martinon1913) |
| `FR_S_VOICED_TRANS` | /s/ → [z], spelled ⟨s⟩, after ⟨n⟩, with more context in the spec | ⟨transition⟩ [tʁɑ̃zisjɔ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_AY_BEFORE_S` | /ɛ/ → [ei], spelled ⟨ay⟩, before ⟨s⟩, with more context in the spec | ⟨paysan⟩ [peizɑ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_OEUFS_CLOSED` | /œ/ → [ø], spelled ⟨œu⟩ ⟨oeu⟩, before ⟨f⟩, with more context in the spec | - | [Martinon 1913](#src-martinon1913) |
| `FR_F_MUTE_OEUFS` | /f/ → ∅, spelled ⟨f⟩, after ⟨œu⟩ ⟨oeu⟩, before ⟨s⟩, with more context in the spec | - | [Martinon 1913](#src-martinon1913) |
| `FR_Y_INITIAL_GLIDE` | /i/ → [j], word-initially, before a vowel, spelled ⟨y⟩ | ⟨yeux⟩ [jø] | [Martinon 1913](#src-martinon1913) |
| `FR_E_CLOSED_LESQUELS` | /ə/ → [e], spelled ⟨e⟩, before ⟨s⟩, with more context in the spec | ⟨lesquels⟩ [lekɛl] | [Martinon 1913](#src-martinon1913) |
| `FR_S_MUTE_LESQUELS` | /s/ → ∅, spelled ⟨s⟩, before ⟨qu⟩ ⟨d⟩, with more context in the spec | - | [Martinon 1913](#src-martinon1913) |
| `FR_X_MUTE_AUXQUELS` | /ks/ → ∅, spelled ⟨x⟩, before ⟨qu⟩, with more context in the spec | ⟨auxquels⟩ [okɛl] | [Martinon 1913](#src-martinon1913) |
| `FR_C_MUTE_SPECT` | /k/ → ∅, spelled ⟨c⟩, before ⟨t⟩, with more context in the spec | ⟨respect⟩ [ʁɛspɛ] | [Martinon 1913](#src-martinon1913) |
| `FR_C_MUTE_SPECT_PLURAL` | /k/ → ∅, spelled ⟨c⟩, before ⟨t⟩, with more context in the spec | - | [Martinon 1913](#src-martinon1913) |
| `FR_CT_FINAL_SOUNDS` | ∅ → [t], word-finally, spelled ⟨t⟩, after ⟨c⟩, with more context in the spec | ⟨contact⟩ [kɔ̃takt] | [Martinon 1913](#src-martinon1913) |
| `FR_NASAL_BLOCK_GEMINATE_AIN` | /ɛ̃/ → [ɛ], spelled ⟨ain⟩, before ⟨n⟩ ⟨m⟩ ⟨nn⟩ ⟨mm⟩ | - | [Fouché 1959](#src-fouche1959), [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_NASAL_BLOCK_PREVOCALIC_AIM` | /ɛ̃/ → [ɛm], before a vowel, spelled ⟨aim⟩ | - | [Fouché 1959](#src-fouche1959), [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_NASAL_BLOCK_GEMINATE_AIM` | /ɛ̃/ → [ɛ], spelled ⟨aim⟩, before ⟨n⟩ ⟨m⟩ ⟨nn⟩ ⟨mm⟩ | - | [Fouché 1959](#src-fouche1959), [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_NASAL_BLOCK_PREVOCALIC_EIN` | /ɛ̃/ → [ɛn], before a vowel, spelled ⟨ein⟩ | - | [Fouché 1959](#src-fouche1959), [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_NASAL_BLOCK_GEMINATE_EIN` | /ɛ̃/ → [ɛ], spelled ⟨ein⟩, before ⟨n⟩ ⟨m⟩ ⟨nn⟩ ⟨mm⟩ | - | [Fouché 1959](#src-fouche1959), [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_NASAL_BLOCK_PREVOCALIC_IEN` | /jɛ̃/ → [jɛn], before a vowel, spelled ⟨ien⟩ | - | [Fouché 1959](#src-fouche1959), [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_NASAL_BLOCK_GEMINATE_IEN` | /jɛ̃/ → [jɛ], spelled ⟨ien⟩, before ⟨n⟩ ⟨m⟩ ⟨nn⟩ ⟨mm⟩ | - | [Fouché 1959](#src-fouche1959), [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_NASAL_BLOCK_PREVOCALIC_OIN` | /wɛ̃/ → [wan], before a vowel, spelled ⟨oin⟩ | ⟨moine⟩ [mwan] | [Fouché 1959](#src-fouche1959), [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_NASAL_BLOCK_GEMINATE_OIN` | /wɛ̃/ → [wɛ], spelled ⟨oin⟩, before ⟨n⟩ ⟨m⟩ ⟨nn⟩ ⟨mm⟩ | - | [Fouché 1959](#src-fouche1959), [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_NASAL_BLOCK_PREVOCALIC_UIN` | /ɥɛ̃/ → [ɥin], before a vowel, spelled ⟨uin⟩ | ⟨ruine⟩ [ʁɥin] | [Fouché 1959](#src-fouche1959), [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_ENT_MUTE_AFTER_AI_OI` | /ə/ → ∅, spelled ⟨e⟩, after ⟨ai⟩ ⟨oi⟩, before ⟨n⟩, with more context in the spec | ⟨parlaient⟩ [paʁlɛ] | [Martinon 1913](#src-martinon1913) |
| `FR_UM_FINAL_LATIN` | /y/ → [ɔ], spelled ⟨u⟩, before ⟨m⟩, with more context in the spec | ⟨forum⟩ [fɔʁɔm] | [Martinon 1913](#src-martinon1913) |
| `FR_UM_FINAL_LATIN_PLURAL` | /y/ → [ɔ], spelled ⟨u⟩, before ⟨m⟩, with more context in the spec | ⟨albums⟩ [albɔm] | [Martinon 1913](#src-martinon1913) |
| `FR_ING_FINAL_ORAL_I` | /i/ → [i], spelled ⟨i⟩, before ⟨n⟩, with more context in the spec | ⟨parking⟩ [paʁkiŋ] | [Fougeron 1993](#src-fougeron_smith1993), [Martinon 1913](#src-martinon1913) |
| `FR_LL_YOD_AFTER_UI` | /l/ → [j], spelled ⟨ll⟩, after ⟨ui⟩ | ⟨juillet⟩ [ʒɥijɛ] | [Martinon 1913](#src-martinon1913) |
| `FR_NASAL_a` | /a/ → [ɑ̃], before a coda nasal | - | [Martinon 1913](#src-martinon1913) |
| `FR_NASAL_ə` | /ə/ → [ɑ̃], before a coda nasal | - | [Martinon 1913](#src-martinon1913) |
| `FR_NASAL_i` | /i/ → [ɛ̃], before a coda nasal | - | [Martinon 1913](#src-martinon1913) |
| `FR_NASAL_ɔ` | /ɔ/ → [ɔ̃], before a coda nasal | - | [Martinon 1913](#src-martinon1913) |
| `FR_NASAL_y` | /y/ → [œ̃], before a coda nasal | - | [Martinon 1913](#src-martinon1913) |
| `FR_UM_FINAL_M` | /m/ → [m], word-finally, after ⟨u⟩ | ⟨album⟩ [albɔm] | [Martinon 1913](#src-martinon1913) |
| `FR_ING_FINAL_VELAR_NASAL` | /n/ → [ŋ], after ⟨i⟩, before ⟨g⟩, with more context in the spec | ⟨parking⟩ [paʁkiŋ] | [Fougeron 1993](#src-fougeron_smith1993), [Martinon 1913](#src-martinon1913) |
| `FR_NASAL_ABSORB` | /n m/ → ∅, in the coda, after a vowel | - | [Martinon 1913](#src-martinon1913) |
| `FR_E_MUTE_AFTER_SOFT_G` | /ə/ → ∅, before a back vowel, spelled ⟨e⟩, after ⟨g⟩ ⟨j⟩ | ⟨mangeait⟩ [mɑ̃ʒɛ] | [Martinon 1913](#src-martinon1913) |
| `FR_IED_CLOSE_MID` | /ə/ → [e], spelled ⟨e⟩, after ⟨i⟩, before ⟨d⟩, with more context in the spec | ⟨pied⟩ [pje] | [Martinon 1913](#src-martinon1913) |
| `FR_IED_CLOSE_MID_PLURAL` | /ə/ → [e], spelled ⟨e⟩, after ⟨i⟩, before ⟨d⟩, with more context in the spec | ⟨pieds⟩ [pje] | [Martinon 1913](#src-martinon1913) |
| `FR_E_RESSUSCITER_RESSUYER` | /ə/ → [e], spelled ⟨e⟩, after ⟨r⟩, before ⟨ss⟩, with more context in the spec | ⟨ressusciter⟩ [ʁesysite] | [Martinon 1913](#src-martinon1913) |
| `FR_E_MUTE_PREFIX_RE_SS` | /ə/ → [ə], spelled ⟨e⟩, after ⟨r⟩, before ⟨ss⟩, with more context in the spec | ⟨ressembler⟩ [ʁəsɑ̃ble] | [Martinon 1913](#src-martinon1913) |
| `FR_E_BEFORE_DOUBLED_NONFINAL` | /ə/ → [e], spelled ⟨e⟩, before ⟨ss⟩ ⟨ll⟩ ⟨tt⟩ ⟨rr⟩ ⟨ff⟩ ⟨pp⟩ ⟨cc⟩, with more context in the spec | ⟨message⟩ [mesaʒ] | [Martinon 1913](#src-martinon1913) |
| `FR_E_BEFORE_DOUBLED_FINAL` | /ə/ → [ɛ], spelled ⟨e⟩, before ⟨ss⟩ ⟨ff⟩ ⟨pp⟩ ⟨cc⟩, with more context in the spec | ⟨messe⟩ [mɛs] | [Martinon 1913](#src-martinon1913) |
| `FR_E_SCHWA_BEFORE_OBSTRUENT_LIQUID` | /ə/ → [ə], before [p] [b] [t] [d] [k] [ɡ] [f] [v], spelled ⟨e⟩, with more context in the spec | - | [Martinon 1913](#src-martinon1913) |
| `FR_E_CLOSED_MULTIGRAPH` | /ə/ → [ɛ], before a consonant cluster, spelled ⟨e⟩ | ⟨Abel⟩ [abɛl] | [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_E_CLOSED_CLUSTER` | /ə/ → [ɛ], before a consonant, spelled ⟨e⟩, with more context in the spec | ⟨Abel⟩ [abɛl] | [Tranel 1987](#src-tranel1987) |
| `FR_E_CLOSED_FINAL` | /ə/ → [ɛ], before a consonant, spelled ⟨e⟩, with more context in the spec | ⟨Abel⟩ [abɛl] | [Tranel 1987](#src-tranel1987) |
| `FR_O_FINAL_OPEN` | /ɔ/ → [o], word-finally, spelled ⟨o⟩ | ⟨mot⟩ [mo] | [Tranel 1987](#src-tranel1987) |
| `FR_O_BEFORE_Z` | /ɔ/ → [o], before [z], spelled ⟨o⟩ | ⟨mot⟩ [mo] | [Tranel 1987](#src-tranel1987) |
| `FR_AU_BEFORE_R` | /o/ → [ɔ], before [ʁ], spelled ⟨au⟩ | ⟨Laure⟩ [lɔʁ] | [Fouché 1959](#src-fouche1959), [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_EU_BEFORE_Z` | /œ/ → [ø], before [z], spelled ⟨eu⟩ | ⟨Deleuze⟩ [dəløz] | [Fouché 1959](#src-fouche1959), [Tranel 1987](#src-tranel1987), [Walker 2001](#src-walker2001) |
| `FR_C_HARD_BEFORE_OEU` | /s/ → [k], spelled ⟨c⟩, before ⟨œu⟩ ⟨oeu⟩ | ⟨cœur⟩ [kœʁ] | [Martinon 1913](#src-martinon1913) |
| `FR_AI_FINAL_CLOSE_MID` | /ɛ/ → [e], before a word boundary, spelled ⟨ai⟩ | ⟨j'ai⟩ [ʒe] | [Fouché 1959](#src-fouche1959), [Walker 2001](#src-walker2001), [Martinon 1913](#src-martinon1913) |
| `FR_E_BEFORE_DOUBLED_CONSONANT` | /ə/ → [ɛ], spelled ⟨e⟩, before ⟨ll⟩ ⟨tt⟩ ⟨rr⟩, with more context in the spec | ⟨elle⟩ [ɛl] | [Féry 2001](#src-fery2001), New et al. 2004 |
| `FR_X_VOICED_INITIAL_EX` | /ks/ → [ɡz], before a vowel, spelled ⟨x⟩, after ⟨e⟩, with more context in the spec | ⟨exemple⟩ [ɛɡzɑ̃pl] | [Martinon 1913](#src-martinon1913) |
| `FR_X_VOICED_INITIAL_EX_H` | /ks/ → [ɡz], spelled ⟨x⟩, after ⟨e⟩, before ⟨h⟩, with more context in the spec | ⟨exhiber⟩ [ɛɡzibe] | [Martinon 1913](#src-martinon1913) |
| `FR_X_VOICED_PREFIXED_EX` | /ks/ → [ɡz], before a vowel, spelled ⟨x⟩, after ⟨e⟩, with more context in the spec | ⟨coexister⟩ [kɔɛɡziste] | [Martinon 1913](#src-martinon1913) |
| `FR_X_Z_ORDINAL` | /ks/ → [z], spelled ⟨x⟩, before ⟨i⟩, with more context in the spec | ⟨deuxième⟩ [døzjɛm] | [Martinon 1913](#src-martinon1913) |
| `FR_G_MUTE_BEFORE_T` | /ɡ/ → ∅, spelled ⟨g⟩, before ⟨t⟩ | ⟨vingt⟩ [vɛ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_G_MUTE_FINAL_AFTER_NASAL` | /ɡ/ → ∅, word-finally, spelled ⟨g⟩, after ⟨n⟩ ⟨ain⟩ ⟨ein⟩ ⟨oin⟩ | ⟨sang⟩ [sɑ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_CH_HARD_BEFORE_SONORANT` | /ʃ/ → [k], before [l] [ʁ] [m] [n], spelled ⟨ch⟩, with more context in the spec | ⟨chrétien⟩ [kʁetjɛ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_CH_HARD_BEFORE_OEU` | /ʃ/ → [k], spelled ⟨ch⟩, before ⟨œu⟩ ⟨oeu⟩ | ⟨chœur⟩ [kœʁ] | [Martinon 1913](#src-martinon1913) |
| `FR_P_MUTE_FINAL_MPT` | /p/ → ∅, spelled ⟨p⟩, after ⟨m⟩, before ⟨t⟩, with more context in the spec | ⟨prompt⟩ [pʁɔ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_P_MUTE_COMPT` | /p/ → ∅, spelled ⟨p⟩, after ⟨m⟩, before ⟨t⟩, with more context in the spec | ⟨compte⟩ [kɔ̃t] | [Martinon 1913](#src-martinon1913) |
| `FR_ING_FINAL_G_MUTE` | /ɡ/ → ∅, before a word boundary, spelled ⟨g⟩, after ⟨n⟩, with more context in the spec | ⟨parking⟩ [paʁkiŋ] | [Fougeron 1993](#src-fougeron_smith1993) |
| `FR_EIL_AFTER_GU` | /ɛj/ → [œj], spelled ⟨eil⟩ ⟨eill⟩, after ⟨gu⟩ | ⟨orgueil⟩ [ɔʁɡœj] | [Martinon 1913](#src-martinon1913) |
| `FR_GU_BEFORE_TREMA_E` | /ɡ/ → [ɡy], spelled ⟨gu⟩, before ⟨ë⟩ | ⟨ambiguë⟩ [ɑ̃biɡy] | [Martinon 1913](#src-martinon1913) |
| `FR_TREMA_E_MUTE_AFTER_GU` | /ɛ/ → ∅, spelled ⟨ë⟩, after ⟨gu⟩ | - | [Martinon 1913](#src-martinon1913) |
| `FR_G_HARD_BEFORE_TREMA_U` | /ʒ/ → [ɡ], spelled ⟨g⟩, before ⟨ü⟩ | ⟨ambigüe⟩ [ɑ̃biɡy] | [Martinon 1913](#src-martinon1913) |
| `FR_C_MUTE_FINAL_AFTER_NASAL` | /k/ → ∅, word-finally, spelled ⟨c⟩, after ⟨n⟩ ⟨ain⟩ ⟨ein⟩ ⟨oin⟩ | ⟨blanc⟩ [blɑ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_X_S_AFTER_OI` | /ks/ → [s], before a vowel, spelled ⟨x⟩, after ⟨oi⟩ | ⟨soixante⟩ [swasɑ̃t] | [Martinon 1913](#src-martinon1913) |
| `FR_NUMERAL_FINAL_X_SOUNDS` | ∅ → [s], spelled ⟨x⟩, in 2 listed words | ⟨six⟩ [sis] | [Martinon 1913](#src-martinon1913) |
| `FR_HUIT_FINAL_T_SOUNDS` | ∅ → [t], spelled ⟨t⟩, in 1 listed words | ⟨huit⟩ [ɥit] | [Martinon 1913](#src-martinon1913) |
| `FR_X_K_BEFORE_SIBILANT` | /ks/ → [k], before [s], spelled ⟨x⟩ | ⟨excès⟩ [ɛksɛ] | [Martinon 1913](#src-martinon1913) |

The spec applies 55 rules across a word boundary. The contexts are regular expressions on the IPA of the two words. A rule may also read the spelling of a word, or its joined spelling, which adds the word before a hyphen.

| Rule | End of word | Start of next word | Change | Example | Cited |
|:--|:--|:--|:--|:--|:--|
| `FR_QUATRE_E_BEFORE_VINGT` | `(ʁ)$`, spelled `^quatre$` | ``, spelled `^vingts?$` | left [ə] | ⟨quatre-vingts⟩ [katʁə vɛ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_NEUF_V_BEFORE_HEURES` | `^nœf$` | `^œʁ$`, spelled `^heures?$` | left [nœv‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_NEUF_V_BEFORE_ANS` | `^nœf$` | `^ɑ̃$`, spelled `^ans$` | left [nœv‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_DIX_Z_BEFORE_HUIT_NEUF` | `^((?:d\|d͡z)[iɪ])s$` | `^(?:ɥit\|nœf\|ɥitjɛm\|nøvjɛm\|nœvjɛm)$` | left [z] | ⟨dix-huitième⟩ [diz ɥitjɛm] | [Martinon 1913](#src-martinon1913) |
| `FR_VINGT_T_BEFORE_UNIT` | `t$\|(?<!t)$`, spelled `^vingt$`, joined `^(?!quatre-vingt$)` | ``, spelled by a long condition | left [t] | ⟨vingt-deux⟩ [vɛ̃t dø] | [Martinon 1913](#src-martinon1913) |
| `FR_VINGT_T_BEFORE_ET_HUIT` | `t$\|(?<!t)$`, spelled `^vingt$`, joined `^(?!quatre-vingt$)` | ``, spelled `^(?:et\|huit\|huitième\|huitièmes)$` | left [t‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_EST_NOUN_AFTER_COMPASS` | `` | `^ɛ$`, joined `^(?:nord\|sud)-est$` | right [ɛst] | - | [Martinon 1913](#src-martinon1913) |
| `FR_EST_NOUN_BEFORE_HYPHEN` | `^ɛ$`, joined `^est$` | ``, joined `^est-(?!(?:ce\|il\|elle\|on\|ils\|elles)$)` | left [ɛst] | ⟨est-allemand⟩ [ɛst aləmɑ̃] | [Martinon 1913](#src-martinon1913) |
| `FR_IENT_MUTE_AFTER_ILS` | ``, joined `^(?:(?:(?:lors\|puis\|quoi)?qu['’])?(?:ils\|elles)\|s['’]ils)$` | `i?j(?:ɛ̃\|ẽ\|ẽ\|ɑ̃\|ã\|ã)$`, spelled `ient$` | right [i] | - | [Martinon 1913](#src-martinon1913) |
| `FR_TIONS_VERB_AFTER_NOUS` | ``, joined `^nous$` | `sj(?=(?:ɔ̃\|õ\|õ\|ɔŋ)$)`, spelled `^(?!(?:ini\|balbu)tions$).*tions$` | right [tj] | - | [Martinon 1913](#src-martinon1913) |
| `FR_ENT_MUTE_AFTER_ILS` | ``, joined `^(?:(?:(?:lors\|puis\|quoi)?qu['’])?(?:ils\|elles)\|s['’]ils)$` | `(?:ɑ̃\|ã\|ã)$`, spelled `ent$` | right ∅ | ⟨ils parlent⟩ [il paʁl] | [Martinon 1913](#src-martinon1913) |
| `FR_IENT_LIAISON_INVERSION` | `i?j(?:ɛ̃\|ẽ\|ẽ\|ɑ̃\|ã\|ã)$`, spelled `ient$` | ``, spelled `^(?:ils\|elles)$`, joined `-` | left [it‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_ENT_LIAISON_INVERSION` | `t?(?:ɑ̃\|ã\|ã)$\|t$\|(?<![t̃ã])$`, spelled `ent$` | ``, spelled `^(?:ils\|elles)$`, joined `-` | left [t‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_T_INVERSION` | `$`, spelled `[td]$` | ``, spelled `^(?:il\|ils\|elle\|elles\|on\|en)$`, joined `-(?!en$)\|(?:^\|-)t-en$` | left [t‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_Z_BEFORE_Y_EN` | `$`, spelled `[sxz]$` | ``, spelled `^(?:y\|en)$`, joined `-` | left [z‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_T_EST_ONZE` | `$`, joined `^(?:[cn]['’])?est$` | ``, spelled `^onze$` | left [t‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_TOUS_DETERMINER` | `^tus$`, joined `^tous$` | ``, joined `^(?:les\|[mtscd]es\|[nv]os\|leurs\|ceux\|deux\|trois\|quatre)$` | left [tu] | ⟨tous les jours⟩ [tu le ʒuʁ] | [Martinon 1913](#src-martinon1913) |
| `FR_TOUS_EN_TOUS_CAS` | `^tus$`, joined `^tous$` | ``, joined `^cas$` | left [tu] | ⟨en tous cas⟩ [ɑ̃ tu ka] | - |
| `FR_H_ASPIRE_BLOCKS_LINK` | `^((?:s\|d\|d͡z)[iɪ])s$\|^(ɥ[iɪ])t$\|$` | ``, spelled by a long condition | left ∅ | ⟨les héros⟩ [le eʁo] | [Tranel 1995](#src-tranel1995), [Martinon 1913](#src-martinon1913), [La prononciation 2026](#src-oqlf_h_aspire) |
| `FR_LINK_BLOCKED_BEFORE_ONZE_OUI` | `^((?:s\|d\|d͡z)[iɪ])s$\|^(ɥ[iɪ])t$\|$` | ``, spelled `^(?:onz\|uhlan\|y(?!eux$)[aeiouéèêëàâîïôû]\|w)` | left ∅ | ⟨les onze⟩ [le ɔ̃z] | [Martinon 1913](#src-martinon1913) |
| `FR_LINK_BLOCKED_BEFORE_HUIT_OUI` | `$` | ``, spelled by a long condition | left ∅ | ⟨les huit⟩ [le ɥit] | [Martinon 1913](#src-martinon1913) |
| `FR_NUMERAL_MUTE_BEFORE_CONSONANT` | `^((?:s\|d\|d͡z)[iɪ])s$` | `^(?!(?:ʒɑ̃vje\|fevʁi?je\|maʁs\|me\|sɛptɑ̃bʁ\|nɔvɑ̃bʁ\|desɑ̃bʁ\|ʒɥ(?:ɛ̃\|ijɛ)\|sɛt\|də\|dy\|de\|puʁ\|paʁ\|syʁ\|kɔ̃tʁ\|ʃe\|pɑ̃dɑ̃\|səlɔ̃\|dəvɑ̃\|deʁjɛʁ\|dɛʁjɛʁ\|dəpɥi\|paʁmi\|dyʁɑ̃\|malɡʁe\|mwɛ̃\|plys?\|lə\|la\|le\|sə\|se\|te\|mɛ\|ni\|dɔ̃k\|nu\|vu\|ʒə\|kə\|ki\|nə)$)[pbtdkɡfvszʃʒmnɲlʁ]` | left ∅ | - | [Martinon 1913](#src-martinon1913) |
| `FR_HUIT_MUTE_BEFORE_CONSONANT` | `^(ɥ[iɪ])t$` | `^(?!(?:ʒɑ̃vje\|fevʁi?je\|maʁs\|me\|sɛptɑ̃bʁ\|nɔvɑ̃bʁ\|desɑ̃bʁ\|ʒɥ(?:ɛ̃\|ijɛ)\|sɛt\|də\|dy\|de\|puʁ\|paʁ\|syʁ\|kɔ̃tʁ\|ʃe\|pɑ̃dɑ̃\|səlɔ̃\|dəvɑ̃\|deʁjɛʁ\|dɛʁjɛʁ\|dəpɥi\|paʁmi\|dyʁɑ̃\|malɡʁe\|mwɛ̃\|plys?\|lə\|la\|le\|sə\|se\|te\|mɛ\|ni\|dɔ̃k\|nu\|vu\|ʒə\|kə\|ki\|nə)$)[pbtdkɡfvszʃʒmnɲlʁ]` | left ∅ | - | [Martinon 1913](#src-martinon1913) |
| `FR_NUMERAL_Z_BEFORE_VOWEL` | `^((?:s\|d\|d͡z)[iɪ])s$` | `^(?!(?:avʁil\|au\|ut\|u\|ɔktɔbʁ\|e\|a)$)[jaeiouyøœəɛɔɑãɛ̃ɔ̃œ̃]`, spelled `^(?!(?:en\|ou\|au\|aux\|avec\|après\|entre\|envers\|y\|à\|et)$)` | left [z‿] | - | [Martinon 1913](#src-martinon1913), [Prononciation de 2026](#src-oqlf_six_dix) |
| `FR_LIAISON_Z_PLUS_EN_PLUS` | `$`, joined `^(?:plus\|moins\|mieux)$` | ``, spelled `^en$` | left [z‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_T_PETIT_A_PETIT` | `$`, joined `^petit$` | ``, joined `^à$` | left [t‿] | - | - |
| `FR_LIAISON_T_COMMENT_ALLEZ` | `$`, joined `^comment$` | ``, spelled `^allez$` | left [t‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_N_RIEN_BIEN_A` | `$`, joined `^(?:rien\|bien)$` | ``, joined `^(?:à\|en)$` | left [n‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_COMPOUND_T` | `(?<![pbtdkɡfvszʃʒmnɲŋlʁr])$` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, joined `[td]-(?:à\|aux?)$` | left [t‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_NO_LIAISON_BEFORE_FUNCTION_WORD` | `$`, joined by a long condition | ``, joined by a long condition | left ∅ | - | [Martinon 1913](#src-martinon1913) |
| `FR_NO_LIAISON_ADJECTIVE_ADVERB` | `$`, joined `^(?:grand\|petit\|saint\|second\|long\|premier\|dernier\|bon)$` | ``, joined `^(?:aussi\|encore\|alors\|ici\|assez)$` | left ∅ | - | [Martinon 1913](#src-martinon1913) |
| `FR_NO_LIAISON_NEGATIVE_PLUS` | `$`, joined `^plus$` | ``, spelled by a long condition | left ∅ | ⟨plus attendre⟩ [ply atɑ̃dʁ] | - |
| `FR_LIAISON_Z_DETERMINER` | `$`, joined by a long condition | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, spelled `^(?!(?:et\|ou\|un\|une)$)` | left [z‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_Z_PREPOSITION` | `$`, joined `^(?:chez\|dans\|dès\|sans\|sous\|très)$` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, spelled `^(?!(?:et\|ou)$)` | left [z‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_Z_INDEFINITE` | `$`, joined `^(?:plusieurs\|certains\|certaines)$` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, spelled by a long condition | left [z‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_Z_QUANTITY` | `$`, joined `^(?:plus\|moins)$` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]` | left [z‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_Z_NUMERAL` | `$`, spelled `^(?:deux\|trois\|vingts\|cents)$` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, spelled `^(?!(?:et\|ou\|avril\|août\|octobre)$)` | left [z‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_Z_PRONOUN` | `$`, joined by a long condition | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, spelled `^(?!(?:et\|ou\|à\|aussi\|avec\|il\|elle\|on\|ils\|elles)$)` | left [z‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_T_PROCLITIC` | `$`, joined by a long condition | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, spelled `^(?!(?:et\|ou)$)` | left [t‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_T_IMPERFECT` | `$`, joined by a long condition | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, spelled `^(?!(?:et\|ou)$)` | left [t‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_T_GRAND` | `$`, joined `^(?:grand\|petit\|saint\|second)$` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]` | left [t‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_T_NUMERAL` | `t$\|(?<!t)$`, spelled `^(?:vingt\|cent)$`, joined `^(?!quatre-vingt$)` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, spelled `^(?!(?:et\|ou\|un\|une\|avril\|août\|octobre)$)` | left [t‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_G_LONG` | `$`, joined `^long$` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]` | left [ɡ‿] | - | - |
| `FR_LIAISON_N_BON` | `(?:ɔ̃\|õ\|õ)$`, joined `^bon$` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]` | left [ɔn‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_N_ARTICLE` | `$`, spelled `^(?:(?:d['’]\|qu['’])?(?:un\|aucun)\|mon\|ton\|son)$` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, spelled `^(?!(?:et\|ou\|avril\|août\|octobre)$)` | left [n‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_N_PRONOUN` | `$`, joined `^(?:(?:[jmtsnl]['’]\|qu['’])?(?:en\|on))$` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, spelled `^(?!(?:et\|ou)$)` | left [n‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_N_ADVERB` | `$`, joined `^(?:rien\|bien)$` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, spelled `^(?!(?:ici\|aujourd['’]hui)$)` | left [n‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_N_COMBIEN` | `$`, joined `^combien$` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, spelled `^(?!(?:ici\|aujourd['’]hui)$)` | left [n‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_R_PREMIER` | `je$`, spelled `^(?:premier\|dernier)$` | `^[aeiouyøœəɛɔɑɪʏʊjwɥãẽõ]`, spelled `^(?!(?:avril\|août\|octobre)$)` | left [jɛʁ‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_Z` | `z$` | `^[aeiouyøœəɛɔɑãɛ̃ɔ̃œ̃]` | left [z‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_T` | `t$` | `^[aeiouyøœəɛɔɑãɛ̃ɔ̃œ̃]` | left [t‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_N` | `n$` | `^[aeiouyøœəɛɔɑãɛ̃ɔ̃œ̃]` | left [n‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_R` | `ʁ$` | `^[aeiouyøœəɛɔɑãɛ̃ɔ̃œ̃]` | left [ʁ‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_LIAISON_P` | `p$` | `^[aeiouyøœəɛɔɑãɛ̃ɔ̃œ̃]` | left [p‿] | - | [Martinon 1913](#src-martinon1913) |
| `FR_ENCHAÎNEMENT` | `([bdɡvzʒ])$` | `^[aeiouyøœəɛɔɑãɛ̃ɔ̃œ̃]` | left [‿] | - | [Martinon 1913](#src-martinon1913) |
<!-- atlas:rules end -->

<!-- atlas:examples begin words="Abel|Algérie|amateur|bon|botte|boulanger|brun|chienne|Deleuze|dinosaure|été|parlent|ennemi|cœur" -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "fr-FR")`. They are engine output, not reference transcriptions.

| Spelling | Engine output |
|:--|:--|
| Abel | [abɛl] |
| Algérie | [alʒeʁi] |
| amateur | [amatœʁ] |
| bon | [bɔ̃] |
| botte | [bɔt] |
| boulanger | [bulɑ̃ʒe] |
| brun | [bʁœ̃] |
| chienne | [ʃjɛn] |
| Deleuze | [dəløz] |
| dinosaure | [dinozɔʁ] |
| été | [ete] |
| parlent | [paʁlɑ̃] |
| ennemi | [ɛnəmi] |
| cœur | [kœʁ] |
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

No downstream repository of the TigreGotico organisation covers this spec. The [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons) package ships no lexicon for it.
<!-- atlas:related end -->

---
[← Franco-Provençal](frp.md) · [Home](../index.md) · [Friulian →](fur.md)
