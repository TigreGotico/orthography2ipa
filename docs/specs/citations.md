# Citation status

<!-- agent-hint
covers: the citation fields of a rule, how the report derives a status for each rule, and the totals
source: `scripts/citation_report.py`, `docs/evaluation/generated/citation_status.json`, `orthography2ipa/schema.py`
generated: no
verify: `PYTHONPATH=$PWD python scripts/citation_report.py --check`
see: `docs/contributing/citations.md`, `docs/specs/bibliography.md`
-->

Each rule in `allophone_rules` and `sandhi_rules` has a citation status: `cited`, `inferred`, `partial` or `unsourced`. The status tells a reader whether a source supports the rule. [`scripts/citation_report.py`](../../scripts/citation_report.py) derives the status of every rule of every spec, stubs included, and writes the counts to [`citation_status.json`](../evaluation/generated/citation_status.json).

## Fields of a rule

A rule can carry three optional fields. A rule without them stays valid, and the report derives its status from its notes. The loader and the IR ignore these fields.

| Field | Value |
| :--- | :--- |
| `source_id` | The `id` of an entry in the `sources` list of the same spec. The schema rejects any other value |
| `locator` | The page or section in that source, for example `p. 46` or `§6` |
| `citation_status` | `cited`, `inferred`, `partial` or `unsourced`. `cited` needs a `source_id` |

## Statuses

| Status | Meaning |
| :--- | :--- |
| `cited` | A source of the spec supports the rule, and the notes give the page or section |
| `inferred` | A source is named, with no page or section |
| `partial` | A source reports the change, but not its exact value or scope. Explicit only: the report never derives it |
| `unsourced` | No source supports the rule |

## How the report derives a status

The first matching line decides.

1. The rule has a `citation_status`: the report uses it.
2. The rule has a `source_id` and a `locator`: `cited`.
3. The notes contain `UNSOURCED`: `unsourced`.
4. The notes name no source: `unsourced`.
5. The notes say that no citation exists: `inferred` if they also give a source with a locator, else `unsourced`.
6. The notes give a locator: `cited`.
7. Otherwise: `inferred`.

A source is named by an id, a title or an author from the spec's `sources`. An author and a year also name a source.

Wording that says no citation exists includes "no citation", "not obtainable", "not asserted", "no source in this spec" and "no source states".

A locator is one of these forms:

- `p.`, `pp.`, `§`, `page`, `section`, `table`, `ch.`, `chapter` or `fn.`, then a number.
- A year, a colon and a page, such as `Keane 2004: 111-116`.
- A journal volume, issue and page, such as `8(1-2):80`.
- `Base` and a numeral.

The test in `tests/test_citation_report.py` keeps the number of `unsourced`, `inferred` and `partial` rules of each spec at or below the committed count. A new rule must carry a citation.

## Totals

`citation_status.json` holds the counts of each spec that has rules of its own. It covers all spec files, stubs included, in one file. The committed file has 3,580 rules in 220 specs: 1,781 `cited`, 772 `inferred`, 501 `partial` and 526 `unsourced`. A stub rule whose notes name no source is `unsourced`. Run `python scripts/citation_report.py --totals` to print the totals per status and the number of specs.

An allophone rule of a spec with the id of a rule of an inherited spec (`inherits` or a `*_base` key) and no `phonemes` only switches that rule off. The report does not count it, because the spec defines no rule. An override that has `phonemes` is a rule of the spec. The report counts it in the spec with its own status.

`python scripts/citation_report.py --write` refuses to raise the `unsourced`, `inferred` or `partial` count of a spec. It prints each rise as `spec: status +n`. Cite the new rules, or pass `--allow-increase` when a rise is intended.

## Limits

The report reads the text of the notes, so it can be wrong for a single rule. The explicit fields override the derivation. Set `source_id`, `locator` and `citation_status` on a rule to correct its status.

These limits are known:

- A source that has no author and year in the note, and is not in the `sources` of the spec, is not recognised. Infopédia is an example.
- The word `UNSOURCED` in a note wins over a locator in the same note.
- A phrase such as "no source states" downgrades the rule even when the note says it about a side detail.

Two seeded samples of 20 rules per status, read by hand, gave these worst counts of wrong statuses: `cited` 1, `inferred` 2 and `unsourced` 3. The two `inferred` errors came from a footnote locator and the phrase "no source read", and the report now handles both. The `unsourced` errors came from the Hindi rules, whose notes cite Ohala with a page and also name an unsourced work.

---
[← Bibliography](bibliography.md) · [Home](../index.md) · [Writing a language spec →](../contributing/spec_authoring.md)
