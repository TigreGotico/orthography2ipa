"""Citation fields of rules of pt-PT, pt-BR, kab and ja, read against saved sources."""
import json
from pathlib import Path

import pytest

DATA = Path(__file__).resolve().parents[1] / "orthography2ipa" / "data"

CITED = [
    ("pt-PT", "PT_FINAL_ENS_GLIDE", "partial", "goncalves_viana1903", "p. 22"),
    ("pt-BR", "BR_LEX_CLOSE_E_SUFFIX", "partial", "abl_volp", "entries estrela, enxaqueca, seca (ê)"),
    ("kab", "KAB_SPIRANT_G", "partial", "bedar_quellec_tifrit_2022", "p. 1, table (3)"),
    ("kab", "KAB_GH_GEM_UVULAR_REALIZATION", "inferred", "agbalu_kabg2p", "34 of 34 words with ⟨ɣɣ⟩"),
    ("kab", "KAB_N_PALATAL_ASSIM", "inferred", "agbalu_kabg2p", "59 of 59 words with ⟨ny⟩"),
    ("kab", "KAB_A_BACKING_PRECEDING", "inferred", "agbalu_kabg2p", "README, Phonological Rules, rule 2"),
    ("ja", "JA_Q_GEMINATE_GY", "partial", "kawahara2006", "PDF pp. 4, 43"),
    ("ja", "JA_Q_GEMINATE_BY", "partial", "kawahara2006", "PDF pp. 4, 43"),
    ("ja", "JA_Q_GEMINATE_Z", "partial", "kawahara2006", "PDF pp. 4, 43"),
    ("ja", "JA_Q_GEMINATE_ZH", "partial", "kawahara2006", "PDF pp. 4, 43"),
    ("ja", "JA_Q_GEMINATE_V", "partial", "kawahara2006", "PDF pp. 4, 43"),
    ("ja", "JA_Q_GEMINATE_VOICED_AFFRICATE", "partial", "kawahara2006", "PDF pp. 4, 43"),
    ("ja", "JA_Q_GLOTTAL_DEFAULT", "partial", "youngberg2021", "p. 3"),
    ("ja", "JA_N_ASSIMILATE_PALATAL", "partial", "okada1991", "p. 95"),
]


def _rule(spec, rule_id):
    data = json.loads((DATA / f"{spec}.json").read_text(encoding="utf-8"))
    rules = [r for key in ("allophone_rules", "sandhi_rules") for r in data.get(key) or () if r["id"] == rule_id]
    assert len(rules) == 1
    return data, rules[0]


@pytest.mark.parametrize("spec, rule_id, status, source_id, locator", CITED)
def test_rule_cites_a_source_of_its_spec(spec, rule_id, status, source_id, locator):
    data, rule = _rule(spec, rule_id)
    assert rule.get("citation_status") == status
    assert rule.get("source_id") == source_id
    assert rule.get("locator") == locator
    assert source_id in {s["id"] for s in data["sources"]}


@pytest.mark.parametrize("rule_id", ["KAB_I_CLOSED", "KAB_U_CLOSED"])
def test_kab_laxing_rules_stay_unsourced(rule_id):
    _, rule = _rule("kab", rule_id)
    assert "source_id" not in rule
    assert "UNSOURCED" in rule["notes"]
    assert "75.59%" in rule["notes"] and "74.99%" in rule["notes"]
