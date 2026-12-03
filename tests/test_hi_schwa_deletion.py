"""Hindi schwa deletion after Narasimhan, Sproat & Kiraz 2004 (IJST 7:319-333).

Expected values come from two sources that the engine does not produce:
WikiPron ``hin_deva_broad`` rows (schwa positions only; WikiPron writes ɑː
where the engine writes aː) and the examples printed in the paper.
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
    ("वर्गहीन", "ʋəɾɡɦiːn"),  # WikiPron: ʋ ə ɾ ɡ ɦ iː n
    ("तुर्कमेन", "t̪ʊɾkmeːn"),  # WikiPron: t̪ ʊ ɾ k m eː n
])
def test_cluster_to_the_left_does_not_block_deletion(word, expected):
    # VCC a C V of p. 326; the examples have a vowel before the cluster.
    assert g2p.transcribe_word(word) == expected


def test_jangali_deletes_after_the_nasal_cluster():
    # p. 326: j a n g a l[ii] -> j a n g l[i i]
    out = g2p.transcribe_word("जंगली")
    assert out.endswith("ɡliː")
    assert "ɡə" not in out


def test_deletion_needs_a_vowel_before_the_cluster():
    # WikiPron: p ɾ ə k ɑː ɾ. VC(C)? needs a vowel before the cluster.
    assert g2p.transcribe_word("प्रकार") == "pɾəkaːɾ"


@pytest.mark.parametrize("word,expected", [
    ("राम", "ɾaːm"),      # WikiPron: ɾ ɑː m; p. 324: final schwa is elided
    ("शब्द", "ʃəbd̪"),     # WikiPron: ʃ ə b d̪
    ("न", "nə"),          # UNSOURCED one-letter word, see HI_SCHWA_FINAL_b
])
def test_word_final_schwa(word, expected):
    assert g2p.transcribe_word(word) == expected


@pytest.mark.parametrize("word,keeps", [
    ("सर्गमे", "ɡəm"),     # p. 327: "rgm" is not attested
    ("शल्गमें", "ɡəm"),    # p. 327: "lgm"
    ("कर्कटी", "kəʈ"),     # p. 328: "rkṭ"
])
def test_unattested_cluster_blocks_deletion(word, keeps):
    assert keeps in g2p.transcribe_word(word)


@pytest.mark.parametrize("word,expected", [
    ("राष्ट्रभाषा", "ɾaːʂʈɾəbʱaːʂaː"),  # WikiPron: ɾ ɑː ʂ ʈ ɾ ə bʱ ɑː ʂ ɑː
    ("चन्द्रविज्ञान", "tʃənd̪ɾəʋɪɡjaːn"),  # WikiPron: t͡ʃ ə n d̪ ɾ ə ʋ ɪ ɡ j ɑː n
])
def test_schwa_after_three_consonants_stays(word, expected):
    # VC(C)? __ allows at most two consonants between the vowel and the schwa.
    assert g2p.transcribe_word(word) == expected
