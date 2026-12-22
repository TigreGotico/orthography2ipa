#!/usr/bin/env python3
"""Regenerate the committed gold-correction overlays.

An OVERLAY is a small, separately committed file that repairs a defect in an
upstream gold set without touching the upstream file: one row per corrected
gold entry, recording the spelling, the reading the upstream gold shipped, the
reading the overlay substitutes, the reason, and the authority the correction
rests on. ``scripts/benchmark.py`` registers the overlaid gold as its OWN
dataset, so the original row and the corrected row both stay on the board and
the correction's effect is visible as the difference between them.

THE RULE THAT MAKES AN OVERLAY HONEST: a correction may be derived ONLY from
the orthography of the word or from a fetched citation. It may NEVER be derived
from what orthography2ipa itself outputs. A gold repaired with this project's
own answers would score beautifully and measure nothing. Nothing in this file
names an orthography2ipa module, and nothing in it may start. A test parses the
source for every way of naming one, but note what that can and cannot promise:
``main`` imports ``benchmark`` for the base gold loader, so the engine IS in
``sys.modules`` while the build runs. The derivation stays honest because
each builder takes only ``(spelling, reading)`` pairs and reads the spelling —
not because the engine is out of reach.

Two overlays:

``vox_communis`` / ``vi`` — the upstream phone tier merges two contrastive
Vietnamese tones. It writes the identical Chao tone letter ˨˨ for both *ngang*
(A1, the unmarked tone) and *huyền* (A2). Kirby (2011: 386) tabulates them as
separate categories on the minimal pair ⟨ma⟩ 'ghost' (ngang, "level") versus
⟨mà⟩ 'but, yet' (huyền, "mid falling"); the two are the classic Vietnamese
tone minimal pair, so a gold that spells them alike has lost a phonemic
contrast, not chosen a notation.

The repair is derivable from spelling alone because Vietnamese orthography
writes huyền with a COMBINING GRAVE ACCENT (U+0300) over the syllable nucleus —
à è ì ò ù ỳ and their circumflex/breve/horn variants — and writes ngang with no
tone mark at all. Which of the two merged tones a syllable carries is therefore
recoverable from the Unicode combining marks of the spelling, with no
phonological model in the loop. ``vi_tone_from_spelling`` below reads exactly
those marks.

The substituted value is ˧˩. Kirby prints tone letters rather than Chao
digits, and labels huyền "mid falling" against hỏi's "low falling"
(2011: 386), so huyền must start above hỏi's register: ˧ (mid) falling to ˩.
The upstream gold's own ngang is ˨˨ and its hỏi is ˨˩˨, so ˧˩ is distinct from
every tone-letter sequence already in the file.

    Kirby, James P. (2011). Vietnamese (Hanoi Vietnamese). Journal of the
    International Phonetic Association 41(3): 381-392.
    https://doi.org/10.1017/S0025100311000181

``ipadict`` / ``pt-BR`` — the upstream ``pt_BR.txt`` writes one primary stress
on a hyphenated word, and on many of them it puts that stress on the wrong
syllable. In enclisis it stresses the penultimate syllable of host and clitic
written as one string (*acusa-o* ``a.ku.ˈza.ʊ``), but an enclitic pronoun is
unstressed and the host keeps its own stress: Toneli (2011: 2) gives host plus
enclitic, as in *fala-se*, as one prosodic word with one primary accent.
In a compound it stresses the first element (*pós-ditadura*), but the last
element of a Portuguese compound carries the main stress: each radical keeps
its stress, "sendo o último o mais forte" (Bechara, *Moderna Gramática
Portuguesa*, p. 340, as quoted in Ciberdúvidas resposta 28042), and the main
prominence of a compound prosodic word "será sempre o elemento mais à direita"
(Toneli 2011: 2).

The repair is derivable from spelling alone. The Acordo Ortográfico 1990 puts
a written accent on exactly the words that break the default stress rule
(Bases VIII, IX, X), so the stressed syllable of each element is read off the
spelling by ``pt_stress_from_end`` and mapped onto the gold's own dotted
syllables. Only the stress mark moves; every segment is kept. A spelling that
the rule cannot map onto the gold's syllables is skipped and counted.

    Toneli, Priscila Marques (2011). O comportamento prosódico de palavras
    compostas no Português Brasileiro. I Congresso Nacional de Estudos
    Linguísticos, Vitória-ES.

    Ciberdúvidas da Língua Portuguesa, resposta 28042, "Composição por
    aglutinação e composição por justaposição, novamente".
    https://ciberduvidas.iscte-iul.pt/consultorio/perguntas/x/28042

Usage::

    PYTHONPATH=. python scripts/build_gold_corrections.py

Rewrites every file under ``orthography2ipa/data/gold/corrections/``. The build
is deterministic: rerunning it on an unchanged upstream cache reproduces the
committed bytes.

    python scripts/build_gold_corrections.py --write | --check
"""
import argparse
import json
import os
import re
import sys
import unicodedata
from typing import Dict, List, Optional, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

STALE: List[str] = []  # overlay files that differ from a check run

CORRECTIONS_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..",
    "orthography2ipa", "data", "gold", "corrections",
)

#: The five Vietnamese tone marks, as Unicode combining characters, mapped to
#: the traditional tone names. An unmarked syllable is *ngang*. These are the
#: ONLY diacritics that carry tone: the circumflex (U+0302), breve (U+0306) and
#: horn (U+031B) of ⟨â ê ô ă ơ ư⟩ are vowel-quality marks and are ignored here.
VI_TONE_MARKS = {
    "̀": "huyen",   # grave       à
    "̉": "hoi",     # hook above  ả
    "̃": "nga",     # tilde       ã
    "́": "sac",     # acute       á
    "̣": "nang",    # dot below   ạ
}

#: Chao tone letters and the glottalisation/creak marks that ride with them,
#: as used by the VoxCommunis Vietnamese phone tier.
TONE_LETTERS = re.compile("[˥-˩̰̃ˀʼ]+")

VI_NGANG_READING = "˨˨"     # ˨˨ — what the upstream gold writes
VI_HUYEN_READING = "˧˩"     # ˧˩ — Kirby 2011:386, "mid falling"

VI_TONE_REASON = (
    "upstream phone tier writes the ngang tone letter ˨˨ on a "
    "syllable spelled with the huyen grave accent, merging two contrastive "
    "tones; replaced with the huyen tone letters ˧˩"
)
VI_TONE_AUTHORITY = (
    "Vietnamese orthography (huyen is written U+0300 COMBINING GRAVE ACCENT) "
    "+ Kirby, James P. (2011), Vietnamese (Hanoi Vietnamese), JIPA 41(3): "
    "381-392, tone table p. 386 (ngang A1 'level' ma vs huyen A2 "
    "'mid falling' mà), https://doi.org/10.1017/S0025100311000181"
)


def vi_tone_from_spelling(word: str) -> Optional[str]:
    """The tone of a Vietnamese syllable, read off its combining marks.

    Returns a name from :data:`VI_TONE_MARKS`, ``"ngang"`` for an unmarked
    syllable, or ``None`` when the spelling carries more than one tone mark —
    a multi-syllable token, where no single tone can be assigned and the row
    must be left uncorrected.

    Orthography only. No phonology, no lexicon, and above all no o2i.
    """
    marks = [VI_TONE_MARKS[c] for c in unicodedata.normalize("NFD", word)
             if c in VI_TONE_MARKS]
    if not marks:
        return "ngang"
    if len(marks) == 1:
        return marks[0]
    return None


def build_vi_tone_rows(pairs: List[Tuple[str, str]]) -> Tuple[List[Dict], Dict[str, int]]:
    """Overlay rows for the VoxCommunis Vietnamese tone merge, plus the counts
    of everything deliberately left alone.

    A row is corrected only when BOTH of these hold, and skipped and counted
    otherwise:

    * the spelling carries exactly one tone mark and it is the huyen grave;
    * the gold reading's tone-letter sequence is exactly ˨˨, i.e. it is a
      single-syllable reading that actually shows the merge.

    A grave-accented spelling whose reading is NOT ˨˨ is not evidence of the
    merge and gets no correction, whatever it is. This is the negative-result
    bucket and it is reported, never silently dropped.
    """
    rows: List[Dict] = []
    stats = {
        "corrected": 0,
        "huyen_reading_not_ngang": 0,
        "tone_undeterminable": 0,
        "not_huyen": 0,
    }
    for word, reading in pairs:
        tone = vi_tone_from_spelling(word)
        if tone is None:
            stats["tone_undeterminable"] += 1
            continue
        if tone != "huyen":
            stats["not_huyen"] += 1
            continue
        if "".join(TONE_LETTERS.findall(reading)) != VI_NGANG_READING:
            stats["huyen_reading_not_ngang"] += 1
            continue
        rows.append({
            "dataset": "vox_communis",
            "lang": "vi",
            "spelling": word,
            "original_reading": reading,
            "corrected_reading": reading.replace(
                VI_NGANG_READING, VI_HUYEN_READING),
            "reason": VI_TONE_REASON,
            "authority": VI_TONE_AUTHORITY,
        })
        stats["corrected"] += 1
    rows.sort(key=lambda r: (r["spelling"], r["original_reading"]))
    return rows, stats


#: Unstressed object pronouns that Portuguese writes after a hyphen in
#: enclisis (Acordo Ortográfico 1990, Base XVII, 1.º: amá-lo, dá-se,
#: deixa-o, partir-lhe), including the contracted forms. Each is one syllable.
PT_CLITICS = frozenset(
    "me te se vos lhe lhes o a os as lo la los las no na nos nas "
    "mo ma mos mas to ta tos tas lho lha lhos lhas".split())

#: The -lo/-la forms follow a verb whose final -r, -s or -z was assimilated,
#: and the host then ends in its tonic vowel, written á, ê or ô after a, e, o
#: (Base VIII, 1.º b and 2.º b: adorá-lo, detê-lo, compô-la). A host ending in
#: an unaccented a, e or o before one of these is misspelt.
PT_LO_CLITICS = frozenset({"lo", "la", "los", "las"})

#: Future and conditional endings that follow the clitic in mesoclisis
#: (amá-lo-ei, fá-lo-á). Those rows are left alone.
PT_MESOCLITIC_ENDINGS = frozenset(
    "ei ás á emos eis ão ia ias íamos íeis iam".split())

_PT_VOWELS = frozenset("aeiouyáéíóúâêôãõàü")
_PT_STRESS_ACCENTS = frozenset("áéíóúâêô")
_PT_TILDE = frozenset("ãõ")
_PT_LETTERS = re.compile("^[a-zçáéíóúâêôãõàü]+$")
_PT_PAROXYTONE_ENDINGS = ("a", "e", "o", "as", "es", "os", "am", "em", "ens")
_PT_OXYTONE_FINALS = frozenset("iuylrzxnm")

PT_STRESS_MARK = "ˈ"

