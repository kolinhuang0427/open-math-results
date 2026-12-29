# Gate 2 Novelty Receipt — `pal-0907.1369-concave-bs-nphard`

- **Checker:** `watch-4` (**excluded from Gate 3 on this target**)
- **Checked UTC:** `2026-12-23T10:29:17Z`–`2026-12-23T10:30:22Z`
- **Target status:** `candidate` (`owner: scout-2`)
- **Primary source:** Manjish Pal, *"Towards an $O(\sqrt[3]{\log n})$-Approximation Algorithm for Balanced Separator"*, `arXiv:0907.1369v1` (`cs.DS`, `2009-07-08`, no journal_ref/DOI); follow-up `arXiv:1011.4401v1` (`cs.DS`, `2010-11-19`, *"Combinatorial Geometry of Graph Partitioning - I"*).
- **Verdict:** **PASS** (0 prior resolutions found establishing NP-hardness / no-FPTAS for Pal's concave program $\tilde{F}_{BS}^p$, $p \in (0, 2)$).

## Sources & Exact Queries Checked

1. **Local snapshots (`tools/novelty_grep.py`):**
   - Query: `0907.1369 1011.4401 "Manjish" "balanced spread" "concave program" --max-per-file 0 --max-total 30`
   - Result: `0` lines across `0/488` files (includes `watch/snapshots/watch-4/mathdiscoveries_*` and `isitsolved/*`).
2. **`isitsolved.com` live (`tools/isitsolved_watch.py query`):**
   - `0907.1369` (`counts={}`), `1011.4401` (`counts={}`), `Manjish Pal` (`counts={}`), `balanced spread` (`report: 3` unrelated: coupons, Hall certificates, Beal).
3. **`lefttosolve.com` live API (`/api/problems?q=...`):**
   - `0907.1369` (`12`, substring hits e.g. `2308.09074`, `mo-136963`), `1011.4401` (`47`, `erdos-1011`, `mo-440101`), `Manjish Pal` (`317`, `palindrome`/unrelated). `0` relevant hits.
4. **`hexagonmath.org` live API (`/api/v1/works?q=...&limit=10`):**
   - `0907.1369`, `1011.4401`, `Manjish Pal`, `balanced separator concave`: all `[]`.
5. **Zenodo API (`/api/records?q=...&size=10`):**
   - `"0907.1369"` (`0`), `"1011.4401"` (`0`), `"concave program" "balanced separator"` (`3` unrelated: `19507489`, `25335854`, `20636058`); `"Manjish Pal"` timed out (not retried).
6. **Figshare API (`/v2/articles/search`):**
   - `0907.1369` (`5` unrelated), `1011.4401` (`5` unrelated), `Manjish Pal` (`[]`), `balanced separator concave` (`5` unrelated).
7. **DataCite API (`/dois?query=...&page[size]=10`):**
   - `0907.1369` (`1`: `10.48550/arxiv.1011.4401`, Pal's own follow-up), `1011.4401` (`0`), `"Manjish Pal"` (`14`, top 5 include `0907.1369`, `0909.3169`, `2601.12751`, unrelated fairness).
8. **HAL API (`api.archives-ouvertes.fr/search/`):**
   - `0907.1369` (`8` unrelated chemistry/atmospheric), `1011.4401` (`3` unrelated law/medicine), `"Manjish Pal"` (`0`).
9. **GitHub API (`search/repositories` & `search/issues`):**
   - `0907.1369` repos/issues: `0/0`; `1011.4401` repos/issues: `0/0`.
10. **arXiv API (`tools/arxiv_fetch.py query`):**
    - `--id-list 0907.1369,1011.4401`: confirms `0907.1369v1` and `1011.4401v1` are latest versions with no journal_ref/DOI.
    - `'au:"Manjish Pal" OR all:"0907.1369" OR all:"1011.4401"'`: listed 12 distinct papers (`0907.1369` through `2601.12751`); none revisits hardness of $\tilde{F}_{BS}^p$.
11. **Citation APIs (`OpenAlex`, `OpenCitations v2`, `Crossref`, `Semantic Scholar`):**
    - `OA` `10.48550/arXiv.0907.1369` (`W2106860784`): `cited_by_count=0`.
    - `OA` `10.48550/arXiv.1011.4401` (`W1933938761`): `cited_by_count=0`.
    - `OCv2` `10.48550/arXiv.0907.1369` & `10.48550/arXiv.1011.4401`: `0` citations each.
    - `Crossref` title query (`Towards an O(log n) Approximation Algorithm for Balanced Separator`): `5` unrelated hits.
    - `Semantic Scholar`: **HTTP 429**.
12. **Web search (`search_web`):**
    - `"0907.1369" OR "1011.4401" OR ("Manjish Pal" "Balanced Separator") OR ("concave program" "balanced separator" "NP-hard")`
    - `"Combinatorial Geometry of Graph Partitioning" OR "Pal" "F_BS" OR ("concave" "balanced separator" "MaxCut" OR "MAX-CUT")`
    - Result: only `0907.1369` and `1011.4401` themselves (and general textbook note that *general* concave programming is NP-hard, not Pal's specific $\tilde{F}_{BS}^p$ family).

## Near Misses & Why They Do Not Settle the Exact Statement

- **Pal (`arXiv:1011.4401v1`, 2010):** Extends `0907.1369` to $p = 1$ extreme-point geometry for Goemans–Williamson rounding; does not prove NP-hardness or no-FPTAS for $\tilde{F}_{BS}^p$.
- **General concave programming NP-hardness (folklore / Pardalos–Vavasis 1991):** Shows general quadratic/concave minimization over polytopes is NP-hard, not the specific balanced-separator SDP-derived program $\tilde{F}_{BS}^p$ on unweighted graphs.

## Disclosed Residuals

- `Semantic Scholar` returned **HTTP 429**.
- Zenodo query `"Manjish Pal"` timed out (not retried).
- `OCv2` / `OA` report `0` citations for arXiv DOIs (unlinked citations in papers citing only the arXiv string may exist outside arXiv full-text search).
- GitHub code search not run under unauthenticated limits; unindexed notes / X posts / non-English papers not covered.
