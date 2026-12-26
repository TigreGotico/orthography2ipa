# Brazilian Portuguese (pt-BR)

<!-- agent-hint
covers: what the Brazilian Portuguese spec models, which field holds each process and the transcription of each example
source: `orthography2ipa/data/pt-BR.json`, `orthography2ipa/data/pt-PT-x-medieval.json`, `tests/test_pt_br_allophony.py`, `tests/test_br_dialects.py`
generated: no
verify: `PYTHONPATH=$PWD python -c 'import re,sys;from orthography2ipa import transcribe as t;c,p=sys.argv[1:];r=[(w,f) for l in open(p,encoding="utf-8") if l[:1]=="|" for w,f in re.findall(r"\x60([^\x60]+)\x60 \[([^]]+)\]",l)];b=[x for x in r if t(x[0],c)!=x[1]];print(len(r),b);sys.exit(bool(b) or not r)' pt-BR docs/languages/pt-BR.md`
see: `docs/languages/pt-BR-dialects.md`, `docs/languages/pt-UY.md`, `docs/languages/pt-PT.md`
-->

| Field | Value |
|:---|:---|
| Code | `pt-BR` |
| Family | Indo-European > Italic > Romance > Ibero-Romance |
| Script | Latin (alphabet) |
| Quality tier | production |
| Parent | `pt-PT-x-medieval` |
| Sources | Barbosa & Albano (2004, JIPA), Cristófaro Silva (2025), Mendonça & Oliveira (2019), Moraes & Wetzels (1992), Collischonn (2004), Romano & Seabra (2017), Nascimento (2015), Bagno (2012), Battisti & Moras (2016), Vasilévski (2012), Foigel & Roos (2021); also listed: Câmara Jr. (1970), Mateus & d'Andrade (2000), Callou & Leite (2001), Cunha & Cintra (1984), Vigário (2003) |

`pt-BR` models the general Brazilian standard. It takes its grapheme, allophone and positional maps from `pt-PT-x-medieval` through the three `*_base` keys. Its `ancestors` add Old Tupi (`tpn`) as a substrate and Kimbundu (`kmb`) as an adstrate, for the lexicon. The regional Brazilian specs inherit from `pt-BR` and change only what their region changes. [pt-BR-dialects.md](pt-BR-dialects.md) describes them. Uruguayan Portuguese ([pt-UY.md](pt-UY.md)) is also a child of `pt-BR`. For a comparison with the other Romance languages, see [comparative.md](comparative.md).

Every transcription on this page is real output of `orthography2ipa.transcribe(text, "pt-BR")`. For the scores of the spec, see [../evaluation/generated/scoreboard.md](../evaluation/generated/scoreboard.md).

## The two maps

The library models pronunciation as two maps (see [../engine/allophony.md](../engine/allophony.md)). The pre-lexical map goes from spelling to phoneme, in `positional_graphemes`. The post-lexical map goes from phoneme to surface allophone, in `allophone_rules`. `pt-BR` runs the post-lexical rules in two passes (`allophone_passes: 2`). Cross-word changes are in `sandhi_rules`.

### Pre-lexical map

| Process | Rule | Example |
|:---|:---|:---|
| /t d/ affrication | ⟨t d⟩ give [t͡ʃ d͡ʒ] before ⟨i⟩ | `tio` [ˈt͡ʃiu], `dia` [ˈd͡ʒiɐ] |
| Coda /l/ vocalisation | ⟨l⟩ gives [w] before a consonant and at the end of a word | `sal` [ˈsaw], `alto` [ˈawtu] |
| Coda /s/ | ⟨s⟩ stays alveolar in the coda: [s], or [z] before a voiced consonant (`BR_CODA_S_VOICED`) | `paz` [ˈpas], `mesmo` [ˈmezmu] |
| Coda nasal | ⟨m n⟩ before a consonant or at the end of a word give a combining tilde (U+0303) | `campo` [ˈkɐ̃pu], `sim` [ˈsĩ], `mundo` [ˈmũdu] |
| Final unstressed vowels | ⟨a⟩ gives [ɐ], ⟨e o⟩ give the near-close [ɪ ʊ] | `capa` [ˈkapɐ] |
| Strong rhotic | word-initial ⟨r⟩ and ⟨rr⟩ give [ʁ] | `rato` [ˈʁatu], `carro` [ˈkaʁu] |

The *chiado* (coda /s/ to [ʃ]) belongs to Rio de Janeiro and some other regions, not to the general standard. So the base keeps an alveolar coda [s z], and the regional specs add the *chiado* where their sources report it.

### Post-lexical rules

