"""stress — primary word-stress detection and IPA stress marking.

Consumes the :class:`~orthography2ipa.types.StressRules` block of a spec to locate
the stressed syllable of a word and to insert the IPA stress mark. The bundled
syllabifier is a vowel-group splitter, enough for end-anchored systems. A spec that
sets ``constrain_onsets`` constrains onset maximisation by the licit onsets of the
language (:class:`_OnsetJudge`). A caller with a real syllabifier passes
``syllabifier=`` or a pre-computed syllable list, which every function accepts.
Nothing installed replaces the bundled splitter on its own.

    >>> rules = get("pt-PT").stress
    >>> detect_stress("falar", rules)     # oxytone: ends in -r
    1
    >>> apply_stress_mark("fɐlaɾ", rules, -1)
    'fɐˈlaɾ'
"""
from __future__ import annotations

import logging
import unicodedata
from collections import OrderedDict
from typing import (Collection, Dict, FrozenSet, List, Optional, Sequence,
                    Tuple)

from orthography2ipa.allophony import segment_ipa
from orthography2ipa.phonetok import lower_str
from orthography2ipa.syllabifier_plugin import SyllabifierPlugin
from orthography2ipa.types import LanguageSpec, StressRules
from orthography2ipa.vowels import (
    SONORITY_FRICATIVE, SONORITY_GLIDE, SONORITY_LIQUID, SONORITY_NASAL,
    SONORITY_STOP,
    SONORITY_UNKNOWN, SEMIVOWEL_CONTEXTUAL, SEMIVOWEL_LETTERS,
    SEMIVOWEL_NUCLEUS, is_basic_vowel_letter, is_ipa_vowel, is_vowel_phone,
    is_labial_approximant, is_orthographic_vowel, is_affricate, is_glottal,
    is_lateral, is_palatal_glide, is_sibilant, is_voiced, place_class,
    semivowel_role, sonority_class)

__all__ = [
    "syllabify",
    "hiatus_positions",
    "syllabify_for_mark",
    "syllabify_ipa",
    "syllable_weight",
    "detect_stress",
    "detect_stress_by_weight",
    "apply_stress_mark",
    "secondary_stress_positions",
    "SECONDARY_ALTERNATING",
    "SECONDARY_MARK",
    "cliticless_keys",
    "is_cliticless",
    "LIGHT",
    "HEAVY",
    "SUPERHEAVY",
    "iambic_length_positions",
    "apply_iambic_length",
]


def cliticless_keys(spec: LanguageSpec) -> frozenset:
    """The spec's ``stress.cliticless_words`` as a normalized lookup set.

    A prosodic clitic — a definite article, a preposition, a vocative particle —
    leans on its host and lives inside the host's stress domain, so it carries no
    word stress of its own (Watson 2002, ch. 3). Which orthographic forms those
    are is a per-language fact declared in the spec; this turns that declaration
    into the set every stress consumer tests against.

    Keys are language-aware lowercased and NFC-normalized so a listed form
    matches the input word regardless of case or Unicode composition — the same
    normalization word-exception lookup uses, so the two never disagree.
    """
    forms = spec.stress.cliticless_words if spec.stress is not None else ()
    return frozenset(
        unicodedata.normalize("NFC", lower_str(f, spec.code)) for f in forms
    )


def is_cliticless(word: str, spec: LanguageSpec) -> bool:
    """Whether *word* is a declared prosodic clitic that takes no word stress.

    An orthographic-form test — it cannot tell a clitic homograph from a full-word
    one — matching the spec's ``stress.cliticless_words``. Any consumer that places
    stress per prosodic word (the engine, or a downstream assembler like arbtok)
    routes through this so a function word is left unstressed exactly once,
    identically, wherever the decision is made.
    """
    keys = cliticless_keys(spec)
    if not keys:
        return False
    return unicodedata.normalize("NFC", lower_str(word, spec.code)) in keys


def _is_vowel_char(ch: str) -> bool:
    """Vowel test used by the naive syllabifier: orthographic vowels of
    Latin/Greek-script languages (with accented forms) plus IPA vocoids,
    so the same splitter works on spellings and on transcriptions.

    A combining mark is never a nucleus: it modifies the character it sits
    on. Counting one as a vowel splits a nasal diphthong down the middle —
    ⟨pão⟩ /pɐ̃w̃/ becomes pɐ̃-w̃, and the stress mark lands on the offglide.
    """
    if unicodedata.combining(ch):
        return False
    return is_orthographic_vowel(ch) or is_ipa_vowel(ch)


def _nucleus_mask(word: str, is_vowel_char, semivowels=None) -> List[bool]:
    """Which characters of *word* belong to a syllable nucleus.

    *is_vowel_char* answers for every character on its own. *semivowels* maps
    a :data:`~orthography2ipa.vowels.SEMIVOWEL_LETTERS` letter to its
    :func:`~orthography2ipa.vowels.semivowel_role` in the language, and its
    answer replaces *is_vowel_char* for that letter. A contextual letter is a
    nucleus only when neither neighbour is a nucleus on its own account: next
    to a vowel letter it is the onset or the off-glide of that vowel (Spanish
    ⟨mayo⟩ ma-yo, ⟨rey⟩ one syllable), and with no vowel letter beside it, it
    is the only nucleus there is (⟨rugby⟩ ru-gby). Combining marks are never
    nuclei, and they are skipped when the neighbours are read.
    """
    roles = semivowels or {}
    fixed: List[Optional[bool]] = []
    for ch in word:
        role = roles.get(ch.lower())
        if unicodedata.combining(ch):
            fixed.append(False)
        elif role is None:
            fixed.append(is_vowel_char(ch))
        elif role == SEMIVOWEL_CONTEXTUAL:
            fixed.append(None)
        else:
            fixed.append(role == SEMIVOWEL_NUCLEUS)
    mask: List[bool] = []
    for i, status in enumerate(fixed):
        if status is None:
            before = next((fixed[k] for k in range(i - 1, -1, -1)
                           if not unicodedata.combining(word[k])), False)
            after = next((fixed[k] for k in range(i + 1, len(word))
                          if not unicodedata.combining(word[k])), False)
            status = not (before or after)
        mask.append(status)
    return mask


#: One semivowel-role table per spec, rebuilt when the spec object changes.
_semivowel_cache: dict = {}


def _semivowel_roles(spec: LanguageSpec) -> Dict[str, str]:
    """The :func:`~orthography2ipa.vowels.semivowel_role` of each semivowel
    letter in *spec*."""
    cached = _semivowel_cache.get(spec.code)
    if cached is not None and cached[0] is spec:
        return cached[1]
    positional = spec.positional_graphemes or {}
    roles = {letter: role for letter in SEMIVOWEL_LETTERS
             if (role := semivowel_role(letter, spec.graphemes,
                                        letter in positional)) is not None}
    _semivowel_cache[spec.code] = (spec, roles)
    return roles


def _ends_in_vowel(ipa: str) -> bool:
    """Whether *ipa*'s final phonetic segment is a vowel (ignoring trailing
    combining marks such as nasality/length). Used to tell a word-final vowel
    deletion (consonant-final result) from an orthographic syllable over-count
    (still vowel-final) when the IPA has fewer syllables than the spelling."""
    for ch in reversed(ipa):
        if unicodedata.combining(ch):
            continue
        return _is_vowel_char(ch)
    return False


_GLIDES = set("jw" "ʲʷ")

#: Liquids (laterals + rhotics), orthographic ⟨l r⟩ and their IPA realisations.
#: A liquid that opens a medial cluster cannot be part of a complex onset —
#: onsets rise in sonority toward the nucleus, and nothing a Latin/Ibero-Romance
#: language writes after ⟨l r⟩ is *less* sonorous while still forming a legal
#: onset. So a medial ``liquid + consonant`` cluster syllabifies with the liquid
#: as the coda of the preceding syllable (bur-mei-lho, not bu-rmei-lho), which
#: is where a following stress mark must land. See :func:`_capture_coda_liquids`.
_LIQUIDS = frozenset("lɫʎɬrɾʁʀɽɭɺ")


def _capture_coda_liquids(
    syllables: List[str],
    nucleus: Sequence[bool],
) -> List[str]:
    """Move a syllable-initial liquid that heads a consonant cluster back onto
    the preceding syllable as its coda.

    The naive splitter is onset-maximising: it hands a whole medial consonant
    run forward to the next nucleus. For a ``liquid + C`` cluster that is wrong
    on sonority grounds (a liquid cannot be the first member of a rising onset),
    so ``ɾm`` in ``buɾmejʎu`` is split ``buɾ | mejʎu``. Only the *leading*
    liquid of a ≥2-consonant onset is captured; a lone onset liquid (``ʎu``) or
    a rising cluster (``bɾ``, ``pl``) is left untouched. Opt-in per spec via
    :attr:`~orthography2ipa.types.StressRules.coda_liquid_capture`.

    *nucleus* is the :func:`_nucleus_mask` of the word the syllables divide.
    """
    if len(syllables) < 2:
        return syllables
    out: List[str] = [syllables[0]]
    start = len(syllables[0])
    for syll in syllables[1:]:
        # onset = the leading consonant segments before the first nucleus char
        j = 0
        while j < len(syll) and (
                unicodedata.combining(syll[j]) or not nucleus[start + j]):
            j += 1
        start += len(syll)
        onset = syll[:j]
        # the base consonant characters of the onset (combining marks ride along)
        cons = [c for c in onset if not unicodedata.combining(c)]
        # Capture only a FALLING cluster: liquid followed by an equal-or-lower
        # sonority consonant (nasal/obstruent/liquid). A liquid + glide
        # (⟨lh⟩+glide ʎj, lj, ɾw) RISES in sonority and is a legal complex
        # onset — mu-lhier stays muˈʎjeɾ, not muʎˈjeɾ — so it is left intact.
        if (len(cons) >= 2 and cons[0] in _LIQUIDS
                and cons[1] not in _GLIDES and out[-1]):
            # peel the leading liquid (plus any combining marks riding on it)
            k = 1
            while k < len(syll) and unicodedata.combining(syll[k]):
                k += 1
            out[-1] += syll[:k]
            out.append(syll[k:])
        else:
            out.append(syll)
    return out


