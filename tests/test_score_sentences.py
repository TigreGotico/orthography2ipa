"""The sentence scorer counts by hand-made gold, and no fold hides a different sound."""
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("score_sentences", ROOT / "scripts" / "score_sentences.py")
scorer = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(scorer)

FOLDS = json.loads(scorer.FOLDS.read_text(encoding="utf-8"))
SOURCES = ["INT", "nl.wiktionary", "en.wiktionary"]


def _row(n, spoken, reading, match="full", note=""):
    return {"sentence_id": "x-001", "n": str(n), "spoken": spoken, "reading": reading,
            "match": match, "source": "INT", "note": note}


def test_the_counts():
    rows = [_row(1, "water", "/ˈʋaː.tər/"),
            _row(2, "bed", "/ˈbɛt/"),
            _row(3, "kanon", "/kaː.ˈnɔn/"),
            _row(4, "lag", "lɑk | /lɑx/"),
            _row(5, "fietspad", "ˈfits + ˈpɑt", match="parts"),
            _row(6, "cbs", "ˌseːbeːˈɛs", note="letters"),
            _row(7, "hebben", "/ˈhɛ.bə/")]
    readings = {"water": "ˈʋaːtəɹ", "bed": "ˈbeːt", "kanon": "ˈkaːnɔn", "lag": "lɑχ", "hebben": "ɦɛbən"}
    rules = {**readings, "water": "ˈʋɑtəɹ"}

    result = scorer.score(rows, readings.__getitem__, rules.__getitem__, FOLDS["nl-NL"])

    assert result["scored"] == 5
    assert result["unmarked"] == {"hebben": 1}
    assert result["not_scored"] == {"parts": 1, "letters": 1}
    assert result["with_lexicon"] == {"sounds": 4, "stress": 4, "both": 3}
    assert result["without_lexicon"] == {"sounds": 3, "stress": 4, "both": 2}
    assert [(w["spoken"], w.get("sounds"), w.get("stress")) for w in result["words"]] == [
        ("water", True, True), ("bed", False, True), ("kanon", True, False), ("lag", True, True),
        ("fietspad", None, None), ("cbs", None, None), ("hebben", True, True)]
    assert result["wrong"] == [{"word": "bed", "ours": "ˈbeːt", "gold": "/ˈbɛt/", "count": 1},
                               {"word": "kanon", "ours": "ˈkaːnɔn", "gold": "/kaː.ˈnɔn/", "count": 1}]


@pytest.mark.parametrize("reading, verdict", [("nordˈbraː | noːrd.braː", False), ("noːrd.braː", True)])
def test_unmarked_variant_states_no_stress_only_alone(reading, verdict):
    assert scorer.judge("ˈnoːrdbraː", _row(1, "noordbra", reading), FOLDS["nl-NL"])[1] is verdict


@pytest.mark.parametrize("ours, gold, verdict", [
    ("ˈblumədaːl", "/ˈblu.mə(n)ˌdaːl/", True), ("ˈblumənˌdaːl", "/ˈblu.mə(n)ˌdaːl/", True),
    ("ə", "/ˈən/", False), ("ˈhɛbən", "/ˈhɛ.bə/", True),
    ("diˈʋaːn", "/diː.ˈʋaːn/", True), ("diˈaːn", "/diː.ˈʋaːn/", False),
    ("ˈviaː", "/ˈviː.jaː/", True), ("ˈjaːnyaːri", "/ˈjaː.nyː.ʋaː.riː/", True),
    ("ˈmoːi", "/ˈmoːj/", True), ("ˈχrui", "/ˈxruːj/", True)])
def test_the_sounds_of_one_word(ours, gold, verdict):
    assert scorer.judge(ours, _row(1, "x", gold), FOLDS["nl-NL"])[0] is verdict


@pytest.mark.parametrize("code", sorted(FOLDS))
def test_each_fold_has_a_reason(code):
    assert [rule["from"] for rule in FOLDS[code] if not rule["reason"].strip()] == []


@pytest.mark.parametrize("source", SOURCES)
@pytest.mark.parametrize("one, other", [("bɛt", "beːt"), ("bɛt", "bet"), ("bɔt", "boːt"), ("bɔt", "bot"),
                                        ("də", "dɛ"), ("sɑl", "ʃɑl")])
def test_different_sounds_stay_different(one, other, source):
    for ours, gold in ((one, other), (other, one)):
        assert (scorer.fold(ours, FOLDS["nl-NL"], "ours", source)
                != scorer.fold(gold, FOLDS["nl-NL"], "gold", source))


@pytest.mark.parametrize("path", sorted(scorer.SENTENCES.glob("*.gold.tsv")), ids=lambda p: p.name)
def test_results_cover_each_gold_row(path):
    results = json.loads(scorer.RESULTS.read_text(encoding="utf-8"))
    words = results["languages"][path.name.removesuffix(".gold.tsv")]["words"]
    assert len(words) == len(scorer.read_gold(path))