PT_ENCLITIC_REASON = (
    "the gold puts the primary stress on the penultimate syllable of the "
    "host and clitic written as one string; an enclitic pronoun is "
    "unstressed and does not move the stress of its host, so the primary "
    "is moved to the host's stressed syllable"
)
PT_COMPOUND_REASON = (
    "the gold puts the only primary stress of a hyphenated compound on an "
    "element other than the last; the last element of a Portuguese compound "
    "carries the main stress, so the primary is moved to the stressed "
    "syllable of the last element"
)
PT_AUTHORITY_ORTHOGRAPHY = (
    "stressed syllable read from the spelling by the Acordo Ortográfico 1990 "
    "accent rules (Bases VIII, IX, X: a written acute or circumflex marks it; "
    "otherwise -a/-e/-o(s), -am, -em/-ens are paroxytone and other endings "
    "oxytone)"
)
PT_ENCLITIC_AUTHORITY = (
    PT_AUTHORITY_ORTHOGRAPHY + " + Acordo Ortográfico 1990, Base VIII, 1.º b "
    "and 2.º b (adorá-lo from adorar-lo: the host keeps its tonic vowel "
    "before the clitic) + Toneli, Priscila Marques (2011), O comportamento "
    "prosódico de palavras compostas no Português Brasileiro, I Congresso "
    "Nacional de Estudos Linguísticos, p. 2: host plus enclitic, as in "
    "fala-se, is a minimal prosodic word with one primary accent"
)
PT_COMPOUND_AUTHORITY = (
    PT_AUTHORITY_ORTHOGRAPHY + " + Bechara, Moderna Gramática Portuguesa, "
    "p. 340, quoted in Ciberdúvidas da Língua Portuguesa, resposta 28042: "
    "each radical keeps its stress, 'sendo o último o mais forte' + Toneli "
    "(2011), p. 2: in a compound prosodic word the main prominence 'será "
    "sempre o elemento mais à direita'"
)

PT_REASONS = {"enclitic": PT_ENCLITIC_REASON, "compound": PT_COMPOUND_REASON}
PT_AUTHORITIES = {"enclitic": PT_ENCLITIC_AUTHORITY,
                  "compound": PT_COMPOUND_AUTHORITY}


def _pt_hiatus_before(word: str, i: int) -> bool:
    """Whether the unaccented i/u at ``word[i]`` stays a syllable of its own
    after a vowel. Base X, 2.º writes no acute on that tonic i/u before
    ⟨nh⟩ or before an l, m, n, r, z that closes its syllable (rainha, ainda,
    juiz, ruim, Raul), so those spellings are hiatuses without a mark."""
    rest = word[i + 1:]
    if rest.startswith("nh"):
        return True
    if rest[:1] in ("l", "m", "n", "r", "z"):
        return len(rest) == 1 or rest[1] not in _PT_VOWELS
    return False


def pt_nuclei(element: str) -> List[str]:
    """The syllable nuclei of one hyphen-free Portuguese element, in order,
    read from the spelling.

    A falling diphthong (a vowel then an unaccented i or u: pai, meu, muito)
    and a nasal diphthong (ão, ãe, ãi, õe) are one nucleus. Every other pair
    of vowels is a hiatus. The u of ⟨qu gu⟩ before a vowel is silent or a
    glide and is never a nucleus.
    """
    word = unicodedata.normalize("NFC", element.lower())
    nuclei: List[str] = []
    i = 0
    while i < len(word):
        ch = word[i]
        if ch not in _PT_VOWELS:
            i += 1
            continue
        if (ch in "uü" and i > 0 and word[i - 1] in "qg"
                and i + 1 < len(word) and word[i + 1] in _PT_VOWELS):
            i += 1
            continue
        nucleus = ch
        nxt = word[i + 1] if i + 1 < len(word) else ""
        if ch in _PT_TILDE and nxt in "oei":
            nucleus += nxt
        elif (nxt in "iuy" and nxt != ch
              and not _pt_hiatus_before(word, i + 1)):
            nucleus += nxt
        nuclei.append(nucleus)
        i += len(nucleus)
    return nuclei


def pt_stress_from_end(element: str) -> Optional[int]:
    """The stressed syllable of one element, counted from the end (1 = the
    last), by the Acordo Ortográfico 1990 accent rules; ``None`` when the
    spelling does not determine it.

    A written acute or circumflex marks the stressed syllable. Without one, a
    tilde in the last syllable makes it oxytone (irmão, maçã). Otherwise a
    word ending in -a, -e, -o, -as, -es, -os, -am, -em or -ens is paroxytone,
    and a word ending in -i, -u, -l, -r, -z, -x, -n, -m (other than -am/-em)
    or in one of those plus -s is oxytone: Bases VIII and IX write an accent
    on exactly the words that break this default.
    """
    word = unicodedata.normalize("NFC", element.lower())
    if not _PT_LETTERS.match(word):
        return None
    nuclei = pt_nuclei(word)
    if not nuclei:
        return None
    accented = [k for k, n in enumerate(nuclei)
                if any(c in _PT_STRESS_ACCENTS for c in n)]
    if len(accented) > 1:
        return None
    if accented:
        return len(nuclei) - accented[0]
    if len(nuclei) == 1:
        return 1
    if any(c in _PT_TILDE for c in nuclei[-1]):
        return 1
    if word.endswith(_PT_PAROXYTONE_ENDINGS):
        return 2
    final = word[:-1] if word.endswith("s") else word
    if final[-1:] in _PT_OXYTONE_FINALS:
        return 1
    return None


def _gold_syllables(reading: str) -> Tuple[List[str], Optional[int]]:
    """The gold's own dotted syllables with the stress mark removed, and the
    index of the syllable that carried the one primary mark."""
    syllables = reading.split(".")
    marked = [k for k, s in enumerate(syllables) if PT_STRESS_MARK in s]
    if len(marked) != 1 or not syllables[marked[0]].startswith(PT_STRESS_MARK):
        return syllables, None
    return [s.replace(PT_STRESS_MARK, "") for s in syllables], marked[0]


def _classify_pt_hyphenated(word: str) -> Tuple[str, Optional[int], Optional[str]]:
    """``(kind, element index carrying the primary, skip reason)`` for one
    hyphenated spelling. ``kind`` is ``enclitic`` or ``compound``."""
    elements = word.split("-")
    if any(not e for e in elements):
        return "", None, "empty_element"
    host = max((k for k, e in enumerate(elements) if e not in PT_CLITICS),
               default=None)
    if host is None:
        return "", None, "no_host"
    if (host == len(elements) - 1 and host > 0
            and elements[host] in PT_MESOCLITIC_ENDINGS
            and elements[host - 1] in PT_CLITICS):
        return "", None, "mesoclisis"
    if host < len(elements) - 1:
        hostword = elements[host]
        if (elements[host + 1] in PT_LO_CLITICS
                and hostword[-1] in "aeorsz"):
            return "enclitic", host, "misspelling"
        return "enclitic", host, None
    return "compound", host, None


def build_pt_stress_rows(
    pairs: List[Tuple[str, str]], upstream_file: str,
) -> Tuple[List[Dict], Dict[str, int]]:
    """Overlay rows that move the one primary stress of a hyphenated
    ipa-dict pt-BR gold to the syllable the spelling stresses, plus the
    counts of everything left alone.

    Only hyphenated spellings are read. The target syllable is the host's
    stressed syllable in enclisis and the last element's stressed syllable in
    a compound, read from the spelling by :func:`pt_stress_from_end` and
    mapped onto the gold's own dotted syllables by counting from the end of
    that element, plus the nuclei of the clitics after it.

    A row is corrected only when all of these hold, and skipped and counted
    otherwise:

    * the nuclei the spelling gives the elements add up to exactly the gold's
      syllable count. The gold marks no element boundary, so the
      per-element agreement is checked through that sum;
    * the gold shows the defect the reason names: in enclisis its primary is
      on the penultimate syllable of the whole string, in a compound it is on
      an element before the last;
    * the spelling is not a misspelt -lo/-la enclisis (ajuda-lo for
      ajudá-lo) and not a mesoclisis.

    Every segment stays as it was; only the stress mark moves. The gold
    writes no secondary stress anywhere, so none is added.
    """
    rows: List[Dict] = []
    stats = {"corrected_enclitic": 0, "corrected_compound": 0,
             "already_correct": 0, "misspelling": 0, "empty_element": 0,
             "no_host": 0, "mesoclisis": 0, "gold_stress_unreadable": 0,
             "gold_stress_other_shape": 0,
             "stress_undeterminable": 0, "nucleus_count_mismatch": 0}
    for word, reading in pairs:
        if "-" not in word:
            continue
        kind, host, skip = _classify_pt_hyphenated(word)
        if skip:
            stats[skip] += 1
            continue
        syllables, gold_index = _gold_syllables(reading)
        if gold_index is None:
            stats["gold_stress_unreadable"] += 1
            continue
        elements = word.split("-")
        stress = pt_stress_from_end(elements[host])
        if stress is None:
            stats["stress_undeterminable"] += 1
            continue
        if sum(len(pt_nuclei(e)) for e in elements) != len(syllables):
            stats["nucleus_count_mismatch"] += 1
            continue
        clitic_syllables = sum(len(pt_nuclei(e)) for e in elements[host + 1:])
        target = len(syllables) - clitic_syllables - stress
        if target == gold_index:
            stats["already_correct"] += 1
            continue
        if kind == "enclitic":
            shows_defect = gold_index == len(syllables) - 2
        else:
            shows_defect = (gold_index
                            < len(syllables) - len(pt_nuclei(elements[-1])))
        if not shows_defect:
            stats["gold_stress_other_shape"] += 1
            continue
        syllables[target] = PT_STRESS_MARK + syllables[target]
        rows.append({
            "dataset": "ipadict",
            "lang": "pt-BR",
            "upstream_file": upstream_file,
            "spelling": word,
            "original_reading": reading,
            "corrected_reading": ".".join(syllables),
            "kind": kind,
            "reason": PT_REASONS[kind],
            "authority": PT_AUTHORITIES[kind],
        })
        stats[f"corrected_{kind}"] += 1
    rows.sort(key=lambda r: (r["spelling"], r["original_reading"]))
    return rows, stats


