"""Endings and letter rules that read a whole class of words, with no row for a word."""
import pytest

from orthography2ipa import G2P, Pipeline

# DìPIn (Canepari 2026) p. 90: ⟨s⟩ between vowels; p. 109: the third person plural -ono, -sero; pp. 92-100: suffixes.
ITALIAN = {"deciso": "deˈtʃizo", "preciso": "preˈtʃizo", "ucciso": "uˈtːʃizo", "uccisione": "utːʃiˈzjone",
           "incisivo": "inʲtʃiˈzivo", "presero": "ˈprezero", "risposero": "riˈspozero", "corsero": "ˈkorsero",
           "realizzano": "reaˈlidːzano", "utilizzano": "utiˈlidːzano", "bambola": "ˈbambola", "omofobo": "oˈmɔfobo",
           "cleptomania": "kleptomaˈnia", "bibliofilia": "bibljofiˈlia",
           "tengano": "ˈtɛŋɡano", "foruncolo": "foˈruŋkolo", "nobile": "ˈnɔbile"}
# Britfone 3.0.1 and the spelling-to-sound tables of wp_english_orthography; Jones 1922 §592 for ⟨-iate -uate⟩.
ENGLISH = {"bombs": "ˈbɒmz", "bombed": "ˈbɒmd", "climbing": "ˈklaɪmɪŋ", "number": "ˈnʌmbə", "changes": "ˈtʃeɪndʒɪz",
           "sponges": "ˈspʌndʒɪz", "flanges": "ˈflændʒɪz", "longed": "ˈlɒŋd", "gratitude": "ˈɡɹætɪtjuːd",
           "bled": "ˈblɛd", "shred": "ˈʃɹɛd", "fled": "ˈflɛd", "appreciate": "əˈpɹiːsieɪt", "evaluating": "ɪˈvæljueɪtɪŋ"}
# INT pronunciation data 2023, in the notation of nl-NL. praatgrage, middellage and extralage: graag and laag with ⟨-e⟩.
DUTCH = {"grootheid": "ˈχroutɦɛit", "percentage": "pɛɹsɛnˈtaːʒə", "lekkage": "lɛˈkaːʒə", "garages": "χaːˈraːʒəs",
         "bijdrage": "ˈbɛidraːχə", "bijlage": "ˈbɛilaːχə", "lage": "ˈlaːχə", "dagen": "ˈdaːχən",
         "praatgrage": "ˈpraːtχraːχə", "middellage": "mɪdəˈlaːχə", "extralage": "ˈɛkstraːlaːχə", "stellage": "stɛˈlaːʒə",
         "inlage": "ˈɪnlaːχə", "bijlages": "ˈbɛilaːχəs",
         "amerikaanse": "aːməriˈkaːnsə", "generatoren": "χeinəraːˈtoᵊrən"}
# Cunha & Cintra, 7th ed., pp. XXX-XXXI.
BRAZILIAN = {"asteroide": "asteˈɾɔjd͡ʒi", "androide": "ɐ̃ˈdɾɔjd͡ʒi", "heroico": "eˈɾɔjku", "boicote": "bojˈkot͡ʃi"}


@pytest.mark.parametrize("code, readings", [("it-IT", ITALIAN), ("en-GB", ENGLISH), ("nl-NL", DUTCH), ("pt-BR", BRAZILIAN)])
def test_the_rules_read_the_class(code, readings):
    engine = G2P(code, pipeline=Pipeline(lexicon={}))
    assert {word: engine.transcribe_word(word) for word in readings} == readings


def test_the_american_suffix_has_no_yod():
    assert G2P("en-US").transcribe_word("gratitude") == "ˈɡɹætɪtud"


@pytest.mark.parametrize("lect", ["marche", "roma", "umbria"])
def test_the_centre_has_ts_after_n(lect):
    """DìPIn p. 769: pranzare."""
    assert G2P(f"it-IT-x-{lect}").transcribe_word("pranzare") == "pranˈtsare"
