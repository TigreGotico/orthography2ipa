"""Italian and Portuguese write an elided clitic with its host.

Italian (Romito 2010, Enciclopedia dell'Italiano, "Elisione"): the elided
clitic and its host are one phonological word with one stress mark, written
with an apostrophe: l'astrazione [lastraˈʦjone], un'ora [uˈnora], d'essere
[ˈdesːere], senz'altro [senˈʦaltro].

Portuguese (Acordo Ortográfico de 1990, Base XVIII, pp. 18-19 of the APEL
text): the apostrophe splits a contraction in writing, d'Os Lusíadas, n'Os
Lusíadas, pel'Os Lusíadas (1º a), p. 18), d'Ele, n'Ela, pel'A, lh'O (1º b),
p. 19), and marks an elision, Sant'Ana, Nun'Álvares (1º c), p. 19). The
split 'nunca impede na leitura a combinação fonética' (p. 18): d'Os reads as
the contraction dos.

The expected IPA is written here. Before the field was set, the clitic was a
word of its own with a stress mark on a bare consonant (it-IT ``l'amico`` was
``ˈl aˈmiko``).
"""
import time

import pytest

import orthography2ipa as o2i
from orthography2ipa import G2P, Pipeline

@pytest.mark.parametrize("text, expected", [
    ("l'amico", "laˈmiko"),
    ("un'amica", "unaˈmika"),
    ("nell'aria", "neˈlːarja"),
    ("un'altra", "uˈnaltra"),
    ("senz'altro", "senˈtsaltro"),     # Romito 2010: [senˈʦaltro]
    ("l’amico", "laˈmiko"),            # U+2019
])
def test_an_italian_elision_is_one_word_with_one_stress(text, expected):
    assert o2i.transcribe(text, "it-IT") == expected


def test_dell_uomo_has_the_open_o():
    # Treccani, Vocabolario, "uomo": the headword is uòmo, and the grave
    # accent marks the open [ɔ].
    assert o2i.transcribe("dell'uomo", "it-IT") == "deˈlːwɔmo"


@pytest.mark.parametrize("tag", ["it-IT-x-toscana", "it-IT-x-roma"])
def test_an_italian_regional_spec_inherits_the_elision(tag):
    assert " " not in o2i.transcribe("l'amico", tag)


def test_an_italian_apostrophe_at_a_word_edge_is_not_an_elision():
    assert o2i.transcribe("po'", "it-IT") == o2i.transcribe("po", "it-IT")


@pytest.mark.parametrize("tag", ["pt-PT", "pt-BR"])
def test_a_portuguese_contraction_or_elision_is_one_word(tag):
    for text in ("d'Ele", "Sant'Ana", "Nun'Álvares", "pel'A", "lh'O"):
        assert " " not in o2i.transcribe(text, tag), text


def test_a_portuguese_elision_reads_like_the_spelling_without_the_mark():
    for text in ("Sant'Ana", "Nun'Álvares", "d'Ele"):
        assert o2i.transcribe(text, "pt-PT") == o2i.transcribe(
            text.replace("'", ""), "pt-PT"), text


@pytest.mark.parametrize("text, clitic", [
    ("l'home", "l"), ("d'aigua", "d"), ("s'ha", "s"), ("n'hi", "n"),
    ("m'agrada", "m"),
])
def test_a_catalan_elision_keeps_its_clitic(text, clitic):
    # Catalan already read these as one word; the clitic must stay.
    spoken = o2i.transcribe(text, "ca").lstrip("ˈ")
    assert " " not in spoken
    assert spoken.startswith(clitic)


@pytest.mark.parametrize("tag, text, expected", [
    # The contraction is an unstressed function word: European Portuguese
    # reads its ⟨o⟩ as [u], ⟨e⟩ as [ɨ] and final ⟨s⟩ as [ʃ]; Brazilian
    # Portuguese keeps [e] and [s].
    ("pt-PT", "d'Os", "duʃ"),        # = dos (1º a))
    ("pt-PT", "n'Os", "nuʃ"),        # = nos
    ("pt-PT", "pel'Os", "pɨluʃ"),    # = pelos
    ("pt-PT", "pel'A", "pɨlɐ"),      # = pela (1º b))
    ("pt-PT", "lh'O", "ʎu"),         # = lho
    ("pt-PT", "D'OS", "duʃ"),
    ("pt-PT", "d’Os", "duʃ"),        # U+2019
    ("pt-BR", "d'Os", "dus"),
    ("pt-BR", "pel'A", "pelɐ"),
])
def test_a_portuguese_split_contraction_reads_as_the_contraction(
        tag, text, expected):
    assert o2i.transcribe(text, tag) == expected
    assert o2i.transcribe(text.replace("'", "").replace("’", ""),
                          tag) == expected


def test_an_italian_elision_keeps_the_host_lexicon_entry():
    # uomo is [ˈwɔmo] with an open ⟨o⟩ (Treccani: uòmo); the rules write a close [o]. The
    # clitic's last consonant opens the host's stressed syllable.
    engine = G2P("it-IT", pipeline=Pipeline(lexicon={"uomo": "ˈwɔmo"}))
    assert engine.transcribe("l'uomo") == "ˈlwɔmo"
    assert engine.transcribe("dell'uomo") == "deˈlːwɔmo"
    assert engine.transcribe("quell'uomo") == "kweˈlːwɔmo"