# ═══════════════════════════════════════════════════════════════════════════
# Licit onsets — maximal onset CONSTRAINED by the language's phonotactics
# ═══════════════════════════════════════════════════════════════════════════
#
# Onset Maximisation says a medial consonant belongs to the following
# syllable. It is a *preference*, not a licence: it applies only as far as the
# language's own phonotactics allow (Blevins, "The Syllable in Phonological
# Theory", in Goldsmith ed., *The Handbook of Phonological Theory*, Blackwell
# 1995, § 3.1 — "maximise the onset subject to the language-particular
# constraints on onset well-formedness"; Vennemann, *Preference Laws for
# Syllable Structure*, Mouton de Gruyter 1988, ch. 1, Head Law and Syllable
# Contact Law). Handing a whole medial cluster forward unconditionally is what
# produced e·le·ktro·nisch (⟨ktr⟩ is no onset in any language), Mo·nsieur and
# wa·nde·len.
#
# The engine must not know which onsets *this* language licenses — that would
# be a hardcoded language list. It derives them:
#
#   (a) the spec's own ``stress.max_onset``, when the spec declares one. A
#       declared cap is the language owner speaking directly and outranks
#       everything below it: Arabic says one, so one it is. It is applied
#       FIRST, before any well-formedness reasoning, because a cap the spec
#       wrote cannot be argued out of by the engine.
#   (b) the spec's own ``stress.onset_clusters``, when the spec declares
#       them. The graphemes of a run are read as IPA through the spec's
#       table, and the list decides every complex onset: Portuguese opens no
#       syllable with ⟨st⟩ or ⟨dv⟩, which the shapes below license.
#   (c) the universal shapes below, read off the spec's own grapheme→IPA
#       table through :mod:`orthography2ipa.vowels`.
#
# No tier harvests onsets from the spec's ``word_exceptions`` keys: Dutch
# yields one cluster, most languages none, and Arabic yields whole words
# because the vowel test does not know the Arabic script.
#
# With no spec in hand (the bare :func:`syllabify` call), or with a spec that
# has not set ``constrain_onsets``, there is nothing to read and the splitter
# is unconstrained. The gate is not a formality: the shapes below are
# calibrated on the Germanic and Romance onset inventories, and Modern Greek ⟨σμ κτ πτ φτ χτ φθ γν μν βγ βδ⟩ — all
# word-initial in Greek, and so all tautosyllabic — is reachable from none of
# them. See :attr:`~orthography2ipa.types.LanguageSpec.constrain_onsets`.
#
# THE ONSET SHAPES
# ────────────────
# A single consonant is a licit onset everywhere. A two-member cluster is
# licit when it is one of four named shapes, and a three-member cluster when
# it is a sibilant appendix on a licit two-member core:
#
#   RISE      obstruent + liquid or glide — ⟨tr⟩ ⟨bl⟩ ⟨kʁ⟩ ⟨dj⟩. The core
#             rising onset of the Head Law (Vennemann 1988, ch. 1).
#   CW        obstruent + labial approximant — ⟨kv⟩ ⟨dv⟩ ⟨tv⟩ ⟨zw⟩ ⟨kw⟩.
#             Swedish *kvinna*, Russian *два*, Polish *kwiat*, German *zwei*
#             and *schwer*; see ``vowels._LABIAL_APPROXIMANTS``.
#   APPENDIX  sibilant + VOICELESS obstruent — ⟨st⟩ ⟨sp⟩ ⟨sk⟩, Dutch ⟨sch⟩
#             /sx/, Polish ⟨szcz⟩ /ʂt͡ʂ/, ⟨św⟩ /ɕf/. The extrasyllabic /s/ of
#             Vennemann 1988, ch. 1 and Blevins 1995, § 3.2. Voicing is not
#             decoration: German licenses ⟨st⟩ and not ⟨sd⟩, so *Ausdruck* is
#             Aus·druck and *Hausbau* is Haus·bau, both split.
#   STOP_N    stop + a NON-HOMORGANIC coronal nasal — ⟨kn⟩ ⟨gn⟩ ⟨pn⟩. The
#             restriction is what separates the onsets German and Dutch have
#             from the ones they do not: *Abmeldung* is Ab·mel·dung (⟨bm⟩ is
#             homorganic labial), *Aufnahme* is Auf·nah·me (⟨fn⟩ has a
#             fricative, not a stop), and Dutch *ritme* is rit·me (⟨tm⟩ has a
#             labial nasal). Wiese, *The Phonology of German*, OUP 1996,
#             ch. 2, on the German onset inventory.
#
# A three-member cluster is APPENDIX + a licit two-member core whose first
# member is a VOICELESS obstruent and not itself a sibilant — ⟨str⟩ ⟨spl⟩
# ⟨schr⟩ /sxr/ ⟨schw⟩ /sxv/ are onsets; ⟨sdr⟩ is not (voiced), and ⟨ssch⟩ is
# not (two sibilants), so Dutch *misschien* is mis·schien.
#
# ONE SEGMENT THAT IS STILL NO HEAD
# ────────────────────────────────
# A single consonant opens a syllable everywhere — with one exception, and it
# is the weakest possible head: the VELAR NASAL. In the inventories this judge
# is calibrated on it is a coda-only segment. Booij, *The Phonology of Dutch*,
# OUP 1995, ch. 2, states that Dutch /ŋ/ occurs only in syllable-final
# position; Wiese, *The Phonology of German*, OUP 1996, ch. 2, says the same
# for German. It is also what the Head Law predicts (Vennemann 1988, ch. 1):
# a head is preferred the greater its consonantal strength, and a nasal at the
# back of the mouth has the least of it.
#
# Without this, a spec whose grapheme table spells /ŋ/ with ONE grapheme —
# Dutch ⟨ng⟩, ⟨nk⟩ — has that grapheme maximised into the onset, and *angel*
# comes out a·ngel with an OPEN first syllable, which then feeds the
# open-syllable length rules the wrong answer ([aː] for [ɑ]). The judgement is
# made on the run's FIRST segment, so it covers both the bare nasal ⟨ng⟩ /ŋ/
# and a grapheme spelling a whole cluster that starts with it (⟨nk⟩ /ŋk/).


#: The velar nasal, by IPA. Coda-only in the inventories this judge is
#: calibrated on, so it heads no onset — see the module comment above.
_VELAR_NASAL = "ŋ"


def _lists_glide_onsets(onsets: Collection[str]) -> bool:
    """Whether a declared inventory lists its onsets on a glide, so that the list decides them also."""
    return any(sonority_class(o[-1]) == SONORITY_GLIDE for o in onsets)


class _OnsetJudge:
    """Decides whether an orthographic consonant run is a licit onset.

    Built once per spec. See the module comment above for the derivation and
    the citations; this class implements it.
    """

    #: More members than this is not an onset in any language this engine
    #: serves (Blevins 1995, § 3.2: three is the attested maximum outside the
    #: appendix, and the appendix is the third member here).
    MAX_MEMBERS = 3

    #: Bound on :attr:`_cache`; onset runs come from caller-supplied words.
    CACHE_MAX = 8192

    def __init__(self, spec: LanguageSpec, max_onset: Optional[int] = None):
        self.spec = spec
        self.code = spec.code
        self.max_onset = max_onset
        graphemes = spec.graphemes or {}
        self._graphemes = sorted(
            (g for g in graphemes if g), key=len, reverse=True)
        self._ipa_of = {g: (v[0] if v else "") for g, v in graphemes.items()}
        #: Consonant graphemes whose last letter is a vowel letter, such as
        #: Spanish ⟨qu gu⟩ (/k ɡ/): every reading is a consonant, so the vowel
        #: letter is part of the onset and is never a nucleus of its own.
        self.vowel_final_consonants = frozenset(
            g.lower() for g, v in graphemes.items()
            if len(g) > 1 and not _is_vowel_char(g[0])
            and _is_vowel_char(g[-1]) and v
            and all(r and not any(_is_vowel_char(c) for c in r) for r in v))
        #: The spec's own complex onsets, in IPA (``stress.onset_clusters``).
        #: Declared, they decide every complex onset in place of the shapes.
        self._onsets = frozenset(
            spec.stress.onset_clusters if spec.stress else ())
        self._glide_onsets = _lists_glide_onsets(self._onsets)
        #: Verdicts, keyed by the consonant run asked about. The runs come
        #: from words the caller supplies, so the key space is unbounded and
        #: the cache is bounded to match.
        self._cache: dict = {}

    # ---- grapheme segmentation -------------------------------------------
    def graphemes_of(self, run: str) -> List[str]:
        """Split an orthographic consonant *run* into the spec's graphemes.

        Longest match first, so a multigraph the spec declares (German ⟨sch⟩,
        Dutch ⟨ch⟩, Polish ⟨sz⟩) is ONE unit and can never be cut in half by a
        syllable boundary. A spec that does not declare one is judged over the
        letters it does declare, which is the same answer for every shape
        above (Dutch ⟨sch⟩ is undeclared and comes out ⟨s⟩+⟨ch⟩ — a sibilant
        appendix on /x/, licit either way).

        Case folding goes through :func:`~orthography2ipa.phonetok.lower_str`,
        the same language-aware fold the rest of the engine uses. It can
        change a string's LENGTH (Turkish ⟨İ⟩), so the fold is done per
        candidate grapheme rather than by walking a lowered copy with indices
        into the original.
        """
        out: List[str] = []
        i = 0
        while i < len(run):
            for g in self._graphemes:
                size = len(g)
                if size <= len(run) - i and \
                        lower_str(run[i:i + size], self.code) == g:
                    out.append(run[i:i + size])
                    i += size
                    break
            else:
                out.append(run[i])
                i += 1
            while i < len(run) and unicodedata.combining(run[i]):
                out[-1] += run[i]
                i += 1
        return out

    # ---- one grapheme's phonology ----------------------------------------
    def ipa_of(self, grapheme: str) -> str:
        ipa = self._ipa_of.get(grapheme)
        if ipa is None:
            ipa = self._ipa_of.get(lower_str(grapheme, self.code), "")
        return ipa or ""

    def _segment(self, grapheme: str) -> Optional[str]:
        """The single IPA segment *grapheme* spells, or ``None``.

        A grapheme that spells a whole cluster (⟨x⟩ → /ks/) or spells nothing
        (a silent letter) has no single tier, and so can only ever stand alone
        in an onset.
        """
        ipa = self.ipa_of(grapheme)
        if not ipa:
            return None
        if is_affricate(ipa):
            return ipa      # one segment however the spec writes the tie bar
        segs = segment_ipa(ipa, _AFFRICATES)
        return segs[0] if len(segs) == 1 else None

    @staticmethod
    def _is_geminate(grapheme: str) -> bool:
        """Whether *grapheme* is a doubled letter — ⟨ss⟩ ⟨tt⟩ ⟨nn⟩.

        A geminate is heterosyllabic: its two halves belong to different
        syllables (Hayes 1989, "Compensatory Lengthening in Moraic Phonology";
        Ladefoged & Maddieson 1996, § 3.3). It can stand alone as an onset
        grapheme — which is what the spec declared it for, and what leaves
        *Wasser* where it was — but it can never join a COMPLEX one, or
        Icelandic *Skíris·skógur* comes out Skíri·sskógur.
        """
        letters = [c for c in grapheme if not unicodedata.combining(c)]
        return len(letters) == 2 and letters[0].lower() == letters[1].lower()

    def _opens_with_velar_nasal(self, grapheme: str) -> bool:
        """Whether *grapheme*'s first IPA segment is the velar nasal.

        A velar nasal is coda-only in the inventories this judge serves, so
        no onset may start with one — see the module comment for the
        citations (Booij 1995, ch. 2; Wiese 1996, ch. 2; Vennemann 1988,
        ch. 1). Read off the first segment rather than the whole IPA so a
        grapheme spelling a cluster (Dutch ⟨nk⟩ /ŋk/) is judged too.
        """
        ipa = self.ipa_of(grapheme)
        if not ipa:
            return False
        segs = segment_ipa(ipa, _AFFRICATES)
        return bool(segs) and segs[0].startswith(_VELAR_NASAL)

    # ---- the judgement ----------------------------------------------------
    def licit(self, run: str) -> bool:
        """Whether the orthographic consonant *run* may open a syllable."""
        cached = self._cache.get(run)
        if cached is None:
            if len(self._cache) >= self.CACHE_MAX:
                self._cache.clear()
            self._cache[run] = cached = self._licit(run)
        return cached

    def _licit(self, run: str) -> bool:
        if not run:
            return True                       # an onsetless syllable is fine
        if not all(ch.isalpha() or unicodedata.combining(ch) for ch in run):
            # A hyphen, an apostrophe, a space or a digit is not a segment. It
            # cannot be an onset and cannot be part of one, so it always ends
            # up in the coda of whatever precedes it — uniformly, whether or
            # not a consonant happens to stand before it. It is then
            # TRANSPARENT to weight: see ``positional._is_open_syllable``.
            return False
        units = self.graphemes_of(run)
        # (a) the spec's own cap, before any reasoning of ours
        if self.max_onset is not None and len(units) > self.max_onset:
            return False
        if self._opens_with_velar_nasal(units[0]):
            return False    # coda-only segment — see the module comment
        if len(units) == 1:
            return True   # every language licenses a simple onset
        if self._onsets:
            return self._declared(units)
        if len(units) > self.MAX_MEMBERS:
            return False
        if any(self._is_geminate(u) for u in units):
            return False        # a geminate never joins a complex onset
        if len(units) == self.MAX_MEMBERS:
            if (self._two_member(units[0], units[1])
                    and self._is_palatal_glide_unit(units[2])):
                return True     # ⟨brj⟩ ⟨glj⟩ — Árnason 2011, ch. 5
            return self._appendix_on(units[0], units[1:])
        return self._two_member(units[0], units[1])

    def _declared(self, units: List[str]) -> bool:
        """Whether the graphemes *units* spell an onset the spec declares.

        The shapes below license an /s/ + stop appendix and an obstruent +
        /v/ onset for every language, and Ibero-Romance has neither: Spanish
        and Portuguese ⟨pasta⟩ ⟨escola⟩ ⟨advogado⟩ split before the stop and
        after the ⟨d⟩. A spec that declares ``stress.onset_clusters`` has
        stated its inventory, so that list decides. A final glide rides on the
        onset before it, as in :class:`_IpaOnsetJudge`.
        """
        last = self._segment(units[-1])
        if last is not None and sonority_class(last) == SONORITY_GLIDE and not self._glide_onsets:
            return len(units) == 2 or self.licit("".join(units[:-1]))
        segments = [self._segment(u) for u in units]
        return None not in segments and "".join(segments) in self._onsets

    # ---- the four shapes --------------------------------------------------
    def _two_member(self, first: str, second: str) -> bool:
        s1, s2 = self._segment(first), self._segment(second)
        if s1 is None or s2 is None:
            return False
        t1, t2 = sonority_class(s1), sonority_class(s2)
        if t1 == SONORITY_UNKNOWN or t2 == SONORITY_UNKNOWN:
            return False
        obstruent = t1 <= SONORITY_FRICATIVE
        if is_glottal(s1):
            # A glottal is placeless and cannot head a rising onset (the Head
            # Law wants a strong head — Vennemann 1988, ch. 1). ⟨h⟩ between a
            # vowel and a consonant closes the syllable it follows, which is
            # also where German orthography puts it: *jäh-rig*, not *jä-hrig*
            # (Duden, *Die deutsche Rechtschreibung*, 28. Aufl., § 107).
            # Icelandic ⟨hr- hl- hv-⟩ are word-INITIAL and never re-judged.
            return False
        # RISE — obstruent + liquid (a palatal glide is judged below: an
        # obstruent + /j/ sequence is heterosyllabic in the continental
        # Germanic inventories, kat·je and dag·je, not ka·tje — Booij 1995,
        # ch. 2–3, on the Dutch diminutive ⟨-je⟩ across a morpheme boundary;
        # Wiese 1996, ch. 2, for German).
        if obstruent and t2 >= SONORITY_LIQUID and not is_palatal_glide(s2):
            # …except a homorganic coronal stop + lateral. */tl dl/ is the
            # systematic gap in the Germanic and Romance onset inventories,
            # and without it every ``-land`` compound resyllabifies:
            # Icelandic *Bret·land* became *Bre·tland*.
            if (t1 == SONORITY_STOP and is_lateral(s2)
                    and place_class(s1) == place_class(s2) == "coronal"):
                return False
            return True
        # CJ — a SONORANT + /j/. Icelandic ⟨mj lj nj rj⟩ (*mjólk*, *ljós*,
        # *njóta*, *rjúpa*) are onsets over a sonorant head, which no rising
        # shape reaches (Árnason, *The Phonology of Icelandic and Faroese*,
        # OUP 2011, ch. 5). An OBSTRUENT head is excluded, per the RISE
        # comment above: continental Germanic cuts kat·je and dag·je. This is
        # the one place the two Germanic branches part company — Icelandic
        # ⟨bjór fjall sjá tjald⟩ ARE onsets — so an Icelandic-type spec must
        # not set ``constrain_onsets`` until this shape is made per-spec.
        if (t2 == SONORITY_GLIDE and is_palatal_glide(s2)
                and not obstruent):
            return True
        # CW — obstruent + labial approximant: ⟨kv⟩ ⟨dv⟩ ⟨tv⟩ ⟨kw⟩ ⟨zw⟩
        # /t͡sv/, German ⟨schw⟩ /ʃv/, Swedish and Icelandic ⟨sv⟩, Russian
        # ⟨св зв хв⟩, Polish ⟨sw zw chw św⟩, Greek ⟨σβ⟩ (*σβήνω* — so *Λέ·σβος*,
        # tautosyllabic, which is the Modern Greek rule). The head may be any
        # obstruent: an earlier revision required a stop or a non-anterior
        # sibilant on the false premise that no Germanic language has ⟨sw⟩ —
        # English *swim*, Swedish *svensk* and Icelandic *svartur* all do.
        if obstruent and is_labial_approximant(s2):
            return True
        # APPENDIX — VOICELESS sibilant + voiceless obstruent (⟨st⟩ ⟨sch⟩
        # ⟨szcz⟩). The appendix is /s/, voiceless: Polish ⟨zc⟩ is no onset.
        if (is_sibilant(s1) and is_voiced(s1) is False
                and t2 <= SONORITY_FRICATIVE
                and is_voiced(s2) is False and not is_sibilant(s2)):
            return True
        # STOP_N — stop + non-homorganic coronal nasal (⟨kn⟩ ⟨gn⟩ ⟨pn⟩)
        if (t1 == SONORITY_STOP and t2 == SONORITY_NASAL
                and place_class(s2) == "coronal"
                and place_class(s1) != place_class(s2)):
            return True
        return False

    def _is_palatal_glide_unit(self, grapheme: str) -> bool:
        seg = self._segment(grapheme)
        return seg is not None and is_palatal_glide(seg)

    def _appendix_on(self, first: str, rest: List[str]) -> bool:
        """A sibilant appendix on a licit two-member core — ⟨str⟩ ⟨schw⟩."""
        s1 = self._segment(first)
        core_head = self._segment(rest[0])
        if s1 is None or core_head is None or not is_sibilant(s1):
            return False
        if is_voiced(s1) is not False:
            return False        # the appendix is /s/, voiceless
        if is_sibilant(core_head):
            return False        # ⟨ssch⟩ is not an onset: mis·schien
        if sonority_class(core_head) > SONORITY_FRICATIVE:
            return False        # the appendix adjoins to an OBSTRUENT core
        if is_voiced(core_head) is not False:
            return False        # ⟨str⟩ yes, ⟨sdr⟩ no: Aus·druck
        return self._two_member(rest[0], rest[1])


