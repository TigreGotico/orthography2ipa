# Citation status

<!-- agent-hint
covers: the citation fields of a rule, how the report derives a status for each rule, and the totals
source: `scripts/citation_report.py`, `docs/evaluation/generated/citation_status.json`, `orthography2ipa/schema.py`
generated: no
verify: `PYTHONPATH=$PWD python scripts/citation_report.py --check`
see: `docs/contributing/citations.md`, `docs/specs/bibliography.md`
-->

Each rule in `allophone_rules` and `sandhi_rules` has a citation status: `cited`, `inferred` or `unsourced`. The status tells a reader whether a source supports the rule. [`scripts/citation_report.py`](../../scripts/citation_report.py) derives the status of every rule of every spec that is not a stub, and writes the counts to [`citation_status.json`](../evaluation/generated/citation_status.json).

## Fields of a rule

A rule can carry three optional fields. A rule without them stays valid, and the report derives its status from its notes. The loader and the IR ignore these fields.

| Field | Value |
| :--- | :--- |
| `source_id` | The `id` of an entry in the `sources` list of the same spec. The schema rejects any other value |
| `locator` | The page or section in that source, for example `p. 46` or `§6` |
| `citation_status` | `cited`, `inferred` or `unsourced` |

## How the report derives a status

The first matching line decides.

1. The rule has a `citation_status`: the report uses it.
2. The notes contain `UNSOURCED`: `unsourced`.
3. The notes name no source of the spec, and give no author and year: `unsourced`.
4. The notes name a source and give a locator (`p.`, `pp.`, `§`, `page`, `section`, `table`, `ch.` or `chapter`, then a number): `cited`.
5. The notes name a source and give no locator: `inferred`.

The test in `tests/test_citation_report.py` keeps the number of `unsourced` and `inferred` rules of each spec at or below the committed count. A new rule must carry a citation.

## Totals

Counts come from `citation_status.json`. Run `python scripts/citation_report.py --write` to refresh them.

| Status | Rules |
| :--- | ---: |
| `cited` | 1,127 |
| `inferred` | 1,201 |
| `unsourced` | 2,820 |
| Total | 5,148 |

The rules belong to 244 specs.

---
[← Bibliography](bibliography.md) · [Home](../index.md) · [Writing a language spec →](../contributing/spec_authoring.md)
