# Rionorês working orthography

<!-- agent-hint
covers: the provisional working spelling of Rionorês (`ast-PT-x-rionor`), its letters, digraphs, accents and stress, each with a cited example
source: `orthography2ipa/data/ast-PT-x-rionor.json`, Macias (2003) pp. 18-30, Vasconcelos (1901) Esquisse p. 199, Vasconcelos (1901) EPM II pp. 55-56
generated: no
verify: `PYTHONPATH=$PWD python -m pytest tests/test_docs_prose.py`
see: `docs/orthographies/guadrami.md`, `orthography2ipa/data/ast-PT-x-rionor.json`
-->

This spelling is a provisional working representation for computational work (G2P, transcript normalization, alignment). It was written from published descriptions only, without linguistic fieldwork and without input from or collaboration with native speakers. It is not an official norm and does not propose one. A norm is a decision for the speakers of Rionorês.

## What this page is

Rionorês is the Astur-Leonese variety of Rio de Onor, in the district of Bragança. It has no official spelling. This page sets down one spelling for two jobs:

- Field transcripts of the variety are normalized to it.
- The spec `ast-PT-x-rionor` reads it.

The spelling follows the forms that Macias prints. The IPA values come from the spec. A source gives an IPA value only where the table says so. Where a source gives no evidence, the table says "no source" and the value stays as the spec has it.

## Sources

| Short name | Work |
| :--- | :--- |
| Macias | Macias, D. R. (2003), *Dialecto rionorês: contributo para o seu estudo*. The page numbers are the printed pages. |
| Esquisse | Leite de Vasconcellos (1901), *Esquisse d'une dialectologie portugaise*, §§149-150, pp. 198-199. |
| EPM II | Leite de Vasconcellos (1901), *Estudos de Philologia Mirandesa*, vol. II, pp. 55-56. |

Macias says that her study rests on published work and not on fieldwork (p. 18). She also wrote down a few phrases that she heard, "sem qualquer rigor científico" (p. 18). The Rionorês narrative on pp. 19-21 is a text that the ethnographer Jorge Dias collected (p. 19, note 21). Macias transcribed it. Its spelling is her spelling of that text. The examples below come from that text and from her word lists on pp. 23-29.

Vasconcelos prints some words with other letters than Macias. The table of differences below lists them.

## The letters

Each row gives one letter, its IPA value in the spec, and a form that a source prints.

| Letter | IPA | Source | Printed example |
| :--- | :--- | :--- | :--- |
| a | a | no source for the value / kept from the spec | *pan* (Macias p. 25) |
| e | e | no source for the value / kept from the spec | *ber* (Macias p. 26) |
| i | i | no source for the value / kept from the spec | *bira* (Macias p. 26) |
| o | o | no source for the value / kept from the spec | *home* (Macias p. 27) |
| u | u | no source for the value / kept from the spec | *tu* (Macias p. 28) |
| b | b | Macias p. 26 writes ‹b› where Portuguese has ‹v› | *ber* (ver) |
| c | k before a, o, u / s before e, i | no source for the value / kept from the spec | *cassa* (Macias p. 19) / *xusticia* (p. 20) / *rapace* (p. 27) |
| ç | s | no source for the value / kept from the spec | *cabeça*, *fuarça* (Macias p. 19) |
| d | d | no source for the value / kept from the spec | *dixu* (Macias p. 27) |
| f | f | no source for the value / kept from the spec | *fuârte* (Macias p. 26) |
| g | ɡ before a, o, u and consonants, x before e, i | no source for the value / kept from the spec | *gobernaba-al* (Macias p. 21). No Rionorês word with ‹g› before ‹e› or ‹i› appears in the examples. |
| h | silent | no source states a value / kept from the spec | *habia* (Macias p. 26) / *hai* (Macias p. 25) |
| j | ʒ | no source / Macias writes ‹x› where Portuguese has ‹j› | *xardineiro* (jardineiro, Macias p. 27) |
| k | k | no source / no printed example | none |
| l | l | no source for the value / kept from the spec | *labar* (EPM II p. 56) |
| m | m | no source for the value / kept from the spec | *mai* (Macias p. 25) |
| n | n | no source for the value / kept from the spec | *nun* (Macias p. 28) |
| p | p | no source for the value / kept from the spec | *pan* (Macias p. 25) |
| r | r at the start of a word, ɾ elsewhere | no source for the value / kept from the spec | *bira* (Macias p. 26) / *rapace* (Macias p. 27) |
| s | s | no source for the value / kept from the spec | *star* (Macias p. 21) |
| t | t | no source for the value / kept from the spec | *tiu* (Macias p. 24) |
| v | b | Macias p. 26 writes ‹b› in Rionorês words / Portuguese words keep ‹v› | *baliente* (valente) |
| w | w | no source / no printed example | none |
| x | ʃ | Macias p. 27 | *dixu* (disse), *xardineiro* |
| y | j | Vasconcelos prints ‹y›. Macias prints ‹y› as the word "and" (p. 19) | *bieyo* (EPM II p. 56) / *ureya* (Esquisse p. 199) |
| z | s | no source for the value / kept from the spec. Macias p. 27 reports that [z] and [s] do not contrast | *dixes* (dizes, Macias p. 27) |

