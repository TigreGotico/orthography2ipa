"""Optional per-language IPA lexicon overlay.

A lexicon is a ``word<TAB>ipa`` TSV (UTF-8, NFC, first entry wins). Nothing is
bundled. The caller supplies a lexicon and gives it to one engine through
``Pipeline(lexicon=...)``. An engine with no lexicon takes the rules.

The transcription is a function of the spec, the input and the caller's
explicit configuration, never of the environment. Installing a provider
package only makes its lexicons discoverable, and entry points are read lazily:
never at import and never during transcription. Precedence is
the engine's lexicon, then ``spec.word_exceptions``, then the rules.

Contract, entry-point groups and examples: ``docs/guide/lexicon.md``.
"""
from __future__ import annotations

import json
import logging
import os
import unicodedata
import urllib.request
from importlib.metadata import EntryPoint, entry_points
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Union

from orthography2ipa.registry import get, resolve, resolves_exactly

_LOG = logging.getLogger(__name__)

__all__ = [
    "resolve_lexicon_source",
    "load_lexicon",
    "packaged_lexicon",
    "packaged_lexicon_sources",
    "packaged_fragments",
    "parse_lexicon_text",
    "validate_lexicon_text",
    "is_ipa_string",
]

#: Entry-point group through which an installed package supplies default
#: lexicons, one entry point per language code.
ENTRY_POINT_GROUP = "orthography2ipa.lexicons"

#: Entry-point group through which an installed package supplies the patches
#: for a code, read only by ``packaged_lexicon(code, patches=True)``.
PATCH_ENTRY_POINT_GROUP = "orthography2ipa.lexicon_patches"

#: Entry-point group through which an installed package supplies an IR fragment
#: for a code, read only by :func:`packaged_fragments`.
FRAGMENT_ENTRY_POINT_GROUP = "orthography2ipa.fragments"

#: Where fetched remote lexicons are cached.
CACHE_DIR = Path(
    os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")
) / "orthography2ipa" / "lexicons"

# entry-point group -> {resolved code -> provider entry point}, filled per
# group on its first discovery
_PACKAGED: Dict[str, Dict[str, EntryPoint]] = {}

# Non-letter IPA symbols allowed in a transcription: length/stress/tone marks,
# spacing modifiers (aspiration, palatalisation …), tie bars and the affricate
# ties, plus combining diacritics (voiceless ring, dental bridge, no-audible-
# release …). Base *letters* are validated separately by Unicode category.
_IPA_MODIFIERS = frozenset(
    "ːˑ"          # length
    "ˈˌ"          # primary / secondary stress
    "ʰʷʲˠˤʼⁿ"     # release / secondary-articulation / ejective / nasal-release
    "‿͜͡"          # linking / tie bars
    ".|‖"         # syllable / prosodic boundaries (tolerated, not required)
    "˥˦˧˨˩"        # tone letters
)


def _is_ipa_char(ch: str) -> bool:
    if ch in _IPA_MODIFIERS:
        return True
    cat = unicodedata.category(ch)
    # Combining marks (IPA diacritics) and letters (Latin + IPA Extensions,
    # e.g. ɡ ʃ ð ŋ ɐ ɹ ʊ) are the phonetic-symbol classes.
    if cat.startswith("M") or cat.startswith("L"):
        return True
    return False


def is_ipa_string(ipa: str) -> bool:
    """Return ``True`` when *ipa* is NFC and contains only IPA characters.

    "IPA characters" = phonetic letters (Latin + IPA-Extensions letters),
    combining diacritics, and the length/stress/tie/tone modifiers used in
    broad and narrow transcription. Whitespace, digits and ASCII punctuation
    (other than the tolerated prosodic boundaries) are rejected. An empty
    string is not a valid transcription.
    """
    if not ipa:
        return False
    if unicodedata.normalize("NFC", ipa) != ipa:
        return False
    return all(_is_ipa_char(ch) for ch in ipa)


def load_lexicon(source: Union[str, os.PathLike]) -> Dict[str, str]:
    """Read the lexicon at *source* into a ``{word: ipa}`` mapping.

    *source* is a local path, an ``http(s)://`` URL, or a Hugging Face id
    (``hf://<repo_id>/<path>``, optionally ``@<revision>``). The mapping is the
    caller's to give to :class:`~orthography2ipa.pipeline.Pipeline`, and this
    call sets no state.

    Raises
    ------
    FileNotFoundError
        A local source that does not exist.
    """
    path = resolve_lexicon_source(os.fspath(source))
    return parse_lexicon_text(path.read_text(encoding="utf-8-sig"))