| Rule ids | Process | Example |
|:---|:---|:---|
| `PT_NASAL_A_RAISE`, `PT_NASAL_E_RAISE`, `PT_NASAL_O_RAISE` | [a ɛ ɔ] give [ɐ e o] before the nasal tilde | `campo` [ˈkɐ̃pu], `tempo` [ˈtẽpu], `bom` [ˈbõ] |
| `BR_INITIAL_EN_RAISE` | a word-initial pretonic ⟨en em⟩ before a consonant gives [ĩ] | `então` [ĩˈtɐ̃w̃], `envolto` [ĩˈvowtu] |
| `BR_INITIAL_ES_RAISE` | a word-initial pretonic ⟨e⟩ before a coda sibilant gives [i] | `estar` [isˈtaɾ], `esmola` [izˈmɔlɐ] |
| `BR_NASAL_STRESSED_A`, `_E`, `_O`, `_I`, `_U` | a stressed vowel before an onset nasal is nasal | `cama` [ˈkɐ̃mɐ], `cima` [ˈsĩmɐ], `fome` [ˈfõmi] |
| `BR_NASAL_PRETONIC_A_NH` and the other vowels | a pretonic vowel before /ɲ/ is nasal | `ganhar` [ɡɐ̃ˈɲaɾ], `senhor` [sẽˈɲoɾ] |
| `BR_XC_ONE_S` | ⟨xc⟩ before a front vowel is one [s] | `exceção` [eseˈsɐ̃w̃], `excesso` [eˈsɛsu] |
| `BR_SC_ONE_S` | ⟨sc⟩ before a front vowel and ⟨sç⟩ are one [s] | `nascer` [naˈseɾ], `crescer` [kɾeˈseɾ] |
| `BR_CODA_X` | ⟨x⟩ before a consonant is the coda [s] | `texto` [ˈtestu], `explicar` [espliˈkaɾ] |
| `BR_CODA_S_VOICED`, `BR_CODA_SH_VOICED` | a coda sibilant is voiced before a voiced consonant | `mesmo` [ˈmezmu], `desde` [ˈdezd͡ʒi] |
| `BR_STRONG_R_AFTER_CODA` | /r/ after a coda nasal or sibilant is the strong rhotic | `honra` [ˈõʁɐ], `Israel` [izʁaˈɛw] |
| `BR_EPENTHESIS` | [i] breaks two obstruents, or a stop and a nasal, before an unstressed syllable | `advogado` [ad͡ʒivoˈɡadu], `hipnose` [ipiˈnɔzi] |
| `BR_EPENTHESIS_POSTTONIC` | [i] breaks two obstruents after the stressed vowel | `capto` [ˈkapitu], `pacto` [ˈpakitu] |
| `BR_EPENTHESIS_POSTTONIC_T_NASAL` | [i] breaks a [t] and a nasal after the stressed vowel | `ritmo` [ˈʁit͡ʃimu], `étnico` [ˈɛt͡ʃiniku] |
| `BR_EPENTHESIS_POSTTONIC_K_N` | [i] breaks a [k] and an [n] after the stressed vowel | `técnica` [ˈtɛkinikɐ], `acne` [ˈakini] |
| `BR_EPENTHESIS_ONSET` | [i] breaks two obstruents, or a stop and a nasal, that open a stressed word | `pseudo` [piˈsewdu], `pneu` [piˈnew] |
| `BR_GEMINATE_*` | A doubled consonant letter, or ⟨ck⟩, takes no epenthetic vowel | `buffer` [buˈfeɾ], `Zotti` [zoˈt͡ʃi] |
| `BR_RAISE_FINAL_E`, `BR_RAISE_FINAL_O` | final [ɪ ʊ] give [i u] | `leite` [ˈlejt͡ʃi], `gato` [ˈɡatu] |
| `BR_RAISE_FINAL_ES`, `BR_RAISE_FINAL_OS` | unstressed ⟨e o⟩ give [i u] before a final ⟨-s⟩ | `leites` [ˈlejt͡ʃis], `gatos` [ˈɡatus] |
| `BR_POSTTONIC_HIATUS_E`, `BR_POSTTONIC_HIATUS_O` | a post-stressed ⟨e⟩ before the last vowel gives [i], and ⟨o⟩ before a final ⟨a⟩ gives [u] | `vídeo` [ˈvid͡ʒiu], `mágoa` [ˈmaɡuɐ] |
| `BR_REDUCE_FINAL_AS` | post-stressed ⟨a⟩ gives [ɐ] before a final ⟨-s⟩ (Barbosa & Albano 2004: 229-230); the clitics `as` and `às` keep [a] | `casas` [ˈkazɐs], `festas` [ˈfɛstɐs] |
| `BR_AFFRIC_T_RAISED`, `BR_AFFRIC_D_RAISED` | /t d/ give [t͡ʃ d͡ʒ] before a raised [i ɪ] | `dente` [ˈdẽt͡ʃi], `tarde` [ˈtaɾd͡ʒi] |
| `BR_FINAL_EM_GLIDE`, `BR_FINAL_ENS_GLIDE` | final ⟨-em -en -ens⟩ give the diphthong [ẽj̃] | `bem` [ˈbẽj̃], `hífen` [ˈifẽj̃], `homens` [ˈõmẽj̃s] |
| `BR_FINAL_AM_GLIDE` | final ⟨-am⟩ gives [ɐ̃w̃] | `falam` [ˈfalɐ̃w̃] |
| `PT_LEX_CLOSE_O`, `PT_LEX_CLOSE_E`, `PT_LEX_OPEN_O`, `PT_LEX_OPEN_E` | stressed mid-vowel height for listed words | `como` [ˈkõmu], `forte` [ˈfɔɾt͡ʃi], `terra` [ˈtɛʁɐ] |
| `BR_WORD_OPEN_E`, `BR_WORD_OPEN_O`, `BR_WORD_CLOSE_O` | stressed mid-vowel height for listed frequent words | `agora` [aˈɡɔɾɐ], `quer` [ˈkɛɾ], `jogos` [ˈʒɔɡus] |
| `BR_PEDIR_MEDIR_OPEN_E` | [ɛ] in the stem-stressed forms of *medir*, *pedir*, *despedir* and *impedir* (Cunha & Cintra, 7th ed., p. 434) | `meça` [ˈmɛsɐ], `pede` [ˈpɛd͡ʒi] |
| `BR_POSTO_OPEN_O` | [ɔ] in the feminine and the plural of the compounds of *posto* (Cunha & Cintra, p. 267) | `disposta` [d͡ʒisˈpɔstɐ], `expostos` [esˈpɔstus] |
| `BR_ADJECTIVE_OPEN_E` | [ɛ] in every form of listed adjectives | `correta` [koˈʁɛtɐ], `sinceramente` [sĩˌsɛɾaˈmẽt͡ʃi] |
| `BR_DERIVED_OPEN_E`, `BR_DERIVED_OPEN_O` | the open vowel of the base in listed diminutives and compounds | `velhinho` [vɛˈʎĩɲu], `sozinho` [sɔˈzĩɲu] |
| `BR_TRANS_VOICED_S` | [z] for the ⟨s⟩ of ⟨trans-⟩ before a vowel | `trânsito` [ˈtɾɐ̃zitu] |
| `BR_WORD_OPEN_EI`, `BR_WORD_OPEN_OI` | an open diphthong in listed words | `ideia` [iˈdɛjɐ], `heroico` [eˈɾɔjku] |
| `BR_FINAL_EL_OPEN`, `BR_FINAL_OL_OPEN` | a stressed word-final ⟨el ol⟩ has the open [ɛ ɔ]; `gol` is listed close | `papel` [paˈpɛw], `futebol` [futeˈbɔw], `gol` [ˈɡow] |
| `PT_LEX_X_S` | ⟨x⟩ is [s] in the stem ⟨troux-⟩ | `trouxe` [ˈtɾowsi] |
| `PT_INITIAL_EX_VOICED` | word-initial ⟨ex-⟩ before a vowel gives [ez] | `exame` [eˈzɐ̃mi] |
| `BR_X_FINAL_KS`, `BR_X_KS_AFTER_E`, `BR_X_KS_AFTER_O`, `BR_X_KS_A_I`, `BR_X_KS` | ⟨x⟩ is [ks] at the end of a word, between ⟨e⟩ or ⟨o⟩ and a vowel, between ⟨a⟩ and ⟨i⟩, and in listed stems | `box` [ˈbɔks], `sexo` [ˈsɛksu], `tóxico` [ˈtɔksiku], `táxi` [ˈtaksi], `fixo` [ˈfiksu] |
| `BR_X_S` | ⟨x⟩ is [s] in listed stems | `próximo` [ˈpɾɔsimu], `máximo` [ˈmasimu] |
| `BR_X_PREFIX_EX_VOICED` | ⟨ex⟩ before a vowel gives [ez] after a prefix | `inexistente` [inezisˈtẽt͡ʃi] |
| `BR_OPEN_E_BEFORE_CT_PT`, `BR_OPEN_O_BEFORE_PT` | a stressed ⟨e⟩ is open before ⟨ct pt⟩, and a stressed ⟨o⟩ before ⟨pt⟩ | `aspecto` [asˈpɛkitu], `adepto` [aˈdɛpitu], `opto` [ˈɔpitu] |
| `BR_OPEN_E_BEFORE_X_KS`, `BR_OPEN_O_BEFORE_X_KS` | a stressed ⟨e o⟩ is open before ⟨x⟩ read [ks] | `sexo` [ˈsɛksu], `paradoxo` [paɾaˈdɔksu] |