class _IpaOnsetJudge(_OnsetJudge):
    """The same onset judgement, read off IPA segments instead of graphemes.

    :class:`_OnsetJudge` answers about SPELLING: it segments a run with the
    spec's grapheme table and looks each grapheme's phonology up there. A
    transcription needs no table — every unit already is its own phonology —
    so segmentation is :func:`~orthography2ipa.allophony.segment_ipa` and a
    unit's segment is itself. The licit shapes, and their citations, are
    inherited unchanged.

    Because nothing here comes from a grapheme table, this judge is safe for
    a spec that does not set ``constrain_onsets``: that flag says the table
    is trustworthy enough to reason over, which is a question about spelling.
    """

    def __init__(self, max_onset: Optional[int] = None,
                 onset_clusters: Sequence[str] = (),
                 atoms: Sequence[str] = ()):
        self.spec = None
        self.code = None
        self.max_onset = max_onset
        self._atoms = tuple(atoms) + _MARK_ATOMS
        self._onsets = frozenset(onset_clusters)
        self._glide_onsets = _lists_glide_onsets(self._onsets)
        self._cache = {}

    def graphemes_of(self, run: str) -> List[str]:
        return segment_ipa(run, self._atoms)

    def ipa_of(self, grapheme: str) -> str:
        return grapheme

    def _segment(self, grapheme: str) -> Optional[str]:
        return grapheme or None

    def _two_member(self, first: str, second: str) -> bool:
        """As the parent, plus every rise onto a GLIDE.

        The parent refuses an obstruent + /j/ onset because the continental
        Germanic evidence for it — Dutch ⟨kat·je⟩, German ⟨jäh·rig⟩ — is a
        MORPHEME boundary, and a boundary is something the spelling shows.
        A transcription shows none, and by sonority alone a glide is the
        strongest possible second member of a rise: Romance /bje tja fja/ are
        onsets (Spanish ⟨Oviedo⟩ o·vie·do, ⟨cambiar⟩ cam·biar), and so are
        the liquid + glide sequences no shape above reaches (⟨mulher⟩
        mu·lher) and the glottal ones (Spanish ⟨Alajuela⟩ a·la·jue·la, where
        the dialects that read ⟨j⟩ as /h/ still open the syllable with it).
        Refusing them put the mark inside the onset: oβ·ˈjeðo.
        """
        s1, s2 = self._segment(first), self._segment(second)
        if s1 and s2:
            t1, t2 = sonority_class(s1), sonority_class(s2)
            if t2 == SONORITY_GLIDE and SONORITY_UNKNOWN < t1 < t2:
                return True
        return super()._two_member(first, second)

    def _licit(self, run: str) -> bool:
        """The parent's judgement, or the spec's own onset inventory.

        The built-in shapes are calibrated on Germanic, Slavic and Romance,
        and a language whose onsets fall outside them gets them wrong in both
        directions: Greek ⟨κτίριο⟩ ⟨πτώση⟩ ⟨σμήνος⟩ open words with clusters
        no shape licenses, while Spanish and Portuguese open none with /s/ +
        stop, which the sibilant appendix licenses for everyone. Neither is
        derivable from a transcription, so a spec that knows its own onset
        inventory declares it in ``stress.onset_clusters``, and that list
        then decides every complex onset. A simple onset stays licit under
        any inventory. A rise onto a glide stays licit also, unless the
        inventory lists an onset on a glide: Dutch opens a syllable with /tʋ/
        (twee) and not with /rʋ/ (ver-wachten).
        """
        if not self._onsets:
            return super()._licit(run)
        units = self.graphemes_of(run)
        if len(units) < 2:
            return super()._licit(run)
        if self.max_onset is not None and len(units) > self.max_onset:
            return False
        if self._opens_with_velar_nasal(units[0]):
            return False
        last = self._segment(units[-1])
        if last is not None and sonority_class(last) == SONORITY_GLIDE and not self._glide_onsets:
            # A glide rides on whatever onset precedes it — Spanish ⟨Adrián⟩
            # is a-drián, not ad-rián — so it is stripped and the rest of the
            # cluster judged on its own. One member left is a simple onset.
            return len(units) == 2 or self.licit("".join(units[:-1]))
        return run in self._onsets


#: Judges are cached per (language code, cap): building one walks the spec's
#: grapheme table, and syllabification is called once per word. Keyed by the
#: spec's CODE and not by ``id(spec)`` — an id is reused the moment its object
#: is collected, which would hand one language another's phonotactics — and
#: bounded, so a process that builds many ad-hoc specs cannot grow it forever.
_JUDGE_CACHE_MAX = 64
_judge_cache: "OrderedDict[tuple, _OnsetJudge]" = OrderedDict()


def _judge_for(
    spec: Optional[LanguageSpec],
    max_onset: Optional[int] = None,
) -> Optional["_OnsetJudge"]:
    """The cached :class:`_OnsetJudge` for *spec*, or ``None`` without one."""
    if spec is None:
        return None
    key = (spec.code, max_onset)
    judge = _judge_cache.get(key)
    if judge is None or judge.spec is not spec:
        judge = _OnsetJudge(spec, max_onset)
        _judge_cache[key] = judge
        while len(_judge_cache) > _JUDGE_CACHE_MAX:
            _judge_cache.popitem(last=False)
    else:
        _judge_cache.move_to_end(key)
    return judge


def _rebalance_onsets(
    syllables: List[str],
    nucleus: Sequence[bool],
    judge: "_OnsetJudge",
    closed_vowels: Collection[str] = (),
    closed_onsets: Collection[str] = (),
) -> List[str]:
    """Move whatever the language cannot license as an onset into the coda.

    The splitters hand a whole medial consonant run forward to the next
    nucleus. This walks the result and, for each syllable after the first,
    keeps the LONGEST suffix of that run which *judge* licenses as an onset —
    maximal onset, constrained (Blevins 1995, § 3.1) — and leaves the rest
    behind to close the preceding syllable.

    The first syllable's onset is never re-judged: a cluster that begins a
    word of the language IS a licit onset of that language.

    *nucleus* is the :func:`_nucleus_mask` of the word the syllables divide.

    After a vowel of *closed_vowels*, a whole run of two or more units stays
    together only when it is in *closed_onsets* (Dutch as·pect, but a·pril).
    """
    if len(syllables) < 2:
        return syllables
    out: List[str] = [syllables[0]]
    start = len(syllables[0])
    for syll in syllables[1:]:
        j = 0
        while j < len(syll) and (
                unicodedata.combining(syll[j]) or not nucleus[start + j]):
            j += 1
        start += len(syll)
        onset = syll[:j]
        if not onset or not out[-1]:
            out.append(syll)
            continue
        units = judge.graphemes_of(onset)
        keep = 0
        for k in range(len(units), 0, -1):
            tail = "".join(units[len(units) - k:])
            if k == len(units) > 1 and out[-1][-1] in closed_vowels and tail not in closed_onsets:
                continue
            if judge.licit(tail):
                keep = len(tail)
                break
        if keep >= len(onset):
            out.append(syll)
            continue
        out[-1] += onset[:len(onset) - keep]
        out.append(syll[len(onset) - keep:])
    return out


#: One IPA judge per (onset cap, declared inventory). There is no spec to key
#: on — the judgement is made over segments — so the declarations are the
#: whole key, and the space is tiny.
_ipa_judges: dict = {}


def _ipa_judge(max_onset: Optional[int],
               onset_clusters: Sequence[str] = ()) -> "_IpaOnsetJudge":
    key = (max_onset, tuple(onset_clusters))
    judge = _ipa_judges.get(key)
    if judge is None:
        judge = _ipa_judges[key] = _IpaOnsetJudge(max_onset, onset_clusters)
    return judge


