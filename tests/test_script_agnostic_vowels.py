"""Vowel-hood is decided per script by the SPEC, not by a Latin letter list.

The engine used to answer "is this grapheme a written vowel?" from a set of
Latin and Greek letters. Every vowel-conditioned position — ``INTERVOCALIC``,
``BEFORE_VOWEL``, ``AFTER_VOWEL``, the front/back vowel classes, the exact
``BEFORE_E``/``AFTER_A`` letters — and every vowel-conditioned allophone class
therefore could not fire in Devanagari, Cyrillic, Arabic, Hebrew or any other
script: a spec could declare them and they would be inert, silently, with no
error and no unmatched-rule warning.

These tests pin the fix down at the level that matters: a positional key that a
non-Latin spec declares must actually FIRE. The unit-level tests below guard the
two ways the derivation can go wrong — under-firing (back to the old bug) and
over-firing (classifying a consonant, or a whole syllable like ⟨ال⟩ → /al/, as a
vowel, which silently corrupts its neighbours' contexts).
"""
import dataclasses

import pytest

from orthography2ipa import G2P, get
from orthography2ipa.allophony import compile_allophone_rescorer
from orthography2ipa.phonetok import PhonetokTokenizer
from orthography2ipa.positional import grapheme_positions
from orthography2ipa.types import GraphemePosition, LanguageSpec
from orthography2ipa.vowels import (
    grapheme_is_vowel,
    grapheme_vowel_axis,
    is_nucleus_only,
    is_orthographic_vowel,
)
from tests.tok_best import best_ipa


def _positions(lang: str, word: str, grapheme: str):
    """Every position offered to any occurrence of *grapheme* inside *word*."""
    tok = PhonetokTokenizer(get(lang))
    seen = set()
    hit = False
    for ctx in tok.tokenize_with_context(word):
        if ctx.grapheme == grapheme:
            hit = True
            seen.update(grapheme_positions(ctx))
    if not hit:
        raise AssertionError(f"{grapheme!r} not tokenised out of {word!r}")
    return seen


# ── The bug: a vowel-conditioned position must FIRE outside Latin ──────────


@pytest.mark.parametrize("lang, word, grapheme, position", [
    # Devanagari: ⟨आ⟩/⟨ा⟩ must be recognised as vowels, so a consonant between
    # them is INTERVOCALIC. (hi declares no vowel-conditioned rule of its own —
    # its ⟨ड⟩ intervocalic entry was removed as a wrong analysis; the flap is the
    # separate nukta letter ⟨ड़⟩. What is asserted here is that the POSITION is
    # computed, which is the bug: before this, it never could be.)
    ("hi", "आडा", "ड", GraphemePosition.INTERVOCALIC),
    ("hi", "आडा", "ड", GraphemePosition.BEFORE_VOWEL),
    ("hi", "आडा", "ड", GraphemePosition.AFTER_VOWEL),
    # Cyrillic: ru declares ⟨я⟩ after_vowel → /ja/ (iotation).
    ("ru", "моя", "я", GraphemePosition.AFTER_VOWEL),
    ("ru", "мая", "я", GraphemePosition.AFTER_VOWEL),
    # Arabic: ar declares ⟨أ⟩ before_vowel → /ʔ/ and ⟨ة⟩ after_vowel → ∅.
    ("ar", "أنأى", "أ", GraphemePosition.BEFORE_VOWEL),
    ("ar", "امرأة", "أ", GraphemePosition.BEFORE_VOWEL),
    ("ar", "قناة", "ة", GraphemePosition.WORD_FINAL),
])
def test_vowel_conditioned_position_fires_in_non_latin_script(
        lang, word, grapheme, position):
    assert position in _positions(lang, word, grapheme)


def test_intervocalic_actually_changes_the_transcription():
    """Arabic ⟨ة⟩ (ta marbuta) elides after a vowel — a rule ar always declared
    and that could never fire, because Arabic letters were not vowels."""
    g2p = G2P("ar")
    # إحالة: the final ⟨ة⟩ follows a vowel and drops.
    assert not str(g2p.transcribe("إحالة")).lstrip("ˈˌ").endswith("t")
    # …and ⟨أ⟩ before a vowel is the glottal stop.
    assert str(g2p.transcribe("أنأى")).lstrip("ˈˌ").startswith("ʔ")


def test_after_vowel_actually_changes_the_transcription():
    """Russian ⟨я⟩ after a vowel is /ja/, not /a/."""
    assert "ja" in str(G2P("ru").transcribe("моя"))