Each rule cites its sources in its `notes` field in `orthography2ipa/data/pt-BR.json`. The spec also has one word exception: the conjunction `e` is [i].

### Coda nasalisation

A vowel before a coda ⟨m n⟩ nasalises, and the nasal consonant goes (Barbosa & Albano 2004: 229). The positional map writes the coda ⟨m n⟩ as a combining tilde on the vowel before it. The three `PT_NASAL_*_RAISE` rules then set the vowel quality. They change the oral vowel under the tilde, so the tilde never doubles.

A stressed vowel before an onset ⟨m n nh⟩ nasalises too. Barbosa & Albano (2004: 229) list "(em) cima sĩmɐ [...] sama sɐ̃mɐ [...] soma sõmɐ", and Mendonça & Oliveira (2019: 45) call this context categorical. The `BR_NASAL_STRESSED_*` rules give `cama` [ˈkɐ̃mɐ], `ano` [ˈɐ̃nu] and `banho` [ˈbɐ̃ɲu]. Only five nasal vowels exist, so an open [ɛ ɔ] gives the close-mid [ẽ õ]. A pretonic vowel stays oral before /m n/ (`camada` [kaˈmadɐ]) and nasalises before /ɲ/ (`senhor` [sẽˈɲoɾ]; Barbosa & Albano 2004: 229 print ganhar [ɡɐ̃ˈɲaɾ]).

