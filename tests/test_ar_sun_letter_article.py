"""The article ال before a sun letter is spec data (Wright, vol. I, §14(a), p. 15).

Wright: the euphonic tèšdīd is "passed over in pronunciation and assimilated to
a following consonant" with the letters ت ث د ذ ر ز س ش ص ض ط ظ ل ن after the
article, as in èt-tèmru and èš-šèmsu; the other letters are the lunar letters
and keep the lām. The expected strings below are written from that rule. They
are not read back from the engine or from the arbtok ``SunLetterRescorer`` that
this data replaces. Cairene /il-/ (Abdel-Massih et al. 1979, vol. 3, p. 83:
"iššams") is unchanged.
"""
import pytest

from orthography2ipa.g2p import G2P

MSA_LECTS = ["ar", "ar-x-mashriqi", "ar-x-maghrebi", "aao", "ayn-YE-x-manakha"]
CLASSICAL = ["arb", "jrb", "xaa"]
CLASSICAL_AND_MSA = CLASSICAL + MSA_LECTS


def plain(lang, word):
    return G2P(lang).transcribe(word).replace("ˈ", "").replace("ˌ", "")


@pytest.mark.parametrize("lang", MSA_LECTS)
@pytest.mark.parametrize("word,expected", [
    ("الشمس", "aʃʃms"),
    ("التمر", "attmr"),
    ("الدار", "addaːr"),
    ("الصبر", "ɑsˤsˤbr"),
    ("الطب", "ɑtˤtˤb"),
    ("الباب", "albaːb"),
    ("الليل", "alljl"),
])
def test_bare_article_word_initial(lang, word, expected):
    assert plain(lang, word) == expected


@pytest.mark.parametrize("lang", CLASSICAL_AND_MSA)
@pytest.mark.parametrize("word", ["الشمس", "التمر", "الدار", "الصبر"])
def test_lam_assimilates_before_a_sun_letter(lang, word):
    assert not plain(lang, word).startswith("al")


@pytest.mark.parametrize("lang", CLASSICAL_AND_MSA)
def test_lam_stays_before_a_moon_letter(lang):
    assert plain(lang, "القمر").startswith("al")


@pytest.mark.parametrize("lang", CLASSICAL)
@pytest.mark.parametrize("word,expected", [
    ("الشمس", "aʃʃms"),
    ("التمر", "attmr"),
    ("الثور", "aθθwr"),
    ("الذهب", "aððhb"),
    ("الرجل", "arrdʒl"),
    ("الزمن", "azzmn"),
    ("السلم", "asslm"),
    ("النور", "annwr"),
    ("الصبر", "ɑsˤsˤbr"),
    ("الضوء", "ɑɮˤɮˤwʔ"),
    ("الطب", "ɑtˤtˤb"),
    ("الظلم", "ɑðˤðˤlm"),
])
def test_classical_assimilates_and_doubles(lang, word, expected):
    """Wright §14: the lām is assimilated and the sun letter takes tèšdīd.

    The letter keeps this spec's own value: ض is the lateral /ɮˤ/ here.
    """
    assert plain(lang, word) == expected


@pytest.mark.xfail(strict=True, reason=(
    "AR_SUN_ARTICLE_PROCLITIC reads the unvocalized spelling of والد and "
    "كالسيوم as proclitic plus article: the spelling cannot tell them apart, "
    "so the stem loses its lām until the input is vocalized"))
@pytest.mark.parametrize("lang", CLASSICAL_AND_MSA)
def test_bare_word_that_opens_on_a_proclitic_letter_keeps_its_lam(lang):
    """والد (father) and كالسيوم (calcium) are not proclitic plus article.

    The spelling cannot tell them from والشمس. A rule for the article after a
    proclitic reads both as the article and deletes the lām of the stem.
    """
    assert plain(lang, "والد") == "wald"
    assert plain(lang, "كالسيوم") == "kalsjwm"


@pytest.mark.parametrize("lang", CLASSICAL_AND_MSA)
def test_stem_internal_alif_lam_is_not_the_article(lang):
    assert plain(lang, "خالد") == "xald"


@pytest.mark.parametrize("lang", MSA_LECTS)
def test_written_shadda_carries_the_assimilation(lang):
    assert plain(lang, "الشَّمْس") == "aʃʃams"


def test_cairene_keeps_its_own_article():
    assert plain("arz-EG", "الشمس") == "iʃʃms"
    assert plain("arz-EG", "التمر") == "ittmr"