def write_overlay(name: str, rows: List[Dict], check: bool = False) -> str:
    """Write one overlay file, or with ``check`` only report a stale one."""
    path = os.path.join(CORRECTIONS_DIR, f"{name}.jsonl")
    text = "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows)
    if check:
        with open(path, encoding="utf-8") as fh:
            if fh.read() != text:
                print(f"stale: {os.path.normpath(path)}")
                STALE.append(path)
        return path
    os.makedirs(CORRECTIONS_DIR, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return path

# ─── portuguese_unified ─────────────────────────────────────────────────────
#
# TigreGotico/portuguese-unified-pronunciation-lexicon merges Infopédia,
# pt.wiktionary.org and the Portal da Língua Portuguesa Dicionário Fonético.
# The overlay corrects only the Infopédia and pt.wiktionary rows. The Portal
# rows are the output of the LUPo rule-based generator, which the benchmark
# scores as a competitor (``portal_lupo``), and a competitor's output is not
# corrected. The human rows carry four defects that the orthography or a
# fetched citation settles:
#
# * a primary mark on a syllable other than the one a written acute or
#   circumflex marks (Infopédia *busílis* ``buziˈliʃ``);
# * a primary mark on an unaccented word that the Acordo Ortográfico 1990
#   accent rules place elsewhere (an unaccented -ar infinitive is oxytone: the
#   Infopédia row for *malucar* reads ``mɐˈlukar``);
# * no primary mark at all (pt.wiktionary *coitado* ``koitádu``);
# * a reading of another headword (Infopédia rows of a neighbouring entry,
#   the pt.wiktionary *halo* row that reads the English word), and rows with
#   mis-encoded text (pt.wiktionary *sundae* ``'sÃndej``).
#
# Each overlay row is keyed on the SOURCE row, not on an o2i language tag:
# dataset, source, region, word, POS and field, plus the reading the row
# shipped. The same rows can then be applied by any consumer of the dataset.
# A ``corrected_reading`` of ``None`` drops the source row.
#
# A corrected reading only moves, adds or removes a stress mark, or drops a
# variant or a row. It never changes a segment, except where a stray symbol
# stands in for the mark (``koitádu``, ``traveˡsejru``). A mark is placed only
# where the vowel at the new stressed position is one the stressed letter can
# spell; where it is not (a stressed [ɨ] cannot spell ⟨ê⟩) the row needs a
# segment fix that no rule here settles, and it is left alone.

PT_UNIFIED_DATASET = "portuguese_unified"
PT_UNIFIED_OVERLAY = "portuguese_unified_pt"

#: Vowel symbols that can be a nucleus in the dataset's readings.
PT_NUCLEI = "aɐeɛəɨioɔuʊɪæyøœɑɒʌɜɘɯäɚ"
PT_MARKS = "ˈ'"

_AO = "Acordo Ortográfico 1990 (Portal da Língua Portuguesa text)"
PT_AUTHORITY = {
    "ba2004": (
        "Barbosa & Albano 2004, Brazilian Portuguese, JIPA 34(2), p. 229: 'In "
        "pre-stressed position, there is a ten-vowel phonetic contrast, where the "
        "quality of the corresponding stressed vowel is roughly preserved'; 'In "
        "post-stressed position, the variety studied here contrasts four oral "
        "vowels', and ópera ends in [ɐ]. An oral pretonic /a/ is [a], and a final "
        "unstressed /a/ is [ɐ]. The source of each row writes the same in most of "
        "its pt-BR rows (one reading per row): Michaelis ends a word in ⟨a⟩ with "
        "an unstressed [ɐ] 3,488 times and [a] 68 times; Wiktionary writes a "
        "word-initial oral pretonic ⟨a⟩ as [a] 314 times and [ɐ] 51 times"
    ),
    "accent": (
        _AO + ", Bases VIII, IX and XI: the acute and the circumflex are written "
        "on the stressed vowel, e.g. Base XI 1.º a 'árabe, cáustico, Cleópatra, "
        "esquálido, exército, hidráulico, líquido, míope' and 2.º a 'cânfora, "
        "cômputo, dinâmico, lâmpada'. The written ⟨{letter}⟩ is the stressed vowel"
    ),
    "oxy_r": (
        _AO + ", Base IX 2.º a and 3.º a: a paroxytone that ends in -l, -n, -r "
        "or -x takes an accent ('amável, Aníbal, dócil'; 'Almodôvar, aljôfar, "
        "âmbar'). An unaccented word with one of these endings is oxytone"
    ),
    "oxy_ao": (
        _AO + ", Base IX 2.º b: a paroxytone that ends in -ã(s), -ão(s), "
        "-ei(s), -i(s), -um, -uns or -us takes an accent ('órfão, órgão, "
        "sótão'). An unaccented word with one of these endings is oxytone"
    ),
    "paroxy": (
        _AO + ", Base IX 1.º: 'As palavras paroxítonas não são em geral "
        "acentuadas graficamente: enjoo, grave, homem, mesa'; Base VIII 1.º a "
        "and c accent an oxytone in -a, -e, -o and a multisyllable oxytone in "
        "-em, -ens ('acém, detém, harém, também'); Base XI accents every "
        "proparoxytone. An unaccented word that ends in -a, -e, -o (-s), -em or "
        "-ens is paroxytone"
    ),
}

#: pt.wiktionary.org syllable templates that state the stressed syllable of a
#: corrected word, fetched with ``action=raw`` at the revision given. An editor
#: types the syllables and picks the template (``oxítona``, ``paroxítona``,
#: ``proparoxítona``) by hand, so the template is a human statement of the
#: stress, apart from the AFI line of the same page.
PT_WIKTIONARY_QUOTES = {
    "abalroa": (3152166, "{{paroxítona|a|bal|ro|a}}"),
    "almargem": (3221772, "{{paroxítona|al|mar|gem}}"),
    "boticário": (2502722, "{{proparoxítona aparente|bo|ti|cá|ri|o}}"),
    "delegacia": (3274189, "{{paroxítona|de|le|ga|ci|a}}"),
    "desgraçar": (2616065, "{{oxítona|des|gra|çar}}"),
    "enfezar": (2617547, "{{oxítona|en|fe|zar}}"),
    "halo": (2786552, "{{paroxítona|ha|lo}}"),
    "malucar": (2528805, "{{oxítona|ma|lu|car}}"),
    "miopia": (3068065, "{{paroxítona|mi|o|pi|a}}"),
    "pseudoetimologia": (3213978, "{{paroxítona|pseu|do|e|ti|mo|lo|gi|a}}"),
    "psicadélico": (3265365, "{{proparoxítona|psi|ca|dé|li|co}}"),
    "telegrafista": (3213982, "{{paroxítona|te|le|gra|fis|ta}}"),
    "unir": (3160228, "{{oxítona|u|nir}}"),
}

PT_MOJIBAKE_REASON = (
    "the reading carries mis-encoded text, not a transcription; the row is "
    "dropped"
)
PT_MOJIBAKE_AUTHORITY = (
    "the reading itself: 'Ã' is not an IPA symbol. It is the first byte of a "
    "two-byte UTF-8 character such as 'ã' (C3 A3) read as Latin-1"
)
PT_NOT_IPA = re.compile(r'[{}~"@ȷ0-9A-Z]')
PT_NOT_IPA_REASON = (
    "the reading is not IPA: a leaked wiki template or X-SAMPA notation; the "
    "row is dropped"
)
PT_NOT_IPA_AUTHORITY = (
    "the reading itself: {chars} is not an IPA symbol (IPA chart, revised to "
    "2020); '{{{{AFI' opens the pt.wiktionary pronunciation template, and '\"', "
    "'~' and the capital letters are X-SAMPA"
)
#: Hand-checked corrections of the ``ipa_narrow`` field:
#: ``(word, region, source, original, corrected, kind, basis)``. ``corrected``
#: ``None`` drops the source row. ``basis`` is a written accent letter, a key
#: of :data:`PT_AUTHORITY`, or, for ``wrong_headword``, what the reading
#: transcribes instead. ``scripts/build_gold_corrections.py`` checks every entry
#: against the upstream file and stops on one that matches no row.
PT_UNIFIED_DECISIONS: Tuple[Tuple[str, str, str, str, Optional[str], str, str], ...] = (
    ("borguinhão", "pt-BR", "wiktionary", "boɹgoˈɲejs", None, "wrong_headword", "borgonhês: the reading has the stressed -ês [ejs] and -go- of that word, not the -guinhão of this one"),
    ("vida", "pt-BR", "wiktionary", "ˈvita", None, "wrong_segment", "the reading has [t] for the ⟨d⟩ of the spelling"),
    ("Blátidas", "pt-PT", "infopedia", "blaˈtidɐʃ", "ˈblatidɐʃ", "accent_contradiction", "á"),
    ("abígeo", "pt-PT", "infopedia", "ɐbiˈʒju", "ɐˈbiʒju", "accent_contradiction", "í"),
    ("acridídeo", "pt-PT", "infopedia", "ɐkridiˈdju", "ɐkriˈdidju", "accent_contradiction", "í"),
    ("amanaié", "pt-PT", "infopedia", "ɐmmɐˈnajɛ", "ɐmmɐnaˈjɛ", "accent_contradiction", "é"),
    ("amaxofóbico", "pt-PT", "infopedia", "ɐmɐˈksufɔbiku", "ɐmɐksuˈfɔbiku", "accent_contradiction", "ó"),
    ("anídrido", "pt-PT", "infopedia", "aniˈdridu", "aˈnidridu", "accent_contradiction", "í"),
    ("atlântico", "pt-PT", "infopedia+wiktionary", "ɐtlɐ̃ˈtiku", "ɐˈtlɐ̃tiku", "accent_contradiction", "â"),
    ("atlântida", "pt-PT", "infopedia", "ɐtlɐ̃ˈtidɐ", "ɐˈtlɐ̃tidɐ", "accent_contradiction", "â"),
    ("aviónica", "pt-PT", "infopedia", "ˈɐvjɔnikɐ", "ɐˈvjɔnikɐ", "accent_contradiction", "ó"),
    ("babaçuê", "pt-PT", "infopedia", "babaˈsuwe", "babasuˈwe", "accent_contradiction", "ê"),
    ("boticário", "pt-BR", "wiktionary", "boʧikaˈɾju", "boʧiˈkaɾju", "accent_contradiction", "á"),
    ("busílis", "pt-PT", "infopedia+wiktionary", "buziˈliʃ", "buˈziliʃ", "accent_contradiction", "í"),
    ("báratro", "pt-BR", "wiktionary", "baˈɾatɾu", "ˈbaɾatɾu", "accent_contradiction", "á"),
    ("daimió", "pt-PT", "infopedia", "ˈdajmjɔ", "dajˈmjɔ", "accent_contradiction", "ó"),
    ("efípio", "pt-PT", "infopedia", "ɛfiˈpju", "ɛˈfipju", "accent_contradiction", "í"),
    ("egagrópilo", "pt-PT", "infopedia", "ɛɡɐɡrɔˈpilu", "ɛɡɐˈɡrɔpilu", "accent_contradiction", "ó"),
    ("enteógeno", "pt-PT", "infopedia", "ˈẽtjɔʒənu", "ẽˈtjɔʒənu", "accent_contradiction", "ó"),
    ("estrogénico", "pt-PT", "infopedia", "iʃtrɔʒɛˈniku", "iʃtrɔˈʒɛniku", "accent_contradiction", "é"),
    ("farmacológico", "pt-PT", "wiktionary", "fɐɾ'mɐkulɔʒiku", "fɐɾmɐku'lɔʒiku", "accent_contradiction", "ó"),
    ("fitóftora", "pt-PT", "infopedia", "fitɔfˈtɔrɐ", "fiˈtɔftɔrɐ", "accent_contradiction", "ó"),
    ("flamívomo", "pt-PT", "infopedia", "flɐmiˈvumu", "flɐˈmivumu", "accent_contradiction", "í"),
    ("frângão", "pt-PT", "infopedia", "frɐ̃ˈɡɐ̃w̃", "ˈfrɐ̃ɡɐ̃w̃", "accent_contradiction", "â"),
    ("gastrícola", "pt-PT", "infopedia", "ɡɐʃtriˈkulɐ", "ɡɐʃˈtrikulɐ", "accent_contradiction", "í"),
    ("gonocórico", "pt-PT", "infopedia", "ɡɔnɔkɔˈriku", "ɡɔnɔˈkɔriku", "accent_contradiction", "ó"),
    ("heteroftálmico", "pt-PT", "infopedia", "ɛtərɔftaɫˈmiku", "ɛtərɔfˈtaɫmiku", "accent_contradiction", "á"),
    ("héctica", "pt-PT", "infopedia", "ɛˈktikɐ", "ˈɛktikɐ", "accent_contradiction", "é"),
    ("imodéstia", "pt-PT", "infopedia", "imudɛʃˈtjɐ", "imuˈdɛʃtjɐ", "accent_contradiction", "é"),
    ("indochinês", "pt-PT", "infopedia", "ĩdɔˈʃineʃ", "ĩdɔʃiˈneʃ", "accent_contradiction", "ê"),
    ("irrelevância", "pt-PT", "infopedia", "iʀələvɐ̃ˈsjɐ", "iʀələˈvɐ̃sjɐ", "accent_contradiction", "â"),
    ("judô", "pt-PT", "infopedia", "ˈʒudo", "ʒuˈdo", "accent_contradiction", "ô"),
    ("locustídeo", "pt-PT", "infopedia", "lukuʃtiˈdju", "lukuʃˈtidju", "accent_contradiction", "í"),
    ("lupuié", "pt-PT", "infopedia", "luˈpujɛ", "lupuˈjɛ", "accent_contradiction", "é"),
    ("lâmpão", "pt-PT", "infopedia", "lɐ̃ˈpɐ̃w̃", "ˈlɐ̃pɐ̃w̃", "accent_contradiction", "â"),
    ("macrolíngua", "pt", "wiktionary", "ˈmakrolĩɡwa", "makroˈlĩɡwa", "accent_contradiction", "í"),
    ("macrósporo", "pt-PT", "infopedia", "mɐkrɔʃˈpuru", "mɐˈkrɔʃpuru", "accent_contradiction", "ó"),
    ("melífluo", "pt-PT", "infopedia", "məliˈflwu", "məˈliflwu", "accent_contradiction", "í"),
    ("melífluo", "pt-PT", "wiktionary", "mɨliˈflwu", "mɨˈliflwu", "accent_contradiction", "í"),
    ("monóxeno", "pt-PT", "infopedia", "mɔnɔˈksənu", "mɔˈnɔksənu", "accent_contradiction", "ó"),
    ("ofídio", "pt-PT", "infopedia", "ɔfiˈdju,uˈfidju", "ɔˈfidju,uˈfidju", "accent_contradiction", "í"),
    ("pagauê", "pt-PT", "infopedia", "paˈɡawe", "paɡaˈwe", "accent_contradiction", "ê"),
    ("precariíssimo", "pt-BR", "wiktionary", "pɾe'kaɾjisɪmu", "pɾekaɾ'jisɪmu", "accent_contradiction", "í"),
    ("profícuo", "pt-PT", "infopedia+wiktionary", "prufiˈkwu", "pruˈfikwu", "accent_contradiction", "í"),
    ("pêntodo", "pt-PT", "infopedia", "pẽˈtudu", "ˈpẽtudu", "accent_contradiction", "ê"),
    ("raticídio", "pt-PT", "infopedia", "ʀɐtisiˈdju", "ʀɐtiˈsidju", "accent_contradiction", "í"),
    ("sudorífico", "pt-PT", "infopedia", "suduriˈfiku", "suduˈrifiku", "accent_contradiction", "í"),
    ("táurida", "pt-PT", "infopedia", "tawˈridɐ", "ˈtawridɐ", "accent_contradiction", "á"),
    ("vagínula", "pt-PT", "infopedia", "vɐʒiˈnulɐ", "vɐˈʒinulɐ", "accent_contradiction", "í"),
    ("álefe", "pt-PT", "infopedia", "aˈlɛf", "ˈalɛf", "accent_contradiction", "á"),
    ("álefe", "pt-PT", "infopedia", "aˈlɛfə", "ˈalɛfə", "accent_contradiction", "á"),
    ("ógea", "pt-PT", "infopedia", "ɔˈʒjɐ", "ˈɔʒjɐ", "accent_contradiction", "ó"),
    ("Albertina", "pt-BR", "wiktionary", "awbertʃinɐ", "awberˈtʃinɐ", "missing_mark", "paroxy"),
    ("Ari", "pt-BR", "wiktionary", "aɾi", "aˈɾi", "missing_mark", "oxy_ao"),
    ("Ari", "pt-PT", "wiktionary", "ɐɾi", "ɐˈɾi", "missing_mark", "oxy_ao"),
    ("Cirilo", "pt-BR", "wiktionary", "siɾilu", "siˈɾilu", "missing_mark", "paroxy"),
    ("Ciríaca", "pt-BR", "wiktionary", "siɾiakɐ", "siˈɾiakɐ", "missing_mark", "í"),
    ("Geni", "pt-BR", "wiktionary", "ʒeni", "ʒeˈni", "missing_mark", "oxy_ao"),
    ("Itacir", "pt-BR", "wiktionary", "itasiʁ", "itaˈsiʁ", "missing_mark", "oxy_r"),
    ("Olavo", "pt-BR", "wiktionary", "olavu", "oˈlavu", "missing_mark", "paroxy"),
    ("Onofre", "pt-BR", "wiktionary", "onɔfɾi", "oˈnɔfɾi", "missing_mark", "paroxy"),
    ("Onofre", "pt-PT", "wiktionary", "ɔnɔfɾɨ", "ɔˈnɔfɾɨ", "missing_mark", "paroxy"),
    ("Rafa", "pt-BR", "wiktionary", "ʀafɐ", "ˈʀafɐ", "missing_mark", "paroxy"),
    ("Violeta", "pt-BR", "wiktionary", "vjuletɐ", "vjuˈletɐ", "missing_mark", "paroxy"),
    ("abada", "pt-PT", "infopedia", "ɐbadɐ", "ɐˈbadɐ", "missing_mark", "paroxy"),
    ("abecásio", "pt-PT", "infopedia", "abekazju", "abeˈkazju", "missing_mark", "á"),
    ("acontraltado", "pt-PT", "infopedia", "ɐkõtrɐɫtadu", "ɐkõtrɐɫˈtadu", "missing_mark", "paroxy"),
    ("acá", "pt-PT", "infopedia", "ɐka", "ɐˈka", "missing_mark", "á"),
    ("alimentar", "pt-BR", "wiktionary", "aˌlimẽtaχ", "aˌlimẽˈtaχ", "missing_mark", "oxy_r"),
    ("ana", "pt-PT", "infopedia", "ɐnɐ", "ˈɐnɐ", "missing_mark", "paroxy"),
    ("antagonista", "pt-BR", "wiktionary", "ɐ̃tagoniʃtɐ", "ɐ̃tagoˈniʃtɐ", "missing_mark", "paroxy"),
    ("antevieiro", "pt-PT", "infopedia", "ɐ̃təvjɐjru", "ɐ̃təˈvjɐjru", "missing_mark", "paroxy"),
    ("avintense", "pt-PT", "infopedia", "ɐvĩtẽs", "ɐvĩˈtẽs", "missing_mark", "paroxy"),
    ("avintense", "pt-PT", "infopedia", "ɐvĩtẽsə", "ɐvĩˈtẽsə", "missing_mark", "paroxy"),
    ("azar", "pt-BR", "wiktionary", "ɐzaɾ", "ɐˈzaɾ", "missing_mark", "oxy_r"),
    ("banza", "pt-BR", "wiktionary", "bɐ̃zɐ", "ˈbɐ̃zɐ", "missing_mark", "paroxy"),
    ("bora", "pt-PT", "infopedia", "bɔrɐ", "ˈbɔrɐ", "missing_mark", "paroxy"),
    ("breque", "pt-PT", "infopedia", "brɛk", "ˈbrɛk", "missing_mark", "paroxy"),
    ("breque", "pt-PT", "infopedia", "brɛkə", "ˈbrɛkə", "missing_mark", "paroxy"),
    ("bunda", "pt-BR", "wiktionary", "bũw̃dɐ", "ˈbũw̃dɐ", "missing_mark", "paroxy"),
    ("bênção", "pt-BR", "wiktionary", "bẽsɐ̃w̃", "ˈbẽsɐ̃w̃", "missing_mark", "ê"),
    ("catacumba", "pt-BR", "wiktionary", "katakũba", "kataˈkũba", "missing_mark", "paroxy"),
    ("cocorote", "pt", "wiktionary", "kokoɾɔti", "kokoˈɾɔti", "missing_mark", "paroxy"),
    ("coitado", "pt-PT", "wiktionary", "koitádu", "koiˈtadu", "missing_mark", "paroxy"),
    ("competição", "pt-BR", "wiktionary", "kõpeʧisɐ̃w", "kõpeʧiˈsɐ̃w", "missing_mark", "oxy_ao"),
    ("câmbio", "pt-PT", "wiktionary", "kɐ̃bju", "ˈkɐ̃bju", "missing_mark", "â"),
    ("dicotomia", "pt-BR", "wiktionary", "dʒikotomia", "dʒikotoˈmia", "missing_mark", "paroxy"),
    ("dormitório", "pt-BR", "wiktionary", "doɾmitɔɾiu", "doɾmiˈtɔɾiu", "missing_mark", "ó"),
    ("elfo", "pt", "wiktionary", "ewfʊ", "ˈewfʊ", "missing_mark", "paroxy"),
    ("encravo", "pt", "wiktionary", "ẽkɾavʊ", "ẽˈkɾavʊ", "missing_mark", "paroxy"),
    ("excrementoso", "pt-PT", "infopedia", "ɐjʃkrəmẽˈtozu,iʃkrəmẽtozu", "ɐjʃkrəmẽˈtozu,iʃkrəmẽˈtozu", "missing_mark", "paroxy"),
    ("excrementoso", "pt-PT", "infopedia", "ɐjʃkrəmẽˈtozu,ʃkrəmẽtozu", "ɐjʃkrəmẽˈtozu,ʃkrəmẽˈtozu", "missing_mark", "paroxy"),
    ("faroense", "pt-PT", "infopedia", "fɐrwẽs", "fɐˈrwẽs", "missing_mark", "paroxy"),
    ("faroense", "pt-PT", "infopedia", "fɐrwẽsə", "fɐˈrwẽsə", "missing_mark", "paroxy"),
    ("galveense", "pt-PT", "infopedia", "ɡaɫvjẽs", "ɡaɫˈvjẽs", "missing_mark", "paroxy"),
    ("galveense", "pt-PT", "infopedia", "ɡaɫvjẽsə", "ɡaɫˈvjẽsə", "missing_mark", "paroxy"),
    ("iatismo", "pt-BR", "wiktionary", "jat͡ʃizmʊ", "jaˈt͡ʃizmʊ", "missing_mark", "paroxy"),
    ("inadimplência", "pt-BR", "wiktionary", "ɪnɐdĩplẽⁿsjɐ", "ɪnɐdĩˈplẽⁿsjɐ", "missing_mark", "ê"),
    ("indenização", "pt-BR", "wiktionary", "ĩjdenizasãw", "ĩjdenizaˈsãw", "missing_mark", "oxy_ao"),
    ("iídiche", "pt-BR", "wiktionary", "jidʒiʃe", "ˈjidʒiʃe", "missing_mark", "í"),
    ("jequitibá", "pt-BR", "wiktionary", "ʒekitʃiba", "ʒekitʃiˈba", "missing_mark", "á"),
    ("liana", "pt", "wiktionary", "liɐ̃nɐ", "liˈɐ̃nɐ", "missing_mark", "paroxy"),
    ("manquitolar", "pt-PT", "infopedia", "mɐ̃kitɔlar", "mɐ̃kitɔˈlar", "missing_mark", "oxy_r"),
    ("moucarrice", "pt-PT", "infopedia", "mokɐʀis", "mokɐˈʀis", "missing_mark", "paroxy"),
    ("moucarrice", "pt-PT", "infopedia", "mowkɐʀisə", "mowkɐˈʀisə", "missing_mark", "paroxy"),
    ("parafusar", "pt", "wiktionary", "paɾafuzaɾ", "paɾafuˈzaɾ", "missing_mark", "oxy_r"),
    ("parecerista", "pt-BR", "wiktionary", "paɾeseɾistɐ", "paɾeseˈɾistɐ", "missing_mark", "paroxy"),
    ("poldra", "pt-PT", "infopedia", "poɫdrɐ", "ˈpoɫdrɐ", "missing_mark", "paroxy"),
    ("sanduicheria", "pt-BR", "wiktionary", "sɐ̃ɴduiʃeɾiɐ", "sɐ̃ɴduiʃeˈɾiɐ", "missing_mark", "paroxy"),
    ("texugueira", "pt", "wiktionary", "teʃugeɾa", "teʃuˈgeɾa", "missing_mark", "paroxy"),
    ("travesseiro", "pt-BR", "wiktionary", "traveˡsejru", "traveˈsejru", "missing_mark", "paroxy"),
    ("tágico", "pt-PT", "infopedia", "taʒiku", "ˈtaʒiku", "missing_mark", "á"),
    ("vexilologia", "pt-BR", "wiktionary", "veksiloloʒiɐ", "veksiloloˈʒiɐ", "missing_mark", "paroxy"),
    ("íbis", "pt-BR", "wiktionary", "ibiʃ", "ˈibiʃ", "missing_mark", "í"),
    ("abalroa", "pt-BR", "wiktionary", "abawxoˈa", "abawˈxoa", "unaccented_stress", "paroxy"),
    ("almargem", "pt-PT", "infopedia", "aɫmarˈʒɐ̃j̃", "aɫˈmarʒɐ̃j̃", "unaccented_stress", "paroxy"),
    ("arrinconar", "pt-PT", "infopedia", "ɐʀĩˈkunar", "ɐʀĩkuˈnar", "unaccented_stress", "oxy_r"),
    ("açougagem", "pt-PT", "infopedia", "ɐsowɡaˈʒɐ̃j̃", "ɐsowˈɡaʒɐ̃j̃", "unaccented_stress", "paroxy"),
    ("açougagem", "pt-PT", "infopedia", "ɐsoɡaˈʒɐ̃j̃", "ɐsoˈɡaʒɐ̃j̃", "unaccented_stress", "paroxy"),
    ("desgraçar", "pt-BR", "wiktionary", "deʒˈgɾasax", "deʒgɾaˈsax", "unaccented_stress", "oxy_r"),
    ("enfezar", "pt-PT", "infopedia", "ẽˈfɛzar", "ẽfɛˈzar", "unaccented_stress", "oxy_r"),
    ("enfezar", "pt-PT", "wiktionary", "ẽˈfɛzaɾ", "ẽfɛˈzaɾ", "unaccented_stress", "oxy_r"),
    ("espajegar", "pt-PT", "infopedia", "iʃpɐˈʒəɡar", "iʃpɐʒəˈɡar", "unaccented_stress", "oxy_r"),
    ("espajegar", "pt-PT", "infopedia", "ʃpɐˈʒəɡar", "ʃpɐʒəˈɡar", "unaccented_stress", "oxy_r"),
    ("fogagem", "pt-PT", "infopedia", "fuɡaˈʒɐ̃j̃", "fuˈɡaʒɐ̃j̃", "unaccented_stress", "paroxy"),
    ("malucar", "pt-PT", "infopedia", "mɐˈlukar", "mɐluˈkar", "unaccented_stress", "oxy_r"),
    ("marrafão", "pt-PT", "infopedia", "mɐˈʀɐfɐ̃w̃", "mɐʀɐˈfɐ̃w̃", "unaccented_stress", "oxy_ao"),
    ("minerval", "pt-PT", "infopedia", "miˈnərvaɫ", "minərˈvaɫ", "unaccented_stress", "oxy_r"),
    ("miopia", "pt-PT", "wiktionary", "ˈmjupiɐ", "mjuˈpiɐ", "unaccented_stress", "paroxy"),
    ("pseudoetimologia", "pt-BR", "wiktionary", "ˌpsewdoˌɛt͡ʃiˌmɔˈlɔʒiɐ", "ˌpsewdoˌɛt͡ʃiˌmɔlɔˈʒiɐ", "unaccented_stress", "paroxy"),
    ("telegrafista", "pt-BR", "wiktionary", "ˌtɛˈlɛɡɾafistɐ", "ˌtɛlɛɡɾaˈfistɐ", "unaccented_stress", "paroxy"),
    ("unir", "pt-PT", "wiktionary", "ˈuniɾ", "uˈniɾ", "unaccented_stress", "oxy_r"),
    ("abstrusamente", "pt-PT", "infopedia", "ɐbʃtruzɐ", None, "wrong_headword", "abstrusa: the reading stops before -mente"),
    ("acometar", "pt-PT", "infopedia", "kuˈmetɐ", None, "wrong_headword", "cometa: the reading has no initial a- and no final -r"),
    ("acridídeos", "pt-PT", "infopedia", "ɐkridiˈdju", None, "wrong_headword", "the singular acridídeo: no reading of the final -s"),
    ("adelgado", "pt-PT", "infopedia", "ɐdɛɫɡɐˈdar", None, "wrong_headword", "adelgadar: the reading ends in -ar, the word in -o"),
    ("algemamento", "pt-PT", "infopedia", "aɫʒəˈmaʒɐ̃j̃", None, "wrong_headword", "a word in -gem: the reading ends in -ʒɐ̃j̃, the word in -mento"),
    ("amanaiés", "pt-PT", "infopedia", "ɐmmɐˈnajɛ", None, "wrong_headword", "the singular amanaié: no reading of the final -s"),
    ("anarrópico", "pt-PT", "infopedia", "ɐnɐʀuˈpiɐ", None, "wrong_headword", "anarropia: the reading ends in -ia, the word in -ico"),
    ("apartadamente", "pt-PT", "infopedia", "ɐpɐrˈtadɐ", None, "wrong_headword", "apartada: the reading stops before -mente"),
    ("artrológico", "pt-PT", "infopedia", "ɐrtruluˈʒiɐ", None, "wrong_headword", "artrologia: the reading ends in -ia, the word in -ico"),
    ("avela", "pt-PT", "infopedia", "ɐvəˈlar", None, "wrong_headword", "avelar: the reading ends in -ar, the word in -a"),
    ("bioplastia", "pt-PT", "infopedia", "bju", None, "wrong_headword", "the reading [bju] covers only bio-"),
    ("brasileiro", "pt-BR", "wiktionary", "l", None, "wrong_headword", "the reading is the single segment [l]"),
    ("dataria", "pt-PT", "infopedia", "dɐˈtar", None, "wrong_headword", "datar: the reading ends in -ar, the word in -ia"),
    ("delegacia", "pt-BR", "wiktionary", "deleˈgadu", None, "wrong_headword", "delegado: the reading ends in -du, the word in -cia"),
    ("emetólogo", "pt-PT", "infopedia", "ɛmɛtuluˈʒiʃtɐ", None, "wrong_headword", "emetologista: the reading ends in -ista, the word in -ogo"),
    ("esculhambo", "pt-PT", "infopedia", "iʃkuʎɐ̃bɐˈsɐ̃w̃", None, "wrong_headword", "esculhambação: the reading ends in -ção, the word in -o"),
    ("esculhambo", "pt-PT", "infopedia", "ʃkuʎɐ̃bɐˈsɐ̃w̃", None, "wrong_headword", "esculhambação: the reading ends in -ção, the word in -o"),
    ("halo", "pt-BR", "wiktionary", "'heɪloʊ", None, "wrong_headword", "the English word halo: [eɪ] and [oʊ] are not Portuguese"),
    ("locustídeos", "pt-PT", "infopedia", "lukuʃtiˈdju", None, "wrong_headword", "the singular locustídeo: no reading of the final -s"),
    ("matutagem", "pt-PT", "infopedia", "mɐtutɐˈsɐ̃w̃", None, "wrong_headword", "matutação: the reading ends in -ção, the word in -gem"),
    ("nanomédico", "pt-PT", "infopedia", "nɐnɔməˈliɐ", None, "wrong_headword", "a word in -melia: the reading ends in -ia, the word in -dico"),
    ("patrónimo", "pt-PT", "infopedia", "pɐtruˈnimiku", None, "wrong_headword", "patronímico: the reading ends in -ico, the word in -imo"),
    ("peruíce", "pt-PT", "infopedia", "pɐrˈvwis", None, "wrong_headword", "parvoíce: the reading has [v] and no [e] of pe-ru"),
    ("peruíce", "pt-PT", "infopedia", "pɐrˈvwisə", None, "wrong_headword", "parvoíce: the reading has [v] and no [e] of pe-ru"),
    ("proxenético", "pt-PT", "infopedia", "prɔksəˈnɛtiku,prɔʃə", "prɔksəˈnɛtiku", "wrong_headword", "the second variant [prɔʃə] covers only proxe-"),
    ("psicadélico", "pt-BR", "wiktionary", "psɪkɐdeˈliɐ", None, "wrong_headword", "psicadelia: the reading ends in -ia, the word in -ico"),
    ("Albânia", "pt-BR", "wiktionary", "ɐwˈbãnjɐ", "awˈbãnjɐ", "a_quality", "ba2004"),
    ("América", "pt-BR", "michaelis", "aˈmɛɾika", "aˈmɛɾikɐ", "a_quality", "ba2004"),
    ("Antártida", "pt-BR", "michaelis", "ãˈtaɾtida", "ãˈtaɾtidɐ", "a_quality", "ba2004"),
    ("Mesoamérica", "pt-BR", "wiktionary", "mezoaˈmɛɾika", "mezoaˈmɛɾikɐ", "a_quality", "ba2004"),
    ("Sena", "pt-BR", "michaelis", "ˈsena", "ˈsenɐ", "a_quality", "ba2004"),
    ("Terra", "pt-BR", "wiktionary", "ˈtɛha", "ˈtɛhɐ", "a_quality", "ba2004"),
    ("abacial", "pt-BR", "wiktionary", "ɐbɐsɪˈaw", "abasɪˈaw", "a_quality", "ba2004"),
    ("abiogênese", "pt-BR", "wiktionary", "ɐbioˈʒenezi", "abioˈʒenezi", "a_quality", "ba2004"),
    ("abolicionista", "pt-BR", "wiktionary", "abolisjoˈnista", "abolisjoˈnistɐ", "a_quality", "ba2004"),
    ("acateco", "pt-BR", "wiktionary", "ɐkɐˈtɛku", "akaˈtɛku", "a_quality", "ba2004"),
    ("acatitar", "pt-BR", "wiktionary", "ɐkɐʧiˈtaɾ", "akaʧiˈtaɾ", "a_quality", "ba2004"),
    ("acerca", "pt-BR", "michaelis", "aˈseɾka", "aˈseɾkɐ", "a_quality", "ba2004"),
    ("acerta", "pt-BR", "wiktionary", "ɐˈsɛɾtɐ", "aˈsɛɾtɐ", "a_quality", "ba2004"),
    ("achara", "pt-BR", "wiktionary", "aˈʃaɾa", "aˈʃaɾɐ", "a_quality", "ba2004"),
    ("acompanhante", "pt-BR", "wiktionary", "ɐkõpãˈɲãⁿʧɪ", "akõpãˈɲãⁿʧɪ", "a_quality", "ba2004"),
    ("acérrimo", "pt-BR", "wiktionary", "ɐˈsɛxɪmʊ", "aˈsɛxɪmʊ", "a_quality", "ba2004"),
    ("adido", "pt-BR", "wiktionary", "ɐˈʤidʊ", "aˈʤidʊ", "a_quality", "ba2004"),
    ("adjudicar", "pt-BR", "wiktionary", "ɐdʒuʤiˈkaɾ", "adʒuʤiˈkaɾ", "a_quality", "ba2004"),
    ("admire", "pt-BR", "wiktionary", "ɐʤiˈmiɾi", "aʤiˈmiɾi", "a_quality", "ba2004"),
    ("adotar", "pt-BR", "wiktionary", "ɐdɔˈtaɾ", "adɔˈtaɾ", "a_quality", "ba2004"),
    ("aduzir", "pt-BR", "wiktionary", "ɐdʊˈziɾ", "adʊˈziɾ", "a_quality", "ba2004"),
    ("aforisma", "pt-BR", "wiktionary", "afoˈɾizma", "afoˈɾizmɐ", "a_quality", "ba2004"),
    ("aforquilhar", "pt-BR", "wiktionary", "ɐfoɾkiˈʎaɾ", "afoɾkiˈʎaɾ", "a_quality", "ba2004"),
    ("africânder", "pt-BR", "wiktionary", "ɐfɾɪˈkãⁿdeɾ", "afɾɪˈkãⁿdeɾ", "a_quality", "ba2004"),
    ("ajaja", "pt-BR", "wiktionary", "ɐˈʒaʒɐ", "aˈʒaʒɐ", "a_quality", "ba2004"),
    ("alativo", "pt-BR", "wiktionary", "ɐlɐˈʧivʊ", "alaˈʧivʊ", "a_quality", "ba2004"),
    ("aleitar", "pt-BR", "wiktionary", "ɐlejˈtaɾ", "alejˈtaɾ", "a_quality", "ba2004"),
    ("alpargata", "pt-BR", "michaelis", "awpaɾˈɡata", "awpaɾˈɡatɐ", "a_quality", "ba2004"),
    ("alérgico", "pt-BR", "wiktionary", "ɐˈlɛɾʒɪkʊ", "aˈlɛɾʒɪkʊ", "a_quality", "ba2004"),
    ("anagrama", "pt-BR", "michaelis", "anaˈɡɾama", "anaˈɡɾamɐ", "a_quality", "ba2004"),
    ("anquinha", "pt-BR", "michaelis", "ɐnˈkiɲa", "ɐnˈkiɲɐ", "a_quality", "ba2004"),
    ("apalpadela", "pt-BR", "michaelis", "apawpaˈdɛla", "apawpaˈdɛlɐ", "a_quality", "ba2004"),
    ("apanhando", "pt-BR", "wiktionary", "ɐpãˈɲãⁿdʊ", "apãˈɲãⁿdʊ", "a_quality", "ba2004"),
    ("aparecia", "pt-BR", "wiktionary", "ɐpɐɾeˈsiɐ", "apaɾeˈsiɐ", "a_quality", "ba2004"),
    ("apartamento", "pt-BR", "wiktionary", "ɐpɐɾtɐˈmẽⁿtʊ", "apaɾtaˈmẽⁿtʊ", "a_quality", "ba2004"),
    ("apesar", "pt-BR", "wiktionary", "ɐpeˈzaɾ", "apeˈzaɾ", "a_quality", "ba2004"),
    ("apicultura", "pt-BR", "michaelis", "apikuwˈtuɾa", "apikuwˈtuɾɐ", "a_quality", "ba2004"),
    ("aposentado", "pt-BR", "wiktionary", "ɐpozẽⁿˈtadʊ", "apozẽⁿˈtadʊ", "a_quality", "ba2004"),
    ("aquemeneres", "pt-BR", "wiktionary", "ɐkemeˈneɾɪs", "akemeˈneɾɪs", "a_quality", "ba2004"),
    ("aquemuneres", "pt-BR", "wiktionary", "ɐkemʊˈneɾɪs", "akemʊˈneɾɪs", "a_quality", "ba2004"),
    ("aquemuneris", "pt-BR", "wiktionary", "ɐkemʊneˈɾɪs", "akemʊneˈɾɪs", "a_quality", "ba2004"),
    ("aquemunéris", "pt-BR", "wiktionary", "ɐkemʊˈnɛɾɪs", "akemʊˈnɛɾɪs", "a_quality", "ba2004"),
    ("arapuca", "pt-BR", "michaelis", "aɾaˈpuka", "aɾaˈpukɐ", "a_quality", "ba2004"),
    ("arnica", "pt-BR", "michaelis", "aɾˈnika", "aɾˈnikɐ", "a_quality", "ba2004"),
    ("aruaque", "pt-BR", "wiktionary", "ɐɾʊˈakɪ", "aɾʊˈakɪ", "a_quality", "ba2004"),
    ("assincronia", "pt-BR", "wiktionary", "ɐsɪŋkɾoˈniɐ", "asɪŋkɾoˈniɐ", "a_quality", "ba2004"),
    ("assumido", "pt-BR", "wiktionary", "ɐsʊˈmidʊ", "asʊˈmidʊ", "a_quality", "ba2004"),
    ("astrólogo", "pt-BR", "wiktionary", "ɐsˈtɾɔlogʊ", "asˈtɾɔlogʊ", "a_quality", "ba2004"),
    ("atando", "pt-BR", "wiktionary", "ɐˈtãⁿdʊ", "aˈtãⁿdʊ", "a_quality", "ba2004"),
    ("ateia", "pt-BR", "wiktionary", "ɐˈtɛjɐ", "aˈtɛjɐ", "a_quality", "ba2004"),
    ("atlante", "pt-BR", "wiktionary", "ɐˈtlãⁿʧɪ", "aˈtlãⁿʧɪ", "a_quality", "ba2004"),
    ("autodefesa", "pt-BR", "michaelis", "awtodeˈfeza", "awtodeˈfezɐ", "a_quality", "ba2004"),
    ("açougue", "pt-BR", "wiktionary", "ɐˈsowgɪ", "aˈsowgɪ", "a_quality", "ba2004"),
    ("baitola", "pt-BR", "wiktionary", "bajˈtola", "bajˈtolɐ", "a_quality", "ba2004"),
    ("banha", "pt-BR", "wiktionary", "ˈbãɲa", "ˈbãɲɐ", "a_quality", "ba2004"),
    ("bazuca", "pt-BR", "wiktionary", "baˈzuka", "baˈzukɐ", "a_quality", "ba2004"),
    ("beca", "pt-BR", "michaelis", "ˈbeka", "ˈbekɐ", "a_quality", "ba2004"),
    ("bexiga", "pt-BR", "wiktionary", "beˈʃiga", "beˈʃigɐ", "a_quality", "ba2004"),
    ("cela", "pt-BR", "wiktionary", "ˈsɛla", "ˈsɛlɐ", "a_quality", "ba2004"),
    ("chibatada", "pt-BR", "wiktionary", "ʃibaˈtada", "ʃibaˈtadɐ", "a_quality", "ba2004"),
    ("ciriguela", "pt-BR", "wiktionary", "siɾiˈgwɛla", "siɾiˈgwɛlɐ", "a_quality", "ba2004"),
    ("copiosa", "pt-BR", "wiktionary", "kopiˈɔza", "kopiˈɔzɐ", "a_quality", "ba2004"),
    ("cova", "pt-BR", "michaelis", "ˈkɔva", "ˈkɔvɐ", "a_quality", "ba2004"),
    ("dalguma", "pt-BR", "wiktionary", "dawˈɡuma", "dawˈɡumɐ", "a_quality", "ba2004"),
    ("defensiva", "pt-BR", "michaelis", "defẽˈsiva", "defẽˈsivɐ", "a_quality", "ba2004"),
    ("diadema", "pt-BR", "wiktionary", "dʒiaˈdema", "dʒiaˈdemɐ", "a_quality", "ba2004"),
    ("dilema", "pt-BR", "wiktionary", "dʒiˈlema", "dʒiˈlemɐ", "a_quality", "ba2004"),
    ("dondoca", "pt-BR", "wiktionary", "dõˈdɔka", "dõˈdɔkɐ", "a_quality", "ba2004"),
    ("empreitada", "pt-BR", "michaelis", "ẽpɾejˈtada", "ẽpɾejˈtadɐ", "a_quality", "ba2004"),
    ("equidna", "pt-BR", "wiktionary", "eˈkidʒna", "eˈkidʒnɐ", "a_quality", "ba2004"),
    ("fantasma", "pt-BR", "wiktionary", "fãˈtazma", "fãˈtazmɐ", "a_quality", "ba2004"),
    ("faxineira", "pt-BR", "michaelis", "faʃiˈnejɾa", "faʃiˈnejɾɐ", "a_quality", "ba2004"),
    ("figurinista", "pt-BR", "michaelis", "fiɡuɾiˈnista", "fiɡuɾiˈnistɐ", "a_quality", "ba2004"),
    ("flamenguista", "pt-BR", "wiktionary", "flamẽjˈgista", "flamẽjˈgistɐ", "a_quality", "ba2004"),
    ("fonema", "pt-BR", "michaelis", "foˈnema", "foˈnemɐ", "a_quality", "ba2004"),
    ("fortaleza", "pt-BR", "wiktionary", "foɹtaˈleza", "foɹtaˈlezɐ", "a_quality", "ba2004"),
    ("gamela", "pt-BR", "wiktionary", "gaˈmɛla", "gaˈmɛlɐ", "a_quality", "ba2004"),
    ("grama", "pt-BR", "wiktionary", "ˈgɾãma", "ˈgɾãmɐ", "a_quality", "ba2004"),
    ("grosa", "pt-BR", "wiktionary", "ˈgɾɔza", "ˈgɾɔzɐ", "a_quality", "ba2004"),
    ("gráfica", "pt-BR", "michaelis", "ˈɡɾafika", "ˈɡɾafikɐ", "a_quality", "ba2004"),
    ("gôndola", "pt-BR", "michaelis", "ˈɡõdola", "ˈɡõdolɐ", "a_quality", "ba2004"),
    ("hinduísta", "pt-BR", "michaelis", "ĩduˈista", "ĩduˈistɐ", "a_quality", "ba2004"),
    ("iluminada", "pt-BR", "wiktionary", "ilumiˈnada", "ilumiˈnadɐ", "a_quality", "ba2004"),
    ("imensa", "pt-BR", "wiktionary", "iˈmẽsa", "iˈmẽsɐ", "a_quality", "ba2004"),
    ("ioruba", "pt-BR", "wiktionary", "ioˈɾuba", "ioˈɾubɐ", "a_quality", "ba2004"),
    ("iraquiana", "pt-BR", "wiktionary", "iɾakiˈɐ̃na", "iɾakiˈɐ̃nɐ", "a_quality", "ba2004"),
    ("javalina", "pt-BR", "wiktionary", "ˌʒavaˈlina", "ˌʒavaˈlinɐ", "a_quality", "ba2004"),
    ("javalina", "pt-BR", "michaelis", "ʒavaˈlina", "ʒavaˈlinɐ", "a_quality", "ba2004"),
    ("lagarta", "pt-BR", "wiktionary", "laˈgaɹta", "laˈgaɹtɐ", "a_quality", "ba2004"),
    ("lixeira", "pt-BR", "michaelis", "liˈʃejɾa", "liˈʃejɾɐ", "a_quality", "ba2004"),
    ("lágrima", "pt-BR", "wiktionary", "ˈlagɾima", "ˈlagɾimɐ", "a_quality", "ba2004"),
    ("machista", "pt-BR", "michaelis", "maˈʃista", "maˈʃistɐ", "a_quality", "ba2004"),
    ("macromolécula", "pt-BR", "wiktionary", "makɾomoˈlɛkula", "makɾomoˈlɛkulɐ", "a_quality", "ba2004"),
    ("madeira", "pt-BR", "michaelis", "maˈdejɾa", "maˈdejɾɐ", "a_quality", "ba2004"),
    ("manauara", "pt-BR", "wiktionary", "manawˈwaɾa", "manawˈwaɾɐ", "a_quality", "ba2004"),
    ("medusa", "pt-BR", "michaelis", "meˈduza", "meˈduzɐ", "a_quality", "ba2004"),
    ("mexerica", "pt-BR", "wiktionary", "meʃeˈɾika", "meʃeˈɾikɐ", "a_quality", "ba2004"),
    ("microempresa", "pt-BR", "michaelis", "mikɾoẽˈpɾeza", "mikɾoẽˈpɾezɐ", "a_quality", "ba2004"),
    ("morsa", "pt-BR", "wiktionary", "ˈmɔɹsa", "ˈmɔɹsɐ", "a_quality", "ba2004"),
    ("motocicleta", "pt-BR", "wiktionary", "ˌmɔtosiˈklɛta", "ˌmɔtosiˈklɛtɐ", "a_quality", "ba2004"),
    ("máxima", "pt-BR", "michaelis", "ˈmasima", "ˈmasimɐ", "a_quality", "ba2004"),
    ("oferenda", "pt-BR", "michaelis", "ofeˈɾẽda", "ofeˈɾẽdɐ", "a_quality", "ba2004"),
    ("oficina", "pt-BR", "michaelis", "ofiˈsina", "ofiˈsinɐ", "a_quality", "ba2004"),
    ("padroeira", "pt-BR", "michaelis", "padɾoˈejɾa", "padɾoˈejɾɐ", "a_quality", "ba2004"),
    ("palafita", "pt-BR", "wiktionary", "palaˈfita", "palaˈfitɐ", "a_quality", "ba2004"),
    ("perna", "pt-BR", "wiktionary", "ˈpɛɹna", "ˈpɛɹnɐ", "a_quality", "ba2004"),
    ("pescada", "pt-BR", "michaelis", "pesˈkada", "pesˈkadɐ", "a_quality", "ba2004"),
    ("pira", "pt-BR", "michaelis", "ˈpiɾa", "ˈpiɾɐ", "a_quality", "ba2004"),
    ("pocilga", "pt-BR", "wiktionary", "poˈsiwga", "poˈsiwgɐ", "a_quality", "ba2004"),
    ("porra", "pt-BR", "michaelis", "ˈpoʁa", "ˈpoʁɐ", "a_quality", "ba2004"),
    ("porrada", "pt-BR", "michaelis", "poˈʁada", "poˈʁadɐ", "a_quality", "ba2004"),
    ("prateleira", "pt-BR", "michaelis", "pɾateˈlejɾa", "pɾateˈlejɾɐ", "a_quality", "ba2004"),
    ("quadratura", "pt-BR", "michaelis", "kwadɾaˈtuɾa", "kwadɾaˈtuɾɐ", "a_quality", "ba2004"),
    ("quatrocentista", "pt-BR", "michaelis", "kwatɾosẽˈtista", "kwatɾosẽˈtistɐ", "a_quality", "ba2004"),
    ("quinta", "pt-BR", "michaelis", "ˈkĩta", "ˈkĩtɐ", "a_quality", "ba2004"),
    ("racha", "pt-BR", "wiktionary", "ˈχaʃa", "ˈχaʃɐ", "a_quality", "ba2004"),
    ("rizicultura", "pt-BR", "wiktionary", "χizikuwˈtuɾa", "χizikuwˈtuɾɐ", "a_quality", "ba2004"),
    ("romãzeira", "pt-BR", "wiktionary", "χomãˈzejɾa", "χomãˈzejɾɐ", "a_quality", "ba2004"),
    ("salsa", "pt-BR", "wiktionary", "ˈsawsa", "ˈsawsɐ", "a_quality", "ba2004"),
    ("sarça", "pt-BR", "wiktionary", "ˈsaɹsa", "ˈsaɹsɐ", "a_quality", "ba2004"),
    ("tartaruga", "pt-BR", "wiktionary", "taɹtaˈɾuga", "taɹtaˈɾugɐ", "a_quality", "ba2004"),
    ("taturana", "pt-BR", "wiktionary", "tatuˈɾãna", "tatuˈɾãnɐ", "a_quality", "ba2004"),
    ("taxista", "pt-BR", "wiktionary", "takˈsista", "takˈsistɐ", "a_quality", "ba2004"),
    ("toga", "pt-BR", "michaelis", "ˈtoɡa", "ˈtoɡɐ", "a_quality", "ba2004"),
    ("tortura", "pt-BR", "michaelis", "toɾˈtuɾa", "toɾˈtuɾɐ", "a_quality", "ba2004"),
    ("trama", "pt-BR", "michaelis", "ˈtɾɐma", "ˈtɾɐmɐ", "a_quality", "ba2004"),
    ("triticultura", "pt-BR", "wiktionary", "tɾitʃikuwˈtuɾa", "tɾitʃikuwˈtuɾɐ", "a_quality", "ba2004"),
    ("têmpora", "pt-BR", "michaelis", "ˈtẽpoɾa", "ˈtẽpoɾɐ", "a_quality", "ba2004"),
    ("ufa", "pt-BR", "michaelis", "ˈufa", "ˈufɐ", "a_quality", "ba2004"),
    ("ultravioleta", "pt-BR", "wiktionary", "ˌuwtɾavioˈleta", "ˌuwtɾavioˈletɐ", "a_quality", "ba2004"),
    ("verbena", "pt-BR", "michaelis", "veɾˈbena", "veɾˈbenɐ", "a_quality", "ba2004"),
    ("vietnamita", "pt-BR", "michaelis", "vietnaˈmita", "vietnaˈmitɐ", "a_quality", "ba2004"),
    ("vina", "pt-BR", "wiktionary", "ˈvina", "ˈvinɐ", "a_quality", "ba2004"),
    ("vitícola", "pt-BR", "michaelis", "viˈtikola", "viˈtikolɐ", "a_quality", "ba2004"),
    ("vírgula", "pt-BR", "michaelis", "ˈviɾɡula", "ˈviɾɡulɐ", "a_quality", "ba2004"),
    ("xoxota", "pt-BR", "wiktionary", "ʃoˈʃɔta", "ʃoˈʃɔtɐ", "a_quality", "ba2004"),
    ("África", "pt-BR", "michaelis", "ˈafɾika", "ˈafɾikɐ", "a_quality", "ba2004"),
)


#: Hand-checked ``ipa_broad`` corrections where the narrow correction changes
#: more than a mark (a variant, or a stray symbol in place of the mark), so
#: the broad one cannot be derived from it. Same layout as
#: :data:`PT_UNIFIED_DECISIONS`, with ``original`` the broad reading.
PT_UNIFIED_BROAD_DECISIONS: Tuple[Tuple[str, str, str, str, Optional[str], str, str], ...] = (
    ("coitado", "pt-PT", "wiktionary", "koitádu", "koiˈtadu", "missing_mark", "paroxy"),
    ("excrementoso", "pt-PT", "infopedia", "ajʃkrəmẽˈtozu,iʃkrəmẽtozu",
     "ajʃkrəmẽˈtozu,iʃkrəmẽˈtozu", "missing_mark", "paroxy"),
    ("excrementoso", "pt-PT", "infopedia", "ajʃkrəmẽˈtozu,ʃkrəmẽtozu",
     "ajʃkrəmẽˈtozu,ʃkrəmẽˈtozu", "missing_mark", "paroxy"),
    ("ofídio", "pt-PT", "infopedia", "ɔfiˈdju,uˈfidju", "ɔˈfidju,uˈfidju",
     "accent_contradiction", "í"),
    ("proxenético", "pt-PT", "infopedia", "prɔksəˈnɛtiku,prɔʃə", "prɔksəˈnɛtiku",
     "wrong_headword", "the second variant [prɔʃə] covers only proxe-"),
    ("travesseiro", "pt-BR", "wiktionary", "traveˡsejru", "traveˈsejru",
     "missing_mark", "paroxy"),
)


def _pt_nuclei(reading: str) -> List[Tuple[int, int]]:
    """``(start, end)`` of each vowel of an NFD *reading*, combining marks
    included. Each vowel counts on its own, so a mark between two vowels (a
    hiatus, *liana* ``liˈɐ̃nɐ``) keeps its place."""
    spans, i = [], 0
    while i < len(reading):
        if reading[i] in PT_NUCLEI:
            j = i + 1
            while j < len(reading) and unicodedata.combining(reading[j]):
                j += 1
            spans.append((i, j))
            i = j
        else:
            i += 1
    return spans


def _pt_strip_marks(reading: str) -> str:
    return "".join(c for c in reading if c not in PT_MARKS)


def _pt_same_form(reading: str, like: str) -> str:
    """*reading* written in the characters of *like*.

    The dataset stores some readings decomposed (Infopédia nasal vowels), some
    composed, and a few mixed. When the two differ only in their stress marks,
    the marks of *reading* are placed among the characters of *like*, so the
    segments of the upstream row stay byte-identical. Otherwise *reading* is
    returned composed.
    """
    norm = unicodedata.normalize
    bare = _pt_strip_marks(like)
    if norm("NFD", bare) != norm("NFD", _pt_strip_marks(reading)):
        return norm("NFC", reading)
    target, out, ti, li = norm("NFD", reading), [], 0, 0
    while ti < len(target):
        if target[ti] in PT_MARKS:
            out.append(target[ti])
            ti += 1
            continue
        out.append(bare[li])
        ti += len(norm("NFD", bare[li]))
        li += 1
    return "".join(out)


def _pt_stressed_nucleus(reading: str) -> Optional[int]:
    """Index of the nucleus after the single primary mark, else ``None``."""
    reading = unicodedata.normalize("NFD", reading)
    marks = [i for i, c in enumerate(reading) if c in PT_MARKS]
    if len(marks) != 1:
        return None
    for k, (start, _) in enumerate(_pt_nuclei(_pt_strip_marks(reading))):
        if start >= marks[0]:
            return k
    return None


def _pt_onset_start(reading: str, start: int) -> int:
    """Where the onset of the nucleus at *start* begins in an NFD *reading*:
    a glide with the consonant before it, one consonant, an obstruent + liquid
    cluster, or an affricate. Infopédia and Wiktionary write the mark before
    the onset."""
    i = start

    def consonant(at):
        return (at >= 0 and reading[at] not in PT_NUCLEI + "jwˌ,"
                and not unicodedata.combining(reading[at]))

    if i > 0 and reading[i - 1] in "jw":
        i -= 1
        return i - 1 if consonant(i - 1) else i
    if consonant(i - 1):
        i -= 1
        if i > 0 and reading[i] in "ɾrlɫ" and reading[i - 1] in "pbtdkɡgfv":
            i -= 1
        elif i > 0 and reading[i] in "ʃʒ" and reading[i - 1] in "td":
            i -= 1
        elif i > 1 and reading[i - 1] == "\u0361":
            i -= 2
    return i


def pt_broad_from_narrow(broad: str, narrow: str) -> Optional[str]:
    """The ``ipa_broad`` correction that matches a corrected ``ipa_narrow``.

    The mark goes on the broad nucleus with the same index, before its onset,
    as Infopédia and pt.wiktionary write it. ``None`` when the broad reading
    already has the mark there, or when its nuclei do not line up with the
    narrow reading's.
    """
    k = _pt_stressed_nucleus(narrow)
    bare = _pt_strip_marks(unicodedata.normalize("NFD", broad))
    spans = _pt_nuclei(bare)
    narrow_bare = _pt_strip_marks(unicodedata.normalize("NFD", narrow))
    if k is None or len(spans) != len(_pt_nuclei(narrow_bare)):
        return None
    if _pt_stressed_nucleus(broad) == k:
        return None
    at = _pt_onset_start(bare, spans[k][0])
    mark = "'" if "'" in broad else "ˈ"
    return _pt_same_form(bare[:at] + mark + bare[at:], broad)


def _pt_authority(kind: str, basis: str, word: str, region: str) -> str:
    if kind == "wrong_headword":
        text = f"the orthography of ⟨{word}⟩ against the reading"
    elif kind == "wrong_segment":
        text = (f"the orthography of ⟨{word}⟩ against the reading; the Michaelis "
                f"row of the same word and region reads the letter as the spelling does")
    elif basis in PT_AUTHORITY:
        text = PT_AUTHORITY[basis]
    else:
        text = PT_AUTHORITY["accent"].format(letter=basis)
    if word in PT_WIKTIONARY_QUOTES:
        revision, template = PT_WIKTIONARY_QUOTES[word]
        text += (f"; pt.wiktionary.org, {word}, revision {revision}, syllable "
                 f"template: '{template}'")
    return text


def _pt_reason(kind: str, basis: str, original: str, corrected: Optional[str]) -> str:
    if kind == "wrong_headword":
        what = "the row is dropped" if corrected is None else "that variant is dropped"
        return f"the reading transcribes another headword, {basis}; {what}"
    if kind == "wrong_segment":
        return f"{basis}; the row is dropped"
    if kind == "missing_mark":
        return "the reading has no primary stress mark; the mark is added"
    if kind == "a_quality":
        return ("an oral pretonic [ɐ] or a final unstressed [a] contradicts the "
                "vowel quality of the variety; [a] and [ɐ] are swapped there")
    if kind == "unaccented_stress":
        return "the primary stress mark is on a syllable the spelling does not stress"
    return "the primary stress mark contradicts the written accent"


def build_pt_unified_rows(rows: List[Dict]) -> Tuple[List[Dict], Dict[str, int]]:
    """Overlay rows for the unified Portuguese gold, plus the counts.

    *rows* are the dataset's JSONL rows in file order. The Portal rows are
    skipped. Two sources of correction run over the rest: the hand-checked
    :data:`PT_UNIFIED_DECISIONS`, and the drop of every row whose reading
    carries mis-encoded text. Each corrected ``ipa_narrow`` brings a matching
    ``ipa_broad`` correction where the broad reading shows the same defect. A
    decision that matches no row raises: a silent no-op would ship a ledger
    that claims a correction it never made.
    """
    from benchmark import pt_unified_source  # the source rule only

    stats = {"rows_in": len(rows)}
    rows = [row for row in rows if pt_unified_source(row) != "portal"]
    stats["portal_rows_skipped"] = stats["rows_in"] - len(rows)
    index: Dict[Tuple[str, str, str, str], List[Dict]] = {}
    for row in rows:
        key = (row["word"], row["region"], pt_unified_source(row),
               unicodedata.normalize("NFC", row["ipa_narrow"]))
        index.setdefault(key, []).append(row)
    out: List[Dict] = []
    seen = set()

    def emit(row, field, original, corrected, kind, reason, authority):
        key = (row["word"], row["region"], pt_unified_source(row), row["pos"], field, original)
        if key in seen:
            return
        seen.add(key)
        out.append({
            "dataset": PT_UNIFIED_DATASET, "source": key[2], "region": key[1],
            "word": key[0], "pos": key[3], "field": field,
            "original_reading": original, "corrected_reading": corrected,
            "kind": kind, "reason": reason, "authority": authority,
        })
        stats[kind] = stats.get(kind, 0) + 1

    def emit_with_broad(row, corrected, kind, reason, authority):
        if corrected is not None:
            corrected = _pt_same_form(corrected, row["ipa_narrow"])
        emit(row, "ipa_narrow", row["ipa_narrow"], corrected, kind, reason, authority)
        if (corrected is None or "," in row["ipa_narrow"] or not row["ipa_broad"]
                or _pt_strip_marks(corrected) != _pt_strip_marks(row["ipa_narrow"])):
            return
        broad = pt_broad_from_narrow(row["ipa_broad"], corrected)
        if broad is not None:
            emit(row, "ipa_broad", row["ipa_broad"], broad, kind, reason, authority)

    for word, region, source, original, corrected, kind, basis in PT_UNIFIED_DECISIONS:
        matches = index.get((word, region, source,
                             unicodedata.normalize("NFC", original)))
        if not matches:
            raise ValueError(f"decision matches no upstream row: {word} {region} "
                             f"{source} {original}")
        for row in matches:
            emit_with_broad(row, corrected, kind,
                            _pt_reason(kind, basis, original, corrected),
                            _pt_authority(kind, basis, word, region))
    broad_index: Dict[Tuple[str, str, str, str], List[Dict]] = {}
    for row in rows:
        key = (row["word"], row["region"], pt_unified_source(row),
               unicodedata.normalize("NFC", row["ipa_broad"]))
        broad_index.setdefault(key, []).append(row)
    for word, region, source, original, corrected, kind, basis in PT_UNIFIED_BROAD_DECISIONS:
        matches = broad_index.get((word, region, source,
                                   unicodedata.normalize("NFC", original)))
        if not matches:
            raise ValueError(f"broad decision matches no upstream row: {word} "
                             f"{region} {source} {original}")
        for row in matches:
            emit(row, "ipa_broad", row["ipa_broad"],
                 _pt_same_form(corrected, row["ipa_broad"]), kind,
                 _pt_reason(kind, basis, original, corrected),
                 _pt_authority(kind, basis, word, region))
    for row in rows:
        if "Ã" in row["ipa_narrow"]:
            emit(row, "ipa_narrow", row["ipa_narrow"], None, "mojibake",
                 PT_MOJIBAKE_REASON, PT_MOJIBAKE_AUTHORITY)
        elif PT_NOT_IPA.search(row["ipa_narrow"]):
            chars = ", ".join(f"'{c}'" for c in sorted(set(PT_NOT_IPA.findall(row["ipa_narrow"]))))
            emit(row, "ipa_narrow", row["ipa_narrow"], None, "not_ipa",
                 PT_NOT_IPA_REASON, PT_NOT_IPA_AUTHORITY.format(chars=chars))
    out.sort(key=lambda r: (r["word"], r["region"], r["source"], r["pos"],
                            r["field"], r["original_reading"]))
    stats["overlay_rows"] = len(out)
    return out, stats


def main_portuguese_unified(check: bool) -> None:
    import benchmark  # the BASE gold file only; never the o2i engine

    text = benchmark._fetch(benchmark._PT_UNIFIED_URL,
                            "portuguese_pronunciation_lexicon.jsonl")
    rows = [json.loads(line) for line in text.splitlines() if line.strip()]
    overlay, stats = build_pt_unified_rows(rows)
    path = write_overlay(PT_UNIFIED_OVERLAY, overlay, check)
    for key, value in sorted(stats.items()):
        print(f"  {key}: {value}")
    print(f"wrote {len(overlay)} rows to {os.path.relpath(path, os.getcwd())}")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Regenerate the committed gold-correction overlays.")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="write the overlay files")
    mode.add_argument("--check", action="store_true",
                      help="exit 1 when an overlay file differs, write nothing")
    args = ap.parse_args(argv)
    import benchmark  # the BASE gold loader only; never the o2i engine

    upstream_file = benchmark._IPADICT_FILES["pt-BR"]
    builds = [
        ("vox_communis_vi", benchmark.load_vox_communis("vi", sys.maxsize),
         build_vi_tone_rows),
        ("ipadict_pt_BR", benchmark.load_ipadict("pt-BR", sys.maxsize),
         lambda pairs: build_pt_stress_rows(pairs, upstream_file)),
    ]
    for name, pairs, build in builds:
        rows, stats = build(pairs)
        path = write_overlay(name, rows, args.check)
        print(f"{name}: read {len(pairs)} upstream pairs")
        for key, value in sorted(stats.items()):
            print(f"  {key}: {value}")
        print(f"wrote {len(rows)} rows to {os.path.relpath(path, os.getcwd())}")
    main_portuguese_unified(args.check)
    return 1 if STALE else 0


if __name__ == "__main__":
    sys.exit(main())
