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
    # one ⟨th⟩ in a name, a loan or a Greek stem, and two morphemes in a compound
    ("arthur", "ˈɑɹtʏɹ"), ("nathalie", "naːˈtaːli"), ("smoothie", "smouˈti"), ("lotharingen", "ˈloutaːrɪŋən"),
    ("krediethypotheek", "kreiˈditɦipouteik"), ("gastheren", "ˈχɑstɦərən"), ("boothuis", "ˈboutɦœys"),
    ("nathals", "ˈnaːtɦɑls"), ("esthetiek", "ɛsˈteitik"),
    # only the French ⟨g⟩ of a compound is [ʒ]
    ("energiegebruik", "einɛɹˈʒiχəbrœyk"), ("bagagewagen", "baːˈχaːʒəʋaːχən"), ("bagagerek", "baːˈχaːʒərɛk"),
    ("genezingspercentage", "χəˈneizɪŋspɛɹsɛntaːʒə"), ("sportagenda", "ˈspɔɹtaːχɛndaː"),
    ("cameragebruik", "ˈkaːməraːχəbrœyk"), ("gecorrigeerd", "χəkɔriˈʒeᵊɹt"),
    ("montagebouw", "mɔnˈtaːʒəbɑu"), ("operagebouw", "ˈoupəraːχəbɑu"), ("malariagebied", "maːˈlaːriaːχəbit"),
    # ⟨ï⟩ before ⟨sm⟩ is lax: INT egoisme eː.ɣoː.ˈʋɪs.mə
    ("egoïsme", "eiχouˈɪsmə"), ("atheïsme", "aːteiˈɪsmə"),
    ("maïs", "ˈmɑis"), ("maïskolf", "ˈmɑiskɔlf"), ("lamaïsme", "laːmaːˈɪsmə"),
    # a word that a rule for its neighbours misreads
    ("inconsistentie", "ɪŋkɔnsɪˈstɛnsi"), ("consistentie", "kɔnsiˈstɛnsi"), ("polyhistor", "pouliˈɦɪstɔɹ"),
    ("cederen", "ˈseidərən"), ("computeren", "kɔmˈpjutərən"),
    ("amethyst", "ˈaːmətist"), ("ernstheem", "ˈɛɹnstɦeim"), ("gruisthee", "ˈχrœystei"),
    # -tie and -tiek before a vowel
    ("boetiekunie", "butiˈkyni"), ("politiekadviseur", "pouliˈtikɑtfisøᵊɹ"), ("politiekaart", "pouˈlitsikaːɹt"),
    ("atletiekunie", "ɑtlətiˈkyni"), ("politiekunde", "pouˈlitikʏndə"), ("politiekantoor", "pouˈlitsikɑntoᵊɹ"),
    # afro- is not the prefix af-
    ("afro", "ˈaːfrou"), ("afro-look", "ˈaːfrou ˈlouk"), ("afronden", "ˈɑfrɔndən"),
    ("afroshop", "ˈaːfrɔʃɔp"), ("afrossen", "ˈɑfrɔsən"),
    ("toeristenplaats", "ˈturɪstənplaːts"), ("operistisch", "oupəˈrɪstis"),
    # words that a list of stems or a voicing rule reads at the wrong seam
    ("ontwijfelbaar", "ɔnˈtʋɛifəlbaːɹ"), ("gevoelsmatig", "χəvulsˈmaːtəχ"), ("afstuderen", "ˈɑfstydeᵊrən"),
    # INT has [i] before the glide in serieus; the vowel of ⟨ieu⟩ is that of milieu
    ("milieu", "miˈljøː"), ("serieus", "seᵊriˈjøːs"), ("serieuze", "seᵊriˈjøːzə"), ("interieur", "ɪntəriˈjøᵊɹ"),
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


@pytest.mark.parametrize("noun", ["villa", "komma", "lava", "pasta", "java", "panama", "omega", "arena", "beta", "tequila"])
@pytest.mark.parametrize("second", ["gemeente", "getal", "gesteente", "gebergte", "gevoel"])
def test_a_noun_in_a_before_ge_has_no_french_g(noun, second):
    """⟨a⟩ + ge- is not the French ending -age."""
    ipa = G2P("nl-NL").transcribe_word(noun + second)
    assert "ʒ" not in ipa and "χə" in ipa, ipa


@pytest.mark.parametrize("word", ["hommage", "ravage", "promillage", "maquillage", "bagagedrager", "montagebouw", "etagewoning"])
def test_the_french_ending_keeps_its_consonant(word):
    """INT prints [ʒ] in each of these headwords."""
    assert "aːʒə" in G2P("nl-NL").transcribe_word(word)


@pytest.mark.parametrize("word, ipa", [
    # INT: vər.ˈʃteː.rə, kɔm.ˈpjuː.tər, poː.liː.ˈhɪs.tɔr, staː.ˈʒeː.rə, ˈtiːn.eː.d͡ʒər
    ("versjteren", "vəɹˈʃteᵊrən"), ("versjteerd", "vəɹˈʃteᵊɹt"), ("versjteerde", "vəɹˈʃteᵊɹdə"),
    ("computers", "kɔmˈpjutəɹs"), ("polyhistors", "pouliˈɦɪstɔɹs"), ("stageren", "staːˈʒeᵊrən"),
    ("teenager", "ˈtineidʒəɹ"),
])
def test_loan_and_its_forms(word, ipa):
    assert G2P("nl-NL").transcribe_word(word) == ipa


@pytest.mark.parametrize("word", ["versjteren", "versjteerd"])
def test_flemish_ver_ends_before_sjt(word):
    assert G2P("nl-BE").transcribe_word(word).startswith("vərˈʃteːr")
