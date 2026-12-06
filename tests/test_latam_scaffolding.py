"""Ancestry / distance scaffolding tests for Latin American Spanish stubs.

Every LatAm national and major regional dialect zone (Lipski 1994, as
summarised in Lipski's "Geographical and Social Varieties of Spanish: An
Overview") has at least a STUB spec wired into a weighted ancestry chain

    es-ES-x-medieval -> es-ES -> es-419 -> {country} -> {region}

plus the relevant indigenous ADSTRATE(s). The indigenous contact languages
(gn, qu, ay, nah, arn, yua, quc) are structural adstrate stubs (no invented
phonology), so the phylogenetic / distance metrics resolve without any
missing-spec KeyError.
"""
import linguatag
import pytest

import orthography2ipa
from orthography2ipa import get, phonological_distance
from orthography2ipa.registry import UnknownVariantWarning
from orthography2ipa.types import QualityTier, AncestorRole

ADSTRATE_STUBS = ["gn", "qu", "ay", "nah", "arn", "yua", "quc"]

# Adstrate nodes that started as bare stubs and have since been described up to
# a higher quality tier. They keep every adstrate-ancestry invariant below but
# no longer assert stub tier (quc: K'iche' now carries a cited grapheme/allophone
# inventory and is a modelled language in its own right, not only a placeholder
# for Guatemalan Spanish contact studies).
SKELETON_ADSTRATES = ["quc"]

# Adstrate nodes promoted all the way to `research` tier: a cited grapheme
# inventory, sources and a registered gold benchmark now exist (arn:
# Mapudungun's Alfabeto Mapuche Unificado orthography, checked against the
# WOLD gold sample; gn: Guaraní's achegety, checked against the wikipron and
# vox_communis golds), so these are modelled languages, not only placeholders
# for Spanish contact studies.
RESEARCH_ADSTRATES = ["arn", "gn"]

REGIONAL_STUBS = [
    "es-AR-x-cordoba", "es-AR-x-cuyo", "es-AR-x-norte", "es-AR-x-patagoni",
    "es-AR-x-litoral",
    "es-MX-x-norte",
    "es-CO-x-santande", "es-CO-x-valluno", "es-CO-x-llanero", "es-CO-x-pacifico",
    "es-PE-x-andino", "es-PE-x-amazonia",
    "es-CL-x-norte", "es-CL-x-chilote",
    "es-VE-x-zulia", "es-VE-x-andino", "es-VE-x-llanero",
    "es-BO-x-andino", "es-BO-x-camba",
    "es-EC-x-andino", "es-EC-x-costa",
]

# Regional nodes that started as stubs and have since been described up to a
# higher quality tier. They keep every regional-ancestry invariant below but no
# longer assert stub tier (es-MX-x-yucatan: Yucatec Maya substrate phonology
# now modelled — final /n/->[m], occlusive /b d g/, /x/->[h]).
RESEARCH_REGIONALS = ["es-MX-x-yucatan"]

# Union used by the resolve/ancestry/family invariants, which hold regardless
# of quality tier.
REGIONAL_NODES = REGIONAL_STUBS + RESEARCH_REGIONALS

NEW_NATIONALS = ["es-HN", "es-SV"]

# region code -> expected indigenous adstrate codes
REGION_ADSTRATE = {
    "es-AR-x-norte": {"qu"},
    "es-AR-x-patagoni": {"arn"},
    "es-AR-x-litoral": {"gn"},
    "es-MX-x-yucatan": {"yua"},
    "es-PE-x-andino": {"qu", "ay"},
    "es-CL-x-norte": {"ay"},
    "es-CL-x-chilote": {"arn"},
    "es-BO-x-andino": {"qu", "ay"},
    "es-BO-x-camba": {"gn"},
    "es-EC-x-andino": {"qu"},
}


# ---------------------------------------------------------------------------
# Every node resolves and is a stub with the right family
# ---------------------------------------------------------------------------
class TestNodesResolve:
    @pytest.mark.parametrize("code", ADSTRATE_STUBS + REGIONAL_NODES + NEW_NATIONALS)
    def test_resolves(self, code):
        spec = get(code)
        assert spec is not None
        assert spec.code == code

    def test_northern_chile_code(self):
        assert get("es-CL-x-norte").code == "es-CL-x-norte"

    def test_old_northern_chile_code_has_no_spec_of_its_own(self):
        with pytest.warns(UnknownVariantWarning):
            assert get("es-CL-x-andino").code == "es-CL"
        with pytest.raises(KeyError):
            get("es-CL-x-andino", strict=True)

    @pytest.mark.parametrize(
        "code",
        [c for c in ADSTRATE_STUBS if c not in SKELETON_ADSTRATES and c not in RESEARCH_ADSTRATES]
        + REGIONAL_STUBS + NEW_NATIONALS,
    )
    def test_is_stub_tier(self, code):
        assert get(code).quality is QualityTier.STUB

    @pytest.mark.parametrize("code", RESEARCH_REGIONALS + RESEARCH_ADSTRATES)
    def test_is_research_tier(self, code):
        assert get(code).quality is QualityTier.RESEARCH

    @pytest.mark.parametrize("code", SKELETON_ADSTRATES)
    def test_is_skeleton_tier(self, code):
        assert get(code).quality is QualityTier.SKELETON

    @pytest.mark.parametrize("code", REGIONAL_NODES + NEW_NATIONALS)
    def test_spanish_is_romance(self, code):
        assert {"Indo-European", "Romance", "Ibero-Romance"} <= set(get(code).family_path)

    @pytest.mark.parametrize("code", SKELETON_ADSTRATES + RESEARCH_ADSTRATES)
    def test_described_adstrate_has_inventory(self, code):
        spec = get(code)
        assert spec.graphemes
        assert spec.allophones

    @pytest.mark.parametrize(
        "code",
        [c for c in ADSTRATE_STUBS if c not in SKELETON_ADSTRATES and c not in RESEARCH_ADSTRATES],
    )
    def test_stub_adstrate_has_no_inventory(self, code):
        """A stub claims no phonology, so it carries no letter table."""
        spec = get(code)
        assert spec.graphemes == {}
        assert spec.allophones == {}


