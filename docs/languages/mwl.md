# Mirandese (`mwl`)

<!-- agent-hint
covers: what the `mwl` spec holds: its place in the family tree, its sources and scores, its sounds, its spelling rules and transcribed examples
source: `orthography2ipa/data/mwl.json`, `benchmarks/results.json`, `scripts/atlas_snapshot.json`
generated: partly. `scripts/gen_language_atlas.py` writes this hint and the blocks between the `atlas:` markers. Edit the generator for those, and the page for the prose between them
verify: `PYTHONPATH=$PWD python scripts/gen_language_atlas.py --check`
see: `docs/languages/a-z.md`, `docs/specs/quality_tiers.md`, `orthography2ipa/data/SCHEMA.md`
-->

<!-- atlas:summary begin -->
Mirandese is an Asturleonese language, written in the Latin script. Glottolog places it in Portugal and Spain. The `mwl` spec is at the research tier. It cites 9 sources and has 3 scored datasets.
<!-- atlas:summary end -->

<!-- atlas:header begin -->
| Field | Value |
|:--|:--|
| Code | `mwl` |
| ISO 639-3 | [mwl](https://iso639-3.sil.org/code/mwl), Mirandese |
| Glottolog | [mira1251](https://glottolog.org/resource/languoid/id/mira1251), Mirandese |
| Wikidata | [Q13330](https://www.wikidata.org/wiki/Q13330) |
| Wikipedia | [Mirandese](https://en.wikipedia.org/wiki/Mirandese) |
| Family | [Indo-European](by-family.md#indo-european) > [Italic > Romance > Ibero-Romance > Asturleonese](by-family.md#indo-european--italic--romance--ibero-romance--asturleonese) |
| Region | [Eurasia](by-region.md#eurasia) > [Portugal](by-region.md#portugal), [Spain](by-region.md#spain) |
| Script | [Latin](by-script.md#latin) (alphabet) |
| Tier | [research](../specs/quality_tiers.md#research) |
| Attested | from 1400, living |
| Ancestor | [Medieval Asturian-Leonese of Portugal](https://tigregotico.github.io/orthography2ipa/#ast-PT-x-medieval) `ast-PT-x-medieval` |
| Child lects | 2, see [Related lects](#related-lects) |
| Explorer | [`mwl` in the data explorer](https://tigregotico.github.io/orthography2ipa/#mwl) |
| Spec file | [`mwl.json`](../../orthography2ipa/data/mwl.json) |
<!-- atlas:header end -->

## Overview

Mirandese (*mirandés*, *lhéngua mirandesa*) is an Asturleonese language of the municipality of Miranda do Douro, in north-eastern Portugal. Portugal has recognised it as a co-official regional language since 1999. It is not a dialect of Portuguese. Its parent in this library is `ast-PT-x-medieval` (Medieval Asturian-Leonese of Portugal), and its features are West Iberian and Leonese, not Portuguese allophony. Modern Mirandese does carry a heavy Portuguese adstrate from schooling and administration, which shows mostly in the reduction of unstressed vowels. The spec `ancestors` list `pt-PT-x-medieval` and `ast-x-sanabria` as adstrates.

Every transcription on this page is real output of `orthography2ipa.transcribe(text, code)`, for the code of its section. Forms in italics are quoted from a source or from the gold.

| Code | Name | Sub-dialect |
|:--|:--|:--|
| `mwl` | Mirandese (Central) | Central, the normal speech |
| `mwl-x-sendim` | Sendinês | Southern (Vila de Sendim) |
| `mwl-x-ifanes` | Ifanês | Northern or Raiano (the border) |

The three sub-dialects are the classical division of Vasconcelos (1900). The Central norm is the base of the orthography. The Northern or Raiano speech belongs to the border of the plateau, and Sendinês to Vila de Sendim.

`mwl` follows Leite de Vasconcelos, *Estudos de Philologia Mirandesa* I (1900, EPM), the first phonetic description of the language. Where later sources disagree with him, the spec `notes` quote both sides with their pages. The later reading stays in the lattice as a lower-ranked candidate.

## The sibilant system

Mirandese keeps the medieval Ibero-Romance sibilants that standard Portuguese and Spanish merged. The spec models a contrast of four sibilants and more:

| Spelling | Phoneme | Description |
|:--|:--|:--|
| ⟨s⟩, ⟨ss⟩ | /s̺/ | voiceless apico-alveolar fricative |
| ⟨s⟩ between vowels or before a voiced consonant | /z̺/ | voiced apico-alveolar |
| ⟨c⟩ before ⟨e i⟩, ⟨ç⟩ | /s̻/ | voiceless predorsal (laminal) dental fricative |
| ⟨z⟩, word-final ⟨ç⟩ before a voiced consonant | /z̻/ | voiced predorsal (laminal) dental |
| ⟨x⟩ | /ʃ/ | voiceless postalveolar |
| ⟨j⟩, ⟨g⟩ before ⟨e i⟩ | /ʒ/ | voiced postalveolar |
| ⟨ch⟩ | /t͡ʃ/ | voiceless postalveolar affricate, which modern European Portuguese changed to /ʃ/ |

The key opposition is apical ⟨s ss⟩ against predorsal ⟨c ç z⟩. The spec marks both series: the apical series with the IPA retracted diacritic (`s̺`, `z̺`) and the predorsal series with the laminal diacritic (`s̻`, `z̻`). The Convenção prints the predorsal series as plain [z] and marks only the apical series with the diacritic (*coser* [kuz̺er], *cozer* [kuzer]). This spec follows the description of the Convenção and not its notation: a plain `s` or `z` would read as apical in a feature system, so both series are marked and the contrast stays visible to a feature-based reader. The Convenção (PDF p. 16) says that ⟨s ss⟩ are apical sibilants, pronounced *"com a ponta da língua aproximada dos alvéolos"*, and that they differ from the predorsal sibilants, pronounced *"com o dorso da língua contra os dentes"*, which are written ⟨ç⟩ and ⟨z⟩. The expert gold `TigreGotico/mirandese_g2p` writes the predorsal series as plain `s` and `z`; that is a difference of notation. Vasconcelos (EPM I §13, pp. 189-190) gives ⟨c⟩, ⟨ç⟩ and ⟨z⟩ *"o valor do ç do Porto"*, a slightly more forward variant of the linguo-dental sibilant of Lisbon. The letter ⟨ç⟩ is a fricative, not the Asturian affricate /t͡s/. It also occurs at the end of a word (*rapaç*, *lhuç*), where Portuguese writes ⟨-z⟩.

The apical ⟨s⟩ voices to [z̺] before a voiced consonant, inside a word and across words: `asno` [ˈaz̺nu], `mesmo` [ˈmez̺mu], `ls nius` [ɫz̺ ˈnjus̺]. A word-final ⟨ç⟩ is [z̻] before a voiced consonant in the next word: `lhuç del cielo` [ˈʎuz̻ ðɨɫ ˈs̻jelu]. Before a voiceless consonant, a vowel or a pause, both stay voiceless. Vasconcelos (EPM I §13, p. 190) gives the voiced apical *"final de palavra antes de consoante sonora"*. He writes that the voiced dorsal *"em fim de palavra só póde ouvir-se quando a palavra seguinte começa por consoante sonora"*.

The letter ⟨j⟩ is always /ʒ/, as in West Iberian, never the Asturian palatal. The letter ⟨y⟩ is the glide [j] (`you` [ˈjow], `yá` [ˈja]). The alphabet table of the Convenção prints *"Y, y [j] yê, you, yá, yêuga, yêrba"*, and the native-speaker word list `mirandese_g2p` writes [j] in its three words with ⟨y⟩. Vasconcelos (p. 191) describes the sound *"Como o y castelhano normal em yo"*, the palatal [ʝ], and the spec keeps it as the second candidate. He gives it as *"Inicial ou medial"*, so a word-final ⟨y⟩ is the glide in the two descriptions (`rey` [ˈrej]). The verb form `ye` is [ˈje]: the Convenção says *"O ditongo [je] escreve-se yê na 3ª pessoa do singular do presente do indicativo do verbo ser"*, and texts also write the word with no accent mark.

## Leonese features

Initial ⟨l⟩ is [l]. A written initial ⟨l⟩ is plain /l/ (`lindo` [ˈlĩndu], `litro` [ˈlitɾu]). Vasconcelos (EPM I §13, p. 188) gives *lĩ-ndo* with [l] and describes l as *"Como em português na palavra lapa"*. The Latin initial L that became [ʎ] is written ⟨lh⟩ (§111, p. 259).

The letter ⟨v⟩ is ⟨b⟩. Vasconcelos writes *"Na pronúncia normal mirandesa não existe differença entre b e v"* (§14, p. 193): `vaca` [ˈbakɐ], `uva` [ˈuβɐ], `envidar` [ɨ̃biˈðaɾ]. The letter ⟨ê⟩ is [e] (Convenção, letter table E): `yê` [ˈje], `yêrba` [ˈjeɾβɐ]. The digraphs ⟨lh⟩ and ⟨nh⟩ are /ʎ/ and /ɲ/ in all positions.

### Leonese diphthongs

Latin short Ĕ gives ⟨iê ie⟩ [je], and Latin short Ŏ gives ⟨uô uo⟩ [wo]: `tierra` [ˈtjerɐ], `puorta` [ˈpwoɾtɐ]. The spelling with the circumflex and the spelling with no accent have the same value.

These are the values of the Convenção. Its table of letters and sounds gives the *i* of *tiêrra* as [j], the *ê* of *abiêspra* as [e], the *u* of *puôrta* as [w] and its *o* as [o]. The word list `mirandese_g2p` writes [je] in 8 words and [wo] in 6.

Vasconcelos writes the nuclei ẹ̌ and ọ̌ (§2, pp. 173 and 177). He puts ẹ̌ between the *i* of Portuguese *viu* and the *ê* of *cêrca*, close to the *i* of English *fill*. He describes ọ̌ as *"muito semelhante ao u do inglês full, butcher"*. He writes that the diphthong [wo] *"não é normal na falla mirandesa"*, and that it *"só se ouve em emphase ou voz pausada"* (p. 182, Obs. 2). Footnote 13 of the Convenção says that in Duas Igrejas and Constantim *"[wo] é esporádico"*, which agrees with him.

In `mwl`, his [jɪ] and [ʊ] are the second candidates, so they stay in the beam for a downstream rescorer. A final unstressed ⟨-uo⟩ after a written accent is two vowels: `mútuo` [ˈmutuu].

### Other vowels

The accented ⟨é ó⟩ are the open [ɛ ɔ]: `pé` [ˈpɛ], `més` [ˈmɛs̺], `abó` [ɐˈβɔ], `chapéu` [tʃɐˈpɛw]. The Convenção reads the acute accent as a *"qualidade relativamente aberta"*, and its table lists *sé, précio, més, mirandés* under [ɛ] and *abó* under [ɔ]. Two footnotes of the table say that these two sounds have a *"timbre intermédio, variável"* between the open and the close vowel. The word list `mirandese_g2p` writes the open vowel in 6 of its 8 words with ⟨é⟩ or ⟨ó⟩.

Vasconcelos writes that the Portuguese open vowels *"não existem na pronúncia normal mirandesa"* (§22, p. 198), and his [e o] are the second candidates of ⟨é ó⟩. A stressed ⟨e⟩ or ⟨o⟩ with no accent mark is [e] or [o], because the spelling does not show its height.

An unstressed ⟨a⟩ is the open [a] before an ⟨l⟩ of the same syllable: `salmuira` [s̺aɫˈmujɾɐ]. The Convenção (letter A) says that ⟨a⟩ has the open value *"em algumas sílabas átonas, como as que terminam em -l (salmuira)"*.

The digraph ⟨ou⟩ is [ow]: `touro` [ˈtowɾu], `sou` [ˈs̺ow]. The word list `mirandese_g2p` writes [ow] in its 14 words with ⟨ou⟩, and Guedes de Oliveira, Veloso and Fernández Rei (2022) give *"Diphthongization of [o] > [ow]"* (`oubrigar`). Vasconcelos writes the diphthong *öu*, with a base vowel that he compares to the *o* of English *go*, *no* (§2, p. 174); [ɵw] is the second candidate.

A final ⟨-on⟩ is the nasal vowel [õ]: `coraçon` [kuɾɐˈsõ], `son` [ˈs̺õ]. The Convenção says *"Em fim de palavra adopta-se a escrita Vogal + n (coraçon, melon, freijon)"*, and its alphabet table gives a final ⟨n⟩ as the mark of the nasal vowel before it. The word list `mirandese_g2p` writes [õ] in its three words in ⟨-on⟩. The nasal diphthong [ɵ̃w̃] is the second candidate: Vasconcelos gives Latin -ONE as *-öũ* (§110, p. 257, *perdigöũ*), with the base vowel *ö* of his diphthong *öu*. Guedes de Oliveira, Veloso and Fernández Rei (2022) transcribe `coraçon` as [kurɐsõw̃]; that reading is not a candidate, because no gold set holds it for a final ⟨-on⟩. Vasconcelos gives *non* as *nó* (`non` [ˈno]).

A final ⟨-ie⟩ or ⟨-ue⟩ has two syllables: *"Não são ditongos propriamente ditos, mas verdadeiros dissyllabos"* (§11, p. 185). So `tie` is [ˈtɪə], `tue` is [ˈtʊə] and `rue` is [ˈrʊə]. The stress falls on the *i* or *u*, and the vowels before it reduce like any pretonic vowel (p. 200): `fazie` [fɐˈzɪə], `tenie` [tɨˈnɪə]. A written accent keeps its place (`série` [ˈs̺eɾɪə]).

The one-syllable *pie* keeps the diphthong of Latin Ĕ (*pi̊ẹ̌*, §50, p. 219): `pie` [ˈpje]. The Convenção (footnote 19) lists four forms for the same syllable. They are the hiatus [íe] (Duas Igrejas), the diphthong [je] (Malhadas), and the monophthongs [e] (Ifanes) and [i] (Sendim). The spec does not split the ending ⟨-ien⟩ in `mwl`. The words *bien* and the verb ending of *fugien* have the same spelling, and no rule can tell them apart.

A velar nasal [ŋ] stands between a nasal vowel and a vowel, inside a word and across words (§13, p. 192: *ũŋa*, *bĩẹ̌̃ ŋ alto*): `ũa` [ˈũŋɐ], `bien alto` [ˈbjẽ ˈŋaɫtu]. The modern sources limit [ŋ] to a stressed nasal *u* before a vowel: Ferreira et al. (2014, §2) and the Convenção (*"Representação da nasalidade"*). The Convenção also allows a hiatus with no [ŋ]. The spec follows Vasconcelos.

The spec keeps the intervocalic /l/ and /n/ that it inherits from its parent. This retention is the defining Leonese trait that separates the group from Portuguese.

### The ⟨Vnh⟩ trigraphs

The digraphs ⟨an en in on un⟩ are nasal vowels. A greedy tokenizer would therefore read `danho` as ⟨an⟩ plus ⟨ho⟩ and lose the /ɲ/. So the spec lists the trigraphs ⟨anh enh inh onh unh⟩ as an oral vowel plus /ɲ/: `danho` [ˈdaɲu], `canhona` [kɐˈɲonɐ].

## Vowels, nasality and stress

The Portuguese adstrate shows in the reduction of unstressed vowels. Unstressed /a/ gives [ɐ], a pretonic or final /e/ gives [ɨ], and unstressed /o/ gives [u] (`abandono` [ɐβɐ̃ˈdonu]). The nasal-vowel digraphs give /ɐ̃ ẽ ĩ õ ũ/ before a consonant or at a word boundary. Before a vowel they are an oral vowel plus /n/. Before a stop the vowel is nasal and no nasal consonant follows it (see [Allophony](#allophony)).

Stress follows the Convenção (§ *Acento*). It falls on the penult by default. The endings `-r -l -z -ç -in -un -on -is -us -ns -ão -ie -ien -i -u` attract it to the last syllable, and any written accent overrides both. The endings ⟨-i⟩ and ⟨-u⟩ include the falling diphthongs: rule 2.1.1 of the Convenção lists, among the oxytones that need no accent mark, the words *"que terminam em i, u (incluindo os ditongos decrescentes ai, ei, iu, ui) seguidas ou não de -s (oubi, oubis; peru, perus; andai, andais; cantei; riu, rius, niu, nius, morriu, fui)"*. So `falou` is [fɐˈlow], `cantei` is [kɐ̃nˈtej], `comi` is [kuˈmi] and `eiqui` is [ejˈki]. A final ⟨-ien⟩ is stressed the same way (`tamien` [tɐˈmjɪ̃]). A paroxytone in ⟨-n⟩ has an acute accent in the norm (rule 2.2.2: `cánten`, `póngan`, `ampeçórun`), but texts often write the third person plural with no accent mark, so an unmarked ⟨-an⟩ or ⟨-en⟩ stays paroxytone (`cantan` [ˈkɐ̃ntɐ̃]).

The function words with no stress of their own are in `stress.cliticless_words`, and the stress notes of the spec give a source for each. The main source is the list of Amadeu Ferreira's *Gramática mirandesa* (lesson "Ls assentos an mirandés (1)", 3.1) of the monosyllables that are not stressed: *a, la(s), na(s), pa, pra; çque, de, le(s), me, ne, que, se, te, zde; bos, lo(s), mos, no(s)*. The degree adverb `mui` occurs only before an adjective or an adverb and is unstressed (`stá mui buôno` [ˈs̺ta muj ˈβwonu]). Three words have a separate spelling at a pause, which is stressed: `que` / `quei`, `porque` / `porquei` (Leite de Vasconcellos 1900, vol. I, pp. 363 and 454) and `nun` / `nó` (Convenção, PDF p. 29: *"De negação: nun, nó (em pausa)"*). The spec reads one stress for each spelling. It cannot separate the uses of `cumo`, `del`, `cul`, `mi` and `quien`, which are unstressed before a word and stressed in a question, after a preposition, or at a pause.

A vowel sequence is one syllable when the Convenção lists it as a diphthong (§ *Grafia dos ditongos*): the falling *ai, au, ei, éu, eu, oi, ói, ou, ui, iu* and the rising ⟨iê⟩ and ⟨uô⟩. A falling diphthong before a vowel keeps its syllable, so `meia` is [ˈmejɐ], `praia` is [ˈpɾajɐ] and `camboio` is [kɐ̃ˈboju]; the native word list has `maias` [ˈmajɐs̺]. A final ⟨iu⟩ after a vowel is the stressed diphthong (`caiu` [kɐˈiw]). A sequence that is not in the list is a hiatus (`poeta` [puˈetɐ]), and so is a vowel with a written accent after another vowel (`caídos` [kɐˈiðus̺], `paíç` [pɐˈis]). The circumflex marks the stressed syllable as the acute does (`defrência` [dɨˈfɾẽsjɐ]). An unstressed final ⟨ia⟩ or ⟨io⟩ counts as two syllables for the accent rules: rule 2.3.1 gives an accent to *"todas as palavras esdrúxulas e pseudo esdrúxulas (próssimo, Márcio, própio, notícia, defrência, óndia, fácele, carátele)"*. The readings are [jɐ] and [iu] (`notícia` [nuˈtisjɐ], `Márcio` [ˈmaɾsiu]), after the word list (`bergáncia` [bɨɾˈɣɐ̃sjɐ], `brício` [ˈbɾisiʉ]). The article ⟨ũa⟩ and its compounds have the same reading when a text writes them with no tilde (`ua`, `algua`, `nua`, `dua`), which the Convenção permits.

The Convenção names two more rising diphthongs: *"há também os ditongos crescentes ua (qual, quarto, guapa) e ia"*. Its three examples of ⟨ua⟩ have ⟨qu⟩ or ⟨gu⟩, where the ⟨u⟩ belongs to the consonant letters: `qual` [ˈkwaɫ], `guapa` [ˈɡwapɐ]. After another consonant, a final ⟨ua⟩ with no accent mark counts as two syllables, as a final ⟨ia⟩ does, and the stress is on the ⟨u⟩: `atua` [ɐˈtuɐ], `situa` [s̺iˈtuɐ]. A final ⟨ua⟩ after a written accent is [wɐ]: `státua` [ˈs̺tatwɐ], `tábua` [ˈtaβwɐ]. Rule 2.3.1 lists no word in ⟨ua⟩, and the five spellings are those of the Mirandese Wikipedia. The same holds before a final ⟨s⟩ or ⟨n⟩, as in the forms of one verb: `atuas` [ɐˈtuɐs̺], `atuan` [ɐˈtuɐ̃]. The final ⟨n⟩ is the nasality of the vowel, as in `cantan` [ˈkɐ̃tɐ̃], and a final ⟨-ian⟩ has it too: `fian` [ˈfiɐ̃], `cámbian` [ˈkɐ̃bjɐ̃]. Away from the end of the word the ⟨u⟩ is the glide: `Juana` [ˈʒwanɐ], `atual` [ɐˈtwaɫ]. The name `Juan` has the letters of a verb form in ⟨-uan⟩, and no cited source prints its syllables; the spec reads it by the rule, [ˈʒuɐ̃].

A rising letter pair before a falling diphthong is one syllable: `criou` [ˈkɾjow], `criei` [ˈkɾjej], `nueira` [ˈnwejɾɐ], `biaige` [ˈbjajʒɨ]. No cited source prints a word of these shapes. The reading joins the glide that the letter table gives ⟨i u⟩ before a vowel with the falling diphthong of the list. The reading with a full vowel is the second candidate.

The spec writes /u/ as [u] and a final ⟨e⟩ as [ɨ], after the published description of the central variety. Vasconcelos worked from the speech of Duas Igrejas. His letter table (EPM I §24, p. 200) gives unstressed ⟨o⟩ the value of the Portuguese unstressed o. It gives unstressed ⟨u⟩ as *"quasi u port. em tu, rua"*, and unstressed ⟨e⟩ as the Portuguese *"e surdo"*, with *de* as the example. Those values are [u] and [ɨ].

His entry for /u/ (§2) makes it closer than Portuguese (*"parecido com o ou francês"*), not central, in stressed and unstressed syllables alike.

Part of the `mirandese_g2p` gold writes the central [ʉ] instead. It does so for stressed ⟨u ú⟩ (*brúzio* [ˈbɾʉziʉ], *bufanda* [bʉˈfãdɐ]) and for a reduced final ⟨-o⟩ (*bagaroso* [bɐɣɐˈɾoz̺ʉ]). A few rows write a final ⟨e⟩ as [e̞].

This is the narrower notation of one contributor, not a second dialect. Under the same `central` tag, the gold writes [u] more often than [ʉ]. No environment separates them: *búltio* [ˈbʉɫtiʉ] and *adulto* [ɐˈdultu] both have closed syllables. A final ⟨e⟩ is also mostly [ɨ]. The remaining disagreements are a notation artefact, not a spec error, and the spec does not follow them.

The coda /l/ is the velarised [ɫ]. EPM I §13 (p. 188) gives a lateral that *"só existe em fim de syllaba"*. It is the same sound as Portuguese *caldo*, *sol* *"quando por si só constitue uma syllaba, como no artigo l antes de consoante"*: `caldo` [ˈkaɫdu], `sol` [ˈs̺oɫ], `l pai` [ɫ ˈpaj]. Vasconcelos writes the symbol *"só em notação phonetica"* and a plain `l` *"no uso corrente"*. That is a choice of spelling, not a second sound.

The gold writes a coda [l] more often than [ɫ], and the spec follows Vasconcelos. An onset /l/ stays [l], and the article `l` before a vowel stays [l]. The spec does not model the velarisation of the vowel before the lateral (§3, p. 179).

## Allophony

The spec declares cited [allophone rules](../engine/allophony.md) and sandhi rules.

### Nasal before a stop

A written ⟨m⟩ or ⟨n⟩ at the end of a syllable is the nasality of the vowel, and not a consonant. So `ambos` is [ˈɐ̃bus̺], `santo` is [ˈs̺ɐ̃tu], `pongo` is [ˈpõɡu] and `siempre` is [ˈs̺jẽpɾɨ]. A word-final nasal goes into the vowel in the same way (`pan` [ˈpɐ̃], `fin` [ˈfĩ]).

The Convenção (letters M and N) says that the letter *m* *"é utilizada para indicar a nasalidade da vogal antes de p e de b"*, and that *n* *"indica a nasalidade da vogal em fim de vocábulo (lhion) e antes de qualquer consoante que não seja p ou b (canto)"*. Its table of letters and sounds has two rows for each letter: [m] for *molino* and *amar*, and "nasal" for *palomba*, *lhimpar* and *sembrar*. The stop after the nasal vowel stays a stop (letter B: *"após vogal nasal (ambeija)"*). The `mirandese_g2p` gold writes the nasal vowel without the consonant (*santo* [ˈsɐ̃tu]).

Vasconcelos keeps a nasal consonant before a stop. He writes that it *"não é mera resonancia nasal"*, and that the words could be written *ã-mbos*, *sã-nto*, *lĩ-ndo*, *põ-ŋgo* (§13, pp. 187-188). The spec follows the Convenção.

The mid vowels [e o] give the broad mid nasals [ẽ õ]. Vasconcelos (EPM I §6, p. 180) gives nasal e as *"Tão aberto como em berra"* and nasal o as *"Tão aberto como em obra"*. The nasal table (§24, p. 201) gives *"com e entre é e ê"* and *"com o entre ó e ô"*.

### Spirants

The voiced stops /b d ɡ/ are the spirants [β ð ɣ] in the contexts that Vasconcelos lists (§13). In these lists, his letter *ʒ* is the voiced dorsal sibilant written ⟨z⟩.

| Letter | Stop | Spirant | Examples |
|:--|:--|:--|:--|
| ⟨b⟩, and ⟨v⟩, which is ⟨b⟩ | *"no princípio de palavra (depois de pausa ou de nasal)"* and after a nasal | *"entre vogaes, e depois de consoante sonora"* (p. 187) | `haber` [ɐˈβeɾ], `silba` [ˈs̺iɫβɐ], `servir` [s̺ɨɾˈβiɾ], `bibal` [biˈβaɫ] |
| ⟨d⟩ | after a pause, a nasal or *l* | *"intervocalico, e depois de s, ç (ʒ) e r"* (p. 188) | `dedo` [ˈdeðu], `tarde` [ˈtaɾðɨ], `mundo` [ˈmũndu], `caldo` [ˈkaɫdu] |
| ⟨g⟩ | elsewhere | *"intervocalico, e depois de s, l, r"* (p. 192) | `mogadouro` [muɣɐˈðowɾu], `algo` [ˈaɫɣu], `lhargo` [ˈʎaɾɣu] |

The spirants also apply across words. An initial ⟨d⟩ is a spirant after a word-final s, ç, r or vowel. An initial ⟨b⟩ is a spirant after s, ç, l, r or a vowel. An initial ⟨g⟩ is a spirant after s, l or r: `ls dedos` [ɫz̺ ˈðeðus̺], `la bida` [lɐ ˈβiðɐ]. For ⟨g⟩ after a vowel the page does not decide, and the stop stays (`la gata` [lɐ ˈɡatɐ]).

The Convenção (letters B and D) agrees with Vasconcelos for ⟨b⟩ and ⟨d⟩. Between vowels, the `mirandese_g2p` gold writes a stop for ⟨d⟩ more often than a spirant. No modern source supports that, so the spirant stays. The spirants are pan-Mirandese: the sub-dialects inherit them through `graphemes_base = mwl`.

## Sub-dialects

The sub-dialect specs inherit the full Central system (`graphemes_base = mwl`) and declare only their deltas.

### Sendinês (mwl-x-sendim)

Sendinês has three documented changes.

1. Monophthongisation: ⟨iê ie⟩ give /i/, and ⟨uô uo⟩ give /u/: `puorta` [ˈpuɾtɐ], `tierra` [ˈtirɐ] (§50, p. 219 and §58, p. 226).
2. The Latin initial L stays [l]. An ⟨lh⟩ at the start of a word is [l] (`lhado` [ˈlaðu], §111, p. 259). A medial ⟨lh⟩ stays [ʎ] (`uolho` [ˈuʎu]). Vasconcelos gives *ulho* (p. 226). The Primeiro Aditamento (2000) lets Sendinese writers spell a word-initial ⟨l-⟩. Secondary sources report that Sendinês loses every ⟨lh⟩ (*alá* for *alhá*). Vasconcelos does not say so, and the spec keeps the medial [ʎ].
3. A final ⟨-ien⟩ has two syllables, with the stress on the *i*: `bien` [ˈbiɨ̃], `quien` [ˈkiɨ̃], `cien` [ˈsiɨ̃] (§50, Obs. 1, p. 220). The final vowel is a reduced nasal. The footnote on p. 220 gives it as ẹ̌̃ or ẽ̥, and §11, Obs. 4 (p. 185) gives ḙ̃ or ẽ̥. The spec uses ẽ̥, written [ɨ̃], the value that both pages give. A proclitic form reduces to ĩ (Obs. 2: *quĩ foi, cĩ pessoas, bĩ feito*): `bien feito` [bĩ ˈfejtu].

Also, a final ⟨-ue⟩ is [u] (`rue` [ˈru], §67, p. 232). A final ⟨-on⟩ is [ɐ̃w̃] (`coraçon` [kuɾɐˈsɐ̃w̃]): the footnote of §110 says *"parece que se diz -ão"*.

### Ifanês (mwl-x-ifanes)

Ifanês is the Northern or Raiano speech of the *raia-sêcca* villages: Paradela, Ifanes, Constantim, Cicouro and S. Martinho de Angueira. In the register of spelling to IPA that the spec models, it has the Central system with one difference: the vowel [e] where Central has the diphthong [je].

Vasconcelos surveys the Raiano villages one by one (EPM II, § "II. Mirandês raiano").

He states that the speech of S. Martinho keeps the Leonese diphthongs (*tierra*, *cielo*) and the mid vowels (*nobe*, *bono*, *posto*, *osso*) exactly as Central does. Of a Padre Nosso specimen, he writes that it *"não offerece differenças phoneticas em relação á do centro"*. The differences from Central are *"morphologicas (em pequeno número) e lexicologicas"*, and Constantim likewise *"não differe, senão no vocabulário"*. In Vol. I (pp. 219-220) he adds that Raiano *tierra* *"concorda com o mirandês normal"*, and he keeps the monophthong /i/ for Sendinês.

The Raiano gold keeps the diphthong of ⟨uo⟩: *fuogo* [ˈfwo.ʊ], against the Sendinês [u]. The Convenção (1999, footnote 13) names Ifanes for ⟨ie⟩: *"Numas localidades, como Ifanes, verifica-se a redução de [je] para [e]"*. Its footnote 19 gives the same vowel for a stressed final ⟨-ie⟩ (*mie*, *tenie*, *die*): *"monotongação em [e] (Ifanes)"*. A final ⟨-ie⟩ after the stress is not in the footnote and keeps the Central value: `série` [ˈs̺ɛɾɪə]. The two sources are 98 years apart, and the spec follows the Convenção, which names the village: `tierra` is [ˈterɐ], `bien` is [ˈbẽ] and `mie` is [ˈme] in `mwl-x-ifanes`.

The attested Raiano traits are lexical and morphosyntactic, not segmental. They include local adverb and pronoun forms at Ifanes (*pa-lhina*, *aquina*, *quina* for Central *alhi*, *eiqui*, and *calhe* "street"). They also include the demonstratives *esto*, *aquesto* and the words *tolho*, *lureiro*, *frol* at S. Martinho, and the border connective *antonces*. None of them changes a mapping from grapheme to phoneme. So the spec inherits the Central system, and the entries for ⟨ie⟩ are its only local values: `fuogo` is [ˈfwoɣu] in `mwl-x-ifanes`, as in `mwl`.

## Input contract

Input is Mirandese text in the official orthography (Convenção 1999). Give the spec ⟨lh⟩, ⟨nh⟩, ⟨iê uô⟩ and ⟨ç⟩ as spelled. The spec respects the stress accent (´) and the nasal tilde (˜).

## Weak points

The `TigreGotico/mirandese_g2p` gold is `expert-human` and small, and its rows for the sub-dialects are very small. Read the confidence interval on [../evaluation/generated/scoreboard.md](../evaluation/generated/scoreboard.md) before you read the PER of a sub-dialect.

The gold writes [ɛ ɔ] in some words with no accent mark, and [d] between vowels. The spelling does not show the first, and the Convenção and Vasconcelos both give a fricative for the second. Some residual error also comes from notation choices of the gold that the rules cannot and should not follow. These are the central final vowel [ʉ] for an unstressed final ⟨-o⟩, and the plain coda [l].

The letter table inherits keys from `ast-PT-x-medieval` that no Mirandese source of the spec gives, such as ⟨yy⟩ [kʲ], ⟨ḥ⟩ [h] and ⟨ñ⟩ [ɲ]. They show in the [spelling table](#spelling) below.


<!-- atlas:lects begin -->
## Related lects

These specs name `mwl` as their parent. They are sorted by country, and a lect with no recorded country comes last.

- [Ifanês (Mirandese septentrional)](mwl-x-ifanes.md) `mwl-x-ifanes`: research tier
- [Sendinês (Mirandese meridional)](mwl-x-sendim.md) `mwl-x-sendim`: research tier
<!-- atlas:lects end -->

<!-- atlas:sources begin -->
## Sources

The spec cites 9 works. 4 of them have a DOI or a URL. The spec file holds a note on what 7 of them support.

1. <a id="src-guedes_veloso_fernandez_rei2022"></a>Guedes de Oliveira, Pedro, Veloso, João & Fernández Rei, Elisa (2022). *A first approach on the phonology of Mirandese language: the neutral declaratives and interrogatives*. 10èmes rencontres du Réseau Français de Phonologie (RFP 2022), Porto, HAL hal-04608677. [hal.science](https://hal.science/hal-04608677)
2. <a id="src-ferreira1995"></a>Ferreira, M.B. (1995). *Variação linguística: perspectiva dialectológica*. Universidade de Lisboa.
3. <a id="src-mateus_dandrade2000"></a>Mateus, M.H.M. & d'Andrade, E. (2000). *The Phonology of Portuguese*. Oxford University Press. Cited: 11.
4. <a id="src-cunha_cintra1984"></a>Cunha, C. & Cintra, L.F.L. (1984). *Nova Gramática do Português Contemporâneo*. Sá da Costa.
5. <a id="src-vasconcelos1900"></a>Vasconcelos, J. Leite de (1900). *Estudos de Philologia Mirandesa*. Imprensa Nacional, Lisboa. Cited: 173-180, 187-191, 200-201, 237-239, 265. [archive.org](https://archive.org/details/estudosdephilolo01vascuoft)
6. <a id="src-vasconcelos1901"></a>Vasconcelos, J. Leite de (1901). *Estudos de Philologia Mirandesa, vol. II*. Imprensa Nacional, Lisboa. Cited: 35-36.
7. <a id="src-convencao1999"></a>Ferreira, M.B. & Raposo, D. (coords.) (1999). *Convenção Ortográfica da Língua Mirandesa*. Câmara Municipal de Miranda do Douro / Centro de Linguística da Universidade de Lisboa. Cited: 62. [mirandadodouro.jfreguesia.com](http://mirandadodouro.jfreguesia.com/images/stories/PDF/convencaomirandes.pdf)
8. <a id="src-aditamento2000"></a>Ferreira, M.B. & Raposo, D. (coords.) (2000). *Primeiro Aditamento à Convenção Ortográfica da Língua Mirandesa*. Câmara Municipal de Miranda do Douro / Centro de Linguística da Universidade de Lisboa.
9. <a id="src-ferreira2014"></a>Ferreira, J.P., Chesi, C., Cho, H., Baldewijns, D., Braga, D. & Dias, M. (2014). *On Mirandese Language Resources for Text-To-Speech*. Proceedings of SLTU-2014, St. Petersburg, pp. 87-92. Cited: 88-89. [isca-archive.org](https://www.isca-archive.org/sltu_2014/ferreira14_sltu.html)
<!-- atlas:sources end -->

### Notes on the sources

The list below adds what each work supports, with the page. It also gives the second volume of Vasconcelos (1901), which the spec file does not list.

- Ferreira, M. B. & Raposo, D. (coords.) (1999). *Convenção Ortográfica da Língua Mirandesa.* Câmara Municipal de Miranda do Douro / Centro de Linguística da Universidade de Lisboa. The official orthography (§ L, § Sibilantes, § Ditongos, § Nasalidade, § Acento).
- Ferreira, M. B. & Raposo, D. (coords.) (2000). *Primeiro Aditamento à Convenção Ortográfica da Língua Mirandesa.* The provisions for Sendinês.
- Vasconcelos, J. Leite de (1900). *Estudos de Philologia Mirandesa* (Vol. I). Imprensa Nacional, Lisboa. The foundational description of the sibilant system and the sub-dialect division (pp. 172-173), from the speech of Duas Igrejas. §2 (pp. 173-179) describes each vowel, and §13 (pp. 187 ff.) each consonant, with the velarised lateral of the coda. §24 (p. 200) tabulates the value of every letter by syllable type, the locator for unstressed ⟨o u⟩ [u] and unstressed ⟨e⟩ [ɨ]. §113 (p. 265) covers a word-final `-l` from Latin `-L`. Raiano *tierra* agrees with the central norm (pp. 219-220).
- Vasconcelos, J. Leite de (1901). *Estudos de Philologia Mirandesa* (Vol. II). Imprensa Nacional, Lisboa. § "II. Mirandês raiano" (pp. 28-31): the Raiano villages have no phonetic differences from Central, only morphological and lexical ones.
- Ferreira, J. P., Chesi, C., Cho, H., Baldewijns, D., Braga, D. & Dias, M. (2014). *On Mirandese Language Resources for Text-To-Speech.* SLTU-2014, pp. 87-92. The Mirandese TTS phone set of 43 phones (§3.4), with the diphthongs *je*, *jen*, *wo*, *won*.
- Mateus, M. H. M. & d'Andrade, E. (2000). *The Phonology of Portuguese.* Oxford University Press. The reference for the shared Ibero-Romance processes (nasal place assimilation, spirantisation) and the adstrate reduction.
- Ferreira, M. B. (1995). *Variação linguística: perspectiva dialectológica*. Listed in the spec sources.
- Cunha, C. & Cintra, L. F. L. (1984). *Nova Gramática do Português Contemporâneo*. Listed in the spec sources.

<!-- atlas:datasets begin -->
## Datasets

Every row of the board that scores this spec. PER is the phoneme error rate against the dataset. A gold row is human work, a silver row is a language model's label, and a generated row is the output of another tool. Only a row marked as gating can promote or block the spec. The [dataset catalogue](../evaluation/datasets.md) describes each set.

| Dataset | Row tag | Class | Provenance | Licence | Words | PER | Gates |
|:--|:--|:--|:--|:--|--:|--:|:--|
| `mirandese_g2p` ([TigreGotico/mirandese_g2p](https://huggingface.co/datasets/TigreGotico/mirandese_g2p)) | `mwl` | gold | expert-human | Not stated upstream | 205 | 0.1278 | yes |
| `mirandese_dict` ([TigreGotico/mirandese-ipa-dict-synthetic](https://huggingface.co/datasets/TigreGotico/mirandese-ipa-dict-synthetic)) | `mwl` | silver | llm-corrected | CC BY-SA 4.0 | 990 | 0.0852 | no |
| `portuguese_tts` | `mwl` | silver | llm-corrected | Apache-2.0 (this repository) | 20 | 0.0744 | no |
<!-- atlas:datasets end -->

<!-- atlas:inventory begin -->
## Inventory

The spec can emit 64 segments. They come from the letter table, the positional readings, the allophones and the rules, so the charts show what the spec can write, not a phonemic analysis. A segment with a diacritic sits in the cell of its base symbol.

| Consonants | Bilabial | Labiodental | Dental | Alveolar | Postalveolar | Palatal | Velar | Glottal |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| Plosive | b p |  |  | d t |  |  | k kʲ ɡ |  |
| Affricate |  |  |  | d͡z ts t͡s | d͡ʒ tʃ |  |  |  |
| Nasal | m |  |  | n |  | ɲ | ŋ |  |
| Trill |  |  |  | r |  |  |  |  |
| Tap |  |  |  | ɾ |  |  |  |  |
| Fricative | β | f | ð | s̺ s̻ z z̺ z̻ | ʃ ʒ | ʝ | ɣ | h |
| Approximant |  |  |  |  |  | j j̃ |  |  |
| Lateral approximant |  |  |  | l ɫ |  | ʎ |  |  |

| Vowels | Front | Central | Back |
|:--|:-:|:-:|:-:|
| Close | i i̯ ĩ | ɨ ɨ̃ | u u̯ ũ |
| Near-close | ɪ ɪ̃ |  | ʊ ʊ̃ |
| Close-mid | e ẽ | ɵ ɵ̃ | o õ |
| Mid |  | ə ə̃ |  |
| Open-mid | ɛ |  | ɔ |
| Near-open |  | ɐ ɐ̃ |  |
| Open | a |  |  |

Sequences that the spec writes as one unit: [w] [w̃] [ɟ͡ʝ].
<!-- atlas:inventory end -->

<!-- atlas:spelling begin -->
## Spelling

Each letter or letter group of the spec with its readings. The first reading is the default, and the others stay in the lattice as lower-ranked candidates. The last column gives the readings that depend on the position in the word.

| Spelling | Readings | By position |
|:--|:--|:--|
| ⟨a⟩ | [a] | nucleus stressed [a] · nucleus unstressed [ɐ] · posttonic [ɐ] · pretonic [ɐ] · word final [ɐ] |
| ⟨ai⟩ | [aj] |  |
| ⟨au⟩ | [aw] |  |
| ⟨b⟩ | [b] | after consonant [b] · intervocalic [b] [β] · word initial [b] |
| ⟨c⟩ | [k] [s̻] | before e [s̻] · before i [s̻] |
| ⟨ch⟩ | [tʃ] |  |
| ⟨d⟩ | [d] | after consonant [d] · intervocalic [ð] [d] · word initial [d] |
| ⟨e⟩ | [e] | nucleus stressed [e] · nucleus unstressed [ɨ] · pretonic [ɨ] · word final [ɨ] |
| ⟨ei⟩ | [ej] |  |
| ⟨eu⟩ | [ew] |  |
| ⟨f⟩ | [f] | intervocalic [f] · word initial [f] |
| ⟨g⟩ | [ɡ] [ʒ] | before e [ʒ] · before i [ʒ] · intervocalic [ɣ] |
| ⟨gu⟩ | [ɡw] [ɡ] | before a [ɡw] · before e [ɡ] · before i [ɡ] |
| ⟨güe⟩ | [ɡwe] |  |
| ⟨güi⟩ | [ɡwi] |  |
| ⟨h⟩ | ∅ |  |
| ⟨h.⟩ | [h] |  |
| ⟨i⟩ | [i] |  |
| ⟨ia⟩ | [ja] | nucleus stressed [iɐ] · posttonic [jɐ] [iɐ] |
| ⟨iai⟩ | [jaj] [iaj] |  |
| ⟨ie⟩ | [je] [jɪ] | word final [ɪə] |
| ⟨iei⟩ | [jej] [iej] |  |
| ⟨io⟩ | [jo] | posttonic [iu] · word final [iu] |
| ⟨iou⟩ | [jow] [jɵw] |  |
| ⟨iu⟩ | [ju] | word final [iw] |
| ⟨iê⟩ | [je] [jɪ] |  |
| ⟨j⟩ | [ʒ] |  |
| ⟨k⟩ | [k] |  |
| ⟨l⟩ | [l] | onset [l] |
| ⟨lh⟩ | [ʎ] |  |
| ⟨ll⟩ | [ʎ] |  |
| ⟨m⟩ | [m] |  |
| ⟨n⟩ | [n] |  |
| ⟨nh⟩ | [ɲ] |  |
| ⟨o⟩ | [o] | nucleus stressed [o] · nucleus unstressed [u] · posttonic [u] · pretonic [u] · word final [u] |
| ⟨oi⟩ | [oj] |  |
| ⟨ou⟩ | [ow] [ɵw] |  |
| ⟨p⟩ | [p] |  |
| ⟨q⟩ | [k] |  |
| ⟨qu⟩ | [k] | before e [k] · before i [k] · before vowel [kw] |
| ⟨r⟩ | [ɾ] | before consonant [ɾ] · intervocalic [ɾ] · word final [ɾ] · word initial [r] |
| ⟨rr⟩ | [r] |  |
| ⟨s⟩ | [s̺] [z̺] | intervocalic [z̺] · word initial [s̺] |
| ⟨ss⟩ | [s̺] |  |
| ⟨t⟩ | [t] |  |
| ⟨ts⟩ | [ts] |  |
| ⟨u⟩ | [u] |  |
| ⟨ua⟩ | [wa] | nucleus stressed [uɐ] · posttonic [wɐ] |
| ⟨uai⟩ | [waj] [uaj] |  |
| ⟨ue⟩ | [we] | word final [ʊə] |
| ⟨uei⟩ | [wej] [uej] |  |
| ⟨ui⟩ | [uj] |  |
| ⟨uo⟩ | [wo] [ʊ] | word final [uu] |
| ⟨uou⟩ | [wow] [wɵw] |  |
| ⟨uô⟩ | [wo] [ʊ] |  |
| ⟨v⟩ | [b] | after consonant [b] · intervocalic [b] [β] · word initial [b] |
| ⟨w⟩ | [w] |  |
| ⟨x⟩ | [ʃ] |  |
| ⟨y⟩ | [j] [ʝ] | word final [j] |
| ⟨yy⟩ | [kʲ] |  |
| ⟨z⟩ | [z̻] | intervocalic [z̻] · word final [s̻] · word initial [z̻] |
| ⟨á⟩ | [a] |  |
| ⟨ái⟩ | [aj] |  |
| ⟨áu⟩ | [aw] |  |
| ⟨ã⟩ | [ɐ̃] |  |
| ⟨ão⟩ | [ɐ̃w̃] |  |
| ⟨ç⟩ | [s̻] |  |
| ⟨é⟩ | [ɛ] [e] |  |
| ⟨éi⟩ | [ɛj] [ej] |  |
| ⟨éu⟩ | [ɛw] [ew] |  |
| ⟨ê⟩ | [e] |  |
| ⟨êi⟩ | [ej] |  |
| ⟨êu⟩ | [ew] |  |
| ⟨í⟩ | [i] |  |
| ⟨ñ⟩ | [ɲ] |  |
| ⟨ó⟩ | [ɔ] [o] |  |
| ⟨ói⟩ | [ɔj] [oj] |  |
| ⟨ô⟩ | [o] |  |
| ⟨õ⟩ | [õ] |  |
| ⟨õe⟩ | [õj̃] |  |
| ⟨ú⟩ | [u] |  |
| ⟨ĩ⟩ | [ĩ] |  |
| ⟨ũ⟩ | [ũ] |  |
| ⟨ḥ⟩ | [h] |  |
| ⟨ẽ⟩ | [ẽ] |  |

Stress falls on the penult by default. A written ⟨á⟩ ⟨é⟩ ⟨í⟩ ⟨ó⟩ ⟨ú⟩ ⟨ã⟩ ⟨ẽ⟩ ⟨ĩ⟩ ⟨õ⟩ ⟨ũ⟩ ⟨ê⟩ ⟨ô⟩ marks the stressed vowel. These endings take final stress: ⟨-r⟩ ⟨-l⟩ ⟨-z⟩ ⟨-ç⟩ ⟨-in⟩ ⟨-un⟩ ⟨-on⟩ ⟨-is⟩ ⟨-us⟩ ⟨-ns⟩ ⟨-ão⟩ ⟨-ie⟩ ⟨-ien⟩ ⟨-ies⟩ ⟨-i⟩ ⟨-u⟩.

Whole-word exceptions (28): ⟨algua⟩ [ɐɫˈɣũŋɐ], ⟨alguas⟩ [ɐɫˈɣũŋɐs̺], ⟨algũa⟩ [ɐɫˈɣũŋɐ], ⟨algũas⟩ [ɐɫˈɣũŋɐs̺], ⟨die⟩ [ˈdɪə], ⟨dua⟩ [ˈdũŋɐ], ⟨duas⟩ [ˈdũŋɐs̺], ⟨frie⟩ [ˈfɾɪə], ⟨guira⟩ [ˈɡujɾɐ], ⟨l⟩ [l], ⟨la⟩ [lɐ], ⟨las⟩ [lɐs̺], ⟨ls⟩ [ɫs̺], ⟨mie⟩ [ˈmɪə], ⟨non⟩ [ˈno], ⟨nua⟩ [ˈnũŋɐ], ⟨nuas⟩ [ˈnũŋɐs̺], ⟨pie⟩ [ˈpje], ⟨pies⟩ [ˈpjes̺], ⟨quien⟩ [ˈkjẽ], ⟨sue⟩ [ˈs̺ʊə], ⟨tie⟩ [ˈtɪə], ⟨tue⟩ [ˈtʊə], ⟨ua⟩ [ˈũŋɐ], ⟨uas⟩ [ˈũŋɐs̺], ⟨ye⟩ [ˈje], ⟨ũa⟩ [ˈũŋɐ], ⟨ũas⟩ [ˈũŋɐs̺].

Grammatical endings: ⟨-ies⟩ [ɪəs̺], ⟨-ion⟩ [jõ], ⟨-ius⟩ [iws̺], ⟨-on⟩ [õ] [ɵ̃w̃], ⟨-ues⟩ [ʊəs̺].
<!-- atlas:spelling end -->

<!-- atlas:rules begin -->
## Rules

The spec applies 29 allophone rules after the letters are read. The change column is built from the rule's conditions. The example and the citation are quoted from the rule's note in the spec file. A dash means that the note holds no worked example or no dated citation.

| Rule | Change | Example | Cited |
|:--|:--|:--|:--|
| `AST_NASAL_a` | /a/ → [ɐ̃], before a coda nasal | - | - |
| `AST_NASAL_e` | /e/ → [ẽ], before a coda nasal | - | [Vasconcelos 1900](#src-vasconcelos1900) |
| `AST_NASAL_i` | /i/ → [ĩ], before a coda nasal | - | - |
| `AST_NASAL_o` | /o/ → [õ], before a coda nasal | - | [Vasconcelos 1900](#src-vasconcelos1900) |
| `AST_NASAL_u` | /u/ → [ũ], before a coda nasal | - | - |
| `AST_NASAL_ABSORB` | /n m/ → ∅, in the coda, after a vowel, before [p] [b] [t] [d] [k] [ɡ] [f] [s̺] and 16 more | ⟨honra⟩ [ˈõɾɐ] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_NASAL_ABSORB_FINAL` | /n m/ → ∅, word-finally, in the coda, after a vowel | ⟨pan⟩ [ˈpɐ̃] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_SPIRANT_B` | /b/ → [β], after a vowel, before a vowel | ⟨rabudo⟩ [rɐˈβudu] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_NASAL_A_REDUCED` | /ɐ/ → [ɐ̃], before a coda nasal | ⟨an Miranda⟩ [ɐ̃ miˈɾandɐ] | - |
| `MWL_NASAL_E_REDUCED` | /ɨ/ → [ɨ̃], before a coda nasal, with more context in the spec | - | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999), [Ferreira 2014](#src-ferreira2014) |
| `MWL_NASAL_E_REDUCED_FINAL` | /ɨ/ → [ə̃], before a coda nasal, with more context in the spec | - | [Vasconcelos 1900](#src-vasconcelos1900) |
| `MWL_NASAL_DIPHTHONG_JI` | /jɪ/ → [jɪ̃], before a coda nasal | ⟨bien⟩ [ˈbjɪ̃] | [Vasconcelos 1900](#src-vasconcelos1900) |
| `MWL_NASAL_U_LAX` | /ʊ/ → [ʊ̃], before a coda nasal | ⟨fuonte⟩ [ˈfʊ̃tɨ] | [Vasconcelos 1900](#src-vasconcelos1900) |
| `MWL_NASAL_DIPHTHONG_JA` | /ja/ → [jɐ̃], before a coda nasal | ⟨criando⟩ [ˈkɾjɐ̃du] | [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_NASAL_DIPHTHONG_WA` | /wa/ → [wɐ̃], before a coda nasal | ⟨Luanda⟩ [ˈlwɐ̃dɐ] | [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_NASAL_A_OF_IA_UA` | /ɐ/ → [ɐ̃], before a coda nasal, before [n] [m], spelled ⟨ia⟩ ⟨ua⟩ | ⟨fian⟩ [ˈfiɐ̃] | [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_NASAL_DIPHTHONG_JE` | /je jɛ/ → [jẽ], before a coda nasal | ⟨bien⟩ [ˈbjẽ] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999), [Ferreira 2014](#src-ferreira2014) |
| `MWL_NASAL_DIPHTHONG_WO` | /wo wɔ/ → [wõ], before a coda nasal | ⟨fuonte⟩ [ˈfwõtɨ] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999), [Ferreira 2014](#src-ferreira2014) |
| `MWL_NASAL_E_OPEN` | /ɛ/ → [ẽ], before a coda nasal | ⟨lhéngua⟩ [ˈʎẽɡwɐ] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_NASAL_O_OPEN` | /ɔ/ → [õ], before a coda nasal | ⟨dóndio⟩ [ˈdõdiu] | [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_S_VOICING` | /s̺/ → [z̺], before [b] [d] [ɡ] [β] [ð] [ɣ] [m] [n] and 7 more | ⟨asno⟩ [ˈaz̺nu] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_A_OPEN_BEFORE_CODA_L` | /ɐ/ → [a], before a coda, before [l] [ɫ] | ⟨salmuira⟩ [s̺aɫˈmujɾɐ] | [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_L_VELAR` | /l/ → [ɫ], in the coda | ⟨caldo⟩ [ˈkaɫdu] | [Vasconcelos 1900](#src-vasconcelos1900) |
| `MWL_SPIRANT_D` | /d/ → [ð], after [s̺] [z̺] [s̻] [z̻] [ɾ] | ⟨tarde⟩ [ˈtaɾðɨ] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_SPIRANT_B_AFTER_CONSONANT` | /b/ → [β], after [l] [ɫ] [ʎ] [ɾ] [r] [s̺] [z̺] [z̻] and 1 more | ⟨silba⟩ [ˈs̺iɫβɐ] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_SPIRANT_G` | /ɡ/ → [ɣ], after [s̺] [z̺] [l] [ɫ] [ɾ] | ⟨algo⟩ [ˈaɫɣu] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_SPIRANT_B_BEFORE_R` | /b/ → [β], after a vowel, before [ɾ] | ⟨pobre⟩ [ˈpoβɾɨ] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_SPIRANT_D_BEFORE_R` | /d/ → [ð], after a vowel, before [ɾ] | ⟨padre⟩ [ˈpaðɾɨ] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_SPIRANT_G_BEFORE_R` | /ɡ/ → [ɣ], after a vowel, before [ɾ] | ⟨negro⟩ [ˈneɣɾu] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999) |

The spec applies 7 rules across a word boundary. The contexts are regular expressions on the IPA of the two words.

| Rule | End of word | Start of next word | Change | Example | Cited |
|:--|:--|:--|:--|:--|:--|
| `MWL_FINAL_S_VOICING` | `s̺$` | `^ˈ?[bdɡβðɣmnɲlɫʎɾrʒz]` | left [z̺] | ⟨ls nius⟩ [ɫz̺ ˈnjus̺] | [Vasconcelos 1900](#src-vasconcelos1900) |
| `MWL_FINAL_C_VOICING` | `(?<!t)s̻$` | `^ˈ?[bdɡβðɣmnɲlɫʎɾrʒz]` | left [z̻] | ⟨diz de⟩ [ˈdiz̻ ðɨ] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999) |
| `MWL_ARTICLE_L_VELAR` | `^l$` | `^ˈ?[pbtdkɡfsʃʒzmnɲlʎɾrβðɣ]` | left [ɫ] | ⟨l pai⟩ [ɫ ˈpaj] | [Vasconcelos 1900](#src-vasconcelos1900) |
| `MWL_NASAL_VELAR_ONSET` | `(?:[ãẽĩõũ]\|[ɐɨɪʊə]̃)$` | `^(ˈ?)(?=[aeiouɐɨɪʊəɵáéíóú])` | right [ŋ] | ⟨bien alto⟩ [ˈbjɪ̃ ˈŋaɫtu] | [Vasconcelos 1900](#src-vasconcelos1900), [Convenção Ortográfica 1999](#src-convencao1999), [Ferreira 2014](#src-ferreira2014) |
| `MWL_SPIRANT_D_ONSET` | `(?:[sz][̺̻]?\|ɾ\|[aeiouɐɨɪʊəɛɔɵjw])$` | `^(ˈ?)d` | right [ð] | ⟨ls dedos⟩ [ɫz̺ ˈðeðus̺] | [Vasconcelos 1900](#src-vasconcelos1900) |
| `MWL_SPIRANT_B_ONSET` | `(?:[sz][̺̻]?\|[lɫɾ]\|[aeiouɐɨɪʊəɛɔɵjw])$` | `^(ˈ?)b` | right [β] | ⟨ls bonos⟩ [ɫz̺ ˈβonus̺] | [Vasconcelos 1900](#src-vasconcelos1900) |
| `MWL_SPIRANT_G_ONSET` | `(?:s̺\|[lɫɾ])$` | `^(ˈ?)ɡ` | right [ɣ] | ⟨l gato⟩ [ɫ ˈɣatu] | [Vasconcelos 1900](#src-vasconcelos1900) |

The spec switches off 16 inherited rules: `AST_GLIDE_I_RISING`, `AST_GLIDE_U_RISING`, `AST_GLIDE_I_FALLING`, `AST_GLIDE_U_FALLING`, `AST_SPIRANT_B`, `AST_SPIRANT_D`, `AST_SPIRANT_G`, `AST_SPIRANT_G_INITIAL`, `AST_AFFRICATE_Y_INITIAL`, `AST_TRILL_AFTER_L_N_S`, `AST_NASAL_LABIAL`, `AST_NASAL_VELAR`, `AST_NASAL_FINAL`, `AST_VOICE_S`, `AST_VOICE_THETA`, `AST_VOICE_SH`.
<!-- atlas:rules end -->

<!-- atlas:examples begin words="lhéngua|asno|ls nius|lhuç del cielo|vaca|tierra|puorta|touro|coraçon|fazie|pie|bien alto|danho|caldo" -->
## Examples

The engine wrote every transcription in this section with `orthography2ipa.transcribe(text, "mwl")`. They are engine output, not reference transcriptions.

| Spelling | Engine output |
|:--|:--|
| lhéngua | [ˈʎẽɡwɐ] |
| asno | [ˈaz̺nu] |
| ls nius | [ɫz̺ ˈniws̺] |
| lhuç del cielo | [ˈʎuz̻ ðɨɫ ˈs̻jelu] |
| vaca | [ˈbakɐ] |
| tierra | [ˈtjerɐ] |
| puorta | [ˈpwoɾtɐ] |
| touro | [ˈtowɾu] |
| coraçon | [kuɾɐˈs̻õ] |
| fazie | [fɐˈz̻ɪə] |
| pie | [ˈpje] |
| bien alto | [ˈbjẽ ˈŋaɫtu] |
| danho | [ˈdaɲu] |
| caldo | [ˈkaɫdu] |
<!-- atlas:examples end -->

<!-- atlas:related begin -->
## Related repositories

No downstream repository of the TigreGotico organisation covers this spec. The [o2i-lexicons](https://github.com/TigreGotico/o2i-lexicons) package ships no lexicon for it.
<!-- atlas:related end -->

---
[← Mingrelian](xmf.md) · [Home](../index.md) · [Mizo →](lus.md)
