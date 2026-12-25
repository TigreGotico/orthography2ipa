"""Dutch words against the INT pronunciation data (2023), in the notation of nl-NL."""
import pytest

from orthography2ipa import G2P


@pytest.fixture(scope="module")
def nl():
    return G2P("nl-NL")


@pytest.mark.parametrize("word, ipa", [
    # stress_words
    ("kantoor", "kɑnˈtoᵊɹ"), ("alarmnummer", "aːˈlɑɹmnʏməɹ"), ("lawaai", "laːˈʋaːi"),
    ("toernooi", "tuɹˈnoːi"), ("banier", "baːˈniːɹ"), ("verkoop", "ˈvɛɹkoup"),
    # the suffixes -aan and -ees (ANS §1.6.4.2), and native words with the same letters
    ("italiaans", "itaːliˈaːns"), ("italiaanse", "itaːliˈaːnsə"), ("albanees", "ɑlbaːˈneis"), ("bestaan", "bəˈstaːn"),
    ("opstaan", "ˈɔpstaːn"), ("parijs", "paːˈrɛis"),
    # a cluster takes voice as a whole
    ("kostbaar", "ˈkɔzdbaːɹ"), ("kwetsbaar", "ˈkʋɛdzbaːɹ"), ("doodsbang", "ˈdoudzbɑŋ"),
    # linking -en before a labial, and openbaar without the change
    ("berekenbaar", "bəˈreikəmbaːɹ"), ("openbaar", "oupənˈbaːɹ"),
    # French ⟨g⟩ against Dutch -age
    ("garage", "χaːˈraːʒə"), ("percentages", "pɛɹsɛnˈtaːʒəs"), ("massage", "mɑˈsaːʒə"),
    ("logeren", "louˈʒeᵊrən"), ("energie", "einɛɹˈʒi"), ("passagier", "pɑsaːˈʒiːɹ"),
    ("bijdrage", "ˈbɛidraːχə"), ("dagen", "ˈdaːχən"), ("zondagen", "ˈzɔndaːχən"),
    # the linking ⟨o⟩ before -scoop
    ("microscoop", "mikrouˈskoup"), ("bioscoop", "biɔˈskoup"),
    # a tense vowel before ⟨st sp⟩ in a closed set of stems, and the lax default
    ("assistent", "ɑsiˈstɛnt"), ("registreren", "reiχiˈstreᵊrən"), ("illustratie", "ɪlyˈstraːtsi"),
    ("infrastructuur", "ˈɪnfraːstrʏktyːɹ"), ("kristal", "krɪsˈtɑl"), ("industrie", "ɪndʏsˈtri"),
    # the prefix af- and a first part such as dak close their own syllable
    ("afrekenen", "ˈɑfreikənən"), ("afrikaans", "aːfriˈkaːns"), ("dakloos", "ˈdɑklous"), ("daglicht", "ˈdɑχlɪχt"),
    # reduced vowels that the spelling does not show
    ("relatie", "rəˈlaːtsi"), ("kapitein", "kɑpiˈtɛin"), ("recept", "rəˈsɛpt"),
    # ANS §1.5.1.2: the canonical form has the full vowel, the schwa is a reduction
    ("persoon", "pɛɹˈsoun"), ("monnik", "ˈmɔnɪk"), ("kennis", "ˈkɛnɪs"),
    # words that a list of stems or a voicing rule reads at the wrong seam
    ("ontwijfelbaar", "ɔnˈtʋɛifəlbaːɹ"), ("gevoelsmatig", "χəvulsˈmaːtəχ"), ("afstuderen", "ˈɑfstydeᵊrən"),
    # /øː/ is [øy] in ⟨ieu⟩ too, and [øᵊ] before r; INT has [i] before the glide in serieus
    ("milieu", "milˈjøy"), ("religieus", "reiliχˈjøys"), ("ingenieur", "ɪnʒənˈjøᵊɹ"), ("serieus", "seᵊriˈjøys"),
    ("interieur", "ɪntəriˈjøᵊɹ"),
    # loans with a foreign spelling
    ("management", "ˈmɛnədʒmənt"), ("live", "ˈlɑjf"), ("frequentie", "frəˈkʋɛnsi"),
    ("computer", "kɔmˈpjutəɹ"), ("chauffeur", "ʃouˈføᵊɹ"), ("toilet", "tʋɑˈlɛt"),
    ("sociaal", "souˈʃaːl"), ("cheque", "ˈʃɛk"), ("baby", "ˈbeibi"), ("crisis", "ˈkrisɪs"),
    ("scène", "ˈsɛːnə"), ("crêpe", "ˈkrɛp"), ("enquête", "ɑŋˈkɛːtə"), ("carrière", "kɑriˈɛːrə"), ("milkshake", "ˈmɪlkʃeik"),
    # a stress mark on ⟨eau⟩ (Taalunie, Technische Handleiding 2016, §12.2)
    ("cadéáu", "kaːˈdou"), ("buréáu", "byːˈrou"), ("nivéáu", "niˈvou"),
])
def test_word_has_the_int_reading(nl, word, ipa):
    assert nl.transcribe(word) == ipa