def syllabify_for_mark(ipa: str, rules: StressRules) -> List[str]:
    """Divide a transcription into syllables for stress marking.

    The mark goes before the stressed syllable, so where that syllable begins decides
    where the mark goes. A vowel-group split alone gives every medial consonant to the
    next nucleus: /kantaɾ/ came out ka-ˈntaɾ. This division keeps the longest suffix of
    each medial run that is a licit onset and closes the preceding syllable with the
    rest (Blevins 1995, § 3.1; Vennemann 1988, ch. 1, for the sonority preferences).

    The spec drives the split. ``ipa_diphthongs``, or ``diphthongs`` where no IPA list
    is declared, says which vowel sequences are one nucleus. ``max_onset`` caps the
    onset, and ``onset_clusters`` replaces the built-in shapes. ``constrain_mark_onsets``
    turns the judgement off, and the mark then falls at a plain vowel-group split.
    """
    nucleus = _nucleus_mask(ipa, _is_vowel_char)
    if rules.ipa_diphthongs is None:
        sylls = syllabify(ipa, diphthongs=rules.diphthongs)
    else:
        sylls = _syllabify_with_diphthongs(ipa, nucleus, rules.ipa_diphthongs)
    if not rules.constrain_mark_onsets:
        if rules.coda_liquid_capture:
            sylls = _capture_coda_liquids(sylls, nucleus)
        return sylls
    judge = _ipa_judge(rules.max_onset if rules.max_onset_declared else None,
                       rules.onset_clusters + rules.mark_onsets)
    sylls = _rebalance_onsets(sylls, nucleus, judge, rules.mark_closed_vowels, rules.mark_closed_onsets)
    if rules.coda_liquid_capture:
        sylls = _capture_coda_liquids(sylls, nucleus)
    return sylls


def _marked_cuts(word: str, nucleus: Sequence[bool],
                 marked: Collection[str]) -> FrozenSet[int]:
    """Offsets where a vowel with a written stress mark opens a nucleus, and
    where the vowel after it does."""
    cuts = set()
    for k, ch in enumerate(word):
        if ch not in marked:
            continue
        base = k
        while base > 0 and unicodedata.combining(word[base]):
            base -= 1
        end = k
        while end + 1 < len(word) and unicodedata.combining(word[end + 1]):
            end += 1
        prev = base - 1
        while prev >= 0 and unicodedata.combining(word[prev]):
            prev -= 1
        if prev >= 0 and nucleus[prev]:
            cuts.add(base)
        if end + 1 < len(word) and nucleus[end + 1]:
            cuts.add(end + 1)
    return frozenset(cuts)


def _split_nuclei(run: str, diphthongs: Sequence[str],
                  hiatus: FrozenSet[int] = frozenset()) -> List[str]:
    """Split a vowel *run* into nuclei using the spec's *diphthongs*.

    Greedy longest-first: a run position that starts a listed sequence
    consumes it as ONE nucleus, any other vowel letter is a nucleus of its
    own, so an empty *diphthongs* makes every vowel a nucleus. Merging the
    whole run, the behaviour of a spec that declares no diphthongs, is
    decided by :func:`syllabify` before this is reached.

    *hiatus* holds offsets into *run* of letters that open a nucleus of
    their own (:func:`hiatus_positions`): no listed sequence is
    consumed across one.
    """
    if len(run) < 2:
        return [run]
    ordered = sorted(diphthongs, key=len, reverse=True)
    lowered = run.lower()
    nuclei: List[str] = []
    i = 0
    while i < len(run):
        for diph in ordered:
            if lowered.startswith(diph, i) and not any(
                    i < h < i + len(diph) for h in hiatus):
                nuclei.append(run[i:i + len(diph)])
                i += len(diph)
                break
        else:
            nuclei.append(run[i])
            i += 1
        # a combining mark, or the length mark, is not a nucleus of its own:
        # it rides on the vowel it was written over (⟨ão⟩ /ɐ̃w̃/ — the tilde
        # belongs to the ɐ; ``aː`` — the length mark belongs to the ``a``)
        while i < len(run) and (unicodedata.combining(run[i])
                                 or run[i] == _LENGTH):
            if nuclei:
                nuclei[-1] += run[i]
            else:                       # a run cannot start with a mark today
                nuclei.append(run[i])
            i += 1
    return nuclei


def syllabify(
    word: str,
    vowels: Optional[set] = None,
    diphthongs: Sequence[str] = (),
    coda_liquid_capture: bool = False,
    spec: Optional[LanguageSpec] = None,
    max_onset: Optional[int] = None,
    semivowels: Optional[Dict[str, str]] = None,
    onset_graphemes: Sequence[str] = (),
    hiatus: FrozenSet[int] = frozenset(),
    marked: Collection[str] = (),
) -> List[str]:
    """Split *word* into syllables by vowel groups.

    Each maximal vowel run is a nucleus. Consonants go to the following nucleus as far
    as the language licenses, and trailing consonants to the last syllable. With *spec*,
    the next syllable keeps the longest suffix of a medial cluster that is a licit onset
    (``elektronisch`` is e-lek-tro-nisch; Blevins 1995, § 3.1; see :class:`_OnsetJudge`).

    *max_onset* caps the onset in graphemes. *diphthongs* splits a run into nuclei
    where the orthography writes hiatus (Catalan ``tenia`` is te-ni-a). *semivowels* is
    the :func:`~orthography2ipa.vowels.semivowel_role` of ⟨y⟩ and ⟨w⟩.
    *onset_graphemes* are consonant graphemes that end in a vowel letter (Spanish
    ⟨qu gu⟩), which stays in the onset before another vowel when *diphthongs* is set.
    *hiatus* holds the indices of letters that open their own nucleus
    (:func:`hiatus_positions`), and is read with *diphthongs* only.
    *marked* holds the written stress marks. Without *diphthongs*, a vowel that
    carries one is its own nucleus (Russian ⟨стои́т⟩ is сто-и́т).
    """
    is_vowel_char = (lambda c: c.lower() in vowels) if vowels is not None else _is_vowel_char
    if not word:
        return []
    nucleus = _nucleus_mask(word, is_vowel_char, semivowels)
    judge = _judge_for(spec, max_onset)
    if diphthongs:
        sylls = _syllabify_with_diphthongs(word, nucleus, diphthongs,
                                           onset_graphemes, hiatus)
        if judge is not None:
            sylls = _rebalance_onsets(sylls, nucleus, judge)
        if coda_liquid_capture:
            sylls = _capture_coda_liquids(sylls, nucleus)
        return sylls
    cuts = _marked_cuts(word, nucleus, marked)
    # indices of nucleus starts
    syllables: List[str] = []
    current = ""
    current_start = 0
    in_nucleus = False
    for i, ch in enumerate(word):
        if unicodedata.combining(ch) or ch == _LENGTH:
            # A combining mark, or the IPA length mark ``ː``, belongs to the
            # character it sits on: neither opens or closes a syllable, and
            # neither counts as a nucleus of its own. Without this a long
            # vowel splits from itself (``aːta`` → a-ːta instead of aː-ta),
            # stranding the length mark as if it were a coda consonant and
            # shifting every later syllable boundary — which is where the
            # stress mark then lands.
            current += ch
            continue
        is_vowel = nucleus[i]
        if is_vowel and in_nucleus and i in cuts:
            syllables.append(current)
            current, current_start = ch, i
        elif is_vowel and not in_nucleus and current and any(
                nucleus[current_start:i]):
            # a new nucleus after the previous syllable already has one:
            # close the syllable before this consonant-less transition
            syllables.append(current)
            current, current_start = ch, i
        elif not is_vowel and in_nucleus:
            # first consonant after a nucleus: close the syllable here so
            # the consonant opens the next one (onset-maximising)
            syllables.append(current)
            current, current_start = ch, i
        else:
            current += ch
        in_nucleus = is_vowel
    if current:
        if any(nucleus[current_start:]) or not syllables:
            syllables.append(current)
        else:
            # trailing consonant cluster joins the last syllable
            syllables[-1] += current
    if judge is not None:
        syllables = _rebalance_onsets(syllables, nucleus, judge)
    if coda_liquid_capture:
        syllables = _capture_coda_liquids(syllables, nucleus)
    return syllables


def _syllabify_with_diphthongs(
    word: str,
    nucleus: Sequence[bool],
    diphthongs: Sequence[str],
    onset_graphemes: Sequence[str] = (),
    hiatus: FrozenSet[int] = frozenset(),
) -> List[str]:
    """:func:`syllabify` with a vowel run split into nuclei by *diphthongs*.

    Onset-maximising exactly like the plain splitter: a whole consonant run
    opens the syllable of the nucleus that follows it, a trailing consonant
    run joins the last syllable, and only the run→nuclei step differs.
    *nucleus* is the :func:`_nucleus_mask` of *word*.

    *onset_graphemes* are consonant graphemes that end in a vowel letter. When
    the onset so far and the next letter spell one of them, and a vowel
    follows, the letter joins the onset: the ⟨u⟩ of Spanish ⟨quieres⟩ is part
    of ⟨qu⟩, so the word is quie-res and not qui-e-res.
    """
    syllables: List[str] = []
    onset = ""
    i = 0
    while i < len(word):
        if onset and i + 1 < len(word) and nucleus[i + 1] and any(
                g[-1] == word[i].lower()
                and onset[len(onset) - len(g) + 1:].lower() == g[:-1]
                for g in onset_graphemes):
            onset += word[i]
            i += 1
            continue
        if not nucleus[i]:
            onset += word[i]
            i += 1
            # a combining mark rides along with whatever it sits on
            while i < len(word) and unicodedata.combining(word[i]):
                onset += word[i]
                i += 1
            continue
        j = i
        while j < len(word) and (
                nucleus[j] or unicodedata.combining(word[j])
                or word[j] == _LENGTH):
            j += 1
        run_hiatus = frozenset(h - i for h in hiatus if i < h < j)
        for k, piece in enumerate(_split_nuclei(word[i:j], diphthongs,
                                                run_hiatus)):
            syllables.append((onset if k == 0 else "") + piece)
        onset = ""
        i = j
    if onset:
        if syllables:
            syllables[-1] += onset
        else:
            syllables.append(onset)
    return syllables


def plugin_syllables(word: str, lang: Optional[str],
                     syllabifier: SyllabifierPlugin) -> Optional[List[str]]:
    """The division of *word* by *syllabifier*, or ``None`` when the plugin
    fails or returns syllables that do not spell *word*."""
    try:
        sylls = syllabifier.syllabify(word, lang)
        if sylls and "".join(sylls) == word:
            return list(sylls)
    except Exception as exc:
        logging.getLogger(__name__).warning(
            "syllabifier plugin %r failed on word %r: %s",
            type(syllabifier).__name__, word, exc)
    return None


def _syllables_for(
    word: str,
    lang: Optional[str],
    diphthongs: Sequence[str] = (),
    spec: Optional[LanguageSpec] = None,
    syllabifier: Optional[SyllabifierPlugin] = None,
) -> List[str]:
    """Syllabify *word*: the caller's plugin, else the bundled splitter.

    *syllabifier* is the plugin the caller named. A word it cannot split goes
    to the bundled splitter.

    *diphthongs* reaches the bundled splitter only.

    *spec* is the language spec the bundled splitter reads its phonotactics
    from — which consonant clusters may open a syllable. When it is not passed
    but *lang* is, the spec is looked up. Without either, the split is
    unconstrained.
    """
    if syllabifier is not None:
        sylls = plugin_syllables(word, lang, syllabifier)
        if sylls is not None:
            return sylls
    if spec is None and lang:
        spec = _spec_for(lang)
    hiatus = (hiatus_positions(word, spec) if spec is not None
              else frozenset())
    return _bundled_syllables(word, spec, diphthongs, hiatus)


def _bundled_syllables(
    word: str,
    spec: Optional[LanguageSpec],
    diphthongs: Sequence[str],
    hiatus: FrozenSet[int] = frozenset(),
) -> List[str]:
    """The bundled splitter's division of *word*, read from *spec*."""
    # Read before the phonotactics guard below can drop the spec: which
    # letters are nuclei is the language's own statement and is independent
    # of whether its onset inventory has been checked.
    vowels = None
    semivowels = None
    if spec is not None and spec.stress is not None \
            and spec.stress.vowel_letters:
        vowels = {v.lower() for v in spec.stress.vowel_letters}
    elif spec is not None:
        semivowels = _semivowel_roles(spec)
    judge = _judge_for(spec)
    onset_graphemes = judge.vowel_final_consonants if judge else frozenset()
    marked = (spec.stress.marked_vowels
              if spec is not None and spec.stress is not None and spec.stress.marked_vowel_is_nucleus else ())
    max_onset = None
    if spec is not None and not spec.constrain_onsets:
        # The spec has not opted in: its onset inventory has not been checked
        # against the shapes the judge knows, and a language whose onsets
        # exceed them would have every one of them split. Maximise the onset
        # unconstrained, exactly as before.
        spec = None
    if spec is not None and spec.stress is not None \
            and spec.stress.max_onset_declared:
        max_onset = spec.stress.max_onset
    return syllabify(word, vowels=vowels, diphthongs=diphthongs, spec=spec,
                     max_onset=max_onset, semivowels=semivowels,
                     onset_graphemes=onset_graphemes, hiatus=hiatus,
                     marked=marked)