# ── Non-Latin vowel letters and their front/back axis ──────────────────────


@pytest.mark.parametrize("lang, grapheme", [
    ("hi", "आ"), ("hi", "ि"), ("hi", "ौ"), ("hi", "ऋ"),   # Devanagari
    ("ru", "а"), ("ru", "ы"), ("ru", "я"),                 # Cyrillic
    ("ar", "ى"), ("ar", "ِ"),                              # Arabic
])
def test_non_latin_vowel_graphemes_are_vowels(lang, grapheme):
    spec = get(lang)
    assert grapheme_is_vowel(grapheme, spec.graphemes[grapheme])


@pytest.mark.parametrize("lang, grapheme", [
    ("hi", "क"),    # abugida consonant: /kə/ carries a vowel but is not one
    ("hi", "य"),    # bare glide /j/
    ("ru", "б"), ("ru", "й"),
    ("ar", "ال"),   # a whole syllable /al/ — not a vowel grapheme
    ("he", "ב"),
])
def test_non_latin_consonant_graphemes_are_not_vowels(lang, grapheme):
    spec = get(lang)
    assert not grapheme_is_vowel(grapheme, spec.graphemes[grapheme])


def test_front_back_axis_derives_from_the_ipa_outside_latin():
    spec = get("hi")
    assert grapheme_vowel_axis("ि", spec.graphemes["ि"]) == "front"   # /ɪ/
    assert grapheme_vowel_axis("ु", spec.graphemes["ु"]) == "back"    # /ʊ/
    # A central vowel belongs to neither axis, exactly as ⟨å⟩ does.
    assert grapheme_vowel_axis("अ", spec.graphemes["अ"]) is None      # /ə/


# ── The nucleus test the derivation rests on ──────────────────────────────


@pytest.mark.parametrize("ipa, expected", [
    ("a", True), ("aː", True), ("ɛː", True), ("ẽ", True),
    ("r̩", True),        # syllabic consonant: a nucleus
    ("ja", True),        # iotated vowel letter: on-glide + nucleus
    ("j", False),        # bare glide
    ("kə", False),       # abugida consonant + inherent vowel
    ("al", False),       # a syllable, not a vowel
    ("b", False), ("ʔ", False), ("", False),
    ("̃", False),         # a bare mark is no nucleus (Devanagari anusvāra)
])
def test_is_nucleus_only(ipa, expected):
    assert is_nucleus_only(ipa) is expected


# ── Latin and Greek must be untouched by all of the above ─────────────────


@pytest.mark.parametrize("grapheme, ipa", [
    ("y", ["i"]),      # ⟨y⟩ is not in the Latin vowel-letter set: still not one
    ("w", ["u"]),      # even when a spec maps it to a vowel
    ("r", ["r̩"]),      # Czech syllabic ⟨r⟩: a consonant letter all the same
    ("b", ["b"]),
])
def test_latin_letters_keep_the_letter_set_answer(grapheme, ipa):
    """The letter set closes the Latin inventory: a spec's IPA cannot promote a
    Latin consonant letter to a vowel (that would change existing languages)."""
    assert grapheme_is_vowel(grapheme, ipa) is is_orthographic_vowel(grapheme)


@pytest.mark.parametrize("grapheme", list("aeiouáéíóúäöüαεηιουω"))
def test_latin_and_greek_vowels_stay_vowels_without_any_ipa(grapheme):
    assert grapheme_is_vowel(grapheme, [])


def test_transliteration_symbols_are_never_vowels():
    """Buckwalter presses ASCII symbols into service (⟨>⟩ = hamza). A symbol is
    neither a letter nor a mark, so it can never be a written vowel."""
    spec = get("ar-Latn-x-buckwalt")
    for grapheme, ipa in spec.graphemes.items():
        if not grapheme[0].isalpha():
            assert not grapheme_is_vowel(grapheme, ipa), grapheme


# ── vowel_graphemes: the per-spec override for a closed-inventory letter ───
#
# The letter sets are authoritative — a spec's IPA cannot itself promote a
# Latin consonant letter to a vowel (see the tests above). But some
# orthographies really do spell a vowel with one of those closed-inventory
# consonant LETTERS — Hmong RPA ⟨w⟩ = /ɨ/, Welsh ⟨w⟩ = /ʊ, w/ — and no
# per-script hand-list can capture that without reopening ⟨w⟩/⟨y⟩/⟨r⟩ for
# every OTHER Latin-script spec too. ``vowel_graphemes`` is the escape hatch:
# a per-spec declaration, checked before the closed-inventory answer.


