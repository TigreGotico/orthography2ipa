# Guadramilês working orthography

<!-- agent-hint
covers: the provisional working spelling of Guadramilês (`ast-PT-x-guadrami`) as a list of differences from the Rionorês spelling, each with a cited source, the spelling variants of one transcript and the working choice for each
source: `orthography2ipa/data/ast-PT-x-guadrami.json`, Vasconcelos (1901) Esquisse §§151-152 p. 200 and p. 201, Vasconcelos (1901) EPM II pp. 54-55, ALEPG_Guadramil_5 (CLUL TEITOK)
generated: no
verify: `PYTHONPATH=$PWD python -m pytest tests/test_docs_prose.py`
see: `docs/orthographies/rionor.md`, `orthography2ipa/data/ast-PT-x-guadrami.json`
-->

This spelling is a provisional working representation for computational work (G2P, transcript normalization, alignment). It was written from published descriptions only, without linguistic fieldwork and without input from or collaboration with native speakers. It is not an official norm and does not propose one. A norm is a decision for the speakers of Guadramilês.

## What this page is

Guadramilês is the Astur-Leonese variety of Guadramil, in the district of Bragança. It has no official spelling. The spec `ast-PT-x-guadrami` takes all its graphemes from the spec `ast-PT-x-rionor`. This page therefore lists only the differences from the [Rionorês spelling](rionor.md). A grapheme that this page does not list has the value that the Rionorês page gives. Word-level exceptions of the Rionorês spec do not apply: the guadrami spec has none.

Where a source gives no evidence for a point, the table says "no source". Such a point keeps the Rionorês spelling or stays open.

## Sources

| Short name | Work |
| :--- | :--- |
| Esquisse | Leite de Vasconcellos (1901), *Esquisse d'une dialectologie portugaise*, §§151-152, pp. 200-201. |
| EPM II | Leite de Vasconcellos (1901), *Estudos de Philologia Mirandesa*, vol. II, pp. 54-55. |
| ALEPG_Guadramil_5 | ALEPG_Guadramil_5 (CLUL TEITOK), "O casamento e a boda", recorded in 1976. The speakers are INF 1 and INF 2, and the interviewer is JS. Utterance ids u-N are the `id` attributes of the TEI file; u-19 to u-36 repeat u-1 to u-18. A copy of the TEI file as served is in the papers library. |

Vasconcelos writes with a phonetic notation. It has dots, tildes and diaeresis marks on vowels. This page keeps the base letters and drops those marks in the working spelling. The tables print a form as Vasconcelos prints it, and name the mark where it matters.

The ALEPG transcript is a transcriber's spelling of a recording. It writes Guadramilês and Portuguese in one line. The words of INF 1 and JS are often Portuguese. Quoted Portuguese speech inside an utterance of INF 2 is also Portuguese. The utterance numbers (u-4 and so on) are the ids in the transcript file.

## Differences from Rionorês in the Esquisse

The Esquisse §152 (p. 200) says that Guadramilês and Rionorês agree on nasals, CT, PL-, the sibilants and -L-, and on the diphthongs. It then lists the points where they differ: the secondary -d-, -N- and the morphology. The rows below follow its list. Row 4 is a point of agreement that Vasconcelos counts for both varieties. It is here because the Rionorês page and this page choose different letters for it.

| # | Rule | Source | Printed example |
| :--- | :--- | :--- | :--- |
| 1 | A secondary -d- stays. Rionorês loses it in -ado. | Esquisse p. 200 | *benado* |
| 2 | -N- stays. | Esquisse p. 200 | *rana*, *cheno*, *cadena* |
| 3 | After -ANE and -ONE the consonant falls and the vowel is nasal. | Esquisse p. 200 | *melõ* |
| 4 | -lh- gives ‹y›, or ‹iy›. Esquisse counts this as agreement with Rionorês. | Esquisse p. 200 (Rionorês *ureya*, p. 199), EPM II p. 54 | *abeya*, *abeiya*, *coneyo* |
| 5 | The masculine article is *ou*. | Esquisse p. 200, EPM II p. 55 | *ou* |
| 6 | Plurals end in -les and -ones. | Esquisse p. 200 | *animales*, *melones* |
| 7 | The first and second person pronouns and others differ from Rionorês. | Esquisse p. 200 | *yöu*, *miu*, *töu*, *söu*, *lo* |
| 8 | Past tense endings are -ei, -este and -ónẽ. | Esquisse pp. 200-201, EPM II p. 55 | *labei*, *labeste*, *labónẽ* |

