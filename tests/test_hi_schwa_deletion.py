"""Hindi schwa deletion after Narasimhan, Sproat & Kiraz 2004 (IJST 7:319-333).

Expected values come from WikiPron ``hin_deva_broad`` rows (the schwa
positions only; WikiPron writes ɑː where the engine writes aː) and from the
paper's own examples, never from the engine.
"""
import pytest

from orthography2ipa.g2p import G2P

g2p = G2P("hi")


def test_schwa_before_consonant_cluster_stays():
    # WikiPron: n ə m ə s t̪ eː. Rule 2 (p. 326) deletes a schwa only before
    # "a consonant followed by a (non-schwa) vowel"; स is followed by त.
    assert g2p.transcribe_word("नमस्ते") == "nəməst̪eː"


@pytest.mark.parametrize("word,expected", [
    ("चौकन्ना", "tʃɔːkənnaː"),  # WikiPron: t͡ʃ ɔː k ə n n ɑː
    ("मनस्वी", "mənəsʋiː"),     # WikiPron: m ə n ə s ʋ iː
])
def test_no_deletion_before_a_cluster(word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("कल्पना", "kəlpənaː"),  # WikiPron: k ə l p ə n ɑː
    ("अप्सरा", "əpsəɾaː"),   # WikiPron: ə p s ə ɾ ɑː
    ("उद्यमी", "ʊd̪jəmiː"),   # WikiPron: ʊ d̪ j ə m iː
    ("प्रकार", "pɾəkaːɾ"),    # WikiPron: p ɾ ə k ɑː ɾ
])
def test_schwa_after_a_cluster_stays(word, expected):
    # HI_SCHWA_KEEP_*: approximates the paper's cluster filter (p. 326).
    assert g2p.transcribe_word(word) == expected


def test_jangali_deletes_after_the_nasal():
    # p. 326: j a n g a l[ii] -> j a n g l[i i]. The anusvara nasalises the
    # vowel and is not a cluster member, so the guard does not apply.
    out = g2p.transcribe_word("जंगली")
    assert out.endswith("ɡliː")
    assert "ɡə" not in out


@pytest.mark.parametrize("word,expected", [
    ("राम", "ɾaːm"),      # WikiPron: ɾ ɑː m; p. 324: final schwa is elided
    ("शब्द", "ʃəbd̪"),     # WikiPron: ʃ ə b d̪
    ("न", "nə"),          # UNSOURCED one-letter word, see HI_SCHWA_FINAL_b
])
def test_word_final_schwa(word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("उलझन", "ʊldʒʱən"),  # p. 326: u l a[jh]a n -> u l [jh]a n; WikiPron: ʊ l d͡ʒʱ ə n
    ("अजगर", "ədʒɡəɾ"),   # p. 324: ajagar -> ajgar; WikiPron: ə d͡ʒ ɡ ə ɾ
    ("बालपन", "baːlpən"),  # WikiPron: b ɑː l p ə n
    ("काटकर", "kaːʈkəɾ"),  # WikiPron: k ɑː ʈ k ə ɾ
    ("टमटम", "ʈəmʈəm"),   # WikiPron: ʈ ə m ʈ ə m
    ("खटमल", "kʰəʈməl"),  # WikiPron: kʰ ə ʈ m ə l
    ("वहशत", "ʋəɦʃət̪"),   # WikiPron: ʋ ə ɦ ʃ ə t̪
    ("शबनम", "ʃəbnəm"),   # WikiPron: ʃ ə b n ə m
    ("अटकल", "əʈkəl"),    # WikiPron: ə ʈ k ə l
    ("सुखमय", "sʊkʰməj"),  # WikiPron: s ʊ kʰ m ə j
])
def test_retained_schwa_counts_as_the_following_vowel(word, expected):
    # Shape V C ə C ə C#: the final schwa goes first, the middle one stays,
    # and the first one deletes (HI_SCHWA_MEDIAL_RETAINED_*).
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,expected", [
    ("अपलक", "əpələk"),    # WikiPron: ə p ə l ə k
    ("आगमन", "aːɡəmən"),  # WikiPron: ɑː ɡ ə m ə n
    ("निगमन", "nɪɡəmən"),  # WikiPron: n ɪ ɡ ə m ə n
    ("असमय", "əsəməj"),    # WikiPron: ə s ə m ə j
])
@pytest.mark.xfail(strict=True, raises=AssertionError, reason=(
    "variation or boundary: these words start with a prefix (a-, aa-, ni-), "
    "and the paper blocks deletion at a morpheme boundary (p. 326); the "
    "spec has no boundary data"))
def test_prefix_boundary_blocks_deletion(word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.xfail(strict=True, raises=AssertionError, reason=(
    "morpheme boundary: the paper (p. 324) says the schwa before g in "
    "mah[aa][++]nagar cannot delete; the spec has no boundary data"))
def test_compound_boundary_blocks_deletion():
    assert g2p.transcribe_word("महानगर") == "məɦaːnəɡəɾ"