def _closed_hiatus_candidates(
    word: str,
    rules: StressRules,
    graphemes: Collection[str],
) -> List[int]:
    """Indices of the letters of *word* that ``rules.closed_hiatus`` splits
    from the vowel before them, before the stress is known.

    The letter and the vowel before it spell one of the rule's ``pairs``,
    and the letters after it spell one of its ``onsets``, or one of its
    ``codas`` that closes the syllable: no vowel letter follows it, and it
    does not start a longer grapheme of *graphemes* (Portuguese ⟨lh rr⟩).
    """
    rule = rules.closed_hiatus
    lowered = word.lower()
    found: List[int] = []
    for k in range(1, len(lowered)):
        if lowered[k - 1:k + 1] not in rule.pairs:
            continue
        rest = lowered[k + 1:]
        if any(rest.startswith(onset) for onset in rule.onsets) or (
                rest[:1] in rule.codas
                and not (len(rest) > 1 and is_orthographic_vowel(rest[1]))
                and not any(len(g) > 1 and rest.startswith(g)
                            for g in graphemes)):
            found.append(k)
    return found


def _final_diphthong_candidates(word: str, rules: StressRules) -> List[int]:
    """Indices of the letters of *word* that ``rules.final_diphthongs`` splits
    from the vowel before them, before the stress is known.

    The letter starts one of the rule's ``diphthongs``, the diphthong ends the
    word alone or before one of its ``finals``, and a vowel letter stands
    before it. Portuguese ⟨distraiu⟩ gives the ⟨i⟩ of the final ⟨iu⟩.
    """
    rule = rules.final_diphthongs
    lowered = word.lower()
    found: List[int] = []
    for diphthong in rule.diphthongs:
        for final in ("", *rule.finals):
            k = len(lowered) - len(diphthong) - len(final)
            if (k >= 1 and lowered.endswith(diphthong + final)
                    and is_orthographic_vowel(lowered[k - 1])):
                found.append(k)
    return found


def hiatus_positions(word: str, spec: LanguageSpec) -> FrozenSet[int]:
    """Indices of the letters of *word* that open a stressed nucleus of their
    own under the spec's ``stress.closed_hiatus`` and
    ``stress.final_diphthongs``.

    A candidate (:func:`_closed_hiatus_candidates`,
    :func:`_final_diphthong_candidates`) is kept only when it starts the
    syllable the stress rules stress, over the division that splits every
    candidate. Portuguese ⟨rainha⟩ divides ra-i-nha and the paroxytone default
    stresses the ⟨i⟩, so it is kept; the ⟨i⟩ of ⟨airbag⟩ is not stressed,
    and that word keeps its diphthong (Acordo Ortográfico 1990, Base X, 2.º
    and Base XIV, 1.º). A candidate from ``atonic_onsets`` is always kept. ⟨saiu⟩ divides sa-iu, and its final ⟨u⟩ stresses the
    ⟨iu⟩ (Base X, 6.º).
    """
    rules = spec.stress
    if rules is None:
        return frozenset()
    found: List[int] = []
    atonic: List[int] = []
    if rules.closed_hiatus is not None:
        found += _closed_hiatus_candidates(word, rules, spec.graphemes)
        atonic = [k for k in range(1, len(word))
                  if word[k - 1:k + 1].lower() in rules.closed_hiatus.pairs
                  and any(word[k + 1:].lower().startswith(o)
                          for o in rules.closed_hiatus.atonic_onsets)]
        found += [k for k in atonic if k not in found]
    if rules.final_diphthongs is not None:
        found += _final_diphthong_candidates(word, rules)
    if not found:
        return frozenset()
    sylls = _bundled_syllables(word, spec, rules.diphthongs, frozenset(found))
    stressed = detect_stress(word, rules, syllables=sylls)
    start = sum(len(syll) for syll in sylls[:stressed])
    return frozenset(k for k in found if k == start or k in atonic)


def _spec_for(lang: str) -> Optional[LanguageSpec]:
    """The loaded spec for *lang*, or ``None`` if there is none to load."""
    from orthography2ipa.registry import get
    try:
        return get(lang)
    except (KeyError, ValueError, ModuleNotFoundError):
        return None


def _plugin_stress(word, syllables, lang):
    """Ask the registered stress plugin, or fail loudly if the spec expects one."""
    from orthography2ipa.registry import MissingStressPlugin, _get_stress_plugin

    plugin = _get_stress_plugin(lang) if lang else None
    if plugin is None:
        raise MissingStressPlugin(
            f"the {lang!r} spec sets stress.source = 'plugin', but no stress plugin "
            f"is registered for it.\n\n"
            f"This is fatal on purpose. The spec is saying its stress cannot be "
            f"expressed by the declarative rules, so falling back to them would not "
            f"be a graceful degradation — it would be a DIFFERENT ANSWER, silently. "
            f"Install the plugin the spec expects, or change the spec."
        )
    return plugin.stressed_index(word, list(syllables), lang)


def _first_part(lowered: str, rules: StressRules) -> int:
    """The length of the longest listed first part of a compound, or 0 for another word."""
    return max((len(first) for first, _ in rules.compound_first_parts
                if lowered.startswith(first) and len(lowered) - len(first) >= 3
                and any(map(is_orthographic_vowel, lowered[len(first):]))
                and lowered[len(first):] not in rules.derivation_endings), default=0)


def _compound_part(lowered: str, rules: StressRules) -> int:
    """The length of the second part of a compound, or 0 for another word."""
    def has_vowel(text: str) -> bool:
        return any(map(is_orthographic_vowel, text))

    start = _first_part(lowered, rules)
    for part in sorted(rules.compound_parts, key=len, reverse=True):
        first = lowered[:-len(part)]
        if len(first) < start or not lowered.endswith(part) or not has_vowel(first):
            continue
        # a compound has a hyphen between two vowels that make a digraph (zee-eend)
        if first[-1] + part[0] in rules.diphthongs and has_vowel(first[-1]) and has_vowel(part[0]):
            continue
        for prefix in sorted(rules.unstressed_prefixes, key=len, reverse=True):
            if first.startswith(prefix):
                # a prefix and the consonants of the stem are no first part (be|sp|reek), but a word is (geld|boom)
                listed = {w for w, _ in rules.stress_words}
                if first == prefix or not has_vowel(first[len(prefix):]) and not any(
                        first.endswith(link) and first[:len(first) - len(link)] in listed
                        for link in ("", *rules.compound_links)):
                    return 0
                break
        return len(part)
    return 0


def _known_stress(word: str, rules: StressRules, sylls: Sequence[str], syllables,
                  neutral: bool = True) -> Optional[int]:
    """The stress that a table of *rules* gives, or None where only the default applies.
    ``syllables(word)`` divides a base of ``neutral_endings``."""
    n = len(sylls)
    lowered = word.lower()
    # a listed word has its stress counted from the end
    n_from_end = dict(rules.stress_words).get(unicodedata.normalize("NFC", lowered), 0)
    if 0 < n_from_end <= n:
        return n - n_from_end
    if n <= 1:
        return None

    # 1. written accent overrides every list below
    if rules.marked_vowels:
        marked = set(rules.marked_vowels)
        for idx, syllable in enumerate(sylls):
            if any(ch in marked for ch in syllable):
                return idx

    # the stress of a compound is that of its first part (Dutch telefoondraad)
    start = _first_part(lowered, rules)
    if start:
        return min(dict(rules.compound_first_parts)[lowered[:start]], n) - 1
    length = _compound_part(lowered, rules)
    if length:
        first = lowered[:-length]
        for link in ("", *rules.compound_links):
            stem = first[:len(first) - len(link)]
            if stem and first.endswith(link):
                index = _known_stress(stem, rules, syllables(stem), syllables)
                if index is not None:
                    return min(index, n - 1)
        return min(_default_stress(first, rules, syllables(first)), n - 1)

    # 2. oxytone endings — longest first so '-im' wins over '-m'
    for ending in sorted(rules.final_stress_endings, key=len, reverse=True):
        if lowered.endswith(ending):
            return n - 1

    # 3. forced paroxytone endings
    for ending in sorted(rules.penult_stress_endings, key=len, reverse=True):
        if lowered.endswith(ending):
            return n - 2

    # 4. forced proparoxytone endings — the end-anchored twin of rule 3,
    #    for the two-syllable pre-stressed suffixes (English -ity, -ography).
    for ending in sorted(rules.antepenult_stress_endings, key=len, reverse=True):
        if lowered.endswith(ending):
            return max(0, n - 3)

    # the start-anchored twin of the ending rules (English about, control, remember)
    if lowered.startswith(rules.second_stress_beginnings):
        return 1

    # an inflected word has the stress of its base (Dutch minuut, minuten)
    for ending, bases in sorted(rules.neutral_endings if neutral else (), key=lambda p: len(p[0]), reverse=True):
        if len(ending) < len(lowered) and lowered.endswith(ending):
            for base in bases:
                stem = lowered[:-len(ending)] + base
                index = _known_stress(stem, rules, syllables(stem), syllables, len(base) < len(ending))
                if index is not None and index < n:
                    return index
            return None
    return None


def detect_stress(
    word: str,
    rules: StressRules,
    syllables: Optional[Sequence[str]] = None,
    lang: Optional[str] = None,
    syllabifier: Optional[SyllabifierPlugin] = None,
) -> int:
    """Return the 0-based index of the stressed syllable of *word*.

    Precedence: written accents (``rules.marked_vowels``), ``final_stress_endings``,
    ``penult_stress_endings``, ``antepenult_stress_endings``,
    ``second_stress_beginnings``, ``neutral_endings``, then
    ``rules.default_position``. A default that falls wholly inside an
    ``unstressed_prefixes`` entry moves to the first syllable after the prefix, unless
    that syllable is final and open or has a ``schwa_rimes`` rime. A monosyllable is
    stressed.

    *syllables* are pre-computed syllables and outrank *syllabifier*. *lang* selects
    the spec that the bundled splitter reads and reaches *syllabifier* and a declared
    stress plugin. Without *syllabifier* the bundled splitter divides *word*.
    """
    sylls = (list(syllables) if syllables is not None
             else _syllables_for(word, lang, rules.diphthongs,
                                 syllabifier=syllabifier))
    n = len(sylls)
    if n <= 1:
        return 0

    # 0. The spec may say its stress is not expressible here at all, and name a
    #    plugin instead. It has to SAY so: a plugin that places the stress changes
    #    the transcription, and the transcription must be a function of the spec
    #    and the input — never of what happens to be installed. A plugin that is
    #    unsure returns None and the declarative rules take over from here.
    if rules.source == "plugin":
        index = _plugin_stress(word, sylls, lang)
        if index is not None:
            return max(0, min(index, n - 1))

    known = _known_stress(word, rules, sylls, lambda stem: _syllables_for(stem, lang, rules.diphthongs,
                                                                          syllabifier=syllabifier))
    return _default_stress(word, rules, sylls) if known is None else known


def _default_stress(word: str, rules: StressRules, sylls: Sequence[str]) -> int:
    """The stress of a word that no table of *rules* knows."""
    n = len(sylls)
    lowered = word.lower()

    # 5. default position, clamped into the word.
    #    Positive values anchor from the start (1 = first syllable).
    #    Negative values anchor from the end (existing behaviour).
    pos = rules.default_position
    index = min(pos - 1, n - 1) if pos >= 1 else max(0, n + pos)

    # 6. a default that lands inside an unstressed prefix moves to the first
    #    syllable after it (Dutch-type ge-, be-, ver-), but never onto a final
    #    open syllable: there the "prefix" is the start of an unprefixed
    #    disyllable with a final schwa (⟨geve⟩, ⟨beste⟩). Nor does it move
    #    onto a final syllable whose rime is one of ``schwa_rimes``: a schwa
    #    takes no stress, so ⟨geven⟩ and ⟨beter⟩ have no prefix.
    for prefix in sorted(rules.unstressed_prefixes, key=len, reverse=True):
        if lowered.startswith(prefix):
            inside = end = 0
            for syll in sylls:
                end += len(syll)
                if end > len(prefix):
                    break
                inside += 1
            final_letters = [ch for ch in sylls[-1] if ch.isalpha()]
            final_open = bool(final_letters) and is_orthographic_vowel(
                final_letters[-1])
            final_schwa = _rime(sylls[-1].lower()) in rules.schwa_rimes
            if (index < inside < n
                    and not (inside == n - 1 and (final_open or final_schwa))):
                return inside
            break
    return index


def _rime(syllable: str) -> str:
    """Return the letters of *syllable* from its first vowel letter on."""
    for i, ch in enumerate(syllable):
        if is_orthographic_vowel(ch):
            return syllable[i:]
    return ""


