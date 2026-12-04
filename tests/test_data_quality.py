"""Permanent data-quality guards over the language spec library.

Validates:
- Every spec declares an explicit quality tier in its JSON file
- Every non-stub spec for a living language resolves (after ancestry
  inheritance) to a non-empty grapheme AND allophone inventory
- Stub tier is reserved for placeholders: a stub may be empty, anything
  else may not
"""
import json
import pathlib
import re

import pytest

from orthography2ipa import get
from orthography2ipa.types import QualityTier

DATA_DIR = (pathlib.Path(__file__).parent.parent
            / "orthography2ipa" / "data")
ALL_CODES = sorted(p.stem for p in DATA_DIR.glob("*.json"))


@pytest.mark.parametrize("code", ALL_CODES)
def test_explicit_quality_tier(code):
    """The quality tier is part of the contract — never left implicit."""
    raw = json.loads((DATA_DIR / f"{code}.json").read_text(encoding="utf-8"))
    assert raw.get("quality") in ("stub", "skeleton", "research",
                                  "production"), (
        f"{code}.json has no explicit quality tier"
    )


@pytest.mark.parametrize("code", ALL_CODES)
def test_positional_graphemes_never_key_on_inert_coda(code):
    """A ``positional_graphemes`` entry must never be keyed on ``coda``.

    The beam resolver derives its position list in ``grapheme_positions``,
    which never yields ``GraphemePosition.CODA`` — a syllable-coda consonant
    is reached as ``word_final`` (final position) or ``before_consonant``
    (pre-consonantal position). A positional override keyed on ``coda`` is
    therefore inert: it can never fire. Genuine syllable-coda phonology
    belongs in an allophone rule (``syllable_position: "coda"``), which is a
    separate, syllabifier-driven mechanism and is unaffected by this guard.
    """
    raw = json.loads((DATA_DIR / f"{code}.json").read_text(encoding="utf-8"))
    pg = raw.get("positional_graphemes") or {}
    offenders = [
        g for g, pos_map in pg.items()
        if isinstance(pos_map, dict) and "coda" in pos_map
    ]
    assert not offenders, (
        f"{code}.json: positional_graphemes keyed on the inert 'coda' "
        f"position for {offenders} — use 'word_final'/'before_consonant', "
        f"or move genuine coda phonology to an allophone rule"
    )


@pytest.mark.parametrize("code", ALL_CODES)
def test_non_stub_resolves_to_content(code):
    """A spec above stub tier must resolve to usable G2P data.

    Empty inventories are only acceptable on stubs; a living language
    advertised as skeleton or better must transcribe something.
    """
    spec = get(code)
    if spec.quality is QualityTier.STUB:
        return
    is_extinct = (spec.timespan is not None
                  and spec.timespan.end_year is not None)
    if is_extinct and not spec.graphemes and not spec.allophones:
        pytest.fail(
            f"{code} is an extinct metadata-only placeholder — its quality "
            f"tier should be 'stub', not '{spec.quality.value}'"
        )
    assert spec.graphemes, f"{code} ({spec.quality.value}) has no graphemes"
    assert spec.allophones, f"{code} ({spec.quality.value}) has no allophones"


# Stub specs allowed to carry a letter table of their own without a base,
# because a source listed in the spec supports the table. Each value names
# that source. Such a spec is a promotion candidate, not a stub.
STUB_TABLE_EXEMPTIONS: dict[str, str] = {}


@pytest.mark.parametrize("code", ALL_CODES)
def test_stub_carries_no_table_of_its_own(code):
    """A stub claims no phonology (QualityTier.STUB: code, name, family and
    script only), so it carries no letter table of its own. A stub dialect
    may still state a small delta over the base it inherits a table from.

    An invented table on a stub hides StubSpecWarning and makes the engine
    print IPA that no source supports.
    """
    raw = json.loads((DATA_DIR / f"{code}.json").read_text(encoding="utf-8"))
    if raw.get("quality") != "stub" or code in STUB_TABLE_EXEMPTIONS:
        return
    if not raw.get("graphemes") and not raw.get("positional_graphemes"):
        return
    assert raw.get("graphemes_base") or raw.get("positional_graphemes_base"), (
        f"{code}.json is a stub with a grapheme table and no base to "
        f"inherit from: remove the table, or cite the source that supports "
        f"it and promote the spec"
    )


_INHERITANCE_CLAIM = re.compile(r"inherit|share|same", re.I)
_NEGATION = re.compile(r"\b(no|not|nothing|never|neither|nor|without)\b", re.I)


@pytest.mark.parametrize("code", ALL_CODES)
def test_empty_spec_does_not_claim_to_inherit_from_its_parent(code):
    """A spec that resolves to no graphemes must not say it inherits one.

    ``parent`` is genealogy only — ``InheritanceMode.OWN_ONLY`` in
    ``FIELD_INHERITANCE`` — so no grapheme data crosses it. Data inheritance
    runs over ``graphemes_base``, which the JSON loader resolves separately.
    A spec that declares a parent, declares no ``graphemes_base``, and whose
    notes tell the reader it therefore uses the parent's system is describing
    a mechanism that does not exist: it silently transcribes every input to
    the empty string. Either declare the ``graphemes_base`` edge, or say in
    the notes that the table is empty. cbk-PH-x-cavite and cbk-PH-x-ternate both
    made this claim against cbk-PH and returned silence for every word.

    A negated sentence ("nothing is inherited from cbk-PH") is the honest
    disclosure this guard wants, so negation clears it.
    """
    raw = json.loads((DATA_DIR / f"{code}.json").read_text(encoding="utf-8"))
    parent = raw.get("inherits")
    if not parent or get(code).graphemes:
        return
    if not get(parent).graphemes:
        return  # parent carries no table either — nothing was promised
    offenders = [
        s for s in re.split(r"(?<=[.;])\s+", raw.get("notes") or "")
        if parent in s and _INHERITANCE_CLAIM.search(s) and not _NEGATION.search(s)
    ]
    assert not offenders, (
        f"{code}.json resolves to an empty grapheme table yet its notes claim "
        f"it takes the system of '{parent}': {offenders}. 'inherits' carries no "
        f"data; declare 'graphemes_base' or correct the notes"
    )
