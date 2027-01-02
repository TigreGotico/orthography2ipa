"""A glide before a vowel is a consonant after its homorganic short vowel.

The ⟨ِي⟩ and ⟨ُو⟩ digraphs read as /iː/ and /uː/ only when the glide is
quiescent. Before a slot that starts with a vowel, the glide is that vowel's
onset: /ij/ and /uw/. A bare و or ي after the digraph stays its own long vowel.

Expected values are the output of arbtok's ConsonantalGlideRescorer, the Python
rescorer that these data rules replace (arbtok tests/data/ipa_golden.tsv).
"""
import pytest

from orthography2ipa.g2p import G2P

LECTS = ["ar", "arb", "ar-x-maghrebi", "ar-x-mashriqi", "ar-x-peninsul", "ary-MA"]


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word,expected", [
    ("أَتْشِيُوت", "ʔatʃiˈjuːt"),
    ("أَبْخَازِيَا", "ʔabˈxaːzijaː"),
    ("أَحُوَل", "ˈʔaħuwal"),
    ("قُوِيَ", "ˈquwija"),
    ("أُبُوَّة", "ʔuˈbuwwa"),
    ("نَبِيّ", "naˈbijj"),
    ("عَرَبِيَّة", "ʕaraˈbijja"),
])
def test_glide_before_a_vowel_is_a_consonant(lect, word, expected):
    assert G2P(lect).transcribe(word).replace("ˈ", "") == expected.replace("ˈ", "")


@pytest.mark.parametrize("lect", LECTS)
@pytest.mark.parametrize("word,expected", [
    ("فِي", "fiː"),
    ("كِيف", "kiːf"),
])
def test_a_quiescent_glide_stays_long(lect, word, expected):
    assert G2P(lect).transcribe(word).replace("ˈ", "") == expected


@pytest.mark.parametrize("lect", ["ar", "ar-x-maghrebi", "ar-x-mashriqi", "ar-x-peninsul", "ary-MA"])
def test_a_bare_glide_after_the_digraph_is_hiatus(lect):
    """Maghrebi first person plural نْمْشِيو: /iː/ then /uː/, not /ij/ then /uː/."""
    assert G2P(lect).transcribe("نْمْشِيو").replace("ˈ", "") == "nmʃiːuː"


# The alif of prolongation stands after a fatḥa (Wright I §6, p. 9), so the
# yāʾ before it has a vowel and is a consonant. Expected values follow from
# that rule, not from a run of the engine.
@pytest.mark.parametrize("lect", ["ar", "ar-x-maghrebi", "ar-x-mashriqi", "ar-x-peninsul", "ary-MA"])
@pytest.mark.parametrize("word,expected", [
    ("قِياس", "qijaːs"),
    ("سِياسة", "sijaːsa"),
    ("مِياه", "mijaːh"),
    ("سِيارة", "sijaːra"),
    ("بِيانات", "bijaːnaːt"),
    ("لِيبِيا", "liːbijaː"),
    ("سُورِيا", "suːrijaː"),
    ("عَالِياً", "ʕaːlijan"),   # the tanwīn on the alif is the vowel of the yāʾ
    ("عَالِيًا", "ʕaːlijan"),   # the same word with the tanwīn on the yāʾ
    ("مِيِين", "mijiːn"),       # a yāʾ with its own kasra, then the letter of prolongation
])
def test_ya_before_a_bare_alif_is_a_consonant(lect, word, expected):
    assert G2P(lect).transcribe(word).replace("ˈ", "") == expected


@pytest.mark.parametrize("word,expected", [
    ("قِياس", "qiˈjaːs"),      # the stress is on the long vowel, not on a hiatus
    ("قِيَاس", "qiˈjaːs"),     # the same word with the fatḥa written
    ("مِيلاد", "miːˈlaːd"),    # a consonant follows: the yāʾ is the letter of prolongation
    ("ثَانِيًا", "ˈθaːnijan"),
    ("ثَانِياً", "ˈθaːnijan"),
    ("قَاضِياً", "ˈqɑːdˤijan"),  # after an emphatic too
    ("فِيها", "ˈfiːhaː"),
])
def test_ya_before_alif_in_ar_with_stress(word, expected):
    assert G2P("ar").transcribe(word) == expected


@pytest.mark.parametrize("bare,written", [
    ("قِياس", "قِيَاس"), ("سِياسة", "سِيَاسة"), ("صِيام", "صِيَام"), ("ضِياء", "ضِيَاء"),
    ("طِيار", "طِيَار"), ("ظِياء", "ظِيَاء"),
])
@pytest.mark.parametrize("lect", ["ar", "arz-EG", "apc-SY", "ary-MA"])
def test_the_word_reads_the_same_with_the_fatha_written(lect, bare, written):
    """An emphatic before the ⟨ِي⟩ does not stop the rule."""
    assert G2P(lect).transcribe(bare) == G2P(lect).transcribe(written)


@pytest.mark.parametrize("lect,word,expected", [
    # /a/ is back next to an emphatic, in a tanwīn too (AR_EMPH_BACK_A_AFTER)
    ("ar", "شَخْصًا", "ˈʃaxsˤɑn"),
    ("ar", "شَخْصاً", "ˈʃaxsˤɑn"),
    # the Gulf affricate before /i/, in a tanwīn too (GULF_G_AFFRICATION)
    ("afb", "بِوَرَقٍ", "biˈwaradʒin"),
])
def test_the_glide_rules_leave_the_vowel_of_a_tanwin_to_the_other_rules(lect, word, expected):
    """A rule context that names the tanwīn as one phoneme hides its vowel from these rules."""
    assert G2P(lect).transcribe(word) == expected