Notes on the rows:

- The scan of p. 200 prints *abeya* ou *abeiya* with ‹y›. It does not print ‹j›.
- The scan prints the pronouns as *yöu*, *miu*, *töu* and *söu*. The ‹u› of *miu* carries a small mark that the scan does not resolve. The form is not *min*.
- Vasconcelos explains *ou* as a change of unstressed initial *o-* to *ou-* (p. 200). The scan prints a diaeresis on the ‹o›.
- Row 3 gives the singular *melõ* with a nasal vowel. The plural *melones* has ‹n› again.
- Row 8: the plural ending is printed with a tilde on the last vowel, and a second form *-ónũ* is given beside it (p. 200). The same page 201 prints *fónũ* (foram).
- Vasconcelos also prints forms that agree with Rionorês: *fruito*, *chaneira*, *xuiç*, *cassa*, *selombra*, *semiente*, *buosso* (p. 200). EPM II p. 54 prints *xardî*, *manhana*, *chano*, *solombra* and *tamie*. These need no separate rule.

## Spelling of each difference

The table gives, for each row above, the spelling variants that ALEPG_Guadramil_5 shows, the working choice, and the reason.

| # | Variants in ALEPG_Guadramil_5 | Working choice | Reason |
| :--- | :--- | :--- | :--- |
| 1 | No form in -ado by INF 1 or INF 2. The transcript keeps ‹d› in other words: *cumbidaba* (INF 1, u-1), *padrino*, *madrina* (INF 2, u-8). | Write ‹d› in -ado words: *benado*. | Esquisse p. 200 prints it. The transcript gives no counter-example. |
| 2 | *una* (INF 2, u-14), *cuna* (INF 2, u-8), *manhana* (INF 2, u-4). | Keep ‹n›. | Esquisse p. 200 and EPM II p. 54 print ‹n›. The transcript agrees. |
| 3 | *mã* (INF 2, u-12), *pan* (INF 2, u-16). | Keep the transcript form. | Esquisse prints *melõ* with no ‹n›. The transcript prints *pan* with ‹n› and *mã* without. No source settles the two. |
| 4 | No word with this sound by INF 1 or INF 2. | Write ‹y›: *abeya*. Do not write ‹lh›. | Esquisse p. 200 and EPM II p. 54 print ‹y›. The Rionorês page keeps ‹lh›, because Macias prints it. No Guadramilês source prints ‹lh›. |
| 5 | *o cura* (INF 2, u-6), *o noibo* (INF 2, u-6), *os que* (INF 2, u-16). | Keep the transcript form ‹o›. Write ‹ou› only where a transcript writes it. | The transcriber writes ‹o›. The Esquisse form *ou* has a diaeresis mark that this spelling does not use. A change from ‹o› to ‹ou› would change the transcript with no source. The Rionorês *al* is not used (Macias p. 27). |
| 6 | *aneles* (INF 2, u-12). | Write -les after ‹l›: *aneles*. | Esquisse p. 200 prints *animales*. The transcript agrees. No form in -ones appears. |
| 7 | *you* (INF 2, u-4). *su* (INF 2, u-16). | Write ‹you› and ‹su› as the transcript does. | The transcript prints *you*. The Esquisse form *yöu* has the diaeresis mark. For *su* the sources print *söu*. No source maps *su* to *sou*. |
| 8 | *cumbidou* (INF 2, u-14). *stiberan* (INF 2, u-4). No form in -ei, -este or -ónẽ. | Keep the transcript form. Leave the endings -ei, -este and -ónẽ open. | The transcript has none of them. Macias writes the Rionorês equivalent of -ónẽ as ‹-nun› (*matanun*, p. 26). No source ties it to the Vasconcelos form. |

## Other variants in ALEPG_Guadramil_5

These variants do not belong to a row of the Esquisse list. Each has a working choice.