def packaged_lexicon(code: str, patches: bool = False) -> Dict[str, str]:
    """The ``{word: ipa}`` mapping an installed package supplies for *code*.

    The mapping holds the exceptions, the words whose reading the spelling cannot
    determine. With *patches* ``True`` it also holds the patches, the words that the rules
    get wrong although a rule could reach them, and an exception wins over a patch for the
    same word. A spec inherits the lexicon of its ``lexicon_base``. Its own rows, and
    each ``word_exceptions`` entry that differs from that of the base, win over the
    inherited rows. The caller gives the mapping to a :class:`~orthography2ipa.pipeline.Pipeline`,
    and this call sets no state. Raises ``LookupError`` when no installed package supplies
    a lexicon file for *code* or its bases, or a patch file when *patches* is ``True``, and
    when the provider of one of these specs fails. It is never a quiet fall back.
    """
    lexicon: Dict[str, str] = {}
    resolved = resolve(code)
    words = get(resolved).word_exceptions or {}
    for owner, _, path in packaged_files(code, patches):
        rows = load_lexicon(path)
        if owner != resolved:
            theirs = get(owner).word_exceptions or {}
            rows = {word: ipa for word, ipa in rows.items() if words.get(word) in (None, theirs.get(word))}
        lexicon = {**rows, **lexicon}
    return lexicon


def packaged_files(code: str, patches: bool = False) -> List[Tuple[str, str, Path]]:
    """The ``(spec code, kind, file)`` rows that ``packaged_lexicon(code, patches)`` merges, the
    strongest first: the files of *code*, then those of each spec along ``lexicon_base``.

    A kind is ``"lexicon"`` or ``"patch"``. Raises ``LookupError`` when no spec of the
    chain has a file of a kind that the call asks for, and when a provider of the chain
    gives no file.
    """
    groups = {"lexicon": ENTRY_POINT_GROUP}
    if patches:
        groups["patch"] = PATCH_ENTRY_POINT_GROUP
    resolved = resolve(code)
    files = []
    base: Optional[str] = resolved
    while base:
        for kind, group in groups.items():
            if base not in _packaged_providers(group):
                continue
            path = _packaged_path(base, group)
            if path is None:
                raise LookupError(f"the {kind} file of {base!r} is not available: its provider failed, and the log has the reason")
            files.append((base, kind, path))
        base = get(base).lexicon_base
    for kind, group in groups.items():
        if kind not in {found for _, found, _ in files}:
            raise LookupError(
                f"no installed package supplies a {kind} file for {resolved!r}; "
                f"installed: {sorted(_packaged_providers(group)) or 'nothing'}")
    return files


def packaged_lexicon_sources(patches: bool = False) -> Dict[str, Path]:
    """The installed packaged lexicons, as ``{resolved code: local file}``.

    With *patches* ``True`` it lists the patch files instead. This lists them
    and enables nothing. A provider that fails is left out and logged at
    WARNING.
    """
    group = PATCH_ENTRY_POINT_GROUP if patches else ENTRY_POINT_GROUP
    found = {}
    for code in sorted(_packaged_providers(group)):
        path = _packaged_path(code, group)
        if path is not None:
            found[code] = path
    return found


def packaged_fragments(code: str) -> Tuple[dict, ...]:
    """The IR fragments an installed package supplies for *code*.

    A lexicon gives the reading of a whole word. A fragment gives the engine word data that
    the rules use: the stressed syllable of a word, which its inflected forms keep, the
    parts of a compound, and the sound rules of listed stems. The caller gives the result to ``Pipeline(fragments=...)``, and this
    call sets no state. Raises ``LookupError`` when no installed package supplies a
    fragment for *code*.
    """
    resolved = resolve(code)
    path = _packaged_path(resolved, FRAGMENT_ENTRY_POINT_GROUP)
    if path is None:
        raise LookupError(
            f"no installed package supplies a fragment for {resolved!r}; "
            f"installed: {sorted(_packaged_providers(FRAGMENT_ENTRY_POINT_GROUP)) or 'nothing'}")
    return (json.loads(path.read_text(encoding="utf-8")),)


def _packaged_providers(group: str = ENTRY_POINT_GROUP) -> Dict[str, EntryPoint]:
    """The entry points of *group*, by resolved spec code.

    Read once per process. An entry point must name a registered spec exactly;
    one that only a nearest-language guess would place is skipped, so a
    provider never lands on a spec it did not name. When two providers serve
    one spec, the one named for the exact resolved code wins, then the first
    by distribution and entry-point name.
    """
    if group in _PACKAGED:
        return _PACKAGED[group]
    candidates = []
    for ep in entry_points(group=group):
        if resolves_exactly(ep.name):
            candidates.append((resolve(ep.name), ep))
        else:
            _LOG.warning("lexicon provider %r names no registered spec; skipped",
                         ep.name)
    candidates.sort(key=lambda c: (c[1].name != c[0],
                                   c[1].dist.name if c[1].dist else "",
                                   c[1].name))
    found: Dict[str, EntryPoint] = {}
    for code, ep in candidates:
        if code in found:
            _LOG.warning("lexicon providers %r and %r both serve %r; using %r",
                         found[code].value, ep.value, code, found[code].value)
        else:
            found[code] = ep
    _PACKAGED[group] = found
    return found