# ═══════════════════════════════════════════════════════════════════════════
# Secondary stress — a second prominence level below the main word accent
# ═══════════════════════════════════════════════════════════════════════════
#
# Word prominence is not a stressed/unstressed switch. A metrical grid has
# levels: syllables are grouped into FEET, every foot has a head, and one of
# those heads is promoted to carry the word accent. The other heads are still
# metrically strong — that is secondary stress (Liberman & Prince 1977, "On
# Stress and Linguistic Rhythm", Linguistic Inquiry 8; Hayes 1995, *Metrical
# Stress Theory*, ch. 2-3).
#
# The engine models exactly one placement rule, the one a spelling can support:
# BINARY FEET BUILT LEFTWARD FROM THE MAIN STRESS (Hayes 1995 ch. 3, binary
# quantity-insensitive foot construction). Every second syllable to the left of
# the main stress is a foot head. Nothing is guessed from morphology, and no
# language is named here: a spec opts in with ``stress.secondary_stress``.

SECONDARY_ALTERNATING = "alternating"

#: IPA secondary-stress mark (U+02CC), written before a secondary foot head.
SECONDARY_MARK = "ˌ"

#: IPA length marks. They belong to the vowel BEFORE them, never to what
#: follows, so a syllable division that leaves one at the head of a syllable
#: has cut inside a long vowel.
_LENGTH_MARKS = "ːˑ"


def _prefix_mark(syll: str, mark: str) -> str:
    """*syll* with *mark* written before its first real segment.

    The naive splitter is a vowel-group splitter over the IPA, so a long
    vowel can be cut in half: ``sɜːkʌmləkjuːʃən`` divides as
    ``sɜ|ːkʌm|lə|kju|ːʃən``, and a mark prefixed blindly lands INSIDE the
    vowel — ``sɜˌːkʌm…``, which claims a syllable starts with half a
    nucleus. A length mark or a combining diacritic at the head of a
    syllable always belongs to the preceding vowel, so the stress mark goes
    after it and the audible syllable still gets marked at its true onset:
    ``sɜːˌkʌm…``.
    """
    i = 0
    while i < len(syll) and (syll[i] in _LENGTH_MARKS
                            or unicodedata.combining(syll[i])):
        i += 1
    return syll[:i] + mark + syll[i:]


def secondary_stress_positions(
    n_syllables: int,
    stress_index: int,
    rules: StressRules,
) -> frozenset:
    """The syllable indices that carry SECONDARY stress, as a 0-based set.

    Empty unless the spec declares ``stress.secondary_stress``. For the
    ``"alternating"`` mode the heads of the binary feet built leftward from
    *stress_index* are returned — ``stress_index - 2``, ``- 4``, … down to 0
    (Hayes 1995 ch. 3). A main stress on the first or second syllable leaves
    no room for a foot and yields the empty set, and so does a
    ``stress_index`` the engine could not place (a negative, end-anchored
    value, or a clitic sentinel): a level below the main accent is only
    definable relative to a known main accent.
    """
    if rules.secondary_stress != SECONDARY_ALTERNATING:
        return frozenset()
    if stress_index is None or stress_index < 0 or n_syllables < 3:
        return frozenset()
    return frozenset(range(stress_index % 2, stress_index - 1, 2))


def _hiatus_merge_sites(syllables: Sequence[str]) -> List[int]:
    """Boundaries of *syllables* where two written syllables can become one.

    A boundary qualifies when the syllable before it ends in a vowel letter
    and the syllable after it starts with one. That is the site of glide
    formation: the spelling has two nuclei there, and a transcription that
    turns the first or the second into a glide has one. ⟨Califòrnia⟩ divides
    ca-li-fò-rni-a and the boundary between ``rni`` and ``a`` is such a site,
    which is why the transcription ka-li-fɔɾ-njɔ has one syllable less than
    the spelling.

    The return value is the index of the syllable AFTER each site, so a site
    at or before the stressed syllable is one whose value is <= the stress
    index.
    """
    sites: List[int] = []
    for i in range(1, len(syllables)):
        before, after = syllables[i - 1], syllables[i]
        if not before or not after:
            continue
        if is_basic_vowel_letter(before[-1]) and is_basic_vowel_letter(after[0]):
            sites.append(i)
    return sites


#: The IPA diacritics that make a vowel NON-syllabic: inverted breve below and
#: inverted breve above. A vowel carrying one is a glide, never a nucleus.
_NON_SYLLABIC = "\u032f\u0311"

#: How a written syllable boundary relates to the transcription.
_HIATUS, _MERGE = "hiatus", "merge"


def _written_vowel_contacts(
    syllables: Sequence[str],
    rules: StressRules,
    spec: Optional[LanguageSpec],
) -> Dict[int, str]:
    """The boundaries of *syllables* where two written vowels are in contact.

    A boundary qualifies when the syllable before it ends in a vowel letter and the
    next starts with one, after an onset that writes nothing (every reading of each
    grapheme is empty, as Spanish ⟨h⟩). The value is ``_HIATUS`` when the two letters
    are not one of the spec's ``diphthongs``: the spelling records two nuclei that the
    transcription may run together (Spanish ⟨país⟩ [pais], ⟨ahorrábamos⟩
    [aoraβamos]). It is ``_MERGE`` when they are, across a silent letter: the pair can
    be one nucleus (⟨desahucio⟩ is de-sahu-cio), and the transcription decides. The
    key is the index of the syllable after the boundary.
    """
    diphthongs = {d.lower() for d in rules.diphthongs}
    judge = _judge_for(spec)
    graphemes = (spec.graphemes or {}) if spec is not None else {}
    contacts: Dict[int, str] = {}
    for i in range(1, len(syllables)):
        before, after = syllables[i - 1], syllables[i]
        if not before or not is_basic_vowel_letter(before[-1]):
            continue
        j = 0
        while j < len(after) and not is_basic_vowel_letter(after[j]):
            j += 1
        if j == len(after):
            continue
        if j and (judge is None or not all(
                g in graphemes and not any(graphemes[g])
                for g in judge.graphemes_of(lower_str(after[:j], spec.code)))):
            continue
        if (before[-1] + after[j]).lower() not in diphthongs:
            contacts[i] = _HIATUS
        elif j:
            contacts[i] = _MERGE
    return contacts


def _split_first_nucleus(syll: str) -> Optional[Tuple[str, str]]:
    """*syll* cut after its first syllabic vowel, when another one follows.

    The onset and the first vowel, with its diacritics and length mark, stay
    on the left. The next vowel and the rest of the syllable go to the right.
    ``None`` when the nucleus has one syllabic vowel only: a vowel with a
    non-syllabic diacritic (Spanish [ai̯]) is a glide.
    """
    i = 0
    while i < len(syll) and not _is_vowel_char(syll[i]):
        i += 1
    if i == len(syll):
        return None
    i += 1
    while i < len(syll) and (unicodedata.combining(syll[i])
                             or syll[i] in _LENGTH_MARKS):
        if syll[i] in _NON_SYLLABIC:
            return None
        i += 1
    if i == len(syll) or not _is_vowel_char(syll[i]):
        return None
    if i + 1 < len(syll) and syll[i + 1] in _NON_SYLLABIC:
        return None
    return syll[:i], syll[i:]


def _one_nucleus(written: str, head: str, tail: str, rules: StressRules) -> bool:
    """Whether the cut divides an entry of ``ipa_diphthongs`` whose first half is not the last letter of *written*.

    Dutch *officiële* [ɔfiˈʃeilə] has one nucleus for ⟨ië⟩. Italian *trofia* has two.
    """
    return any(head.endswith(d[:i]) and tail.startswith(d[i:]) and written[-1:].lower() != d[0]
               for d in rules.ipa_diphthongs or () for i in range(1, len(d)))


def _align_written_syllables(
    syllables: Sequence[str],
    ipa_sylls: Sequence[str],
    rules: StressRules,
    spec: Optional[LanguageSpec],
) -> Optional[Tuple[List[str], List[int]]]:
    """Map each written syllable onto the IPA syllable that holds its nucleus.

    The stress index counts written syllables, so a shorter transcription needs to
    know where it has fewer. Where two written vowels are in contact
    (:func:`_written_vowel_contacts`), the spelling says it. The walk goes through both
    divisions in step. At a hiatus, the IPA syllable is cut after its first syllabic
    vowel when the transcription ran the vowels together (Spanish [pais] is pa-is). At
    a merge, the next written syllable maps onto the same IPA syllable when it holds
    both vowels. At any other boundary, the walk moves to the next IPA syllable.

    Returns the IPA syllables, cut where needed, and the IPA index of each written
    syllable. Returns ``None`` when the walk does not use up the transcription exactly,
    or no contact accounts for the difference (elision, glide formation): the caller
    then keeps its own anchoring.
    """
    contacts = _written_vowel_contacts(syllables, rules, spec)
    if not contacts:
        return None
    out: List[str] = []
    slots = [0]
    pending = ipa_sylls[0]
    j = 0
    for k in range(1, len(syllables)):
        kind = contacts.get(k)
        cut = _split_first_nucleus(pending) if kind else None
        if kind == _HIATUS and cut is not None and _one_nucleus(syllables[k - 1], *cut, rules):
            cut = None
        if kind == _MERGE and cut is not None:
            slots.append(len(out))
            continue
        if kind == _MERGE or cut is None:
            j += 1
            if j == len(ipa_sylls):
                return None
            out.append(pending)
            pending = ipa_sylls[j]
        else:
            out.append(cut[0])
            pending = cut[1]
        slots.append(len(out))
    if j != len(ipa_sylls) - 1:
        return None
    out.append(pending)
    return out, slots


def _glide_anchored_index(
    syllables: Optional[Sequence[str]],
    ipa_sylls: Sequence[str],
    stress_index: int,
    rules: StressRules,
) -> Optional[int]:
    """The IPA syllable that the stress lands on when glide formation alone explains a
    shorter transcription.

    End-anchoring assumes that every lost syllable stands before the stress. Glide
    formation breaks that, because its merge can stand after the stressed syllable:
    Occitan ⟨Califòrnia⟩ is ca-li-fò-rni-a, and ka-li-fɔɾ-njɔ in the transcription, so
    end-anchoring moves the mark onto the /i/ and gives the wrong stressed vowel.

    The sites that the transcription shows as merged (:func:`_merged_sites`) must account
    for the missing syllables. The final syllable may be missing too. It is when the
    transcription ends in a consonant, Alentejo ⟨caíque⟩ [kɐˈik] and ⟨genuíno⟩ [ʒɨˈnwin],
    or when its last syllable opens with a vowel and the last written one does not:
    ⟨saúde⟩ [sɐˈy]. If they do not, all the merge sites are counted. Otherwise the loss has
    another cause, and the caller keeps the end-anchored default. ⟨sciéncia⟩ needs the count
    and not the accent: its site sci|én is before the stressed ⟨én⟩, so the index
    shifts down by one and the mark stays on [e].
    """
    if syllables is None or not ipa_sylls:
        return None
    if not 0 <= stress_index < len(syllables):
        return None
    marked = set(rules.marked_vowels)
    if not marked or not any(ch in marked for ch in syllables[stress_index]):
        # Only a WRITTEN ACCENT names its own syllable in the spelling. Every
        # other rule in `detect_stress` reads an ENDING, so its index is
        # end-relative already and the end-anchored default is what it means.
        # This guard is also what keeps a silent digraph out: Portuguese
        # ⟨segue⟩ divides se-gu-e, the ⟨u⟩ of ⟨gu⟩ is not a nucleus at all,
        # and the site read off it is an artefact. ⟨segue⟩ carries no accent,
        # so it never reaches the count below.
        return None
    sites = _merged_sites(syllables, ipa_sylls)
    lost = len(syllables) - len(sites) - len(ipa_sylls)
    if lost and (lost != 1 or stress_index == len(syllables) - 1 or not (
            not _ends_in_vowel("".join(ipa_sylls))
            or _is_vowel_char(ipa_sylls[-1][0]) and not is_basic_vowel_letter(syllables[-1][0]))):
        sites = _hiatus_merge_sites(syllables)
        if len(syllables) - len(sites) != len(ipa_sylls):
            return None
    shifted = stress_index - sum(1 for site in sites if site <= stress_index)
    if not 0 <= shifted < len(ipa_sylls):
        return None
    return shifted


