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


# word, gold: Infopédia syllables (silabificador o2i-written-gap audit, cause "consonant moved across a hyphen").
HYPHEN_GOLD = [
    ("ab-reagir", "ab-re.a.gir"),
    ("ad-rectal", "ad-rec.tal"),
    ("anti-stress", "an.ti-stress"),
    ("anis-estrelado", "a.nis-es.tre.la.do"),
    ("albatroz-arisco", "al.ba.troz-a.ris.co"),
    ("aligátor-americano", "a.li.gá.tor-a.me.ri.ca.no"),
    ("aloés-aljava", "a.lo.és-al.ja.va"),
    ("amendoim-acácia", "a.men.do.im-a.cá.ci.a"),
    ("abóbora-spaguetti", "a.bó.bo.ra-spa.guet.ti"),
    ("arte-psicoterapeuta", "ar.te-psi.co.te.ra.peu.ta"),
    ("armilária-sem-anel", "ar.mi.lá.ri.a-sem-a.nel"),
    ("arinto-dos-açores", "a.rin.to-dos-a.ço.res"),
    ("argos-ocelado-de-malaca", "ar.gos-o.ce.la.do-de-ma.la.ca"),
    ("arara-azul-e-amarela", "a.ra.ra-a.zul-e-a.ma.re.la"),
    ("abelha-do-mel-anã-vermelha", "a.be.lha-do-mel-a.nã-ver.me.lha"),
    ("andorinha-das-rochas-africana", "an.do.ri.nha-das-ro.chas-a.fri.ca.na"),
    ("alcatraz-australasiático", "al.ca.traz-aus.tra.la.si.á.ti.co"),
    ("apális-ardósia", "a.pá.lis-ar.dó.si.a"),
    ("acácia-das-espigas", "a.cá.ci.a-das-es.pi.gas"),
    ("alfinete-das-areias", "al.fi.ne.te-das-a.rei.as"),
]


def test_pt_hyphen_is_a_hard_syllable_boundary():
    # Each hyphen-separated part is syllabified on its own; no dot touches the hyphen.
    it = interpreter("pt-PT")
    got = [(w, it.syllabify_text(w)[0]) for w, _ in HYPHEN_GOLD]
    assert got == HYPHEN_GOLD


def test_pt_hyphen_boundary_keeps_the_stressed_syllable_in_both_modes():
    it = interpreter("pt-PT")
    for mode in ("written", "phonological"):
        assert it.syllabify_text("guarda-chuva sub-humano dá-lo", mode=mode) == (
            "guar.da-chu.va sub-hu.ma.no dá-lo", [2, 2, 0])