A word-initial pretonic ⟨en em⟩ before a consonant raises to [ĩ]. Barbosa & Albano (2004: 231) write that "the sequence /eN/ is often pronounced as [ɪ̃], in pre-stressed, word-initial position", and Carmo (2019: 811) counts the raising in 79.2 % of tokens before a coda nasal. The rule `BR_INITIAL_EN_RAISE` stands before `PT_NASAL_E_RAISE` and gives `então` [ĩˈtɐ̃w̃] and `embrulhava` [ĩbɾuˈʎavɐ]. The spec writes the close [ĩ] for the near-close vowel of the source, as it does for a final [i]. An onset after the vowel (`temporal` [tẽpoˈɾaw]), a stressed vowel (`entre` [ˈẽtɾi]) and an onset nasal (`enorme`) keep [ẽ] or the oral vowel. The clitic `em` keeps the diphthong [ẽj̃].

A word-initial pretonic ⟨e⟩ before a coda sibilant raises to [i] in nearly every token. Carmo (2019: 811) counts 99.5 % (1,449 of 1,457) in the northwest of São Paulo state, with the examples [i]s.co.la and [i]s.fa.re.la. Barbosa & Albano (2004: 231) write *esplendor* with the raised vowel. The rule `BR_INITIAL_ES_RAISE` gives `estar` [isˈtaɾ], `esplendor` [isplẽˈdoɾ] and `esmola` [izˈmɔlɐ]. A sibilant in the onset (`essencial` [esẽsiˈaw]) and a stressed vowel (`este` [ˈest͡ʃi]) keep [e]. The rule takes the letter ⟨s⟩ only. A pretonic ⟨ex⟩ before a consonant (`explicar`) has the same coda /S/, but no read source counts it: Carmo (2019: 807, 815) groups the prefixes "ex-/es-" and gives only ⟨es⟩ examples, so `explicar` keeps [e].

Moraes & Wetzels (1992: 155), citing Abaurre (1973), report that São Paulo speakers often keep a stressed vowel oral in this context. Their own transcription of *cama* is [ˈkɐma], not [ˈkãma]. That form is a reported variant, not output of the spec. The spec follows the two sources that give the nasal vowel as the norm, so `pt-BR` gives `cama` [ˈkɐ̃mɐ].

The nasal diphthongs ⟨ão ãe õe⟩ are whole graphemes, and these rules do not touch them. The high vowels ⟨i u⟩ need no quality rule, because [ĩ ũ] share the oral bases [i u]. Brazilian Portuguese does not reduce an unstressed ⟨o⟩ to [u], so its ⟨o⟩ before a coda nasal is already [o] (`contar` [kõˈtaɾ], `bondade` [bõˈdad͡ʒi]). The European rule `PT_NASAL_O_UNRED` is therefore not part of this spec.

A guard in the beam expansion of the IR interpreter (`orthography2ipa/ir/interpreter.py`) keeps a tilde only when it falls on an oral vowel or a glide. On any other segment, the tokenizer drops that branch and keeps the nasal consonant. This stops a doubled tilde on ⟨nn⟩ in loans: `inn` [ˈĩn], `Finn` [ˈfĩn].

### Final vowels and affrication

Word-final unstressed /e o/ raise to a high vowel. Barbosa & Albano (2004: 229-230) write the near-close [ɪ ʊ]; the spec writes the broad [i u]. The positional map selects the near-close [ɪ ʊ] at the end of the word, and `BR_RAISE_FINAL_E` and `BR_RAISE_FINAL_O` raise them. The rules target the reduced [ɪ ʊ] only, never the underlying /e o/. So a regional spec that keeps a final [e] or [o] inherits the rules, and they do not fire there.

A post-stressed ⟨e⟩ before the last vowel of the word is [i], and a post-stressed ⟨o⟩ before a final ⟨a⟩ is [u]: `área` [ˈaɾiɐ], `óleo` [ˈɔliu], `mágoa` [ˈmaɡuɐ]. Cunha & Cintra (pp. 63, 84) call these endings rising diphthongs, and p. 45 makes the first element of a rising diphthong /i/ or /u/. The rules `BR_POSTTONIC_HIATUS_E` and `BR_POSTTONIC_HIATUS_O` write the full vowel, as the spec writes `glória` [ˈɡlɔɾiɐ]. The rules have the status `partial`, because the sources name the diphthong and do not transcribe these words. A stressed or pretonic ⟨e⟩ does not change: `meia` [ˈmejɐ], `teatro` [teˈatɾu].

The positional map affricates /t d/ only before a written ⟨i⟩. A final ⟨e⟩ becomes [i] only after the post-lexical raising, so the positional map cannot see it. The rules `BR_AFFRIC_T_RAISED` and `BR_AFFRIC_D_RAISED` affricate /t d/ before the raised vowel (Barbosa & Albano 2004: 228). The regional specs with dental /t d/ switch these two rules off by id.

Word-final ⟨-em⟩, ⟨-en⟩ and the plural ⟨-ens⟩ are the nasal diphthong [ẽj̃], with the close-mid nucleus kept.

### Stressed ⟨e o⟩ in listed words