# ---------------------------------------------------------------------------
# Ancestry chains: parent role + es-419 + indigenous adstrate, no dangling refs
# ---------------------------------------------------------------------------
class TestRegionalAncestry:
    @pytest.mark.parametrize("code", REGIONAL_NODES)
    def test_single_parent_is_country(self, code):
        spec = get(code)
        parents = spec.get_ancestors(AncestorRole.PARENT)
        assert len(parents) == 1
        # parent code is the national variety (e.g. es-AR for es-AR-x-norte)
        assert code.startswith(parents[0].code + "-x-")

    @pytest.mark.parametrize("code", REGIONAL_NODES + NEW_NATIONALS)
    def test_es419_in_chain(self, code):
        assert linguatag.ancestry_similarity(code, "es-419", temporal_decay=False) > 0.0

    @pytest.mark.parametrize("code", REGIONAL_NODES + NEW_NATIONALS)
    def test_chain_reaches_medieval_castilian(self, code):
        """The full es-ES-x-medieval -> es-ES chain resolves transitively."""
        assert linguatag.ancestry_similarity(code, "es-ES", temporal_decay=False) > 0.0
        assert linguatag.ancestry_similarity(code, "es-ES-x-medieval", temporal_decay=False) > 0.0

    @pytest.mark.parametrize("code,expected", sorted(REGION_ADSTRATE.items()))
    def test_indigenous_adstrate_present(self, code, expected):
        adstrates = {a.code for a in get(code).get_ancestors(AncestorRole.ADSTRATE)}
        assert expected.issubset(adstrates)

    @pytest.mark.parametrize("code", REGIONAL_NODES + NEW_NATIONALS)
    def test_no_dangling_ancestor(self, code):
        """Every ancestor code must resolve — no missing-spec KeyError."""
        for anc in get(code).get_ancestors():
            assert get(anc.code) is not None


# ---------------------------------------------------------------------------
# Augmented existing nationals keep their parent field but gain adstrates
# ---------------------------------------------------------------------------
class TestNationalAugmentation:
    def test_es_mx_parent_field_preserved(self):
        # test_iberian_extended asserts es-MX/es-CL/es-VE/es-419 parent == es-ES
        assert get("es-MX").inherits == "es-ES"
        assert get("es-CL").inherits == "es-ES"

    @pytest.mark.parametrize("code,expected", [
        ("es-MX", {"nah", "yua"}),
        ("es-PE", {"qu", "ay"}),
        ("es-BO", {"qu", "ay"}),
        ("es-CL", {"arn"}),
        ("es-PY", {"gn"}),
        ("es-GT", {"quc"}),
    ])
    def test_national_indigenous_adstrate(self, code, expected):
        adstrates = {a.code for a in get(code).get_ancestors(AncestorRole.ADSTRATE)}
        assert expected.issubset(adstrates)

    def test_paraguay_guarani_weight_is_strong(self):
        gn = [a for a in get("es-PY").get_ancestors(AncestorRole.ADSTRATE)
              if a.code == "gn"][0]
        assert gn.weight >= 0.15


# ---------------------------------------------------------------------------
# Distance metrics run on the new stubs
# ---------------------------------------------------------------------------
class TestDistanceMetrics:
    def test_national_vs_castilian(self):
        d = phonological_distance(get("es-AR"), get("es-ES"))
        assert isinstance(d.combined, float)
        assert 0.0 <= d.combined <= 1.0

    def test_stub_vs_stub(self):
        d = phonological_distance(get("es-PE-x-andino"), get("es-BO-x-andino"))
        assert isinstance(d.combined, float)
        assert 0.0 <= d.combined <= 1.0

    def test_region_shares_adstrate_ancestry(self):
        """es-AR-x-litoral is ancestrally connected to Guaraní via adstrate."""
        assert linguatag.ancestry_similarity("es-AR-x-litoral", "gn", temporal_decay=False) > 0.0

    def test_andean_regions_closer_than_to_unrelated(self):
        """Two Andean stubs (shared es-419 + Quechua/Aymara) are closer to each
        other than a highland stub is to an unrelated language (Basque)."""
        andean = linguatag.ancestry_similarity("es-PE-x-andino", "es-BO-x-andino", temporal_decay=False)
        unrelated = linguatag.ancestry_similarity("es-PE-x-andino", "eu", temporal_decay=False)
        assert andean > unrelated
