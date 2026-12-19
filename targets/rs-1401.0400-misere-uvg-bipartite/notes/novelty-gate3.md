# Gate 3 Novelty Receipt — `targets/rs-1401.0400-misere-uvg-bipartite`

- **Checked UTC:** `2026-12-14T18:24:32Z` – `2026-12-14T18:25:30Z`
- **Checker:** `wch-1b` (independent of Gate 2 `wch-2b`)
- **Verdict:** **PASS** — no prior proof, preprint, repo, or formalization settling the complexity of misère `Undirected Vertex Geography` on bipartite graphs (`Renault & Schmidt`, `arXiv:1401.0400v2` §4 / *TCS* 590 (2015) 60–66) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):**
   - `grep -inE "1401\.0400|vertex geography|misere.*geography|renault.*schmidt|tcs\.2015\.06\.034" RESULTS.md` → `0` hits.
   - Sister target `rs-1401.0400-misere-nimg-mr-bipartite` is a disjoint problem (`NimG-MR`).
2. **Local snapshot corpus (`tools/novelty_grep.py`, `925` files):**
   - Broad query hit only unrelated surname matches (`Johannes Schmidt`, `Simon Schmidt` quantum sampling, `Waldschmidt`, `GramSchmidt`, `renault-five-speed`). Exact follow-up query (`"1401.0400" "misere-uvg" "undirected vertex geography" "tcs.2015.06.034" "misere vertex geography"`) confirmed `0` relevant hits (see verification command output).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"undirected vertex geography"`, `"misere vertex geography"`, `"1401.0400"`, `"Renault Schmidt"` → `counts={}` on all 4 queries.
4. **Live GitHub (`gh search code`, `gh search issues`):**
   - `gh search code '"vertex geography" bipartite misere'` → `[]`.
   - `gh search code '"misere" "undirected vertex geography"'` → `[]`.
   - `gh search issues '"vertex geography" bipartite'` → `[]`.
5. **Live arXiv API (`tools/arxiv_fetch.py query --max-age 3600`):**
   - `'(all:"vertex geography" OR all:"undirected geography") AND (all:"bipartite" OR all:"misere" OR all:"misère")'` → `3` results only: `1401.0400v2` (source), `2106.02114v1` (FOCS 2021 Grundy values, normal play), `2611.24709v1` (Nov 2026 `UIR_3` height-3 undirected geography, normal play; full PDF confirmed `0` hits for `misère`/`misere`/`Renault`/`Schmidt`/`1401.0400` during Gate 2 check of `nimg-mr`).
6. **Citation sweeps (`10.1016/j.tcs.2015.06.034`):**
   - OpenCitations `2/2` unchanged (`10.1214/16-aap1190` random trapping games, `10.1109/focs52979.2021.00119` Grundy values); Gate 2 S2 `4/4` also confirmed only those plus 2016 survey and 2015 HDR thesis.
7. **Live Web Search (`google_search`, 2 queries):**
   - `"undirected vertex geography" "misere" OR "misère" "bipartite" "PSPACE" OR "polynomial"`, `"Renault" "Schmidt" "vertex geography" "bipartite" solved OR PSPACE-complete` → `0` competing resolutions.

## Uncovered Scope

- OpenAlex API returned HTTP 429 (`daily_budget` exhausted; resets midnight UTC) — compensated via OpenCitations + Gate 2 S2 check.
- Paywalled / unindexed full texts not directly inspected: `10.1016/j.tcs.2015.06.034` journal PDF (checked via `arXiv:1401.0400v2`) and `2015 HDR thesis`.
