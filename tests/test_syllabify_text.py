"""Interpreter.syllabify_text: the written syllables and the stressed syllable of each word."""
from orthography2ipa.cli import main
from orthography2ipa.ir.cache import interpreter


def test_pt_stress_falls_on_the_syllable_that_the_spelling_rules_give():
    # A written accent marks the stressed vowel (café, sábado); with no accent, a word in -r
    # stresses the last syllable (nascer) and a word in -o the one before it (carro, caderno).
    # The article and the conjunction carry no stress.
    text, stressed = interpreter("pt-PT").syllabify_text("O carro, nascer! café, sábado e caderno")
    assert text == "O car.ro, nas.cer! ca.fé, sá.ba.do e ca.der.no"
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
    assert capsys.readouterr().out == "O car.ro\n-1 0\n"


def test_the_cli_mode_flag_gives_the_phonological_split(capsys):
    main(["syllables", "pt-PT", "O carro", "--mode", "phonological"])
    assert capsys.readouterr().out == "O ca.rro\n-1 0\n"


def test_pt_written_split_divides_rr_and_ss_between_syllables():
    # AO1990 Base XX, 2.º: bir-reme, cor-roer, pror-rogar; as-segurar, bis-secular, sos-segar.
    # The written split moves no boundary of another word and no stress.
    it = interpreter("pt-PT")
    text, stressed = it.syllabify_text("corroer prorrogar assegurar sossegar bairro nascer")
    assert text == "cor.ro.er pror.ro.gar as.se.gu.rar sos.se.gar bair.ro nas.cer"
    assert stressed == it.syllabify_text("corroer prorrogar assegurar sossegar bairro nascer",
                                         "phonological")[1]


def test_pt_phonological_mode_keeps_the_onset_of_the_transcription():
    text, _ = interpreter("pt-PT").syllabify_text("O arroz passa", "phonological")
    assert text == "O a.rroz pa.ssa"


def test_pt_br_reads_the_same_written_split():
    assert interpreter("pt-BR").syllabify_text("carro passo")[0] == "car.ro pas.so"


def test_an_unknown_mode_is_an_error():
    import pytest
    with pytest.raises(ValueError):
        interpreter("pt-PT").syllabify_text("carro", "spoken")
