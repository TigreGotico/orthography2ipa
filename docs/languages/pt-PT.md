# European Portuguese (pt-PT)

<!-- agent-hint
covers: what the European Portuguese spec models, which field holds each process and the transcription of each example
source: `orthography2ipa/data/pt-PT.json`, `orthography2ipa/data/pt-PT-x-medieval.json`, `tests/test_pt_pt_allophony.py`, `tests/test_pt_coda_l.py`
generated: no
verify: `PYTHONPATH=$PWD python -c 'import re,sys;from orthography2ipa import transcribe as t;c,p=sys.argv[1:];r=[(w,f) for l in open(p,encoding="utf-8") if l[:1]=="|" for w,f in re.findall(r"\x60([^\x60]+)\x60 \[([^]]+)\]",l) if " " not in w];b=[x for x in r if t(x[0],c)!=x[1]];print(len(r),b);sys.exit(bool(b) or not r)' pt-PT docs/languages/pt-PT.md`
see: `docs/languages/pt-PT-dialects.md`, `docs/engine/allophony.md`, `docs/languages/pt-BR.md`
-->

| Field | Value |
|:---|:---|
| Code | `pt-PT` |
| Family | Indo-European > Romance > Ibero-Romance |
| Script | Latin (alphabet) |
| Quality tier | research |
| Base spec | `pt-PT-x-medieval` (Old Portuguese), which takes its own base from `roa-x-galaico-pt` |
| Sources | Mateus & d'Andrade (2000), Cruz-Ferreira (1995, *JIPA* 25(2)), Cruz-Ferreira (1999), Cunha & Cintra (1984), Mateus et al. (2003), Vigário (2003) |

The `pt-PT` spec models the broad standard of European Portuguese (EP). Its two defining traits are strong reduction of unstressed vowels and a large set of coda consonant realisations. This page gives what the spec models and the place in the pipeline where each process runs.

The `pt-PT` spec is also the base of the regional European Portuguese specs. The [European Portuguese dialects](pt-PT-dialects.md) page describes those specs and what each one changes. Input is standard spelling under the Acordo Ortográfico (1990).

## Two maps: where each process is modelled

The library realises pronunciation as two maps (see [../engine/allophony.md](../engine/allophony.md)). The pre-lexical map goes from spelling to phoneme, in `graphemes` and `positional_graphemes`. The post-lexical map goes from phoneme to surface allophone, in `allophone_rules`. Cross-word changes are in `sandhi_rules`.

| Process | Map | Field |
|:---|:---|:---|
| Unstressed vowel reduction | pre-lexical | `positional_graphemes` |
| Coda vowel nasalisation (⟨m n⟩) | pre-lexical and post-lexical | `positional_graphemes` (tilde) and `allophone_rules` (vowel quality) |
| Dark (velarised) coda /l/ | post-lexical | `allophone_rules` |
| Coda sibilants (*chiado*) | post-lexical | `allophone_rules` |
| Coda /s/ voicing across words | sandhi | `sandhi_rules` |

## Unstressed vowel reduction

Reduction is the most diagnostic EP feature. Unstressed vowels raise or move to the centre:

| Vowel | Stressed | Unstressed | Example |
|:---:|:---:|:---:|:---|
| a | [a] | [ɐ] | `casa` [ˈkazɐ], and `cada` [ˈkɐdɐ] with the [ɐ] of a [function word](#function-words) |
| e | [ɛ] or [e] | [ɨ] | `pele` [ˈpɛlɨ] |
| o | [ɔ] or [o] | [u] | `bola` [ˈbɔlɐ], `pomar` [puˈmaɾ] |

The positional rows of ⟨a⟩, ⟨e⟩ and ⟨o⟩ carry the reduction. They are `nucleus_stressed`, `nucleus_unstressed`, `pretonic` and `word_final`, plus `posttonic` for ⟨a⟩. Each row sets the vowel by stress and position. The `allophone_rules` layer does not repeat the reduction, because a second rule for the same change would never fire.

Speakers often delete a word-final [ɨ]. The spec writes the vowel in most contexts. The sandhi rule `PT_ELISION` deletes it when the next word starts with [a e i o u ɛ ɔ]: `norte e` gives [ˈnɔɾt i]. The engine applies this rule by default. The word that loses the vowel must carry a primary or secondary stress mark. Final-vowel fall applies only at the edge of a prosodic word inside a prosodic word group (Paulino 2016: 9, reporting Vigário 2003 and 2010). The first element of a compound is a prosodic word, so `verde-escuro` gives [ˌvɛɾd iʃˈkuɾu]. A proclitic has no lexical stress, so it keeps the vowel: `que o` gives [kɨ u]. The same page says that an enclitic joins the prosodic word of its host (`come-o`). The engine writes a hyphenated enclitic as a separate word with no stress mark, so `sinto-me estranho` keeps the [ɨ] of `me`. This is a known gap. A next word that starts with [ɐ] or a stress mark also keeps the vowel: `de amor` gives [dɨ ɐˈmoɾ], and `de ouro` gives [dɨ ˈoɾu]. A word exception maps the conjunction `e` to [i].

### Open vowels before the stress

A large number of words keep an open vowel before the stress. The Acordo Ortográfico of 1990 (Nota Explicativa, 4.2) names *corar*, *padeiro*, *oblação* and *pregar*, and Vigário (2003: 72) writes of "a large number of (unpredictable) exceptions". The spelling does not show them, so the spec holds them as lists from Infopédia:

| Rules | Match | Example |
|:---|:---|:---|
| `PT_PRETONIC_STEM_*` | a stem inside the word | `fotocópia` [fɔtɔˈkɔpjɐ], `normal` [nɔɾˈmaɫ] |
| `PT_PRETONIC_WORD_*` | the whole word | `padaria` [padɐˈɾiɐ], `rapidamente` [ˌʁapidɐˈmẽtɨ] |

The rules act only before the stress. A stem is in a list only when no Infopédia headword with the same letters has the reduced vowel there. The end of a rule name gives the letter that follows the vowel.

### Final syllables in ⟨r⟩

An unstressed vowel in a final syllable that a sonorant closes is open (Vigário 2003: 71, ex. 82; pp. 85-87). `PT_FINAL_R_E_OPEN`, `PT_FINAL_R_O_OPEN` and `PT_FINAL_R_A_OPEN` write it: `líder` [ˈlidɛɾ], `repórter` [ʁɨˈpɔɾtɛɾ]. The rules leave the exceptions reduced, such as `açúcar` [ɐˈsukɐɾ].

### Unstressed vowels before a coda ⟨l⟩

An implosive ⟨l⟩ stops the reduction. Cunha & Cintra (7th ed., p. 53) list among the unstressed vowels that do not reduce "as vogais [a], [ɛ], [o] protegidas por l implosivo de *altar*, *delgado*, *soldado*, *colchão*, *Setúbal* e *amável*". A word-final ⟨l⟩ is in a coda, so it is implosive too, and two examples of the source, *Setúbal* and *amável*, have one. The `PT_CODA_L` rules give the full vowel and keep the reduced one as a lattice candidate:

| Vowel | Rules | Lattice | Example |
|:---:|:---|:---|:---|
| a | `PT_CODA_L_A_OPEN` and its candidate | [a], [ɐ] | `altar` [aɫˈtaɾ], `falcão` [faɫˈkɐ̃w̃] |
| e | `PT_CODA_L_E_OPEN` and its candidate | [ɛ], [e], [ɨ] | `delgado` [dɛɫˈɡadu], `amável` [ɐˈmavɛɫ] |
| o | `PT_CODA_L_O_CLOSE` and its candidates | [o], [ɔ], [u] | `soldado` [soɫˈdadu], `soltar` [soɫˈtaɾ] |

Infopédia writes [a] first in 2,720 of 2,726 changed words, [ɛ] in 213 of 217 with a medial ⟨el⟩ and in 1,852 of 1,858 with a word-final ⟨el⟩, and [o] in 279 of 360 with a medial ⟨ol⟩. It writes [ɔ] in 56 of those 360 and in the 4 words with a word-final ⟨ol⟩, such as `álcool`. So [ɔ] is the second candidate of ⟨o⟩. Infopédia carries the Lisbon assumption.

The rules leave three cases alone. A stressed vowel keeps its reading: `alto` [ˈaɫtu], `selva` [ˈsɛɫvɐ], `solto` [ˈsɔɫtu]. A word-initial ⟨o⟩ or ⟨e⟩ keeps the word-initial ranking: `olfato` [ɔɫˈfatu]. The digraph ⟨lh⟩ is not a coda ⟨l⟩: `molhar` [muˈʎaɾ].

### Unstressed vowels before a stop and another consonant

An unstressed ⟨e⟩ or ⟨o⟩ before a stop letter ⟨p b t d c k g⟩ and another consonant does not reduce. Cunha & Cintra (7th ed., p. 53) write "Também não se reduziram as vogais átonas de cultismos, como o [a] de *actor*; o [ɛ] de *director*; o [ɔ] de *adopção*". On p. 88 they write that Portugal kept the etymological consonant in the spelling "sempre que se seguem às vogais átonas a (aberta), e ou o (semiabertas), como forma de indicar a abertura dessas vogais". The same page calls this the way to distinguish "no português europeu, as pretônicas abertas ou semiabertas das reduzidas", and it names *autóctone*, *compacto*, *apto* and *inepto* as words where the consonant is spoken.

Neither page names a spoken consonant as the cause of the full vowel. The `PT_CODA_STOP` rules take an inference from the two pages: a stop letter before another consonant is the written mark of a learned word, and the unstressed ⟨e⟩ and ⟨o⟩ of a learned word do not reduce. AO90 removes the consonants that are not spoken, so in AO90 spelling the stop letter is spoken. The reduced vowel stays as a lattice candidate:

| Vowel | Rules | Lattice | Example |
|:---:|:---|:---|:---|
| e | `PT_CODA_STOP_E_OPEN` and its candidates | [ɛ], [ɨ], [e] | `aspectável` [ɐʃpɛkˈtavɛɫ], `hectare` [ɛkˈtaɾɨ], `bíceps` [ˈbisɛpʃ] |
| o | `PT_CODA_STOP_O_OPEN` and its candidates | [ɔ], [u], [o] | `noctâmbulo` [nɔkˈtɐ̃bulu], `cocção` [kɔkˈsɐ̃w̃] |
| word-initial e | `PT_CODA_STOP_INITIAL_E_OPEN` and its candidates | [ɛ], [e], [i], [ɨ] | `etnia` [ɛtˈniɐ], `ecdémico` [ɛkˈdɛmiku] |

In the single Infopédia words that no word list holds, and where Infopédia writes the stop, it gives [ɛ] in 405 of 425 medial ⟨e⟩ slots and [ɔ] in 166 of 178 medial ⟨o⟩ slots. It gives [ɛ] first in 89 of the 91 words with a word-initial ⟨e⟩ in this context. Infopédia carries the Lisbon assumption.

The rules take ⟨gn⟩ and ⟨gm⟩, because the source names no exception for them. Infopédia writes [ɛ] in `segmento` [sɛˈɡmẽtu] and [ɔ] in `dogmático` [dɔˈɡmatiku] and `cognitivo` [kɔɡniˈtivu]. It reduces the vowel in some words where its syllabification puts ⟨gn⟩ or ⟨gm⟩ in the onset: `impregnar` [ĩprəˈɡnar], `apotegmático` [ɐputəˈɡmatiku], `prognóstico` [pruˈɡnɔʃtiku]. Those words are lexical.

The rules leave four cases alone. A stop before ⟨l⟩ or ⟨r⟩ starts the next syllable: `decrescer` [dɨkɾɨʃˈseɾ], `cobrança` [kuˈbɾɐ̃sɐ]. A stressed vowel keeps its reading: `aspecto` [ɐʃˈpɛktu]. A word-initial ⟨o⟩ keeps the `PT_INITIAL_O` ranking: `optar` [ɔpˈtaɾ]. An unstressed ⟨a⟩ keeps [ɐ], with [a] as the second candidate: `captar` [kɐpˈtaɾ]. The p. 53 clause gives [a] for *actor*, but Infopédia writes [ɐ] in 295 of 411 medial ⟨a⟩ slots before a spoken stop, so the spec does not take the clause for ⟨a⟩.

## Word-initial ⟨es⟩ before a consonant

A word-initial unstressed ⟨e⟩ before a coda sibilant is [i]. `PT_INITIAL_ES_RAISE` gives `estar` [iʃˈtaɾ], `escola` [iʃˈkɔlɐ] and `esmola` [iʒˈmɔlɐ]. Vázquez Diéguez (2015: 242) gives [i] for Europe and lists the series "esc- [(i)ʃk]" and "est- [(i)ʃt]" on p. 250.

The vowel can drop. Vázquez writes "pode desaparecer, p. ex. [iʃˈtaɾ / ʃˈtaɾ]" (p. 265), and Teyssier (1989: 28, quoted on Vázquez's p. 244) writes "o [i] quase não se ouve". Mateus & d'Andrade (1998: 26) state that the vowel is deleted before a coda /S/. Cruz-Ferreira (1999: 130) writes `todo o esplendor` as ['todu ʃplẽ'dor], a narrow transcription of connected speech. The spec writes the vowel and does not model the drop.

The rule stays off for double ⟨ss⟩, for a stressed ⟨e⟩, and for ⟨es⟩ before a vowel. A stressed ⟨e⟩ keeps its reading: `este` [ˈeʃtɨ]. Before ⟨ss⟩ or ⟨s⟩ and a vowel the first syllable is open, so the rules of the next section apply: `essência` [iˈsẽsjɐ], `esotérico` [izuˈtɛɾiku]. Initial ⟨ex⟩ has a separate reading.

## Word-initial ⟨s⟩ before a consonant

A word-initial ⟨s⟩ before a consonant is [s]. `PT_INITIAL_S_BEFORE_CONSONANT` gives `stop` [ˈstɔp], `smog` [ˈsmɔɡ], `snobe` [ˈsnɔbɨ] and `smartphone` [smɐɾtˈfɔnɨ]. The words are loans. A native word writes the vowel (`estar`, `esperar`), and its ⟨s⟩ is a coda with the palatal value: `estar` [iʃˈtaɾ].

Freitas & Rodrigues (2003: 64) separate the two groups. They write that the words of the group of *stop*, *stress* and *snob* "have a specified /s/ (not an /S/) in initial position and, therefore, the fricative belongs to the onset of the first syllable", and that "the fricative in EP is always produced as a [s]". The Infopédia rows of the unified pronunciation lexicon agree: each of the 76 readings of a headword that starts with ⟨s⟩ and a consonant letter has [s].

The rule names the consonant letters, so ⟨sh⟩ keeps [ʃ]: `show` [ˈʃɔw]. An ⟨s⟩ before a consonant inside a word, or at the end of a word, keeps the coda rules: `pasta` [ˈpaʃtɐ], `mesmo` [ˈmeʒmu].

## The digraph ⟨ph⟩

⟨ph⟩ is [f]: `smartphone` [smɐɾtˈfɔnɨ], `phishing` [ˈfiʃĩɡ]. The Formulário Ortográfico of 1911 replaced the digraph in native words: "O grupo ph será expresso por f". A loan or a foreign name keeps the spelling and the value. Priberam respells `smartphone` as |smartfóne|, and the six Infopédia headwords with ⟨ph⟩ have [f].

## The trigraph ⟨tch⟩

⟨tch⟩ is the one affricate [t͡ʃ]: `tchau` [ˈt͡ʃaw], `atchim` [ɐˈt͡ʃĩ], `match` [ˈmat͡ʃ]. The spelling is in loans and in *atchim*. Infopédia writes [tʃ] in each of its headwords with these letters.

## Word-initial ⟨ex⟩ before a vowel

A word-initial ⟨ex⟩ before a vowel writes [z] for the ⟨x⟩ and [i] for an unstressed ⟨e⟩. `PT_INITIAL_EX_VOICED` gives the consonant, and `PT_INITIAL_E_BEFORE_X_VOICED` gives the vowel: `exame` [iˈzɐmɨ], `existir` [iziʃˈtiɾ], `exato` [iˈzatu], `exótico` [iˈzɔtiku]. A stressed ⟨e⟩ keeps its reading: `êxito` [ˈezitu]. The Portal da Língua Portuguesa Dicionário fonético (ILTEC, Lisbon variety) writes `exame` [i.zˈɐ.mɨ], `exato` [i.zˈa.tu], `existir` [i.ziʃ.tˈiɾ] and `exótico` [i.zˈɔ.ti.ku]. Infopédia prints [i] as the only vowel in 150 of its 160 headwords of this context that do not start with ⟨exo⟩. The vowel slot keeps [ɨ] and [ɛ] as lower candidates. ⟨ex⟩ before a consonant is [ejʃ] and is not matched (`texto` [ˈtejʃtu]).

The learned element ⟨exo⟩ keeps [e]: `exógeno` [eˈzɔʒɨnu]. Infopédia prints [e] as the only vowel in 31 of its 36 headwords. The stems of `exonerar`, `exorar`, `exorbitar`, `exórdio`, `exornar`, `exortar` and `exótico` do not hold that element. `PT_INITIAL_E_BEFORE_X_VOICED_EXO` gives them [i], which is the only vowel in 18 of their 21 Infopédia headwords.

The prefix ⟨ex⟩ after another prefix has the same [z]. `PT_X_PREFIX_EX_VOICED` lists the stems ⟨inex⟩, ⟨coex⟩, ⟨preex⟩, ⟨reex⟩ and ⟨autoex⟩: `inexorável` [inɨzuˈɾavɛɫ], `coexistir` [koiziʃˈtiɾ]. Each of the 22 Infopédia headwords with one of these stems has [z]. The Portal gives `inexato` [i.ni.zˈa.tu] and `coexistir` [kwi.ziʃ.tˈiɾ]. The hyphenated prefix keeps [ʃ]: `ex-marido` [ˌeʃmɐˈɾidu]. Infopédia writes that word [ɐjʃmɐˈridu].

pt-AO, pt-MZ and pt-TL apply the [z] rules and keep [e] in the first syllable. The Portal pages for Luanda and Maputo write `exame` with [e], and the page for Díli writes no vowel.

## The values of ⟨x⟩

The default value of ⟨x⟩ is [ʃ]: `lixo` [ˈliʃu], `caixa` [ˈkajʃɐ], `mexer` [mɨˈʃeɾ]. The spelling does not mark the other values, so the rules follow the dictionary. Each count in the table is a number of Infopédia headwords of the unified pronunciation lexicon with the value that Infopédia prints for the ⟨x⟩. A rule with a stem list has two counts: all the words of the context, and the words that remain when the listed stems are left out.

| Context | Value | Rule | Infopédia | Examples |
| :--- | :--- | :--- | :--- | :--- |
| ⟨e⟩ + ⟨x⟩ + vowel, not word-initial | [ks] | `PT_X_KS_AFTER_E` | 220 of 288; 213 of 221 outside the list | `conexão` [kunɛkˈsɐ̃w̃], `flexível` [flɛkˈsivɛɫ] |
| ⟨o⟩ + ⟨x⟩ + ⟨i e o⟩ | [ks] | `PT_X_KS_AFTER_O` | 192 of 236; 163 of 164 outside the list | `oxigenar` [ɔksiʒɨˈnaɾ], `ortodoxia` [ɔɾtɔdɔkˈsiɐ] |
| ⟨a⟩ + ⟨x⟩ + ⟨i⟩ | [ks] | `PT_X_KS_A_I` | 117 of 153; 116 of 117 outside the list | `taxímetro` [tɐkˈsimɨtɾu], `axioma` [ɐkˈsjomɐ] |
| word-final ⟨x⟩ | [ks] | `PT_X_FINAL_KS` | 54 of 56 | `fax` [ˈfaks], `látex` [ˈlatɛks] |
| listed learned stems | [ks] | `PT_X_KS`, `PT_X_KS_STEMS` | 102 of 102 for `PT_X_KS_STEMS` | `fixar` [fikˈsaɾ], `hidróxido` [iˈdɾɔksidu] |
| ⟨hex⟩ + vowel | [ɡz] | `PT_X_HEX_GZ` | 19 of 19 | `hexágono` [ɛɡˈzaɡunu] |
| listed stems | [s] | `PT_X_S`, `PT_LEX_X_S` | 12 of 12 for the stem ⟨proxim⟩ | `próximo` [ˈpɾɔsimu], `aproximar` [ɐpɾɔsiˈmaɾ], `trouxe` [ˈtɾosɨ] |
| listed words | [ʃ] | `PT_X_PALATAL_WORDS` | `cálix` and `cóccix` end in [ʃ] | `cálix` [ˈkaliʃ] |

The lists of stems that keep [ʃ] hold the words that the dictionary gives with [ʃ] in a context where most words have [ks]: `mexer`, `bexiga`, `vexame`, `roxo`, `coxa`, `abacaxi`, `faxina`. `intoxicar` is on the list because Infopédia prints [ʃ] first and [ks] second: `intoxicar` [ĩtɔʃiˈkaɾ].

An unstressed ⟨e⟩ or ⟨o⟩ before an ⟨x⟩ with the value [ks] is open. `PT_OPEN_E_BEFORE_X_KS` and `PT_OPEN_O_BEFORE_X_KS` give `anexar` [ɐnɛkˈsaɾ], `complexidade` [kõplɛksiˈdadɨ] and `oxidar` [ɔksiˈdaɾ]. Infopédia prints [ɛ] in 93 of 93 such ⟨e⟩ slots, and [ɔ] in 105 of 107 such ⟨o⟩ slots. The Portal writes `conexão` [ku.nɛk.sˈɐ̃w], `flexível` [flɛk.sˈi.vɛɫ] and `oxigénio` [ɔk.si.ʒˈɛ.nju]. The stem ⟨proxim⟩ has the same open vowel, and the Portal writes `aproximar` [ɐ.pɾɔ.si.mˈaɾ]. One pass of the rules cannot read the value that another rule gives to the ⟨x⟩. For that reason the vowel rules repeat the stem lists of the ⟨x⟩ rules.

pt-AO, pt-MZ and pt-TL take these rules, because the Portal pages for Luanda, Maputo and Díli write the same [ks] and the same open vowel (`conexão` [konɛksˈɐ̃w], `anexar` [anɛksˈaɾ] for Luanda). The Portal is the output of a rule-based generator, so those specs have no speaker data for the context. The creoles, pt-CV, pt-GW, pt-ST, pt-MO and Barranquenho have no source for these contexts and switch the rules off.

## Word-initial ⟨e⟩

The value of an unstressed word-initial ⟨e⟩ depends on its first syllable. Mateus & d'Andrade (1998, D.E.L.T.A. 14(1), p. 26) give the contexts: "Underlying /e/ and /ɛ/ occur as: a) ɛ] when the coda is /L/ (see Elvira); b) as [i] when the rhyme has no coda (see elefante); c) there is some variation between [i], [e] and [E] when the coda is an /R/ (see ermida)". Cunha & Cintra (7th ed., p. 53) write "o [e] inicial absoluto de *enorme*, *erguer*, que se pronuncia geralmente [i]". The spec has five contexts:

| First syllable | Rules | Lattice | Example |
|:---|:---|:---|:---|
| open: ⟨e⟩ + consonant + vowel | `PT_INITIAL_E_OPEN` and its candidates | [i], [e], [ɛ], [ɨ] | `enorme` [iˈnɔɾmɨ], `elefante` [ilɨˈfɐ̃tɨ] |
| closed by ⟨l⟩ or ⟨r⟩ | `PT_INITIAL_E_LIQUID_CODA` and its candidates | [ɛ], [e], [i], [ɨ] | `ermida` [ɛɾˈmidɐ], `elvense` [ɛɫˈvẽsɨ] |
| closed by a stop before a consonant | `PT_CODA_STOP_INITIAL_E_OPEN` and its candidates | [ɛ], [e], [i], [ɨ] | `etnia` [ɛtˈniɐ], `ecdémico` [ɛkˈdɛmiku] |
| closed by another consonant | `PT_INITIAL_E_CODA_CANDIDATE_*` | [e], [ɛ], [i], [ɨ] | `eclipse` [eˈklipsɨ], `ecler` [eˈklɛɾ] |
| ⟨es⟩, ⟨ex⟩, ⟨e⟩ + vowel, ⟨e⟩ + coda nasal | other rules | unchanged | `estar` [iʃˈtaɾ], `eólico` [eˈɔliku], `entrar` [ẽˈtɾaɾ] |

The source gives [i] in an open syllable and [ɛ] before a coda /L/. Before a coda /R/ it gives variation between [i], [e] and [ɛ], so Infopédia decides the order. Infopédia writes [ɛ] first in 50 of the 73 single words with a coda ⟨r⟩. Before a stop and another consonant the `PT_CODA_STOP` rules give [ɛ] (see the section on unstressed vowels before a stop). No source read names the other codas or an obstruent before a liquid. There the default stays [e], and the [ɛ] candidate rests on Infopédia only. In an open syllable Infopédia writes [i] first in 747 of 1,553 single words, [e] in 496 and [ɛ] in 303. Infopédia carries the Lisbon assumption. A silent ⟨h⟩ does not change the position: the ⟨e⟩ of ⟨he⟩ begins the spoken word, and Vigário (2003: 93) writes that an initial front vowel is never [ɨ]. `PT_INITIAL_HE_OPEN` gives [ɛ] by default (`helicóptero` [ɛliˈkɔptɨɾu]). `PT_INITIAL_HE_RAISED` lists the Infopédia stems with [i] (`herói` [iˈɾɔj], `hesitar` [iziˈtaɾ]), and `PT_INITIAL_HE_CLOSE` those with [e] (`herança` [eˈɾɐ̃sɐ]).

Two verbs have their own rule. `PT_INITIAL_E_ERGUER` gives [i] in `erguer` [iɾˈɡeɾ], the value of Vigário (2003: 93, ex. 135) and of the passage of Cunha & Cintra. `PT_INITIAL_E_ECOAR` gives [e] in `ecoar` [eˈkwaɾ], as Infopédia does. A stressed word-initial ⟨e⟩ keeps the `word_initial` row and the word lists: `elmo` [ˈɛɫmu]. The conjunction `e` stays [i].

## Word-initial ⟨o⟩

An unstressed word-initial ⟨o⟩ is [ɔ]. `PT_INITIAL_O_OPEN` gives `obter` [ɔbˈteɾ], `ovelha` [ɔˈveʎɐ] and `opinião` [ɔpiˈnjɐ̃w̃]. Cruz-Ferreira (1999: 130) writes `obrigar` as [ɔbɾiˈgaɾ] in her Lisbon transcription. Infopédia writes [ɔ] in 1,126 of the 1,195 single words that the rule changes. Infopédia carries the Lisbon assumption.

The grammar gives two other values. Cunha & Cintra (7th ed., p. 51) reduce an unstressed back vowel to [u]. On p. 53 they name the exception "o [o] inicial absoluto de *ovelha*, *obter*, *opinião*", which is the careful-speech value. The lattice keeps both values. The slot ranks [ɔ], then [u], then [o]. The rules `PT_INITIAL_O_CANDIDATE_U` and `PT_INITIAL_O_CANDIDATE_O` set that order and do not change the transcription.

Before a coda nasal the vowel stays nasal: `ondular` [õduˈlaɾ]. The guard `PT_INITIAL_O_KEEP_BEFORE_CODA_NASAL` keeps the rule off there. The article `o` stays [u]. A stressed word-initial ⟨o⟩ keeps the `word_initial` row and the word lists: `olho` [ˈoʎu], `olhos` [ˈɔʎuʃ]. Infopédia writes [o] in some stem families, such as `orelha` and `ostra`. These are facts about single words, and the rule does not cover them.

A word-initial ⟨h⟩ has no sound, so the ⟨o⟩ after it begins the spoken word. The `PT_INITIAL_HO` rules give that ⟨o⟩ the same ranking: `hospital` [ɔʃpiˈtaɫ], `hotel` [ɔˈtɛɫ]. Infopédia gives [ɔ] as the first reading in 221 of the 274 single words that these rules change. In 43 it gives [u] first, and 28 of these words list [ɔ] as the second reading (`horrível`, `homenagem`). A stressed ⟨ho⟩ keeps its reading: `homem` [ˈɔmɐ̃j̃], `hora` [ˈɔɾɐ]. `hoje` [ˈoʒɨ] takes its close vowel from a word list (see [Function words](#function-words)). Before a coda nasal the vowel stays nasal: `honrar` [õˈʁaɾ].

## Coda vowel nasalisation

A vowel before a nasal ⟨m⟩ or ⟨n⟩ in the same syllable becomes nasal. This happens word-finally or before another consonant. The nasal consonant joins the vowel and is not a separate segment (Mateus & d'Andrade 2000, ch. 2, *Nasality*). Portuguese has five nasal vowels, /ɐ̃ ẽ ĩ õ ũ/:

| Spelling | Oral base | Nasal vowel | Example |
|:---|:---:|:---:|:---|
| ⟨am an⟩ | [a] to [ɐ] | [ɐ̃] | `campo` [ˈkɐ̃pu], `cantar` [kɐ̃ˈtaɾ], `ambos` [ˈɐ̃buʃ] |
| ⟨em en⟩ | [ɛ] to [e] | [ẽ] | `tempo` [ˈtẽpu], `entre` [ˈẽtɾɨ] |
| ⟨im in⟩ | [i] | [ĩ] | `sim` [ˈsĩ], `fim` [ˈfĩ], `lindo` [ˈlĩdu] |
| ⟨om on⟩ | [ɔ] to [o] | [õ] | `bom` [ˈbõ], `onde` [ˈõdɨ] |
| ⟨um un⟩ | [u] | [ũ] | `mundo` [ˈmũdu], `um` [ˈũ] |

The process uses both maps, as in the [Barranquenho](ext-PT-x-barranco.md) spec.

The pre-lexical map makes the vowel nasal. The `positional_graphemes` entries for ⟨m⟩ and ⟨n⟩ map the coda positions (`before_consonant`, `word_final`) to one combining tilde, U+0303. The tilde replaces the nasal consonant and attaches to the vowel before it. An ⟨m⟩ or ⟨n⟩ between vowels matches no coda key, so it stays a consonant and the vowel stays oral: `cama` [ˈkɐmɐ], `ano` [ˈɐnu], `nome` [ˈnomɨ].

The post-lexical map sets the vowel quality. Five rules move the vowel to the oral base of its nasal vowel when the next segment is the tilde. The rule `PT_NASAL_A_RAISE` changes a to ɐ, `PT_NASAL_E_RAISE` changes ɛ to e and `PT_NASAL_O_RAISE` changes ɔ to o.

The rules `PT_NASAL_O_UNRED` and `PT_NASAL_E_UNRED` undo the reduction of an unstressed ⟨o⟩ and ⟨e⟩ (see below). The tilde comes only from the ⟨m n⟩ slot, so a vowel never gets two tildes. A lexical ⟨i⟩ or ⟨u⟩ needs no rule, because [ĩ ũ] have the same oral base as [i u].

### Stressed ⟨a⟩ before an onset nasal

The rule `PT_STRESSED_A_BEFORE_NASAL` raises a stressed plain ⟨a⟩ to [ɐ] before an onset /m n ɲ/: `cama` [ˈkɐmɐ], `banho` [ˈbɐɲu], present `falamos` [fɐˈlɐmuʃ]. A written ⟨á⟩ keeps [a], so preterite `falámos` is [fɐˈlamuʃ]. Cunha & Cintra (7th ed., p. 49) give both facts. Other oral vowels before an onset nasal do not change.

The value varies by region. Lao, Rodrigues & Brissos (2020, p. 308) give [a] and [ã] in the Northwest, [ɐ] in Trás-os-Montes, Beira Alta, Beira Litoral and Estremadura, and [ɐ̃] elsewhere. So the Minho, Braga, Viana, Porto and Alfena specs disable the rule, and the Alentejo and Algarve specs give [ɐ̃]. The Terceira spec disables the rule too, because its a-metaphony gives [ɔ] in `ramo`. The paper covers the mainland only, so the Azores, Madeira and Macau specs disable the rule for lack of a source, as do the African specs.

### Reduced ⟨o⟩ and ⟨e⟩ before a nasal

Unstressed vowel reduction changes ⟨o⟩ to [u], which would give `contar` as [kũˈtaɾ]. Before a coda nasal the reduction does not apply. An unstressed ⟨o⟩ there is the nasal mid vowel [õ], never [ũ] (Mateus & d'Andrade 2000, ch. 2, *Nasality*). The pre-lexical map has already reduced the vowel to [u] when the allophone layer runs. So `PT_NASAL_O_UNRED` changes that [u] back to [o] before the tilde: `contar` [kõˈtaɾ], `comprar` [kõˈpɾaɾ], `bondade` [bõˈdadɨ], `pombal` [põˈbaɫ], `montanha` [mõˈtɐɲɐ], `bombom` [bõˈbõ].

The rule has a grapheme condition (`AllophoneRule.grapheme`). It fires only on a reduced ⟨o⟩. A lexical ⟨u⟩ before a nasal keeps its high [ũ]: `um` [ˈũ], `mundo` [ˈmũdu], `algum` [aɫˈɡũ], `segundo` [sɨˈɡũdu]. Both vowels are the phoneme [u] at that point, and only the spelling tells them apart. The pt-BR spec and the non-reducing varieties (pt-AO, pt-MZ, pt-TL) do not reduce ⟨o⟩ to [u]. Their ⟨o⟩ before a nasal is already [o], so the rule has no effect there.

The rule `PT_NASAL_E_UNRED` does the same for ⟨e⟩. An unstressed ⟨e⟩ before a coda nasal is [ẽ], not a reduced vowel: `entender` [ẽtẽˈdeɾ], `pensar` [pẽˈsaɾ]. Cruz-Ferreira (1999) lists no nasal counterpart of the unstressed [ɨ]. The rule note gives the quote.

### Word-final ⟨-em⟩, ⟨-en⟩ and ⟨-er⟩

A word-final ⟨-em⟩ is the nasal diphthong [ɐ̃j̃] (Mateus & d'Andrade 2000, ch. 4, and Cruz-Ferreira 1995). `PT_FINAL_EM_NUCLEUS` sets the nucleus [ɐ] and `PT_FINAL_EM_GLIDE` adds the glide: `bem` [ˈbɐ̃j̃], `homem` [ˈɔmɐ̃j̃]. The `PT_FINAL_ENS_*` rules do the same for the plural ⟨-ens⟩ (`homens` [ˈɔmɐ̃j̃ʃ]), and `PT_FINAL_AM_GLIDE` gives ⟨-am⟩ as [ɐ̃w̃] (`falam` [ˈfalɐ̃w̃]).

A learned noun in ⟨-en⟩ keeps a final consonant. Infopédia gives `hífen` [ˈifɛn], `pólen` [ˈpɔlɛn] and `abdómen` [ɐˈbdɔmɛn]. The ⟨-em⟩ diphthong rules match ⟨m⟩ only, so these words never get [ɐ̃j̃]. `PT_FINAL_EN_NUCLEUS` sets the open vowel [ɛ] and `PT_FINAL_EN_CODA` sets the consonant [n]. The spec gives `hífen` [ˈifɛn], `pólen` [ˈpɔlɛn] and `abdómen` [ɐbˈdɔmɛn]. The plural `hífenes` has no word-final ⟨n⟩ and gives [ˈifɨnɨʃ].

The stressed ⟨e⟩ of an infinitive in ⟨-er⟩ is close-mid [e]: `comer` [kuˈmeɾ], `ter` [ˈteɾ], `entender` [ẽtẽˈdeɾ]. Spelling does not show open or close quality. So the pre-lexical map writes [ɛ] for every stressed ⟨e⟩, and `PT_ER_CLOSE` closes it before a word-final ⟨r⟩. A word list, `PT_LEX_OPEN_ER`, keeps the open vowel of the nouns and loan words that Infopédia writes with [ɛ]: `mulher` [muˈʎɛɾ], `talher` [tɐˈʎɛɾ], `qualquer` [kwaɫˈkɛɾ], `quer` [ˈkɛɾ], `mister` [miʃˈtɛɾ].

The Baixo-Minho specs `pt-PT-x-porto` and `pt-PT-x-braga` diphthongise both: `comer` [kuˈmjeɾ] and `mulher` [muˈʎjɛɾ]. The African and Asian varieties and Barranquenho switch off `PT_ER_CLOSE`, `PT_LEX_OPEN_ER`, `PT_FINAL_EN_NUCLEUS` and `PT_FINAL_EN_CODA`, and keep their own output. The rule notes carry the sources.

### Engine guard: the nasal tilde attaches only to a vowel

The coda ⟨m n⟩ slot carries an oral consonant fallback, [m] or [n], below the tilde in the beam. An engine guard in the beam expansion of the IR interpreter (`orthography2ipa/ir/interpreter.py`) drops the tilde branch when the phoneme before it is not an oral vowel or a nasal-diphthong glide. The fallback consonant then wins. The guard keeps the output valid IPA in two cases:

1. The ⟨gu⟩ to [ɡ] vowel drop (`algum`, `segundo`) leaves a consonant before the coda slot. The tilde does not attach to the [ɡ].
2. In ⟨nn⟩ loans (`inn` [ˈĩn], `Finn` [ˈfĩn]), a second nasal slot does not put a second tilde on a vowel that is already nasal.

A tilde that lands on a vowel is never touched, so the nasal diphthongs ⟨ão ãe õe⟩, with their glides [w̃ j̃], do not change.

The design avoids two other collisions:

- The digraphs ⟨nh⟩ and ⟨lh⟩ stay whole. Longest-match tokenisation reads ⟨nh⟩ as one grapheme, [ɲ], before the rule for a single ⟨n⟩ can see it. So the ⟨n⟩ of ⟨nh⟩ never makes the vowel before it nasal: `banho` [ˈbɐɲu].
- The nasal diphthongs ⟨ão ãe õe⟩ are whole graphemes, [ɐ̃w̃], [ɐ̃j̃] and [õj̃], with no separate ⟨m n⟩. The coda-nasal rules do not touch them: `pão` [ˈpɐ̃w̃], `mãe` [ˈmɐ̃j̃], `põe` [ˈpõj̃].

## Stressed ⟨e⟩ and ⟨o⟩ in suffix endings

Spelling does not show whether an unmarked stressed ⟨e⟩ or ⟨o⟩ is open or close. The pre-lexical map writes the open vowel, [ɛ] and [ɔ]. In Infopédia, outside the suffix classes below, the open vowel is the more frequent one, so the default stays open.

A suffix class is different, because its stressed vowel has one value. Seven post-lexical rules close the vowel of these word-final endings:

| Rule | Ending | Example |
|:---|:---|:---|
| `PT_SUFFIX_EZ_CLOSE` | ⟨-ez⟩ | `rapidez` [ʁɐpiˈdeʃ] |
| `PT_SUFFIX_EZA_ESA_CLOSE` | ⟨-eza -esa⟩ | `beleza` [bɨˈlezɐ], `mesa` [ˈmezɐ] |
| `PT_SUFFIX_EMA_CLOSE` | ⟨-ema⟩ | `sistema` [siʃˈtemɐ] |
| `PT_SUFFIX_ESCO_CLOSE` | ⟨-esco -esca⟩ | `dantesco` [dɐ̃ˈteʃku] |
| `PT_SUFFIX_OR_CLOSE` | ⟨-or⟩ | `trabalhador` [tɾɐbɐʎɐˈdoɾ], `amor` [ɐˈmoɾ] |
| `PT_SUFFIX_OSO_CLOSE` | ⟨-oso⟩ | `famoso` [fɐˈmozu] |
| `PT_SUFFIX_ONHO_CLOSE` | ⟨-onho -onha⟩ | `risonho` [ʁiˈzoɲu] |

Cunha and Cintra name each ending as a suffix. The rule notes quote the grammar and give the Infopédia counts behind each rule. The words that Infopédia writes with the open vowel are in two lists that come before the rules, `PT_LEX_OPEN_E_SUFFIX` and `PT_LEX_OPEN_O_SUFFIX`. They hold the comparatives `melhor` [mɨˈʎɔɾ], `pior` [ˈpjɔɾ], `maior` [maˈjɔɾ] and `menor` [mɨˈnɔɾ], and also `suor`, `reza` and `pesca`. The ⟨e⟩ list also holds the verb forms `pesa`, `preza`, `despreza`, `pesco`, `rema` and `crema`, because the verb form of a homograph has the open vowel.

### In listed words

The rules `PT_WORD_CLOSE_E` and `PT_WORD_CLOSE_O` list frequent words with a close vowel that no ending shows: `teve` [ˈtevɨ], `devo` [ˈdevu], `conheço` [kuˈɲesu], `cabeça` [kɐˈbesɐ], `senhora` [sɨˈɲoɾɐ], `foste` [ˈfoʃtɨ]. `PT_WORD_OPEN_E` and `PT_WORD_OPEN_O` list words that another rule closes: `ordem` [ˈɔɾdɐ̃j̃], `major` [mɐˈʒɔɾ]. A dictionary word is in a list only when Infopédia gives the height and WikiPron, if it has the word, gives it too. A form that only WikiPron has is in a list only when WikiPron gives one height. The verb forms follow the conjugation of Cunha and Cintra (pp. 429-433).

### Before ⟨m⟩ and ⟨n⟩

A stressed ⟨e⟩ or ⟨o⟩ before ⟨m⟩ or ⟨n⟩ and a final ⟨a⟩ or ⟨o⟩ is close, with or without a final ⟨s⟩: `pena` [ˈpenɐ], `pequeno` [pɨˈkenu], `zona` [ˈzonɐ], `sono` [ˈsonu], `aromas` [ɐˈɾomɐʃ]. Cunha and Cintra (p. 85) say that these vowels are close or open in Portugal, and they give no rule for the choice. The rules follow the Infopédia headwords. `scripts/count_pt_stressed_mid_vowels.py` makes the counts from the unified pronunciation lexicon:

| Ending | Headwords with the close vowel |
|:---|:---|
| ⟨-eno⟩ | 139 of 142 |
| ⟨-ona⟩ | 115 of 116 |
| ⟨-oma⟩ | 112 of 113 |
| ⟨-ema⟩ | 99 of 99 |
| ⟨-ena⟩ | 75 of 77 |
| ⟨-ono⟩ | 25 of 29 |
| ⟨-omo⟩ | 23 of 29 |
| ⟨-emo⟩ | 11 of 13 |

The lists `PT_LEX_OPEN_E_BEFORE_NASAL` and `PT_LEX_OPEN_O_BEFORE_NASAL` hold the words that Infopédia writes with the open vowel: `remo` [ˈʁɛmu], `carbono` [kɐɾˈbɔnu], `cromo` [ˈkɾɔmu]. Before a final ⟨e⟩ the dictionary has the open vowel, so the rules do not apply there: `telefone` [tɨlɨˈfɔnɨ], `fome` [ˈfɔmɨ]. The word `nome` and its compounds have their own list, with the close vowel: `nome` [ˈnomɨ].

The first person plural in ⟨-emos⟩ and ⟨-omos⟩ is in the same context, and it is close: `temos` [ˈtemuʃ], `podemos` [puˈdemuʃ], `somos` [ˈsomuʃ]. Ciberdúvidas (consultório 37720) says that the vowel is "sempre fechada" in the regular verbs of the second conjugation, and that only the irregular verbs have an open vowel in the preterite. The list `PT_STRONG_PRETERITE_EMOS_OPEN` holds those preterites: `pudemos` [puˈdɛmuʃ], `fizemos` [fiˈzɛmuʃ], `tivemos` [tiˈvɛmuʃ]. The word `demos` gets the reading of the preterite.

The stem-stressed forms of a first-conjugation verb keep the open default: `toma` [ˈtɔmɐ], `funciona` [fũˈsjɔnɐ], `ordena` [ɔɾˈdɛnɐ], `telefona` [tɨlɨˈfɔnɐ]. The sources differ on these forms. Cunha and Cintra (p. 431) print the close vowel for Portugal. Infopédia has the open vowel in `toma` and in `remo`, which are two of the examples of that page, and the Portugal readings of the English Wiktionary have it in every form of the class. So three rules keep these forms out of the close rules. `PT_VERB_IONAR_OPEN` matches the spelling ⟨-iona -iono⟩ of the verbs in -ionar. The lists `PT_LEX_VERB_OPEN_E_BEFORE_NASAL` and `PT_LEX_VERB_OPEN_O_BEFORE_NASAL` hold the forms of frequent verbs. A noun with the same stem is close: `abandono` [ɐbɐ̃ˈdonu] against `abandona` [ɐbɐ̃ˈdɔnɐ]. A form in ⟨-am⟩ is outside the rules and keeps the default: `tomam` [ˈtɔmɐ̃w̃]. A verb form that no list holds gets the close vowel of the context.

### In hiatus

A stressed ⟨o⟩ before a final ⟨a⟩, ⟨o⟩ or ⟨e⟩ is close: `pessoa` [pɨˈsoɐ], `boas` [ˈboɐʃ], `voo` [ˈvou], `perdoe` [pɨɾˈdoɨ]. Cunha and Cintra give the close vowel for the words in ⟨-oo⟩ (p. 85) and for the verbs in -oar (p. 431), and the 83 Infopédia headwords in ⟨-oa⟩ and ⟨-oo⟩ that the script counts have it. The count leaves out a word with a vowel letter before the ending; one such word, the rare `eoo`, has the open vowel. The rules need the end of the word after the second vowel, or a final ⟨s⟩ or ⟨m⟩, so a loanword such as `snowboard` is outside them.

### Regular plurals

A regular plural keeps the vowel of its singular. Four rules close the plural of the suffix endings: `valores` [vɐˈloɾɨʃ], `vezes` [ˈvezɨʃ], `meses` [ˈmezɨʃ], `empresas` [ẽˈpɾezɐʃ], `risonhos` [ʁiˈzoɲuʃ]. Cunha and Cintra (pp. 197-198) list the nouns that open the vowel in the plural, and each of them is a noun in ⟨-o⟩. The lists `PT_LEX_OPEN_ORES` and `PT_LEX_OPEN_E_SIBILANT_PLURAL` hold the forms with the open vowel: `maiores` [maˈjɔɾɨʃ], `teses` [ˈtɛzɨʃ], `pesas` [ˈpɛzɐʃ], and the second person of a verb such as `chores` [ˈʃɔɾɨʃ]. These endings are also verb forms of rare verbs (`valores` of *valorar*), and the rules give the reading of the noun.

### Nouns that are also verb forms

Some nouns with a close vowel have the spelling of a first person verb form with the open vowel: `controlo`, `governo`, `concerto`. The lists `PT_LEX_NOUN_CLOSE_O` and `PT_LEX_NOUN_CLOSE_E` give the reading of the noun, which is the dictionary entry: `controlo` [kõˈtɾolu], `governo` [ɡuˈveɾnu], `segredo` [sɨˈɡɾedu], `boca` [ˈbokɐ], `rede` [ˈʁedɨ]. The spec cannot read the word class, so the verb form gets the same vowel.

### Forms of the strong perfect stems

A verb with a strong perfect stem has an open [ɛ] in the endings of that stem. `PT_STRONG_STEM_ER_OPEN` lists the future subjunctive, before the rule that closes the ⟨-er⟩ of an infinitive: `tiver` [tiˈvɛɾ], `quiser` [kiˈzɛɾ], against `ter` [ˈteɾ]. The spelling shows the open vowel in the accented forms of the same stems (`pusésseis`, `fizéramos`), and the unaccented forms are an inference from them. For the same reason `eram` [ˈɛɾɐ̃w̃] follows `éramos`, and `fosse` [ˈfosɨ] and `foram` [ˈfoɾɐ̃w̃] follow `fôsseis`.

The feminine and the plural of ⟨-oso⟩ keep the open vowel, because only the masculine singular closes it. The gate of `PT_SUFFIX_OSO_CLOSE` is the word-final ⟨o⟩, so these forms do not match: `famosa` [fɐˈmɔzɐ], `famosos` [fɐˈmɔzuʃ].

Other word lists set the height of frequent words outside the suffix classes. The lists `PT_LEX_CLOSE_O` and `PT_LEX_CLOSE_E` pin a close vowel (`sopa`, `como`, `fresco`). `PT_LEX_CLOSE_O` also holds the 25 single words in ⟨-orto⟩, because Infopédia writes [o] in all of them: `porto` [ˈpoɾtu], `desporto` [dɨʃˈpoɾtu], `morto` [ˈmoɾtu], `conforto` [kõˈfoɾtu]. A suffix rule would also catch verb forms such as `suporto`, so the words stay in a list. The list also holds words of the Cunha and Cintra class of close-vowel nouns that open in the plural, where Infopédia writes [o]: `corpo` [ˈkoɾpu], `povo` [ˈpovu], `jogo` [ˈʒoɡu]. Their plurals keep the open vowel: `corpos` [ˈkɔɾpuʃ]. The same page lists nouns that keep the close vowel in the plural, and the list holds both forms: `bolo` [ˈbolu], `bolos` [ˈboluʃ]. A stressed word-initial ⟨o⟩ takes the close first value of its row, so `PT_LEX_OPEN_O` names `olhos`, `ossos` and `ovos`. The lists `PT_LEX_OPEN_O` and `PT_LEX_OPEN_E` pin an open vowel (`sol`, `forte`, `terra`, `dez`). The rule `PT_LEX_X_S` gives the ⟨x⟩ of the stem ⟨troux-⟩ of *trazer* as [s].

Porto, Braga and Terceira have their own process for the stressed mid vowels, so they switch these rules off. The African and Asian varieties, Barranquenho and the creoles also switch them off, because no source for them was read.

## Stressed ⟨e⟩ before a palatal consonant

A stressed ⟨e⟩ before ⟨lh nh j ch⟩ is the close [e]: `fecho` [ˈfeʃu], `espelho` [iʃˈpeʎu], `telha` [ˈteʎɐ], `tenho` [ˈteɲu]. Cunha & Cintra (7th ed., p. 431, obs. 1.ª b and c) give the verbs of this class "no português de Portugal, com [e] ou [ɐ] nas formas rizotônicas" (`fecho`, `desejo`, `aparelho`, `empenho`). They give [ɛ] only for *invejar*, *embrechar*, *frechar* and *vexar*. On p. 49 they place the [ɐ] in Lisbon speech, with the nouns *rei*, *tenho* and *telha*. So the rules take nouns as well as verbs.

The rules `PT_STRESSED_E_PREPALATAL_CLOSE`, `PT_STRESSED_E_PREPALATAL_CANDIDATE_LISBON` and `PT_STRESSED_E_PREPALATAL_CANDIDATE_OPEN` rank the slot [e], [ɐ], [ɛ]. They leave out ⟨x⟩, which is often [ks] (`complexo`), and ⟨g⟩ before ⟨e i⟩. An unstressed ⟨e⟩ keeps its reduction: `fechar` [fɨˈʃaɾ].

In the 378 single Infopédia words of this class that no word list holds, Infopédia gives an [e] reading in 325, mostly second after the Lisbon [ɐ]: `fecho` [ˈfɐ(j)ʃu, ˈfeʃu]. It gives [ɛ] first in 27, such as `velho`, `flecha` and `brejo`. Those words are lexical. `PT_LEX_OPEN_E_PREPALATAL` lists `velho` [ˈvɛʎu] and `evangelho`, and the rules give the others [e]. Infopédia carries the Lisbon assumption.

`pt-PT-x-lisbon` switches the rules off and keeps `LX_STRESSED_E_PREPALATAL`, which gives [ɐ]. An ⟨x⟩ with the value [ks] is not a palatal consonant: `LX_STRESSED_E_BEFORE_X_KS` and `LX_STRESSED_E_BEFORE_FINAL_X` keep the [ɛ] of `sexo` [ˈsɛksu] and `telex` in that spec, and the Portal rows of the unified pronunciation lexicon write `sexo` [sˈɛksu] and `fecho` [fˈɐʃu] for Lisbon. Porto and Braga switch them off, because their diphthongisation of the tonic mid vowels must reach the vowel first.

## Function words

The stressed vowel of a function word or a frequent adverb is a fact of the word. These rules give it, and each word in them has a source:

| Rule | Value | Words |
|:---|:---|:---|
| `PT_LEX_REDUCED_A` | [ɐ] | `cada` [ˈkɐdɐ], `para` [ˈpɐɾɐ], `mas` [ˈmɐʃ] |
| `PT_LEX_FUNCTION_CLOSE_E` | [e] | `aquele` [ɐˈkelɨ], the contractions `deste`, `desse`, `daquele`, `dele` and the others, `mesmo` [ˈmeʒmu], `desde`, `menos`, `apenas`, `cedo` |
| `PT_LEX_FUNCTION_OPEN_E` | [ɛ] | `esta` [ˈɛʃtɐ], `essa`, `aquela`, `ela` [ˈɛlɐ], their plurals and contractions |
| `PT_LEX_FUNCTION_CLOSE_O` | [o] | `connosco`, `convosco`, `hoje` [ˈoʒɨ] |
| `PT_LEX_FUNCTION_OPEN_O` | [ɔ] | `ora` [ˈɔɾɐ] |
| `PT_LEX_TODO_CLOSE` | [o] | `todo` [ˈtodu], `toda`, `todos`, `todas` |
| `PT_LEX_VOCE_OPEN_O` | pretonic [ɔ] | `você` [vɔˈse], `vocês` |
| `PT_LEX_SOB_CLOSE_O` | atonic [o] | `sob` [sob] |

Infopédia gives most of the readings. WikiPron pt-PT gives the plurals and contractions that Infopédia does not list. Cruz-Ferreira (1999, Handbook of the IPA, p. 130) writes `aquele` [ɐˈkel], `mas` [mɐʃ] and `todo` [ˈtodu]. A native-speaker report gives `cada` [ˈkɐdɐ] and calls [ˈkadɐ] the Brazilian reading.

The masculine and feminine forms differ: `aquele` [ɐˈkelɨ] against `aquela` [ɐˈkɛlɐ], `dele` [ˈdelɨ] against `dela` [ˈdɛlɐ]. Cunha & Cintra (7th ed., pp. 291 and 343) list the forms with no pronunciation, and no source read states the alternation, so the rules hold word lists. `este`, `esse` and `ele` and their plurals are not in the lists, because the word-initial ⟨e⟩ row already ranks [e] first. That row ranked [e] first for `esta`, `essa` and `ela` too, which is wrong.

A homograph keeps its other reading as a lattice candidate. `para` ranks [ɐ], [a]: the [a] is the verb form of *parar*, which Cunha & Cintra (p. 87) list with the preposition among the homographs that lost the differential accent. `todo` ranks [o], [ɔ]: the [ɔ] is the noun *o todo* (Infopédia [ˈtodu, ˈtɔdu]).

`sob` is atonic. Cunha & Cintra (p. 69) list it among the atonic monosyllables, and Infopédia writes it [sob] with no stress mark, so `stress.cliticless_words` holds it. The same page lists `mas`, but Infopédia marks `mas`, and every spec that inherits the pt-PT stress block shares that list, the creoles among them. So `mas` keeps its stress mark and takes [ɐ] from a rule that a spec can switch off. `sequer` joins `PT_LEX_OPEN_ER` with the open vowel of `quer` [ˈkɛɾ].

The European dialect specs inherit the rules. Porto, Braga and Terceira switch off the rules that set a stressed mid vowel, as they switch off the other `PT_LEX` lists, because their own stressed mid-vowel process must reach the vowel first. The 18 specs that keep their own vowels switch off all of them. These specs share the pt-PT stress block, so `sob` is atonic there too. `pt-BR` does not inherit them.

## Coda consonants

EP has three coda consonant processes that the pre-lexical map cannot reach cleanly at word edges. They are `allophone_rules` keyed on `syllable_position: "coda"`:

| Rule id | Process | Example |
|:---|:---|:---|
| `PT_CODA_L_DARK` | velarised coda /l/ to [ɫ] | `sol` [ˈsɔɫ], `alto` [ˈaɫtu] |
| `PT_CODA_S_HUSH` | coda /s/ to [ʃ] (*chiado*) | `pasta` [ˈpaʃtɐ] |
| `PT_CODA_Z_HUSH` | coda /z/ to [ʒ] | the voiced counterpart |

An onset /l/ or /s/ does not change: `bola` [ˈbɔlɐ], `casa` [ˈkazɐ].

The coda sibilant values are the standard (Lisbon) realisation. Some northern and island dialects keep an apico-alveolar [s̺] in the coda. The `pt-PT-x-*` specs carry those differences. They inherit these three rules by id and override only what differs (see [how the dialect specs inherit](pt-PT-dialects.md#how-the-dialect-specs-inherit-from-pt-pt)).

## The strong rhotic after a coda

An ⟨r⟩ that starts a syllable after a coda consonant or a nasal vowel is the strong rhotic [ʁ], the value of ⟨rr⟩ in `carro` [ˈkaʁu]. `PT_STRONG_R_AFTER_CODA` gives [ʁ] after the ⟨n⟩ or ⟨m⟩ of a nasal vowel, a coda ⟨s⟩ and a coda ⟨l⟩: `honra` [ˈõʁɐ], `genro` [ˈʒẽʁu], `Israel` [iʒʁɐˈɛɫ], `melro` [ˈmɛɫʁu], `desrespeito` [dɨʒʁɨʃˈpejtu]. Pereira (2020: 11) lists these contexts and cites Mateus e Andrade (2000: 15) and Mateus, Falé & Freitas (2016: 135-136) for them. The condition is the letter, so ⟨ch⟩, which also spells [ʃ], keeps the tap after it (`Christo`). Infopédia's readings write the strong rhotic after ⟨n⟩ in 180 of 182, after ⟨l⟩ in 126 of 126 and after ⟨s⟩ in 77 of 77.

The tap stays in a branching onset (`prato` [ˈpɾatu]) and after a diphthong (`feira` [ˈfejɾɐ]). The coda sibilant before the strong rhotic is voiced, because `PT_CODA_S_VOICING_INTERNAL` reads the tap and [ʁ] alike. The `pt-PT-x-*` dialect specs inherit the rule. The specs whose strong rhotic is not [ʁ], and the creoles, disable it by id.

## External /s/-sandhi

A word-final coda /s/ is [ʃ] alone and before a voiceless consonant. Across a word boundary it changes with the next word. Three `sandhi_rules` set the value:

| Rule id | Context | Value | Example |
|:---|:---|:---|:---|
| `PT_FINAL_S_PREVOCALIC_VOICE` | `…s#` + `#V…` | [z] | `estás a ver` [iʃˈtaz ɐ ˈveɾ], `os amigos` [uz ɐˈmiɡuʃ] |
| `PT_CODA_S_VOICING` | `…s#` + `#[voiced C]…` | [ʒ] | `estás bem` [iʃˈtaʒ ˈbɐ̃j̃], `as bocas` [ɐʒ ˈbɔkɐʃ], `os dois` [uʒ ˈdojʃ] |
| `PT_CODA_S_BEFORE_ZH` | `…Vs#` + `#ʒ…` | deleted | `mais giro` [ˈmaj ˈʒiɾu], `as janelas` [ɐ ʒɐˈnɛlɐʃ] |

Before a vowel, the final sibilant joins the next syllable and is voiced to the alveolar [z]. Before a voiced consonant, it takes the voicing of that consonant and is the post-alveolar [ʒ] (Mateus & d'Andrade 2000, ch. 2). Before a voiceless consonant it stays [ʃ]: `estás feliz` [iʃˈtaʃ fɨˈliʃ]. A single word does not change: `estás` [iʃˈtaʃ].

The `right_context` of `PT_CODA_S_VOICING` is `^[ˈˌ]?[bdɡvzmnɲɾʁlʎ]`. The optional stress mark lets it fire on a next word that starts with a stressed syllable, such as `bocas` [ˈbokɐʃ]. The velar in the class is IPA ɡ (U+0261), the code point the engine emits, so `os gatos` gives [oʒ ˈɡatuʃ]. An ASCII g (U+0067) in its place never matches.

Before /ʒ/ the sibilant is deleted: "Syllable-final /ʃ/ occurs as [ʒ] before a voiced consonant (except before /ʒ/ itself, where it is deleted)" (Cruz-Ferreira 1999: 128). The voiced class of `PT_CODA_S_VOICING` leaves /ʒ/ out, so the two rules never compete. The source speaks of a syllable-final /ʃ/, so the `left_context` of `PT_CODA_S_BEFORE_ZH` needs a vowel before the [ʃ] in the same word. A word that is only [ʃ], such as the letter s, has no syllable and keeps its sibilant: `s jogos` [ˈʃ ˈʒɔɡuʃ], `S João` [ˈʃ ʒuˈɐ̃w̃].

The standard [z] before a vowel is well documented (Mateus & d'Andrade 2000, ch. 2). Wikipedia, *Portuguese phonology*, section Consonant sandhi, gives `bons amigos` [bõz ɐˈmiɣuʃ]. Every `pt-PT-x-*` spec inherits both rules by id. Some dialects use [ʒ] before a vowel as well. The [dialect page](pt-PT-dialects.md#s-sandhi-before-a-vowel) gives the value of each spec and its sources.

## Not modelled

Spirantisation of the voiced stops between vowels (/b d ɡ/ to [β ð ɣ], Mateus & d'Andrade 2000) is a real EP process, but the spec does not encode it. Every available `pt` gold (`infopedia_pt`, `ep_dialects`, WikiPron) is broad and writes the plain stops. So no gold rewards the rule. It is left for a narrow-transcription task. The rule for shipping a rule is that it is correct and that it is neutral or better on an adequate gold.

## Gold sets that disagree with the spec

Two gold sets write some processes differently from the spec. See [../evaluation/generated/scoreboard.md](../evaluation/generated/scoreboard.md) for the scores.

WikiPron writes the EP coda /l/ as a plain [l]. So `PT_CODA_L_DARK` disagrees with the WikiPron `pt` row, while the narrow human gold sets agree with it. The rule stays, because it is correct and the higher-quality gold sets support it.

`styletts2_phonemes` is a machine gold from an espeak-style phonemiser. It writes a coda nasal as a nasal vowel plus a nasal consonant or [ŋ] (`campo` as `kˈɐ̃mpʊ`, `conde` as `kˈoŋdɨ`). The standard broad transcription, and every higher-quality gold here, puts the consonant into the nasal vowel (`campo` [ˈkɐ̃pu]). The spec follows the standard.

## Other notes

Portuguese keeps the /v/ and /b/ distinction, which Castilian lost: `vinho` [ˈviɲu], `bebe` [ˈbɛbɨ]. The nasal vowels and nasal diphthongs (⟨ão ãe õe⟩) are diagnostic, and they drive the placement of final stress.

A doubled consonant letter in a loan reads as one consonant, because the spec sets `collapse_geminates`. So `lobby` is [ˈlɔbi] and `hobby` is [ˈɔbi], as Priberam gives them (|lóbi|, |óbi|). The pass merges only two identical consonants. In ⟨sc⟩ the coda [ʃ] differs from the [s] after it, so `nascer` [nɐʃˈseɾ] keeps both.

---
[← Pyrenean-valley Aragonese subdialects](an-valleys.md) · [Home](../index.md) · [European Portuguese dialects →](pt-PT-dialects.md)