Notes on the table:

- ‹b› and ‹v› both give [b] in the spec. A Rionorês word uses ‹b›.
- Macias p. 27 says that the pair [z] and [s] is neutralized. The sibilant quality is not given. The spec keeps the plain [s].
- The sources do not say how ‹g› sounds before ‹e› or ‹i›. The value [x] stays open.

## Digraphs

| Digraph | IPA | Source | Printed example |
| :--- | :--- | :--- | :--- |
| ch | ʃ | no Rionorês word with ‹ch› alone in Macias / see the note below | none |
| lh | ʎ | Macias prints it | *milhor* (Macias p. 25) / *dixu-lhe* (Macias p. 20) |
| nh | ɲ | Macias prints it | *benhir* (Macias p. 26) / *manhana* (Macias p. 24) / *ninhum* (Macias p. 19) |
| qu | k before e, i / kw before a, o | no source for the value / kept from the spec | *qui* (Macias p. 19) / *quatru* (Macias p. 20) |
| gu | ɡ | no source for the value / kept from the spec | *guarda* (Macias p. 19) |
| rr | r | no source for the value / kept from the spec | *arrastru* (Macias p. 19) |
| ss | s | Esquisse p. 199 pairs ‹ss› with Portuguese ‹s› between vowels | *queisso* (Esquisse p. 199) / *cassa* (Macias p. 19) |
| tch | tʃ | Macias p. 26, which gives the affricate as [c] | *tchamar* (chamar), *martchar-se* |

Notes on the digraphs:

- Macias uses ‹nh› and ‹lh›, so the working spelling does not use ‹ñ› or ‹ll›. The spec also reads ‹ñ› and ‹ll›. No source prints them for Rionorês.
- Macias writes the affricate as ‹tch›. Vasconcelos prints ‹ch› for the result of Latin PL- and CL- (*ché*, *chabe*, Esquisse p. 199) and says that they behave as in Portuguese and Galician. He does not give the sound. Macias prints the same Portuguese words with ‹tch› (*tchamar* for *chamar*, p. 26). The sources do not settle whether the sound is [ʃ] or [tʃ] in each word. A form that a transcript writes with ‹ch› stays as written.
- The letters ‹ss› and ‹rr› are not spelling choices that the sources discuss. They are in Macias's printed forms, and the table cites those forms.

## Vowel groups and diphthongs

| Group | IPA | Source | Printed example |
| :--- | :--- | :--- | :--- |
| ai | aj | Macias p. 25 | *mai* (mãe), *hai*, *bai* |
| au | aw | Macias p. 24, from loss of ‹d› in -ado | *pasmau* (pasmado) |
| ei | ej | no source for the value / kept from the spec | *seia* (Macias p. 20) / *conseio* (Macias p. 27) |
| ou | ow | no source for the value / kept from the spec | *nou* (Macias p. 19) / *dou* (Macias p. 19) |
| oi | oj | no source / no printed example | none |
| ui | uj | no source / no printed example | none |
| iu | ju / iw at the end of a word | Macias pp. 24-25 | *riu*, *tiu*, *friu* |
| ie | je | Macias p. 25 | *piedra*, *pierna*, *baliente*, *iera* |
| ié | jɛ | Macias p. 24 | *iérades* (éreis) |
| iê | je | Macias p. 25 | *iêla* (ela) |
| uâ | wɐ | Macias p. 26 | *puârta*, *fuârte*, *muârtu* |
| uô | wɔ | Macias p. 26 | *ruôdra* (roda) |

Notes on the vowel groups:

- Final ‹iu› is one stressed syllable. Macias p. 24 says: "palavras agudas em vez de graves: riu (rio) tiu (tio)".
- Macias p. 26 says that ‹uâ› has "um timbre semelhante ao a fechado do português". The spec reads it as [wɐ].
- Macias gives no IPA for ‹uô›. The spec value [wɔ] is kept. The sources do not say whether the vowel is open or close.
- Macias's own text also prints ‹ua› and ‹uo› with no accent: *fuarça*, *puonte* (p. 19), *muartu*, *fuora* (p. 20). The accented forms of the word list (p. 26) are the working spelling. An unaccented form in a transcript stays as written.
- Final unstressed [u] is written ‹u›: *piquenu* (p. 25), *muârtu* (p. 26), *suxeitu* (p. 27). The spec also reads a final ‹o› as [u].

## Nasal vowels

| Rule | Source | Printed example |
| :--- | :--- | :--- |
| A nasal vowel at the end of a word is written with final ‹n›. | Macias p. 25 | *man* (mão), *pan* (pão) |
| The ending -uma loses ‹m› and the vowel becomes nasal. The spelling is ‹ua›. | Macias p. 25 | *algua*, *ua* |
| The third person plural of the past ends in ‹-un›. | Macias pp. 26, 29 | *matanun*, *fonun* |
| Macias also prints ‹-um› for the same ending. | Macias p. 26 | *metienum*, *prendenum* |
| A nasal consonant can be lost in some words. | Macias p. 27 | *home* (homem), *bô* (bom) |