def test_a_vowel_before_the_apostrophe_is_no_elided_clitic():
    # tu'A (Acordo, Base XVIII 1º b)) is tua with a capital: the part
    # before the mark keeps its vowel, so the article a after it does not
    # make the word a clitic.
    assert o2i.transcribe("tu'A", "pt-PT") == o2i.transcribe("tua", "pt-PT")
    assert "ˈ" in o2i.transcribe("tu'A", "pt-PT")


def test_a_consonant_after_the_apostrophe_is_no_host():
    # N'Djamena holds no elision: an entry for djamena does not apply.
    plain = G2P("pt-PT")
    with_entry = G2P("pt-PT", pipeline=Pipeline(lexicon={"djamena": "dʒaˈmenɐ"}))
    assert with_entry.transcribe("N'Djamena") == plain.transcribe("N'Djamena")


@pytest.mark.timeout(60)
@pytest.mark.parametrize("lang", ["fr-FR", "it-IT", "pt-PT"])
def test_many_elisions_in_one_word_take_linear_time(lang):
    # Each split looks its host up once. A recursive lookup visited 2^n
    # host chains: 20 elisions took 11 s in fr-FR.
    start = time.perf_counter()
    o2i.transcribe("l'a" * 40, lang)
    assert time.perf_counter() - start < 20


@pytest.mark.timeout(60)
@pytest.mark.parametrize("lang", ["pt-PT", "pt-BR", "ext-PT-x-barranco"])
def test_many_elisions_before_a_non_clitic_host_take_linear_time(lang):
    # ou is no clitic, so the clitic check reaches every elided host. A
    # recursive check visited 2^n host chains: 18 elisions took 12 s in pt-PT.
    word = "d'ou" * 40
    start = time.perf_counter()
    o2i.transcribe(word, lang)
    G2P(lang).transcribe_word(word)
    assert time.perf_counter() - start < 20


@pytest.mark.parametrize("word, expected", [
    ("ultima", "ˈlultima"),        # Treccani, Vocabolario, "ultimo": ùltimo
    ("anima", "ˈlanima"),          # Treccani, Vocabolario, "anima": ànima
    ("autosalone", "lawtosaˈlone"),  # auto + salone: the ⟨s⟩ starts the second element
])
def test_an_elided_article_leaves_the_reading_of_its_noun_unchanged(word, expected):
    assert G2P("it-IT").transcribe_word("l'" + word) == expected


@pytest.mark.parametrize("tag, clitic, words", [
    ("it-IT", "l'", "ultima anima isola opera albero aerosol antisemita azienda uomini"),
    ("fr-FR", "l'", "hiver eau homme arbre idée"),
    ("ca", "l'", "home aigua illa arbre"),
])
def test_a_host_reads_as_it_does_alone(tag, clitic, words):
    g2p = G2P(tag)
    for word in words.split():
        elided, alone = g2p.transcribe_word(clitic + word), g2p.transcribe_word(word)
        assert elided.replace("ˈ", "") == "l" + alone.replace("ˈ", ""), word


def test_the_stress_mark_stands_before_a_long_affricate_of_the_clitic():
    assert G2P("it-IT").transcribe_word("mezz'ora") == "meˈdːzora"  # Collins, "mezzora": [medˈdzora]


@pytest.mark.parametrize("tag, word, expected", [
    # Barbosa & Albano 2004: 228: dental plosives are affricates before [i].
    ("pt-BR", "d'escola", "d͡ʒisˈkɔlɐ"),
    ("pt-BR", "t'espera", "t͡ʃisˈpɛɾɐ"),
    ("pt-BR", "d'inverno", "d͡ʒĩˈvɛɾnu"),
    ("pt-BR", "d'água", "ˈdaɡwɐ"),
    ("pt-BR", "d'hipólito", "d͡ʒiˈpɔlitu"),
])
def test_the_clitic_consonant_has_the_value_before_the_first_sound_of_the_host(tag, word, expected):
    assert G2P(tag).transcribe_word(word) == expected


@pytest.mark.parametrize("tag, clitic, host", [("it-IT", "l'", "accento"), ("fr-FR", "l'", "homme")])
def test_an_elided_word_has_the_candidate_readings_of_its_host(tag, clitic, host):
    g2p = G2P(tag)
    hosts = [r.replace("ˈ", "") for r in g2p.word_candidates(host, k=5)]
    assert len(hosts) > 1
    assert [r.replace("ˈ", "") for r in g2p.word_candidates(clitic + host, k=5)] == ["l" + r for r in hosts]
    detailed = g2p.transcribe_detailed(clitic + host, search="beam")
    assert len(detailed.words[0].candidates) == len(g2p.transcribe_detailed(host, search="beam").words[0].candidates)


@pytest.mark.parametrize("code, word, clitic", [
    ("fr-FR", "l'h", "l"), ("fr-FR", "l'e", "l"), ("it-IT", "l'h", "l"), ("pt-BR", "d'h", "d")])
def test_a_silent_host_leaves_the_clitic_as_a_candidate(code, word, clitic):
    g2p = G2P(code)
    assert g2p.transcribe_word(word).strip("ˈ") == clitic
    assert g2p.word_candidates(word)[0] == g2p.transcribe_word(word)