def _merged_sites(syllables: Sequence[str],
                  ipa_sylls: Sequence[str]) -> List[int]:
    """The sites of :func:`_hiatus_merge_sites` that the transcription merged.

    A site whose second vowel still opens an IPA syllable did not merge:
    ⟨violência⟩ is vi-o-lên-ci-a, and viu-lẽ-sjɐ divides vi-u-lẽ-sjɐ, so the
    site i|o keeps its hiatus and the site i|a is a glide. A glide inside the
    syllable before it shows a merge too: ⟨possuía⟩ is pos-su-í-a, and pu-swi-ɐ
    merged u|í and not í|a.
    """
    merged: List[int] = []
    glided = -1
    for site in _hiatus_merge_sites(syllables):
        slot = site - len(merged)
        inner = (0 < slot <= len(ipa_sylls) and slot - 1 != glided
                 and sum(map(is_basic_vowel_letter, syllables[site - 1])) == 1
                 and _inner_glide(ipa_sylls[slot - 1]))
        if inner or slot >= len(ipa_sylls) or not (
                _is_vowel_char(ipa_sylls[slot][0]) or ipa_sylls[slot][0] in _GLIDES):
            merged.append(site)
            glided = slot - 1
    return merged


def _inner_glide(syll: str) -> bool:
    """Whether *syll* holds a glide between its onset and its vowel."""
    return any(syll[i] in _GLIDES and _is_vowel_char(syll[i + 1])
               for i in range(1, len(syll) - 1))


def _lost_after_stress(
    ipa: str,
    syllables: Sequence[str],
    ipa_sylls: Sequence[str],
    stress_index: int,
) -> bool:
    """Whether a shorter consonant-final *ipa* lost its syllables after the
    stress, so that the stress index still counts from the start.

    The answer is no when written vowels that the transcription merged account
    for every missing syllable and none of them stands after the stress:
    dis-tri-bu-i-do-ras has one such site and [d͡ʒistɾibujdoɾɐs] has one syllable
    less, so the loss is before the stress. A site whose second vowel still
    opens a syllable did not merge: Catalan ⟨redueixin⟩ keeps the hiatus in
    [rəðuəʃjn], Alentejo ⟨teatro⟩ keeps it in [tɨatɾ], and Alentejo ⟨havaiano⟩
    keeps two syllables in [ɐvajan], with [j] as the onset of the second.
    """
    if _ends_in_vowel(ipa):
        return False
    merged = _merged_sites(syllables, ipa_sylls)
    return (len(syllables) - len(merged) != len(ipa_sylls)
            or any(site > stress_index for site in merged))


def _glide_to_diphthong(
    syllables: Sequence[str],
    ipa_sylls: List[str],
    stress_index: int,
    rules: StressRules,
) -> List[str]:
    """*ipa_sylls* with the glide of a written diphthong moved back into the syllable
    before the stress, under ``rules.tonic_after_diphthong``.

    The IPA division puts a glide in the onset of the next vowel, so [bajukɐ] is
    ba-ju-kɐ and the mark splits the diphthong: [baˈjukɐ]. The spelling says that the
    stressed vowel is a syllable of its own (baiuca is bai-u-ca; Acordo Ortográfico
    1990, Base X, 4.º), so the mark goes after the glide: [bajˈukɐ]. The move happens
    only when both divisions have the same number of syllables, the stressed written
    syllable starts with a declared vowel letter, the written syllable before it ends in
    one of the spec's ``diphthongs``, and the stressed IPA syllable starts with an
    oral glide before a vowel, after a syllable that ends in a vowel.
    """
    letters = rules.tonic_after_diphthong
    if not letters or len(ipa_sylls) != len(syllables):
        return ipa_sylls
    i = stress_index if stress_index >= 0 else len(syllables) + stress_index
    if not 1 <= i < len(syllables):
        return ipa_sylls
    stressed = unicodedata.normalize("NFC", syllables[i]).lower()
    before = unicodedata.normalize("NFC", syllables[i - 1]).lower()
    if not stressed or stressed[0] not in letters:
        return ipa_sylls
    if not any(len(d) > 1 and before.endswith(d.lower())
               for d in rules.diphthongs):
        return ipa_sylls
    head, prev = ipa_sylls[i], ipa_sylls[i - 1]
    if (len(head) < 2 or head[0] not in "jw" or not _is_vowel_char(head[1])
            or not prev or not _is_vowel_char(prev[-1])):
        return ipa_sylls
    out = list(ipa_sylls)
    out[i - 1] = prev + head[0]
    out[i] = head[1:]
    return out


def apply_stress_mark(
    ipa: str,
    rules: StressRules,
    stress_index: int,
    syllables: Optional[Sequence[str]] = None,
    ipa_syllables: Optional[Sequence[str]] = None,
    mark: Optional[str] = None,
    secondary_indices: Sequence[int] = (),
    spec: Optional[LanguageSpec] = None,
) -> str:
    """Insert ``rules.stress_mark`` before the stressed syllable of *ipa*.

    *mark* replaces ``rules.stress_mark`` when given (the accent-2 caller passes
    ``rules.accent2_mark``). A non-negative *stress_index* counts orthographic syllables
    (*syllables* is needed) and becomes an end-anchored offset, which holds when the IPA
    has another syllable count. A negative one is the end-anchored offset.

    *secondary_indices* count like *stress_index* and each gets ``ˌ``. One on the
    main-stress syllable is dropped. A quantity-sensitive caller passes back its own
    division as *ipa_syllables*, because the naive :func:`syllabify` cuts ``saːliq`` as
    ``sa|ːliq`` and puts the mark inside the long vowel. *spec* tells which letters are
    silent, so a hiatus written across one (Spanish ⟨ahí⟩) can divide the transcription.
    A marked transcription is returned unchanged.
    """
    _mark = mark or rules.stress_mark
    if _mark in ipa or rules.stress_mark in ipa:
        return ipa
    # The spec's diphthongs split the IPA too, not just the spelling: without
    # them a vowel run is one nucleus, so a HIATUS merges and the mark lands a
    # syllable early (⟨coelho⟩ /kuɐʎu/ → ˈkuɐʎu instead of kuˈɐʎu). A language
    # whose diphthongs are written with glides (Portuguese /aj aw/) therefore
    # leaves only true hiatus as a two-vowel run, and it must split: such a
    # spec declares ``ipa_diphthongs`` so its orthographic ⟨ui⟩ entry does not
    # merge the IPA [ui] of ⟨proíbe⟩ (see syllabify_for_mark).
    ipa_sylls = (list(ipa_syllables) if ipa_syllables
                 else syllabify_for_mark(ipa, rules))
    if not ipa_sylls:
        return ipa
    if syllables is not None:
        ipa_sylls = _glide_to_diphthong(syllables, ipa_sylls, stress_index,
                                        rules)
    aligned = (_align_written_syllables(syllables, ipa_sylls, rules, spec)
               if syllables is not None and len(ipa_sylls) < len(syllables)
               and -len(syllables) <= stress_index < len(syllables)
               else None)
    if aligned is not None:
        # The transcription has fewer syllables than the spelling, and the
        # spelling shows where: two written vowels in contact. The anchorings
        # below would guess the place instead, and a merge on the other side
        # of the stress (⟨ahorrábamos⟩ [aoraβamos]) moves the mark.
        ipa_sylls, slots = aligned
        main = slots[stress_index]
        marked = {main}
        for sec in secondary_indices:
            if 0 <= sec < len(slots) and slots[sec] not in marked:
                marked.add(slots[sec])
                ipa_sylls[slots[sec]] = _prefix_mark(ipa_sylls[slots[sec]],
                                                     SECONDARY_MARK)
        ipa_sylls[main] = _prefix_mark(ipa_sylls[main], _mark)
        return "".join(ipa_sylls)

    if stress_index < 0:
        offset_from_end = -stress_index
    else:
        n_orth = len(syllables) if syllables is not None else len(ipa_sylls)
        overflow = len(ipa_sylls) - n_orth
        if overflow > 0:
            # The IPA has MORE syllables than the orthography. Two very
            # different causes share these counts:
            #
            # * the orthographic syllabifier UNDERCOUNTED a vowel
            #   sequence (Spanish ``ayer`` → 1 orth syllable, IPA
            #   a-ʝeɾ) — end-anchoring below still lands right, because
            #   ``detect_stress`` computed its index over the same
            #   undercounted syllables;
            # * an allophone rule EPENTHESIZED a nucleus (Irish
            #   svarabhakti, ``gorm`` → ɡɔ-ɾˠəmˠ) — end-anchoring
            #   lands one syllable LATE, on the epenthetic vowel.
            #
            # The discriminator is the nucleus itself: anaptyctic vowels
            # are reduced (ə — the cross-linguistic epenthesis default),
            # while an undercounted written sequence splits into FULL
            # vowels. Fold excess non-initial ə-nucleus syllables back
            # into the preceding syllable for COUNTING, then end-anchor
            # as before. A word-final OPEN ə syllable is normally a real
            # written vowel (Catalan ``casa`` → ka-zə, Irish ``-cha`` →
            # xə) and is left alone; a word-final CLOSED one is the
            # classic anaptyxis site (Irish ``gorm`` → ɡɔ-ɾˠəmˠ) and
            # merges. When there is no overflow this is dead code, so
            # languages whose ə is a real written vowel are untouched.
            def _epenthetic(syll: str, final: bool) -> bool:
                if [c for c in syll if _is_vowel_char(c)] != ["ə"]:
                    return False
                return not (final and syll.endswith("ə"))

            merged: List[str] = [ipa_sylls[0]]
            for i, syll in enumerate(ipa_sylls[1:], start=1):
                if overflow > 0 and _epenthetic(
                        syll, final=i == len(ipa_sylls) - 1):
                    merged[-1] += syll
                    overflow -= 1
                else:
                    merged.append(syll)
            ipa_sylls = merged
        elif (overflow < 0
              and (_glide_anchored_index(
                       syllables, ipa_sylls, stress_index, rules) is not None
                   or stress_index <= len(ipa_sylls) - 1
                   and _lost_after_stress(
                       ipa, syllables, ipa_sylls, stress_index))):
            # The IPA has FEWER syllables than the orthography, the
            # start-anchored stress index still points inside it, AND the
            # transcription ends in a consonant while the spelling ended in a
            # vowel — the signature of word-final vowel APOCOPE (Alentejo
            # ⟨fazendo⟩ → [fɐˈzẽd]). The apocope rule only ever deletes
            # UNSTRESSED final vowels, so the stressed nucleus is untouched and
            # keeps its start-anchored index; end-anchoring would drag the mark
            # forward onto an earlier syllable (ˈfɐzẽd). The consonant-final
            # guard is what separates a real trailing deletion from an
            # orthographic OVER-count of a digraph (⟨linya⟩ → [ˈliɲa], IPA
            # still vowel-final): the latter falls through to end-anchoring,
            # which lands correctly. A loss BEFORE the stress (initial/medial
            # syncope) overshoots the end and also falls through, and so does
            # a loss the spelling places before the stress: the division
            # dis-tri-bu-i-do-ras counts a syllable that the transcription
            # writes with a glide (see `_lost_after_stress`).
            #
            # The second licensed cause is glide formation, which merges two
            # written syllables into one and can do it AFTER the stress, or on
            # both sides of it (⟨geociência⟩ → [ʒjuˈsjẽsjɐ]), where the written
            # index is past the end of the transcription. There
            # the index is not the start-anchored one but the one
            # `_glide_anchored_index` counts, and the transcription is
            # vowel-final, which is what the apocope guard above refuses.
            glide_index = _glide_anchored_index(
                syllables, ipa_sylls, stress_index, rules)
            target_index = (stress_index if glide_index is None
                            else glide_index)
            for sec in secondary_indices:
                if 0 <= sec < len(ipa_sylls) and sec != target_index:
                    ipa_sylls[sec] = _prefix_mark(ipa_sylls[sec],
                                                  SECONDARY_MARK)
            ipa_sylls[target_index] = _prefix_mark(
                ipa_sylls[target_index], _mark)
            return "".join(ipa_sylls)
        offset_from_end = max(1, n_orth - stress_index)

    def _target(index: int) -> int:
        """The IPA-syllable slot *index* lands on, by the same anchoring the
        main stress used — so the two levels can never disagree about where a
        syllable is."""
        if index < 0:
            return max(0, len(ipa_sylls) + index)
        n = len(syllables) if syllables is not None else len(ipa_sylls)
        return max(0, len(ipa_sylls) - max(1, n - index))

    target = max(0, len(ipa_sylls) - offset_from_end)
    marked = {target}
    for sec in secondary_indices:
        sec_target = _target(sec)
        if sec_target not in marked:
            marked.add(sec_target)
            ipa_sylls[sec_target] = _prefix_mark(ipa_sylls[sec_target],
                                                 SECONDARY_MARK)
    ipa_sylls[target] = _prefix_mark(ipa_sylls[target], _mark)
    return "".join(ipa_sylls)