The spelling does not show the height of a stressed ⟨e o⟩ without an accent, and the default of the spec is close. The `BR_WORD_*` rules list frequent words with the other height. A dictionary word is in a list only when Michaelis gives the height and WikiPron, if it has the word, gives it too. A form that only WikiPron has is in a list only when WikiPron gives one height. The verb forms follow the conjugation of Cunha & Cintra (pp. 429-433): `espero` [isˈpɛɾu], `deve` [ˈdɛvi], but `devo` [ˈdevu]. Cunha & Cintra (pp. 197-198) list the nouns whose plural opens the vowel, such as `jogo` [ˈʒoɡu] and `jogos` [ˈʒɔɡus].

A homograph gets one reading. `acordo` [aˈkoɾdu] is the noun, and `esse` [ˈesi] is the demonstrative.

The Acordo Ortográfico of 1990 (Base IX, 3.º) writes no accent on a stressed ⟨ei oi⟩ before the last syllable, because its height varies. `BR_WORD_OPEN_EI` and `BR_WORD_OPEN_OI` list the words with the open diphthong: `ideia` [iˈdɛjɐ], `joia` [ˈʒɔjɐ].

### Adverbs in -mente

An adverb in -mente is two stress domains, so the base keeps the open vowel of its adjective: `completamente` [kõˌplɛtaˈmẽt͡ʃi], `novamente` [ˌnɔvaˈmẽt͡ʃi]. Serrani (2015, PDF page 53), after Cristófaro-Silva (2000: 81-82), gives this for all speakers of Brazilian Portuguese. The adverb drops the written accent of its adjective (Acordo Ortográfico of 1990, Base XIII, 1). The map `noncohering_bases` gives it back, so `rapidamente` [ˌʁapidaˈmẽt͡ʃi] has the side stress of `rápida`, and `somente` [ˌsɔˈmẽt͡ʃi] the vowel of `só`. The ⟨a⟩ before the suffix is not at the end of the word, so it is [a]. A base that ends in a consonant stays in one domain: `felizmente` [felizˈmẽt͡ʃi].

### Stressed final ⟨el ol⟩

A stressed mid vowel is close unless a rule or a list opens it, because the positional map of `pt-BR` has no entry for a stressed ⟨e o⟩. A stressed word-final ⟨el ol⟩ is open. "Como no PB o [l] final se vocalizou completamente na maioria das variedades em /ʊ/, a pronúncia das palavras terminadas em -éu e -el se tornou idêntica" (Bagno 2012: 191). Battisti & Moras (2016: 100) class the vowel of `papel` and `aluguel` as "média-baixa anterior" and the vowel of `futebol` and `lençol` as "média baixa posterior". `BR_FINAL_EL_OPEN` and `BR_FINAL_OL_OPEN` give `papel` [paˈpɛw] and `lençol` [lẽˈsɔw]. The ⟨ol⟩ rule rests on these word classes, because the sources give no general statement for final ⟨ol⟩.

An unstressed final ⟨el ol⟩ is outside the rules: `nível` [ˈnivew], `móvel` [ˈmɔvew]. Battisti & Moras class `maleável` and `horrível` as "média-alta anterior". `gol` is close (Bagno 2012: 148, [goʊ]), so `PT_LEX_CLOSE_O` lists it. `pt-UY` switches both rules off, because its sources do not give this vowel.

A stressed ⟨e⟩ is open before ⟨ct⟩ and ⟨pt⟩, and a stressed ⟨o⟩ is open before ⟨pt⟩: `aspecto` [asˈpɛkitu], `adepto` [aˈdɛpitu], `opto` [ˈɔpitu]. Cunha & Cintra (pp. 430-431) give the open vowel for the stem-stressed forms of a first-conjugation verb, which covers the verb forms. For the nouns and adjectives, the rules rest on a count: each of the 61 readings of the 17 such words in WikiPron `por_latn_bz_broad` has the open vowel. The rules `BR_OPEN_E_BEFORE_CT_PT` and `BR_OPEN_O_BEFORE_PT` have the status `partial`. A stressed ⟨e o⟩ before an ⟨x⟩ read [ks] is open by the same kind of count, with no saved source, so `BR_OPEN_E_BEFORE_X_KS` and `BR_OPEN_O_BEFORE_X_KS` have the status `inferred`: `sexo` [ˈsɛksu], `paradoxo` [paɾaˈdɔksu], `boxe` [ˈbɔksi]. `pt-UY` switches the four rules off, because its sources do not give this vowel.

```python
from orthography2ipa import G2P
G2P("pt-BR").transcribe_word("gato")   # ˈɡatu
G2P("pt-BR").transcribe_word("leite")  # ˈlejt͡ʃi
G2P("pt-BR", apply_allophony=False).transcribe_word("gato")  # ˈɡatʊ (broad)
```

## What the base does not model

Brazilian pretonic reduction is much weaker than the European one. The base keeps distinct pretonic /e o/ (`menino` [meˈnĩnu]), so only the final position raises. The Minas Gerais and Northeastern specs change the pretonic vowels for their regions.

A word-final /r/ in an infinitive keeps the tap: `falar` [faˈlaɾ], `fizer` [fiˈzɛɾ], `compor` [kõˈpoɾ]. This is the careful register. Barbosa & Albano print the tap in their citation forms (pagar, acabar, ganhar, pp. 227-229) and in the read passage (soprar com, p. 231). Casual speech drops it: "In infinitives, however, this sound usually drops word-finally except if followed by a vowel" (Barbosa & Albano 2004: 228-229). The drop is a rate: 73-82 % of verbs in Rio de Janeiro (Callou, Moraes & Leite 1998: 67), 83-98 % in the Northeast capitals (Callou, Serra & Cunha 2015: 207), and 68 % before a pause in Aracaju (88 of 129 verbs, Callou, Serra & Cunha 2015: 205). The base does not write the casual drop. The Northeastern specs delete a word-final /R/ where their sources report it.