The spec lists ‹algua› and ‹ua› as word exceptions with a nasal [ũ]. Macias glosses *cua* as "com uma" (p. 28: *cua piedra*, *cua fia*). The spec reads ‹ua› as oral except in *algua* and *ua*. That oral reading is the spec's own choice, with no source: it is an open point.

## Diacritics

Accents mark the stressed vowel. The sources print them in a small set of words.

| Mark | Printed in | Source |
| :--- | :--- | :--- |
| Acute ‹á é í ó ú› | *fáçamos*, *iérades*, *stímabades*, *tínhades*, *matéste* | Macias pp. 23, 24, 29 |
| Circumflex ‹â ê ô› | *sêjamos*, *comprêste*, *iêla*, *puârta*, *ruôdra* | Macias pp. 23, 24, 25, 26 |

Macias gives no rule for the choice between acute and circumflex. She prints the same word as *matéste* (p. 24) and as *matêste* (pp. 20, 29). The spec reads ‹é› as [ɛ] and ‹ê› as [e]. Macias says only that the stressed vowel [a] of this ending is [e] (p. 24, "A vogal tónica [a] está representada por [e]"). The open or close quality stays open.

The groups ‹uâ›, ‹uô› and ‹iê› carry the accent on the second vowel. The spec reads each group as one unit.

## Stress

| Rule | Source | Printed example |
| :--- | :--- | :--- |
| Stress stays where it is in Portuguese. | Macias p. 23, "o acento tónico mantém-se" | none |
| The first person plural of the present subjunctive moves the stress back. | Macias p. 23 | *nôs sêjamos*, *nós fáçamos* |
| A word that loses a syllable keeps the stress. | Macias p. 24 | *vós iérades* (éreis), *pasmau* (pasmado), *chamau* |
| A word ends in a stressed syllable where Portuguese has a paroxytone. | Macias p. 24 | *riu*, *tiu* |
| Stress falls on the second-last syllable by default. It falls on the last syllable of a word that ends in r, l, d, z, x, t, n, m or f. | no source for Rionorês. The spec takes this rule from a grammar of Asturian. | none |

The default in the last row is not a Rionorês rule. As a working rule with no source, write an accent on the stressed vowel of a word that the default stresses wrongly.

## Differences between Macias and Vasconcelos

| Point | Macias | Vasconcelos | Working choice |
| :--- | :--- | :--- | :--- |
| Result of -lh- | *milhor* (p. 25) / *mior* (p. 27) | *bieyo*, *ureya* (EPM II p. 56 / Esquisse p. 199) | Keep each form as the source prints it. The sources do not say which sound the speakers use. |
| Final unstressed vowel | *piquenu* (p. 25) | *solo*, *queisso*, *xugo* (Esquisse p. 199) | Write ‹u›, as Macias does. |
| Result of -N- | *man*, *pan* (p. 25) | *mau*, *pã* (Esquisse p. 199) / *man* (EPM II p. 56) | Write ‹n›, as Macias does. |
| Article, masculine singular | *al rapace*, *al tiu* (p. 27) | *ál* (Esquisse p. 199) | Write ‹al›. |
| First person pronoun | *ieu*, *iou* (p. 28) | *yöu* (Esquisse p. 199) | Keep the transcript form. No source settles it. |

## Normalizing a field transcript

1. Keep a Portuguese word in Portuguese spelling. Macias says that older speakers often mix Portuguese or Castilian words into their speech (p. 17). Do not turn such a word into a Rionorês form.
2. Keep a Castilian word as the transcript writes it. Macias calls *hasta*, *hasté* and *asté* Castilian forms (p. 29, note 32).
3. Apply a rule of this page only when a source above prints the form. Use ‹b› for [b], ‹tch› for [tʃ], ‹x› for [ʃ], ‹nh› and ‹lh›, ‹u› for a final unstressed [u], and a final ‹n›.
4. Keep the transcript form when the sources do not settle a point. Do not replace it with a form from Macias or Vasconcelos. A different letter for the same sound is not a reason to change the transcript.
5. Do not add an accent that the transcript lacks. Keep an accent that the transcript has.

## Open points

- The sound of ‹g› before ‹e› and ‹i›.
- The sound of the result of PL- and CL-: [ʃ] or [tʃ].
- The sound of the result of -lh-: [ʎ] or [j].
- The vowel quality of ‹uô›, and the choice between acute and circumflex.
- The stress of third person plural forms such as *tchamaban* (Macias p. 26). Macias prints them with no accent. The spec stresses a final syllable that ends in ‹n›. If the stress stays where Portuguese *chamavam* has it, the two do not agree.
- *cua* ("com uma", Macias p. 28) and other ‹ua› words: oral or nasal. The spec reads ‹ua› as oral except in *algua* and *ua*, with no source.
- The letters ‹k›, ‹w›, ‹oi› and ‹ui›. No Rionorês form is printed for them.

---
[← Working orthographies](index.md) · [Home](../index.md) · [Guadramilês working orthography →](guadrami.md)
