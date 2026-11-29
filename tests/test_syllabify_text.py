"""Interpreter.syllabify_text: the written syllables and the stressed syllable of each word."""
from orthography2ipa.cli import main
from orthography2ipa.ir.cache import interpreter


def test_pt_stress_falls_on_the_syllable_that_the_spelling_rules_give():
    # A written accent marks the stressed vowel (café, sábado); with no accent, a word in -r
    # stresses the last syllable (nascer) and a word in -o the one before it (carro, caderno).
    # The article and the conjunction carry no stress.
    text, stressed = interpreter("pt-PT").syllabify_text("O carro, nascer! café, sábado e caderno")
    assert text == "O ca.rro, nas.cer! ca.fé, sá.ba.do e ca.der.no"
    assert stressed == [-1, 0, 1, 1, 0, -1, 1]


def test_separators_digits_and_unknown_chars_stay_in_place():
    text, stressed = interpreter("pt-PT").syllabify_text("2024  ε, psst")
    assert text == "2024  ε, psst"
    assert stressed == [0]


def test_pl_stresses_the_penultimate_syllable():
    _, stressed = interpreter("pl").syllabify_text("uniwersytet gramatyka")
    assert stressed == [3, 2]


def test_the_cli_prints_the_text_then_the_stressed_syllables(capsys):
    main(["syllables", "pt-PT", "O carro"])
    assert capsys.readouterr().out == "O ca.rro\n-1 0\n"