def test_vowel_graphemes_override_promotes_a_closed_inventory_letter():
    # Without an override, ⟨w⟩ stays a consonant letter no matter its IPA —
    # the existing, deliberate guarantee (see
    # test_latin_letters_keep_the_letter_set_answer above).
    assert not grapheme_is_vowel("w", ["ɨ"])
    # The override makes it a vowel — matched as a WHOLE grapheme, not by
    # first character.
    assert grapheme_is_vowel("w", ["ɨ"], vowel_overrides=frozenset({"w"}))
    # A different grapheme is not accidentally promoted by an unrelated
    # override.
    assert not grapheme_is_vowel("y", ["ɨ"], vowel_overrides=frozenset({"w"}))


def test_vowel_graphemes_override_axis_derives_from_the_ipa():
    # Without the override, ⟨w⟩'s axis is None (closed-inventory consonant
    # letter) regardless of its IPA.
    assert grapheme_vowel_axis("w", ["u"]) is None
    # With the override, the axis is read off the IPA the spec gives it —
    # exactly as it is for a non-Latin vowel grapheme.
    assert grapheme_vowel_axis(
        "w", ["u"], vowel_overrides=frozenset({"w"})) == "back"
    assert grapheme_vowel_axis(
        "w", ["i"], vowel_overrides=frozenset({"w"})) == "front"


def test_czech_syllabic_r_is_unaffected_by_an_unrelated_override():
    """An override for a DIFFERENT grapheme must never leak onto ⟨r⟩ —
    Czech syllabic ⟨r̩⟩ stays a consonant letter."""
    assert not grapheme_is_vowel(
        "r", ["r̩"], vowel_overrides=frozenset({"w"}))


def test_real_specs_default_to_no_vowel_grapheme_overrides():
    """Absent the field, every spec keeps exactly the previous behaviour."""
    assert get("es").vowel_graphemes == ()
    assert get("cs").vowel_graphemes == ()


def _hmong_rpa_like_spec(vowel_graphemes=()) -> LanguageSpec:
    """A minimal synthetic spec modelling the RPA tone-letter phenomenon:
    a word-final consonant LETTER (here ⟨v⟩/⟨s⟩) marks tone and is silent —
    but only once the engine recognises the preceding ⟨w⟩ as a vowel, since
    the silencing rule is keyed on ``AFTER_VOWEL``. Isolates exactly the
    mechanism ``vowel_graphemes`` fixes, independent of ``get("mww")``'s own
    (much larger) grapheme table — see
    :func:`test_mww_vowel_graphemes_override_silences_tone_letter_after_w`
    below for the same phenomenon against the real spec."""
    return LanguageSpec(
        code="x-test-rpa-tone",
        name="Test RPA-tone-letter spec",
        family="",
        script="Latn",
        graphemes={
            "t": ["t"], "k": ["k"], "s": ["s"], "w": ["ɨ"], "v": ["s"],
        },
        allophones={"t": ["t"], "k": ["k"], "s": ["s"], "ɨ": ["ɨ"]},
        positional_graphemes={
            "v": {GraphemePosition.AFTER_VOWEL: [""]},
            "s": {GraphemePosition.AFTER_VOWEL: [""]},
        },
        vowel_graphemes=tuple(vowel_graphemes),
    )


def test_vowel_graphemes_override_silences_tone_letter_after_w():
    """Without the override, ⟨w⟩ is not a vowel letter, ``AFTER_VOWEL`` never
    fires for the following tone letter, and it keeps a spurious consonant
    reading. With the override, ⟨w⟩ is a vowel letter, ``AFTER_VOWEL`` fires,
    and the tone letter goes silent — exactly the mww ⟨w⟩=/ɨ/ fix."""
    tok_without = PhonetokTokenizer(_hmong_rpa_like_spec())
    tok_with = PhonetokTokenizer(_hmong_rpa_like_spec(("w",)))

    # "tswv": ⟨t⟩⟨s⟩⟨w⟩⟨v⟩ — the final ⟨v⟩ is the tone letter.
    assert best_ipa(tok_without, "tswv").endswith("s")
    assert not best_ipa(tok_with, "tswv").endswith("s")

    # "kws": ⟨k⟩⟨w⟩⟨s⟩ — the other tone letter, same phenomenon.
    assert best_ipa(tok_without, "kws").endswith("s")
    assert not best_ipa(tok_with, "kws").endswith("s")