| Variants | Where | Working choice | Reason |
| :--- | :--- | :--- | :--- |
| *noibo*, *noiba* and *noivo* | *noibo* by INF 2 (u-4, u-6). *noivo* by INF 1 (u-11). | Write ‹b› for [b] in a Guadramilês word. Keep ‹v› in a Portuguese utterance. | Macias p. 26 writes ‹b› for ‹v› in Rionorês. The utterance u-11 is in Portuguese. |
| *cumbidar*, *cumbersar* and *convida* | *cumbidar* by INF 1 (u-3). *cumbersar* by INF 2 (u-4). *convida* by JS (u-2). | Keep ‹cum-›. Keep *convida* as written. | Macias prints *cun* and *cumu* (pp. 19-20). JS speaks Portuguese. |
| *nun* and *num* | *nun* by INF 2 (u-12). *num* by INF 2 (u-16). | Write ‹nun›. | Macias prints *nun* (pp. 19, 28). The sources for Guadramilês give no form. This keeps the Rionorês spelling. |
| *yá* and *já* | Both by INF 2, in u-4. | Keep both as written. | No source says whether ‹y› and ‹j› mark two sounds. The spec reads ‹y› as [j] and ‹j› as [ʒ]. |
| *staba*, *stában* and *estava* | *staba* and *estava* both by INF 2 (u-6). *stában* by INF 2 (u-4). | Keep both as written. | Macias prints *staba* and *star* (pp. 19, 21). No source gives a rule for when the first ‹e› drops. |
| *pa* and *para* | *pa* by INF 2 (u-14). *para* by INF 2 (u-4, u-16). | Keep both as written. | Macias prints *pa* (pp. 20-21). No source says which word is Portuguese here. |
| *ao depois*, *ao despois* and *depois* | *ao despois* by INF 2 (u-6, u-12). *ao depois* by INF 2 (u-12). | Keep the transcript form. | Macias prints *aspois* and *despois* (p. 19). The sources do not settle it. |
| Final ‹o› and ‹u› | *noibo*, *cumo*, *gusto*, *bino* by INF 2 (u-4, u-16). Macias prints ‹u›. | Keep ‹o›. | The transcript prints ‹o›, and so does Vasconcelos (*benado*, *cheno*, p. 200). The spec reads a final ‹o› as [u]. |
| *ele* forms | *el*, *ela* by INF 2 (u-12). Macias prints *iêl*, *iêla* (p. 25). | Keep *el* and *ela*. | The transcript does not write ‹iê›. No source for Guadramilês gives the word. |
| *mã* and *pan* with *man* | *mã* and *pan* by INF 2. Macias prints *man* and *pan* (p. 25). | Keep the transcript form. | See row 3 above. |
| *diç* | INF 2 (u-4, u-12). Macias prints *dixes* (dizes, p. 27). | Keep *diç*. | The forms are not the same person of the verb. No source says whether Guadramilês has [ʃ] here. |
| *díban*, *diban* | *díban* and *diban* by INF 2 (u-4). | Keep the accent as written. | The accent marks the stress. Macias prints *tchamaban* with no accent (p. 26). The spec stresses a last syllable that ends in ‹n›, and the accent overrides that. |
| *almuorço*, *fiesta*, *mientras* | By INF 2 (u-4). | Keep ‹uo› and ‹ie›. | Macias prints ‹uô›, ‹uâ› and ‹ie› (pp. 25-26). Esquisse p. 200 prints *buosso* and *semiente*. The transcript has no accent. |
| *una*, *cuna*, *cuno* | By INF 2 (u-8, u-14). Macias prints *ua*, *cua* (p. 25). | Keep the transcript form. | The spellings write different forms. No source settles it. |

## Normalizing a Guadramilês field transcript

Use the rules of the [Rionorês page](rionor.md#normalizing-a-field-transcript). Two points differ:

1. Keep a masculine article ‹o› or ‹ou› as the transcript has it. Do not write ‹al›.
2. Write ‹y› for the result of -lh-, as Vasconcelos does. Keep a form that the transcript writes with ‹lh›.

## Open points

- The sound of the result of -lh- in the speech of today.
- The past tense endings -ei, -este and -ónẽ in an ordinary spelling.
- The masculine article: ‹o› or ‹ou›.
- *ua* and *algua*: the rionor spec lists them as word exceptions with a nasal [ũ] (Macias p. 25), but the guadrami spec has no word exceptions, so it reads them as oral (*ua* [ˈwa]). No Guadramil source gives these words.
- The one transcript with text has two speakers, and it was recorded in 1976. A larger body of transcripts can change the choices above.

---
[← Rionorês working orthography](rionor.md) · [Home](../index.md) · [Benchmarks →](../evaluation/benchmarks.md)