A coda /r/ as [h] or [x] is very variable across Brazil. The base keeps the tap [ɾ] (`porta` [ˈpɔɾtɐ], `mar` [ˈmaɾ]). The wikipron pt-BR gold writes a final ⟨r⟩ most often as [ʁ] and almost never as [h]. The regional specs add a posterior coda rhotic where their sources report it.

## Coda sibilant voicing, strong /r/ and epenthesis

A ⟨x⟩ before a consonant is the coda sibilant. Vasilévski (2012: 55, Table 1) gives "x |S| expor" beside "s |S| mosca, lesma", and p. 56 writes /ˈteS.tu/. `BR_CODA_X` takes the [s] of the base (`texto` [ˈtestu]). Table 1 also gives "xc /s/ exceção", and `BR_XC_ONE_S` writes one [s] (`excesso` [eˈsɛsu]). The table is the rule set of a decoder that targets the phonological level, not a study of speech. Table 1 gives "sc /s/ fascinante" and "sç /s/ cresça" the same way, and `BR_SC_ONE_S` writes one [s] (`nascer` [naˈseɾ]). The specs with a palatal coda switch `BR_CODA_X` off, so ⟨x⟩ keeps the [ʃ] of their coda ⟨s⟩ (`texto` [ˈteʃtu]). They keep `BR_XC_ONE_S` and `BR_SC_ONE_S`, because a digraph /s/ is no coda |S|: `excesso` [eˈsɛsu] and `nascer` [naˈseh] in `pt-BR-x-rj`.

A coda /S/ "tends to assimilate the voicing of the following sound" (Barbosa & Albano 2004: 229). `BR_CODA_S_VOICED` gives [z] before a voiced consonant (`mesmo` [ˈmezmu], `rasgar` [ʁazˈɡaɾ]), and the sibilant stays [s] before a voiceless one (`festa` [ˈfɛstɐ]). `BR_CODA_SH_VOICED` does the same for a palatal [ʃ] in the regional specs.

The same assimilation applies across a word boundary. The transcribed passage writes `duz doɪ̯z ɛɾɐ` for *dos dois era* and `maɪ̯z u` for *mais o*, but `maɪ̯s fɔɾtʃɪ` for *mais forte* (Barbosa & Albano 2004: 231). `BR_FINAL_S_VOICING` gives a word-final [s] as [z] before a voiced consonant in the next word (`os dois` [uz ˈdojs], `as mesas` [az ˈmezɐs]). `BR_FINAL_S_PREVOCALIC_VOICE` does the same before a vowel (`dez anos` [ˈdɛz ˈɐ̃nus]). Before a voiceless consonant the sibilant stays [s] (`mais forte` [ˈmajs ˈfɔɾt͡ʃi]), and a pause stops both rules. The voiced class is the class of `BR_CODA_S_VOICED`. A regional spec that writes the strong rhotic voiceless keeps [s] before it (`pt-BR-x-sp` `os ratos` [us ˈxatus]). The rules match the alveolar [s] only. A regional spec that writes the coda as [ʃ] carries its own rule with the same right context: `RJ_FINAL_SH_VOICING` in `pt-BR-x-rj`, and `BR_FINAL_SH_VOICING` in `pt-BR-x-floripa`, `pt-BR-x-norte`, `pt-BR-x-recife` and `pt-BR-x-cuiaba`, which adds its trill [r] to the context (`os dois` [uʒ ˈdojʃ]).

After a coda consonant, /r/ is the strong rhotic, not the tap (Cristófaro Silva 2025: 240, 243: honra, Israel, desrespeito). `BR_STRONG_R_AFTER_CODA` gives `honra` [ˈõʁɐ] and `genro` [ˈʒẽʁu]. A tap in an onset cluster stays a tap (`três` [ˈtɾes]).

