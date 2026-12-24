"""Italian nasal place assimilation.

Sources (read in the papers library, Languages/Romance/Italian):
- Bertinetto & Loporcaro (2005) JIPA 35(2) 131-151, printed p. 134 (PDF p. 4):
  "nasals categorically assimilate for place to following consonants (glides
  excluded): canto [ˈkan̪to] 'sing.1sg', anfora [ˈaɱfora] 'amphora', fango
  [ˈfaŋɡo] 'mud', conscio [ˈkɔnʲʃo] 'aware'".
- Canepari, DìPIn (2026), simbolario pp. 8-9: (M) /n/ labio-dentale, gonfio
  /'gonfjo/ ('goM:fjo); (m) /n/ bilabiale, un po' //un'pO// → (um'pO);
  (>) /n/ postalveo-palatale, pancia /'panca/ ('pa>:ca); (N) /n/ palatale,
  con gnocchi //kon'NOkki//; (Ò) /n/ prevelare, vinco /'vinko/ ('viÒ:kø);
  (˙) /n/ velare, banca /'banka/ ('ba˙:ka). Headword input 'imput p. 568.

DìPIn headwords print a plain n in several of these words (cinque 'cinkwe
p. 396, conforto kon'fOrto p. 413, concerto kon'cErto p. 411): a broad-notation
convention that conflicts with the paper's phonetic statement; the rules follow
Bertinetto & Loporcaro. The dental nasal before /t d/ (B&L canto [ˈkan̪to]; DìPIn mondo 'mo<:do) is not
modelled.
⟨gl⟩ read as the glide [ʎ] does not trigger the velar rule (B&L exclude glides); read as the cluster [ɡl] it does (ganglio [ˈɡaŋɡljo]).
word_exceptions bypass the allophone pass, so each exception form writes the
assimilated nasal itself.
"""
import pytest

from orthography2ipa import G2P

G = G2P("it-IT")

VELAR = [
    ("banco", "ˈbaŋko"), ("banca", "ˈbaŋka"), ("bianco", "ˈbjaŋko"),
    ("stanco", "ˈstaŋko"), ("fango", "ˈfaŋɡo"), ("lungo", "ˈluŋɡo"),
    ("vinco", "ˈviŋko"), ("cinque", "ˈtʃiŋkwe"), ("lingua", "ˈliŋɡwa"),
    ("sangue", "ˈsaŋɡwe"), ("unghia", "ˈuŋɡja"), ("anguria", "aŋˈɡurja"),
    ("ancora", "aŋˈkora"), ("panchina", "paŋˈkina"),
]
LABIODENTAL = [
    ("anfora", "ˈaɱfora"), ("gonfio", "ˈɡoɱfjo"), ("inverno", "iɱˈvɛrno"),
    ("invito", "iɱˈvito"), ("conforto", "koɱˈfɔrto"), ("conforti", "koɱˈforti"),
]
BILABIAL = [("input", "ˈimput")]
PALATAL = [
    ("concerto", "konʲˈtʃɛrto"), ("concerti", "konʲˈtʃɛrti"),
    ("pancia", "ˈpanʲtʃa"), ("lancio", "ˈlanʲtʃo"), ("angelo", "ˈanʲdʒelo"),
    ("conscio", "ˈkonʲʃo"), ("vincere", "ˈvinʲtʃere"),
]
KEPT = [
    ("nonna", "ˈnɔnːa"), ("anno", "ˈanːo"),    # written geminates
    ("canto", "ˈkanto"), ("mondo", "ˈmondo"),  # before /t d/: dental, not modelled
    ("antico", "anˈtiko"), ("campo", "ˈkampo"),
    ("colonia", "koˈlonja"), ("arteria", "arˈtɛrja"),      # glide excluded
    ("pesca", "ˈpeska"), ("bene", "ˈbɛne"),                # controls
    # /s/ before the /ɡ/ of ⟨gu⟩ stays voiced (B&L 2005 p. 134)
]
S_VOICED = [
    ("sguardo", "ˈzɡwardo"), ("disguido", "dizˈɡwido"),
    ("sguazzare", "zɡwaˈtːsare"),
]
EXCEPTIONS = [
    ("anglicano", "aŋɡliˈkano"), ("ganglio", "ˈɡaŋɡljo"),
    ("incisoria", "inʲtʃizoˈria"), ("incisorie", "inʲtʃizoˈrie"),
    ("incorporeo", "iŋkorˈpɔreo"), ("bioingegneria", "bioinʲdʒeɲɲeˈria"),
    ("malinconia", "maliŋkoˈnia"), ("malinconie", "maliŋkoˈnie"),
    ("sinfonia", "siɱfoˈnia"), ("sinfonie", "siɱfoˈnie"),
]


@pytest.mark.parametrize("word,expected", VELAR)
def test_n_velar(word, expected):
    assert G.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", LABIODENTAL)
def test_n_labiodental(word, expected):
    assert G.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", BILABIAL)
def test_n_bilabial(word, expected):
    assert G.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", PALATAL)
def test_n_palatal(word, expected):
    assert G.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", KEPT)
def test_n_kept(word, expected):
    assert G.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", S_VOICED)
def test_s_stays_voiced_before_gu(word, expected):
    assert G.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", EXCEPTIONS)
def test_word_exceptions_assimilate(word, expected):
    assert G.transcribe_word(word) == expected