def test_mww_vowel_graphemes_override_silences_tone_letter_after_w():
    """The real White Hmong (RPA) spec, not a synthetic stand-in: ⟨w⟩=/ɨ/ is
    a bare rhyme, and the tone letter that follows it (⟨v⟩ in ``tswv``, ⟨s⟩
    in ``kws``) is a real tone letter in mww's own ``positional_graphemes``
    (see mww.json's notes) — ``after_vowel`` spells its Chao pitch mark
    rather than a coda consonant. Without ``vowel_graphemes``, ⟨w⟩ never
    counts as a vowel, so ``after_vowel`` never fires and the tone letter
    surfaces as a spurious consonant instead.

    The allophone-rescorer pass (``MWW_MID_UNSPELLED_*``, which strips the
    default mid tone ˧ baked onto the nucleus once a real tone letter
    supplies the actual tone) only runs through the compiled rescorer, not
    on a bare lattice-top read — see
    ``test_allophone_rules.py``'s ``_apply`` helper for the same pattern —
    so it must be passed explicitly here, exactly as every other allophone-
    rule test in this repo does."""
    spec = get("mww")
    assert spec.vowel_graphemes == ("w",)

    allo = compile_allophone_rescorer(spec.allophone_rules)
    tok_with = PhonetokTokenizer(spec)
    tok_without = PhonetokTokenizer(dataclasses.replace(spec, vowel_graphemes=()))

    tswv_with = best_ipa(tok_with, "tswv", rescorer=allo)
    tswv_without = best_ipa(tok_without, "tswv", rescorer=allo)
    assert not tswv_with.endswith("v")
    assert tswv_without.endswith("v")
    # ⟨v⟩ is not silent after a vowel: it spells the mid-rising tone ˧˦,
    # replacing (not appending to) the default mid tone ˧ the nucleus
    # would otherwise carry. Exactly one tone mark survives either way.
    assert tswv_with == "t͡ʂɨ˧˦"
    assert tswv_without == "t͡ʂɨ˧v"

    kws_with = best_ipa(tok_with, "kws", rescorer=allo)
    kws_without = best_ipa(tok_without, "kws", rescorer=allo)
    assert not kws_with.endswith("ʂ")
    assert kws_without.endswith("ʂ")
    # ⟨s⟩ after a vowel spells the low tone ˩, likewise replacing ˧.
    assert kws_with == "kɨ˩"
    assert kws_without == "kɨ˧ʂ"


def test_mww_nucleus_by_tone_letter_matrix_has_exactly_one_tone_each():
    """Every declared vowel nucleus mww can produce, crossed with all seven
    marked tone letters, must resolve through the allophone rescorer to
    the onset plus the bare nucleus plus EXACTLY the tone letter's own
    tone mark — never the default mid tone ˧ left un-stripped underneath
    it (the bake-then-strip mechanism documented on
    ``MWW_MID_UNSPELLED_*``). Expected forms are built directly from the
    spec's own grapheme/positional-grapheme tables, not read back from the
    allophone rules under test."""
    spec = get("mww")
    allo = compile_allophone_rescorer(spec.allophone_rules)
    tok = PhonetokTokenizer(spec)

    # nucleus grapheme -> bare (tone-stripped) surface, from the allophone
    # rules' own `surface` field, which is independent of the `phonemes`
    # (tone-baked) side under test.
    nucleus_surface = {r.phonemes[0].rstrip("˧"): r.surface
                        for r in spec.allophone_rules}
    nuclei = ("a", "e", "i", "o", "u", "ee", "oo", "ia", "ua", "ai", "au", "aw", "w")
    assert len(nucleus_surface) == len(nuclei)

    # tone letter -> its Chao pitch mark: unconditional for b/j/g, the
    # `after_vowel` positional candidate for s/m/v/d.
    tone_of_letter = {"b": "˥", "j": "˥˧", "g": "˧˩̤"}
    for letter in ("s", "m", "v", "d"):
        tone_of_letter[letter] = \
            spec.positional_graphemes[letter][GraphemePosition.AFTER_VOWEL][0]

    for nucleus_grapheme in nuclei:
        bare = nucleus_surface[spec.graphemes[nucleus_grapheme][0].rstrip("˧")]
        for letter, tone in tone_of_letter.items():
            word = "ts" + nucleus_grapheme + letter
            expected = "t͡ʂ" + bare + tone
            out = best_ipa(tok, word, rescorer=allo)
            assert out == expected, f"{word} -> {out!r}, want {expected!r}"