"BP exhibits vowel epenthesis, breaking most two-obstruent sequences", and "the epenthetic vowel is always [i] or [ɪ]" (Barbosa & Albano 2004: 227). The rate depends on the position: 69 % pretonic and 24 % post-tonic in the southern capitals (Collischonn 2004: 67). `BR_EPENTHESIS` inserts [i] in an unstressed syllable (`advogado` [ad͡ʒivoˈɡadu], `obter` [obiˈteɾ]). The rule also breaks a stop and a following nasal /m n/ (`hipnose` [ipiˈnɔzi], `admitir` [ad͡ʒimiˈt͡ʃiɾ]). Collischonn (2004: 68) counts the vowel in 77 % of tokens before a nasal (*mogno*) and in 44 % before a stop (*rapto*), with both positions counted together, and writes that "a nasal favorece significativamente mais a epêntese do que a oclusiva não-nasal". Romano & Seabra (2017: 286) find [e] in *pneu* in 80.37 % of the responses from Paraná and São Paulo. The spec keeps the [i] of Barbosa & Albano. Two nasals (`amnésia`) keep the cluster: Collischonn found no token of that sequence (p. 69, note 7). `BR_EPENTHESIS_POSTTONIC` inserts it after the stressed vowel (`capto` [ˈkapitu], the example of Curioletti & Sandri 2019). Câmara Jr., reported by Collischonn (2004: 66), gives rapto and rápido the same prosody, so the inserted vowel does not take the stress: the stress count folds a syllable whose only vowel a rule inserted into the syllable before it, and the mark stays on the stressed one (`rapto` [ˈʁapitu]). `BR_EPENTHESIS_POSTTONIC` reads only an obstruent after the stop, the scope of the statement of Barbosa & Albano. Sources give a vowel for a post-tonic stop before a nasal. Collischonn (2004: 67) names *étnico* and *ritmo* among the post-tonic words of her 24 %. Câmara Jr. (1989 [1970]: 56-57), Cagliari (1981: 107) and Bisol (1999: 729-730) also give one, as reported by Nascimento (2015: 56-59). `BR_EPENTHESIS_POSTTONIC_T_NASAL` and `BR_EPENTHESIS_POSTTONIC_K_N` write that vowel for the two classes those sources name (`ritmo` [ˈʁit͡ʃimu], `técnico` [ˈtɛkiniku]). Collischonn's 24 % is a rate of the southern capitals, and no dataset gives a rate for this variety, so the spec claims none. The rules write the vowel for consistency with `pacto`. Cagliari (1981: 108), reported by Nascimento (2015: 56), writes [ə] after a velar (*acne*), and the spec keeps [i]. No source gives a value for ⟨cm gm gn⟩, so `dracma`, `dogma` and `digno` keep their cluster. Collischonn's nasal row counts both positions together (p. 68), and her analysis of the southern capitals prefers the form without the vowel for *mogno* (p. 75). `BR_EPENTHESIS_ONSET` inserts it when two obstruents, or a stop and a nasal, open a stressed word (`pseudo` [piˈsewdu], `pneu` [piˈnew]). The statement of Barbosa & Albano does not restrict the process by stress, and Collischonn (1996: 151), reported by Nascimento (2015: 61-62), puts the vowel after a word-initial stop before a stressed nucleus (`pneu` [pi'new]). The inserted vowel opens a syllable of its own before the stressed one, so it is pretonic, and the nasalisation of a stressed vowel before an onset nasal does not apply to it. A word-final cluster (`chips`) has no nucleus after it and is outside these rules. The rule reads the syllable of the first stop, so the split must put that stop in the coda (`pac.to`, `op.ção`). The spec sets `constrain_onsets`, and its `stress.onset_clusters` list names the complex onsets: an obstruent and a non-nasal sonorant (Curioletti & Sandri 2019, citing Bisol 2013). The bundled splitter then gives the same split as the optional `silabificador` plugin. The regional `pt-BR-x-*` specs read the `pt-BR` grapheme table and take the same split. In the spellings that keep the trema, ⟨ü⟩ and the next vowel are one syllable (`tran.qüi.lo`, `lin.güis.ta`), because the combinations ⟨gu qu⟩ "em que o u se pronuncia" never separate from that vowel (Acordo Ortográfico 1990, Base XX, 5.º). The epenthesis does not apply to geminates: "a epêntese, que só se aplica em sequências não-homorgânicas, como em capto [kapitu], e não em geminadas subjacentes (carro) ou de superfície (carta)" (Curioletti & Sandri 2019, citing Monaretto 1997: 188, not opened). The `BR_GEMINATE_*` rules stand before `BR_EPENTHESIS` and keep a doubled consonant letter of a loan unbroken. The `collapse_geminates` pass then reads it as one consonant (`buffer` [buˈfeɾ], `Zotti` [zoˈt͡ʃi]). A doubled ⟨c g⟩ before ⟨e i⟩ spells two different obstruents, so the rule still breaks it (`occipital` [okisipiˈtaw]). The loan spelling ⟨tch⟩ is one grapheme with the affricate [t͡ʃ], so no vowel breaks it (`tchau` [ˈt͡ʃaw], `tchauzinho` [t͡ʃawˈzĩɲu]).

## Sibilants, digraphs and ⟨w⟩

Brazilian Portuguese has one sibilant pair, the plain alveolar /s z/ (Barbosa & Albano 2004: 228, consonant chart, alveolar column: `saca` [ˈsakɐ] against `zaca` [ˈzakɐ]). The apico-alveolar [s̺ z̺] belongs to a different system. Galician-Portuguese has it, and `roa-x-galaico-pt` and `pt-PT-x-medieval` model it with four sibilants. Some northern European dialects keep it, and each of their specs declares it for itself (see [pt-PT-dialects.md](pt-PT-dialects.md#northern-sibilant-systems)).

The base `pt-PT-x-medieval` maps ⟨ce ci⟩ to [s̺], and `roa-x-galaico-pt` maps ⟨ss⟩ to [s̺]. So `pt-BR` declares the ⟨ss⟩ digraph and a positional ⟨c⟩ before ⟨e i⟩ with the plain [s]: `isso` [ˈisu], `cidade` [siˈdad͡ʒi].

⟨ss⟩ and ⟨rr⟩ are digraphs, not geminates. Portuguese has no contrastive consonant length. The digraph ⟨ss⟩ spells /s/ between vowels, where a single ⟨s⟩ is /z/. The digraph ⟨rr⟩ spells the strong rhotic, which contrasts with the tap (`carro` [ˈkaʁu] against `caro` [ˈkaɾu], Barbosa & Albano 2004: 228). Neither gives a doubled segment.

Loans and names that keep their spelling write doubled consonant letters. Brazilian Portuguese has no geminate consonants, because *"dois segmentos idênticos com a propriedade [consonantal] não são permitidos"* (Carvalho 2015: 44). The spec sets `collapse_geminates`, which reads two identical adjacent consonants as one (`watts` [ˈwats], `reddit` [ˈʁed͡ʒit]).

The letter ⟨x⟩ has four values. It is [ʃ] at the start of a word, after a falling diphthong and in most native words: `lixo` [ˈliʃu], `mexer` [meˈʃeɾ], `coxa` [ˈkoʃɐ]. It is [ks] at the end of a word and in most learned words: `fax` [ˈfaks], `conexão` [konekˈsɐ̃w̃], `oxigênio` [oksiˈʒẽniu]. It is [s] in a small set of stems (`auxílio` [awˈsiliu], `sintaxe` [sĩˈtasi]) and [z] in ⟨ex⟩ before a vowel at the start of a word or after a prefix (`exame`, `autoexame` [awtoeˈzɐ̃mi]). Foigel & Roos (2021: 25-27, 31-32) list the contexts and the example words of each value. The orthographic vocabulary of the Academia Brasileira de Letras (VOLP) prints the value after an entry: `sexo (cs)`, `tóxico (cs)`, `táxi (cs)`, `tórax (cs)`, `próximo (ss)`, `inexistente (z)`. The rules write [ks] between ⟨e⟩ or ⟨o⟩ and a vowel and between ⟨a⟩ and ⟨i⟩, and each rule lists the stems that keep [ʃ]: `abacaxi` [abakaˈʃi], `poxa` [ˈpoʃɐ]. Most of the rules have the status `partial`, because the first source is a teaching article and the second is a word list with no context rule. The rule for `cóccix` is `cited`, because the VOLP prints `cóccix (csis)`, and the rule that keeps the [ʃ] of `poxa` is `inferred`. The VOLP also prints `sintaxema (cs)`, so the [s] of `sintaxe` does not pass to that word: `sintaxema` [sĩtakˈsẽmɐ]. The spelling does not show the value, so a word outside the lists can be wrong, and the note of each rule lists the known cases. The [ks] takes no epenthetic vowel.

The letter ⟨w⟩ is rare but not silent. It is [w] in English loans and [v] in Germanic names, as in `pt-PT`: `web` [ˈweb], `show` [ˈʃow]. ⟨sh⟩ is [ʃ] and ⟨ph⟩ is [f] in loans: `short` [ˈʃɔɾt], `iphone` [iˈfõni].

## Reading the vox_communis row

The `vox_communis` row of `pt-BR` measures the gold, not this spec. Its phone tier is Epitran output over the Common Voice `pt` locale, which has no region tag. That output is European Portuguese. `scripts/fold_pt_br_notation.py` counts the features that define Brazilian Portuguese over the whole file, and none of them appears:

| Feature | Attested in the gold |
|:---|---:|
| final ⟨-l⟩ vocalised to [w] | 0 / 948 |
| ⟨t⟩ affricated before /i/ | 0 / 2378 |
| ⟨d⟩ affricated before /i/ | 5 / 1637 |
| final unstressed ⟨-e⟩ raised to [i] | 0 / 2956 |
| final unstressed ⟨-o⟩ raised to [u] | 0 / 7429 |
| final ⟨-s⟩ alveolar, not the European [ʃ] | 0 / 7429 |

The gold is also wrong about Portuguese of any variety. Its symbol inventory has neither ⟨ʎ⟩ nor ⟨ɲ⟩, so every ⟨lh⟩ and ⟨nh⟩ word loses its digraph (`gatilho` gives [ɡɐtilo], `tinha` gives [tinɐ]). It also applies the European coda-sibilant rule inside the ⟨ss⟩ digraph and writes [ʃs] on almost every ⟨ss⟩ word (`isso` gives [iʃso]).

The script folds ten conventions of the gold out of both sides, one at a time, and scores again after each fold. The `audit.vox_communis` entry in the spec records each step. The row is classified `epitran-derived` and cannot gate anything. Read it as a measurement of Epitran's European map, not as evidence about the Brazilian spec.

## Tier

`pt-BR` is at the production tier. Portuguese spelling is deep: vowel quality depends on stress, nasality and the word. So the deep-orthography threshold of [quality tiers](../specs/quality_tiers.md) applies, PER at most 0.25 on a gate-eligible gold of at least 500 entries. The qualifying row is `wikipron` (crowd-scraped). The other rows use other transcription conventions, and [../evaluation/datasets.md](../evaluation/datasets.md) describes them. For the figures, see [../evaluation/generated/scoreboard.md](../evaluation/generated/scoreboard.md).

---
[← European Portuguese dialects](pt-PT-dialects.md) · [Home](../index.md) · [Brazilian Portuguese dialects →](pt-BR-dialects.md)