# ═══════════════════════════════════════════════════════════════════════════
# Quantity-sensitive stress — placement by syllable weight
# ═══════════════════════════════════════════════════════════════════════════
#
# The systems above are end-anchored: an orthographic ending picks the
# stressed syllable. Arabic and Latin do not work that way. Their stress is
# *quantity-sensitive* — it falls on a syllable because that syllable is
# HEAVY, and weight is a property of the transcription (a long vowel, a coda),
# not of the spelling. No ending table can express it.
#
# The catch is that weight depends on where a syllable ends, so the syllable
# division has to be right. The bundled `syllabify` maximises the onset (as far
# as the language licenses one), which for a language whose onsets are legally
# complex still hands medial consonants forward and leaves the
# previous syllable with no coda: `mudarris` comes out `mu-da-rris`, its penult
# is light, and the stress lands on the antepenult. The correct division obeys
# the language's onset limit — Arabic takes exactly one consonant as an onset,
# so it is `mu-dar-ris`, the penult is heavy, and the stress lands there:
# `muˈdarris`. Weight-based stress therefore ships its own syllabifier.

#: Length mark; a nucleus carrying it is long.
_LENGTH = "ː"

#: Glide letters. After a vowel letter in one atom, a glide is the second half
#: of a diphthong (``aj``, ``aw``), unless a vowel follows it as its nucleus.
_OFFGLIDES = frozenset("jwɥɰ")

LIGHT, HEAVY, SUPERHEAVY = "light", "heavy", "superheavy"


#: Affricates written as two symbols. An affricate is ONE consonant — it is a
#: single stop-fricative contour, not a cluster — so a coda ``dz``/``dʒ`` must
#: count once when weighing a syllable, and must never be split across a
#: syllable boundary. This is a closed, cross-linguistic list (the IPA's
#: affricate series), not a per-language table: no language weighs ``t͡ʃ`` as
#: two consonants. Both spellings are listed: the tie bar is a combining mark
#: and binds only to the ``t``, so ``t͡ʃ`` needs its own entry to be one segment.
_BARE_AFFRICATES = (
    "tʃ", "dʒ", "tɕ", "dʑ", "ts", "dz", "ʈʂ", "ɖʐ", "pf", "tɬ", "dɮ", "kx",
)
_TIE = "\u0361"
_AFFRICATES: Sequence[str] = tuple(
    a[0] + _TIE + a[1:] for a in _BARE_AFFRICATES
) + _BARE_AFFRICATES

#: Affricates as they reach the stress marker, where a boundary drawn inside
#: one would cut a phoneme in half. Two things the weight tables never see
#: appear in a transcription: an affricate can be LENGTHENED on its stop
#: (Italian ⟨Acceglio⟩ /atːʃeʎʎo/), and it carries the secondary articulations
#: any consonant carries — ejective, aspirated, palatalized, labialized
#: (Georgian ⟨წ⟩ /tsʼ/, ⟨ც⟩ /tsʰ/, Russian ⟨ць⟩ /tsʲ/). Each writes its mark
#: inside the two-symbol sequence. The
#: two remaining post-alveolar shapes are listed for the same reason: Polish
#: ⟨dż⟩ is one affricate whether a spec writes it /ɖʐ/ or /dʐ/. A diacritic
#: below the fricative part marks the place of articulation, as in the Basque
#: apical and laminal affricates /ts̺/ and /ts̻/, and it stays inside the segment.
_MARK_ATOMS: Sequence[str] = tuple(sorted(
    {stop + length + tie + base[1:] + place + release
     for base in tuple(_BARE_AFFRICATES) + ("dʐ", "tʂ")
     for stop in (base[0],)
     for length in ("", "ː")
     for tie in ("", _TIE)
     for place in ("", "\u033a", "\u033b")
     for release in ("", "ʼ", "ʰ", "ʲ", "ʷ")},
    key=len, reverse=True))


def _is_vowel_segment(seg: str) -> bool:
    """Whether a segment is a vocoid — decided by its BASE character.

    ``segment_ipa`` glues a base to its trailing modifiers, so the length mark
    of ``aː`` and the pharyngealization of ``tˤ`` never stand alone.
    """
    return bool(seg) and is_ipa_vowel(seg[0])


def syllabify_ipa(
    ipa: str,
    max_onset: int = 1,
    atoms: Sequence[str] = (),
) -> List[str]:
    """Split an IPA word into syllables, dividing clusters by *max_onset*.

    Each maximal vowel run is a nucleus. A cluster between two nuclei is divided so that
    the next syllable takes at most *max_onset* consonants, and the rest close the
    syllable before. Unlike :func:`syllabify`, the boundaries are phonological, because
    weight depends on them. The division is over segments: a base plus its trailing
    modifiers (``tˤ``, ``aː``, ``kʰ``) is one consonant, and so is a declared
    multi-character *atom* (an affricate such as ``ts``). Counting an affricate as two
    consonants would split it across a syllable boundary.
    """
    if not ipa:
        return []

    segs = segment_ipa(ipa, tuple(atoms) + tuple(_AFFRICATES))

    # Nucleus spans (in SEGMENTS): maximal runs of vocoids. A length mark rides
    # on the vowel it lengthens, so it is already inside its segment.
    nuclei: List[List[int]] = []
    i = 0
    while i < len(segs):
        if _is_vowel_segment(segs[i]):
            start = i
            while i < len(segs) and _is_vowel_segment(segs[i]):
                i += 1
            nuclei.append([start, i])
        else:
            i += 1

    if not nuclei:
        return [ipa]

    syllables: List[str] = []
    for n, (start, end) in enumerate(nuclei):
        if n == 0:
            onset_start = 0  # everything before the first nucleus is its onset
        else:
            prev_end = nuclei[n - 1][1]
            cluster = start - prev_end
            # The following syllable takes at most max_onset consonants; the
            # rest stay behind as the previous syllable's coda.
            onset_start = start - min(max_onset, cluster)

        if n + 1 < len(nuclei):
            nxt_start = nuclei[n + 1][0]
            cluster = nxt_start - end
            coda_end = nxt_start - min(max_onset, cluster)
        else:
            coda_end = len(segs)  # trailing consonants close the last syllable

        syllables.append("".join(segs[onset_start:coda_end]))

    return syllables


def _holds_diphthong(segment: str) -> bool:
    """Whether one segment holds a vowel letter followed by a second vowel
    letter, or by a glide letter that no vowel letter follows."""
    letters = [c for c in segment if not unicodedata.combining(c)]
    vowel = [is_ipa_vowel(c) or is_vowel_phone(c) for c in letters]
    vowel.append(False)
    return any(vowel[i] and (vowel[i + 1] or (c in _OFFGLIDES and not vowel[i + 2]))
               for i, c in enumerate(letters[1:]))


def syllable_weight(syllable: str, atoms: Sequence[str] = ()) -> str:
    """Classify one IPA syllable as ``light``, ``heavy`` or ``superheavy``.

    Light is a short open vowel (CV). Heavy is a long vowel (CVː) or a short vowel with
    one coda (CVC). Superheavy is a long vowel with a coda (CVːC) or a short vowel with
    two codas.

    The coda counts in segments, not characters. ``latˤ`` is CVC and heavy, because
    ``tˤ`` is one pharyngealized consonant. ``lidz`` is CVC when ``dz`` is a declared
    affricate atom. Counting characters made both superheavy and pulled the stress onto
    them.
    """
    segs = segment_ipa(syllable, tuple(atoms) + tuple(_AFFRICATES))
    start = next((i for i, s in enumerate(segs) if _is_vowel_segment(s)), None)
    if start is None:
        return LIGHT  # no nucleus — nothing to weigh

    end = start
    while end < len(segs) and _is_vowel_segment(segs[end]):
        end += 1

    nucleus = segs[start:end]
    coda = segs[end:]

    # A long vowel or a diphthong is a branching (heavy) nucleus. A diphthong
    # the spec declares as one atom is one segment that holds a vowel letter
    # and, next to it, a second vowel letter (``ai``, ``œʏ``) or a glide letter
    # with no vowel after it (``aj``, ``aw``). The vowel table also lists the
    # combining tilde and the non-syllabic mark, which are not vowel letters
    # of their own, and it leaves out ``ʏ``, which the feature table holds.
    long_vowel = (any(_LENGTH in s for s in nucleus) or len(nucleus) > 1
                  or any(_holds_diphthong(s) for s in nucleus))

    if long_vowel and coda:
        return SUPERHEAVY
    if len(coda) >= 2:
        return SUPERHEAVY
    if long_vowel or coda:
        return HEAVY
    return LIGHT


def detect_stress_by_weight(
    ipa: str,
    rules: StressRules,
    atoms: Sequence[str] = (),
) -> int:
    """Locate the stressed syllable of *ipa* by weight. Returns an end-anchored
    index (``-1`` final, ``-2`` penult, …), ready for :func:`apply_stress_mark`.

    The cascade (Ryding 2005, § 2.3; Watson 2002, ch. 3): a superheavy final syllable
    takes the stress (``kiˈtaːb``) unless
    :attr:`~StressRules.superheavy_final_attracts` is unset. Otherwise a heavy penult
    takes it (``muˈdarris``). Otherwise the default position applies (the antepenult
    for Arabic: ``ˈmadrasa``). A word with fewer syllables than the default reaches for
    takes its first syllable.
    """
    syllables = syllabify_ipa(ipa, rules.max_onset, atoms)
    n = len(syllables)
    if n <= 1:
        return -1

    if (rules.superheavy_final_attracts
            and syllable_weight(syllables[-1], atoms) == SUPERHEAVY):
        return -1

    if n >= 2 and syllable_weight(syllables[-2], atoms) in (HEAVY, SUPERHEAVY):
        return -2

    default = rules.default_position
    if default < 0:
        return default if n >= -default else -n
    return -n  # a positive default counts from the start: the first syllable


# ═══════════════════════════════════════════════════════════════════════════
# Iambic length — the accent MARK and the LONG nucleus can be different facts
# ═══════════════════════════════════════════════════════════════════════════
#
# Some languages accent an end-anchored syllable for the purposes of the
# written accent, but the vowel that is actually pronounced longer follows a
# separate, weight-alternating footing rule. Carib is the case this was
# written for (Courtz 2008, *A Carib Grammar and Dictionary*, §2.3.1-2.3.2,
# §2.4.1 — Eastern Surinamese Carib, a description the author states
# explicitly differs from Hoff 1968's Western Surinamese Carib stress
# system): feet are built from the first syllable, whose own WEIGHT decides
# whether the alternation starts on it or skips it — a heavy (diphthong/coda)
# first syllable is itself a foot head, a light one is not, and every other
# syllable after that is a foot head in turn. The word-final syllable is
# never a foot head (Courtz 2008 §2.3.2). Only a foot head that is itself
# light gets the extra length: a syllable already closed or diphthongal
# carries its own weight and is not further lengthened.

def iambic_length_positions(
    ipa_syllables: Sequence[str],
    atoms: Sequence[str] = (),
) -> frozenset:
    """The 0-based indices of *ipa_syllables* whose nucleus should lengthen.

    Empty for a word of fewer than three syllables — the footing needs a
    first syllable, an internal foot head and a final syllable to distinguish
    the two roles (Courtz 2008 §2.3.2 states the rule only for "words of
    more than two syllables").
    """
    n = len(ipa_syllables)
    if n < 3:
        return frozenset()
    first_heavy = syllable_weight(ipa_syllables[0], atoms) != LIGHT
    candidates = range(0, n - 1, 2) if first_heavy else range(1, n - 1, 2)
    return frozenset(
        i for i in candidates
        if syllable_weight(ipa_syllables[i], atoms) == LIGHT
    )


def _lengthen_nucleus(syllable: str, atoms: Sequence[str] = ()) -> str:
    """*syllable* with a length mark written after its (short) nucleus."""
    segs = segment_ipa(syllable, tuple(atoms) + tuple(_AFFRICATES))
    for i, seg in enumerate(segs):
        if _is_vowel_segment(seg):
            segs[i] = seg + _LENGTH
            break
    return "".join(segs)


def apply_iambic_length(
    ipa: str,
    rules: "StressRules",
    atoms: Sequence[str] = (),
) -> str:
    """Lengthen the foot-head nuclei of *ipa* per :attr:`StressRules.iambic_length`.

    No-op unless the spec opted in, and a no-op word already carrying a
    length mark is returned unchanged (a forced/lexicon reading has already
    stated its own vowel length and is not re-derived). Runs on the bare
    phoneme string, BEFORE the stress mark is written, so it never moves it.
    """
    if not rules.iambic_length or not ipa or _LENGTH in ipa:
        return ipa
    ipa_sylls = syllabify_ipa(ipa, rules.max_onset, atoms)
    idxs = iambic_length_positions(ipa_sylls, atoms)
    if not idxs:
        return ipa
    for i in idxs:
        ipa_sylls[i] = _lengthen_nucleus(ipa_sylls[i], atoms)
    return "".join(ipa_sylls)
