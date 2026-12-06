"""``G2P.sentence_lattice``: the words of an utterance in order, with the
phrase and utterance position of each word."""
import unicodedata

import pytest

from orthography2ipa import G2P, Position
from orthography2ipa.sentence import span_position


_CORPUS = [
    ("pt", "olá mundo bonito"),
    ("pt", "o gato preto, e o cão."),
    ("es-ES", "la casa grande"),
    ("fr", "les amis sont ici"),
    ("en-GB", "the quick brown fox"),
    ("ar", "الكتاب الجديد والقلم"),
]


@pytest.mark.parametrize("lang,text", _CORPUS)
def test_sentence_lattice_ipa_matches_default_when_no_crossword(lang, text):
    """``sentence_lattice`` is a pure read: its per-word IPA join matches the
    default transcription for specs with no sandhi rules."""
    g = G2P(lang)
    sl = g.sentence_lattice(text)
    if not g.spec.sandhi_rules:  # sandhi would legitimately diverge the join
        assert sl.ipa == g.transcribe(text)


# ─── phrase / utterance position ────────────────────────────────────────────

def test_phrase_and_utterance_positions():
    g = G2P("pt")
    sl = g.sentence_lattice("um dois, tres quatro cinco, seis")
    phrase = [w.phrase_position for w in sl]
    utt = [w.utterance_position for w in sl]
    # Phrases: [um dois] [tres quatro cinco] [seis]
    assert phrase == [
        Position.INITIAL, Position.FINAL,          # um dois
        Position.INITIAL, Position.MEDIAL, Position.FINAL,  # tres quatro cinco
        Position.SOLE,                             # seis
    ]
    # Utterance span over all six words.
    assert utt[0] == Position.INITIAL
    assert utt[-1] == Position.FINAL
    assert all(p == Position.MEDIAL for p in utt[1:-1])


def test_single_word_is_sole():
    sl = G2P("pt").sentence_lattice("olá")
    assert len(sl) == 1
    assert sl[0].phrase_position == Position.SOLE
    assert sl[0].utterance_position == Position.SOLE
    assert sl[0].pausal is True


def test_pausal_flag_equals_phrase_final():
    sl = G2P("pt").sentence_lattice("olá mundo, bonito")
    for w in sl:
        assert w.pausal == w.phrase_position.is_final()


def test_span_position_helper():
    assert span_position(0, 0, 1) == Position.SOLE
    assert span_position(0, 0, 3) == Position.INITIAL
    assert span_position(1, 0, 3) == Position.MEDIAL
    assert span_position(2, 0, 3) == Position.FINAL


def test_edge_slots_expose_adjacent_candidates():
    sl = G2P("pt").sentence_lattice("gato preto")
    w0, w1 = sl[0], sl[1]
    assert w0.final_slot is w0.slots[-1]
    assert w1.initial_slot is w1.slots[0]
    # A cross-word rule reaching across the boundary sees w1's onset slot.
    assert w1.initial_slot.grapheme == "p"


def test_empty_input():
    sl = G2P("pt").sentence_lattice("   ")
    assert len(sl) == 0
    assert sl.ipa == ""


def test_span_contract_nfc_span_preserved():
    """WordSlot lattice slots keep the SegmentSlot span/NFC contract."""
    text = "gato"
    sl = G2P("pt").sentence_lattice(text)
    w = sl[0]
    for s in w.slots:
        start, end = s.span
        assert unicodedata.normalize("NFC", w.surface)[start:end].lower() \
            == s.grapheme
