"""Dutch loans and learned words read as the INT dictionary of the Netherlands prints them.

The expected values are the INT readings (Instituut voor de Nederlandse Taal, pronunciation data, 2023) in the
notation of the spec: [x ɣ] is [χ], a coda [r] is [ɹ], [eː oː] are [ei ou], and the final ⟨n⟩ of ⟨-en⟩ is written.
"""
import pytest

from orthography2ipa import G2P

LOANS = {
    "dashboard": "ˈdɛʃbɔːɹt", "keyboard": "ˈkibɔːɹt", "recorder": "riˈkɔːɹdəɹ", "talkshow": "ˈtɔːkʃouʋ",
    "coupe": "ˈkup", "cocaine": "koukaːˈinə", "manoeuvre": "maːˈnœːvrə", "jaguar": "ˈjaːɡuɑɹ", "barrel": "ˈbɛrəl",
    "grill": "ˈɡrɪl", "gletsjer": "ˈɡlɛtʃəɹ", "transfer": "trɑnsˈfœːɹ", "sceptisch": "ˈskɛptis",
}
#: A stressed or full vowel that the spelling does not show.
LEARNED = {
    "architect": "ɑɹʒiˈtɛkt", "redactie": "rəˈdɑksi", "travestiet": "traːvɛsˈtit", "watermeloen": "ˈʋaːtəɹmeilun",
    "fysica": "ˈfizikaː", "episode": "eipiˈzoudə", "nobelprijs": "nouˈbɛlprɛis",
}
#: An inflected loan has the reading of its base.
PLURALS = {"recorders": "riˈkɔːɹdəɹs", "dashboards": "ˈdɛʃbɔːɹts", "gletsjers": "ˈɡlɛtʃəɹs"}
#: Gussenhoven (1992: 46) gives zone the marginal long vowel [ɔː].
LONG_OPEN_O = {
    "zone": "ˈzɔːnə", "gevarenzone": "χəˈvaːrənzɔːnə", "controle": "kɔnˈtrɔːlə", "controlekamer": "kɔnˈtrɔːləkaːməɹ",
    "controleverlies": "kɔnˈtrɔːləvəɹlis", "controleren": "kɔntrouˈleᵊrən", "controleur": "kɔntrouˈløᵊɹ", "zonen": "ˈzounən",
}
#: ANS §1.5.1.2, table 4: persoon keeps its full vowel; the ending -is keeps [ɪ].
ANS = {"persoon": "pɛɹˈsoun", "basis": "ˈbaːzɪs", "kennis": "ˈkɛnɪs"}


@pytest.fixture(scope="module")
def nl():
    return G2P("nl-NL")


@pytest.mark.parametrize("word, ipa", [*LOANS.items(), *LEARNED.items(), *PLURALS.items(), *LONG_OPEN_O.items(),
                                       *ANS.items()])
def test_reading(nl, word, ipa):
    assert nl.transcribe_word(word) == ipa


@pytest.mark.parametrize("lang, ipa", [
    ("nl-NL", "aːˈneiŋχoːjən"), ("nl-NL-x-limburg", "aːˈneiŋxoːjən"), ("nl-BE", "aːˈneːŋɣoːjən"),
])
def test_the_g_of_gooien_stays_after_een(lang, ipa):
    assert G2P(lang).transcribe_word("aaneengooien") == ipa


def test_limburg_writes_its_own_consonants_in_a_loan():
    assert G2P("nl-NL-x-limburg").transcribe_word("recorder") == "riˈkɔːrdər"