def _packaged_path(code: str, group: str = ENTRY_POINT_GROUP) -> Optional[Path]:
    """The file a provider in *group* supplies for resolved *code*, or ``None``."""
    ep = _packaged_providers(group).get(code)
    if ep is None:
        return None
    try:
        path = Path(ep.load()(ep.name))
    except Exception as exc:
        _LOG.warning("lexicon provider %r failed for %r: %s", ep.value, code, exc)
        return None
    if not path.is_file():
        _LOG.warning("lexicon provider %r returned %s, which is not a file",
                     ep.value, path)
        return None
    return path


def resolve_lexicon_source(source: str) -> Path:
    """Resolve a lexicon *source* to a local file, fetching it if remote.

    Local paths are returned as-is. ``http(s)://`` URLs and ``hf://`` ids are
    downloaded once into :data:`CACHE_DIR` and reused on later calls.

    Raises
    ------
    FileNotFoundError
        A local source that does not exist.
    """
    if source.startswith("hf://"):
        return _fetch_hf(source[len("hf://"):])
    if source.startswith(("http://", "https://")):
        return _fetch_url(source)
    path = Path(source).expanduser()
    if not path.is_file():
        raise FileNotFoundError(f"lexicon not found: {source}")
    return path


def _cache_path(key: str) -> Path:
    safe = "".join(c if c.isalnum() or c in "-._" else "_" for c in key)
    return CACHE_DIR / safe


def _fetch_url(url: str) -> Path:
    dest = _cache_path(url)
    if dest.is_file():
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url) as resp:              # noqa: S310 - caller-supplied
        data = resp.read()
    dest.write_bytes(data)
    return dest


def _fetch_hf(spec: str) -> Path:
    """Fetch ``<repo_id>/<path>[@<revision>]`` from the Hugging Face Hub.

    Needs ``huggingface_hub``; it is an optional dependency because a lexicon
    is optional and the library must import without network machinery.
    """
    ref, _, revision = spec.partition("@")
    owner, repo, *rest = ref.split("/")
    if not rest:
        raise ValueError(
            f"hf lexicon must be 'hf://<owner>/<repo>/<file>', got 'hf://{spec}'"
        )
    try:
        from huggingface_hub import hf_hub_download
    except ImportError as exc:                              # pragma: no cover
        raise ImportError(
            "a hf:// lexicon needs huggingface_hub — "
            "pip install orthography2ipa[hf]"
        ) from exc
    return Path(hf_hub_download(
        repo_id=f"{owner}/{repo}",
        filename="/".join(rest),
        revision=revision or None,
        repo_type="dataset",
    ))


def parse_lexicon_text(text: str) -> Dict[str, str]:
    """Parse TSV *text* into a ``{word: ipa}`` map, first entry winning.

    Blank lines are skipped. Each non-blank line must be ``word<TAB>ipa``;
    the word is NFC-normalised (keys are stored as-authored, i.e. already
    lowercase in a well-formed file — see :func:`validate_lexicon_text`).
    A duplicate word keeps the FIRST occurrence (sorted files make "first"
    deterministic).
    """
    out: Dict[str, str] = {}
    for line in text.split("\n"):
        if not line or not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) != 2:
            continue
        word = unicodedata.normalize("NFC", parts[0])
        ipa = unicodedata.normalize("NFC", parts[1])
        if word and ipa and word not in out:
            out[word] = ipa
    return out


def validate_lexicon_text(text: str) -> List[Tuple[int, str]]:
    """Validate a lexicon TSV body; return a list of ``(line_no, reason)``.

    An empty list means the file is clean. Checks, per non-blank line:

    - exactly one TAB (``word<TAB>ipa`` shape);
    - word and IPA both non-empty;
    - word is NFC and lowercase (``word == word.lower()``), with no space beside it;
    - IPA is NFC and contains only IPA characters (:func:`is_ipa_string`);
    - the word is not a duplicate of an earlier line.

    Run it over a lexicon before an engine reads it.
    """
    problems: List[Tuple[int, str]] = []
    seen: set = set()
    for i, line in enumerate(text.split("\n"), start=1):
        if not line or not line.strip():
            continue
        parts = line.split("\t")
        if len(parts) != 2:
            problems.append((i, f"expected 'word<TAB>ipa', got {len(parts)} fields"))
            continue
        word, ipa = parts
        if not word or not ipa:
            problems.append((i, "empty word or IPA"))
            continue
        if unicodedata.normalize("NFC", word) != word:
            problems.append((i, f"word not NFC-normalised: {word!r}"))
        if word != word.strip():
            problems.append((i, f"space beside the word: {word!r}"))
        if word != word.lower():
            problems.append((i, f"word not lowercase: {word!r}"))
        if not is_ipa_string(ipa):
            problems.append((i, f"IPA not NFC / not IPA-only: {ipa!r}"))
        if word in seen:
            problems.append((i, f"duplicate word: {word!r}"))
        seen.add(word)
    return problems
