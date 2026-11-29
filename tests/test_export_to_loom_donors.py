"""The loom export of a contact lect: its donor IRs go in the file, and the script reads loanwords with them."""
import json
from pathlib import Path

import pytest
from gguf import GGUFReader

from orthography2ipa.export_to_loom import export_to_loom
from tests.lua_host import field, phonemize

DATA = Path(__file__).parent / "data"
VECTORS = Path(__file__).parent / "conformance" / "ir-v1" / "arz-EG-contact.jsonl"


def _fragment():
    return json.loads((DATA / "ir_fragment_contact.json").read_text(encoding="utf-8"))


def _vector_records():
    with VECTORS.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f]


def _text(cps):
    return "".join(map(chr, cps))


@pytest.fixture(scope="module")
def exported(tmp_path_factory):
    out = tmp_path_factory.mktemp("loom") / "arz.gguf"
    meta = export_to_loom(["arz-EG"], out, fragments=[_fragment()])
    return meta, GGUFReader(str(out))


def test_the_donor_list_is_the_donors_of_the_vector_file(exported):
    meta, reader = exported
    want = [r["lang"] for r in _vector_records() if r["kind"] == "donor"]
    assert want == ["en-GB"]
    assert field(reader, "loom.phonemizer.donors") == want == meta["donors"]
    assert field(reader, "loom.text.languages") == ["arz-EG"]
    doc = json.loads(field(reader, "loom.phonemizer.data.en-GB"))
    assert doc["lang"] == "en-GB"


def test_a_file_with_no_contact_part_has_no_donor_key(tmp_path):
    out = tmp_path / "kab.gguf"
    assert export_to_loom(["kab"], out)["donors"] == []
    assert "loom.phonemizer.donors" not in GGUFReader(str(out)).fields


def test_the_script_gives_the_vector_outputs(exported, tmp_path):
    _, reader = exported
    cases = [r for r in _vector_records() if r["kind"] == "case" and r["input"]]
    assert len(cases) == 10
    for case in cases:
        ipa, _ = phonemize(reader, _text(case["input"]), 0, tmp_path)
        assert ipa == _text(case["expect"]), _text(case["input"])
    assert [phonemize(reader, w, 0, tmp_path)[0] for w in ("model", "the", "كتاب")] == ["mɑdeːl", "zeː", "ˈktaːb"]


def test_the_script_refuses_a_donor_index(exported, tmp_path):
    import subprocess
    _, reader = exported
    with pytest.raises(subprocess.CalledProcessError) as err:
        phonemize(reader, "model", 1, tmp_path)
    assert "language index 1 is a donor" in err.value.stderr


def test_a_donor_that_is_also_a_language_is_refused(tmp_path):
    with pytest.raises(ValueError, match="en-GB is also an exported language"):
        export_to_loom(["arz-EG", "en-GB"], tmp_path / "x.gguf", fragments=[_fragment()])
    assert not (tmp_path / "x.gguf").exists()


def test_a_donor_listed_twice_is_refused():
    from orthography2ipa.export_to_loom import check_donors
    with pytest.raises(ValueError, match="en-GB is listed twice"):
        check_donors(["arz-EG"], ["en-GB", "en-GB"], ["en-GB"])


def test_a_donor_with_no_ir_is_refused():
    from orthography2ipa.export_to_loom import check_donors
    with pytest.raises(ValueError, match="en-GB has no IR"):
        check_donors(["arz-EG"], ["en-GB"], [])


def test_two_donor_words_tables_for_one_donor_are_refused(tmp_path):
    other = _fragment()
    other["contact"][0]["donor_words"] = {"bank": "bɑŋk"}
    with pytest.raises(ValueError, match="two different donor_words"):
        export_to_loom(["arz-EG"], tmp_path / "x.gguf", fragments=[_fragment(), other])
