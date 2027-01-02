"""Tests for the lexicon overlay (orthography2ipa/lexicon.py).

- **Precedence** — the engine's lexicon > inline ``word_exceptions`` > rules.
- **Stress** — a lexicon hit still routes through the ``word_exceptions``
  pathway, so stress marks are applied (for a spec that declares stress).
- **Data quality** — the validator callers run over a lexicon before an engine reads it
  (format, NFC, lowercase, IPA-only, sorted, no duplicates).
- **Byte-identical** — an engine with no lexicon entry is unchanged.
"""
import pytest

import orthography2ipa
from orthography2ipa import lexicon as lexmod


@pytest.fixture
def en_lexicon(tmp_path):
    """A small en-GB lexicon, the way a caller would load one."""
    p = tmp_path / "en-GB.tsv"
    p.write_text("nature\tˈneɪtjʊə\n", encoding="utf-8")
    return lexmod.load_lexicon(p)


def _engine(code, lexicon):
    return orthography2ipa.G2P(code, pipeline=orthography2ipa.Pipeline(lexicon=lexicon))


# ─── a caller lexicon ───────────────────────────────────────────────────────

def test_a_loaded_lexicon_is_used(en_lexicon):
    """No lexicon ships; the engine reads the one the caller gives it."""
    assert en_lexicon["nature"] == "ˈneɪtjʊə"
    assert _engine("en-GB", en_lexicon).transcribe_word("nature") == en_lexicon["nature"]
    # bare "en" resolves to the en-GB spec
    assert _engine("en", en_lexicon).transcribe_word("nature") == en_lexicon["nature"]


# ─── precedence: lexicon > inline > rules ───────────────────────────────────

def test_lexicon_beats_rules(en_lexicon):
    """A word only in the lexicon (not inline word_exceptions) uses the lexicon
    IPA, and that differs from the pure-rules output."""
    eng = _engine("en-GB", en_lexicon)
    word = "nature"
    assert word not in (eng.spec.word_exceptions or {})
    with_lex = eng.transcribe_word(word)
    assert with_lex == en_lexicon[word]
    # an empty lexicon → rules-only path, which is different here
    rules_only = orthography2ipa.G2P(
        "en-GB", pipeline=orthography2ipa.Pipeline(lexicon={})).transcribe_word(word)
    assert rules_only != with_lex


def test_the_row_of_a_cliticless_word_beats_the_lexicon():
    """A lexicon holds the citation form of a clitic, so the row wins."""
    eng = orthography2ipa.G2P("en-GB")
    assert eng.spec.word_exceptions.get("the") == "ðə"
    # force a conflicting lexicon entry for the same word
    pipeline = orthography2ipa.Pipeline(lexicon={"the": "ZZZ"})
    assert orthography2ipa.G2P("en-GB", pipeline=pipeline).transcribe_word("the") == "ðə"


@pytest.mark.parametrize("word, text", [("drawer", "drawer"), ("drawer", "Drawer,")])
def test_a_lexicon_entry_beats_the_row_of_an_ordinary_word(word, text):
    pipeline = orthography2ipa.Pipeline(lexicon={word: "ˈtɛst"})
    engine = orthography2ipa.G2P("en-GB", pipeline=pipeline)
    assert word in engine.spec.word_exceptions
    assert engine.transcribe_word(text) == "ˈtɛst"


def test_no_override_falls_to_rules():
    """A word in neither inline nor lexicon transcribes via the beam."""
    eng = orthography2ipa.G2P("en-GB")
    word = "qwrtplk"  # not a real word; certainly not inline
    # does not raise, produces something from the rules
    assert isinstance(eng.transcribe_word(word), str)


# ─── stress: lexicon hits route through the word_exceptions pathway ─────────

def test_lexicon_entry_gets_stress_applied():
    """A lexicon hit for a STRESSED-language spec still gets the stress mark
    inserted — proving it rejoins the same override pathway inline exceptions
    use (which also stress-mark their output)."""
    eng = orthography2ipa.G2P("pt-PT")
    assert eng.spec.stress is not None
    # inject a lexicon entry with no stress mark for a paroxytone word
    pipeline = orthography2ipa.Pipeline(lexicon={"casa": "kaza"})
    out = orthography2ipa.G2P("pt-PT", pipeline=pipeline).transcribe_word("casa")
    assert "ˈ" in out, f"stress mark not applied to lexicon entry: {out!r}"
    assert out == "ˈkaza"


def test_lexicon_hit_has_full_confidence(en_lexicon):
    """A lexicon override is a certain answer: confidence == 1.0, like an
    inline exception (coverage is 1.0 for a fully-mapped word)."""
    detail = _engine("en-GB", en_lexicon).transcribe_detailed("nature")
    assert detail.words[0].confidence == 1.0


# ─── byte-identical for languages with no lexicon ───────────────────────────

@pytest.mark.parametrize("lang", ["pt-PT", "es-ES", "fr-FR"])
def test_non_lexicon_language_unchanged(lang):
    """For a language shipping no lexicon, output with the feature is identical
    to the rules-only path (its override map is empty either way)."""
    text = "casa branca mundo"
    baseline = orthography2ipa.G2P(lang).transcribe(text)
    pipeline = orthography2ipa.Pipeline(lexicon={})
    disabled = orthography2ipa.G2P(lang, pipeline=pipeline).transcribe(text)
    assert baseline == disabled


# ─── data-quality guard over every shipped TSV ──────────────────────────────

def test_validator_accepts_a_clean_lexicon_and_rejects_a_dirty_one():
    """The data-quality guard callers should run before an engine reads a lexicon."""
    assert lexmod.validate_lexicon_text("cat\tkæt\nnature\tˈneɪtjʊə\n") == []
    problems = lexmod.validate_lexicon_text("Cat\tkæt\nnoipa\n")
    assert problems and any("lowercase" in why for _, why in problems)


# ─── helper unit tests ───────────────────────────────────────────────────────

def test_is_ipa_string():
    assert lexmod.is_ipa_string("neɪtʃə")
    assert lexmod.is_ipa_string("ˈkaza")
    assert not lexmod.is_ipa_string("")          # empty
    assert not lexmod.is_ipa_string("hello!")    # ASCII punctuation
    assert not lexmod.is_ipa_string("ka za")     # whitespace
    assert not lexmod.is_ipa_string("kaz4")      # digit


def test_parse_lexicon_text_first_wins():
    text = "a\tə\nb\tbiː\na\tXXX\n\n"
    parsed = lexmod.parse_lexicon_text(text)
    assert parsed == {"a": "ə", "b": "biː"}  # first "a" wins, blank skipped


def test_validate_flags_bad_rows():
    bad = "Word\twɜːd\n"            # uppercase word
    assert lexmod.validate_lexicon_text(bad)
    dup = "a\tə\na\tə\n"           # duplicate
    assert lexmod.validate_lexicon_text(dup)
    shape = "a b c\n"              # wrong field count
    assert lexmod.validate_lexicon_text(shape)
