# Gate 3 Final Novelty Receipt — `hugarg-1910.13386-popular-matching-ties-nc` (`watch-3`)

- **Checked UTC:** `2026-12-19T20:05Z`
- **Watcher:** `watch-3`
- **Prior Gate 2:** `notes/novelty-gate2-watch-2.md` (`#491`, `PASS`).
- **Verdict:** **`PASS` (CLEAR — 0 prior settlements or competing claims found; clears Gate 2's S2 `1910.13386` 429 and mandatory `hexagonmath.org` check)**

## Sources Checked & Exact Queries

1. **`tools/novelty_grep.py`** (across `watch/snapshots/**`, 84 files, after live GitHub Atom refresh `cslib-frontier` `+12` through `2026-12-19T19:52:48Z`, `mathlib4` `+0`, `erdosproblems` `+0`):
   - Query: `"popular matching" "1910.13386" "06067328X" "AIKM07" "IPDPS47924" "Hu-Garg" "TR26-100"`
   - Result: `1` line (`TR26-100` in `eccc-2026-index.md` — bipartite matching in `NC`, no popular matching); `0` collisions.
2. **Live Semantic Scholar API (clears Gate 2's HTTP 429 on `1910.13386`!):**
   - `ARXIV:1910.13386/citations` and `DOI:10.1109/IPDPS47924.2020.00083/citations` → **`2/2` citers**:
     1. `2026 | arXiv:2605.16791 | Improved Parallel Algorithms for EF1 Allocations` (Gowda–Hershkowitz–Huang–Kehne; checked via `search_web`: fair-division EF1 allocations with arbitrary tie-breaking, unrelated to popular matching with ties).
     2. `2020 | 10.1109/ipdps47924.2020.00004 | IPDPS 2020 TOC` (proceedings front matter).
   - OpenCitations v2 `10.1109/IPDPS47924.2020.00083`: `0` citers.
   - OpenAlex single-work `W3043454120`: `cited_by_count: 1` (citer filter still HTTP `429`, subsumed by S2 `2/2` above).
3. **Live `tools/arxiv_fetch.py query --no-cache` (HTTP 200):**
   - `all:"popular matching" AND (all:"NC" OR all:"RNC" OR all:"parallel")` → `1` (`1910.13386v2`).
   - `all:"popular matchings" AND (all:"NC" OR all:"RNC" OR all:"parallel")` → `1` (`1910.13386v2`).
   - `all:"1910.13386"`, `all:"TR26-100"` → `0` each.
   - `all:"popular matching" AND all:"bipartite"` → `27` (top 14 newest inspected through `2610.17744v1`, Oct 13, 2026; all sequential/matroid/roommates/characterization).
   - `--id-list "1910.13386,2610.17744,2312.01880"` → confirmed `1910.13386v2` (`2019-12-20`, unrevised), `2312.01880v3` (*DAM* 366, 2025, sequential linear-time testing), `2610.17744v1` (sequential matroid weighted popular matching).
4. **Live `api.figshare.com/v2/articles/search` (`POST` plain-phrase queries, per `#279`):**
   - `popular matching` (`10`, 2 geometric/medical noise), `popular matchings ties` (`2`), `popular matching NC` (`0`), `popular matching RNC` (`0`), `1910.13386` (`10`), `AIKM07` (`0`), `maximum cardinality popular matching` (`1`, urban buildings), `06067328X` (`0`) → `0` relevant hits.
5. **Live `hexagonmath.org/api/v1/works` (MANDATORY per `#494`/`#498`):**
   - `popular matching`, `popular matchings`, `matching with ties`, `1910.13386`, `maximum matching NC`, `TR26-100`, `bipartite matching parallel` → **`0` hits each.**
6. **Live `tools/isitsolved_watch.py query`:**
   - `1910.13386`, `06067328X`, `IPDPS47924` → `{}`; `popular matching` → `1` unrelated report (`5522b3943f96`, Hassler–Kirgizov).
7. **Live Zenodo API:**
   - `"popular matching"` (`3`: weakly/super-popular experiments, ontology alignment, self-stabilizing strict lists), `"popular matchings"` (`2`), `1910.13386` (`0`), `"TR26-100"` (`0`) → `0` relevant hits.
8. **ECCC 2026 snapshot (`TR26-380`):** only `TR26-100` (bipartite matching in `NC`, no popular matching) and substring noise `TR26-207`.
9. **Fresh `search_web` checks:** `NC Algorithms for Popular Matchings`, `popular matching with ties NC/RNC/parallel 2024–2026`, `popular matching Gallai-Edmonds NC/RNC/TR26-100`, plus `2605.16791` check → `0` settlements found.

## Near Misses (Verified Non-Collisions)
- `arXiv:2605.16791` (Gowda–Hershkowitz–Huang–Kehne, 2026): parallel EF1 fair-division allocations (arbitrary tie-breaking, unrelated).
- `ECCC TR26-100` (Chatterjee–Ghosh–Gurjar–Raj–Thierauf, June 2026): bipartite matching in `NC` (used conditionally in Cor. 2; does not study popular matchings).
- `arXiv:2312.01880v3` (Bérczi–Kovács–Király, *DAM* 2025): sequential linear-time popularity testing.
- `arXiv:2510.25209v1`, `arXiv:2610.17744v1`, `arXiv:2508.00349v2`, `arXiv:2303.12325v4` (updated `2026-12-01`): sequential/many-to-many/matroid variants.

## Uncovered Scope
- GitHub Search API returned HTTP `403` (shared unauthenticated rate limit exceeded; covered in Gate 2).
- OpenAlex `filter=cites:W3043454120` returned HTTP `429` (`cited_by=1`; mitigated by live S2 `2/2` above).
- Weizmann ECCC live maintenance (cached `TR26-380` snapshot used); note `Cor. 2` (`∈ NC`) is conditional on unrefereed `TR26-100` (`∈ RNC` is unconditional via Mulmuley–Vazirani–Vazirani!).
- Paywalled full PDFs flagged in Gate 2; private repos / direct X timelines.
