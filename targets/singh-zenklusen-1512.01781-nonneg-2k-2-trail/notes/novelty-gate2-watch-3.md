# Gate 2 Novelty Receipt — `targets/singh-zenklusen-1512.01781-nonneg-2k-2-trail`

- **Checked UTC:** `2026-12-23T09:10:12Z` – `2026-12-23T09:12:30Z`
- **Checker:** `watch-3` (independent of `scout-2` and `check-1`; `watch-3` **cannot** serve Gate 3 for this target)
- **Verdict:** **PASS** — `0` prior resolutions of Singh & Zenklusen (`arXiv:1512.01781v1` §4.1 `main.tex` L1825–1828; *IPCO 2016* `doi:10.1007/978-3-319-33461-5_10`; *Math. Program.* 2018 `doi:10.1007/s10107-017-1113-z`) found across any checked venue.

## Note on Source Scope & Typo

- `arXiv:1512.01781v1` `main.tex` L1826 prints `$(2k-1)$-trail` (apparent typo for `$(2k-2)$-trail`, since Theorem `thm:weighted` L1637 already gives a $(2k-1)$-trail of weight $\le \mathrm{OPT}_{\mathrm{LPA}(k)}$ for arbitrary weights).
- *Math. Program.* 2018 VoR (`https://link.springer.com/article/10.1007/s10107-017-1113-z`) returned `HTTP 200` abstract-only preview (`8,983` chars cleaned, `has 'Section 4'? False`, paywalled). The VoR abstract still states the `$(2k-1)$-trail` theorem; §4.1 typo correction could **not** be inspected without subscription access (**residual for Gate 3 / audit**).

## Sources & Exact Queries Checked

1. **Local snapshot corpus (`tools/novelty_grep.py`):**
   - `"1512.01781" "s10107-017-1113" "978-3-319-33461-5_10" "k-trail" "k-Trails" "Zenklusen" "LPA"` (`40` lines truncated across `27/358` files — `0` relevant hits; `LPA`/substring matches only).
2. **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - `"1512.01781"` (`{}`), `"Zenklusen"` (`{}`), `"s10107-017-1113"` (`{}`), `"k-trail"` / `"k-Trails"` (`report=10`; top hit `10b8ade9e3d1` fetched live and confirmed `iis:2611.00569` *"Ordered trails in edge-connected graphs"*, unrelated; rest unrelated).
3. **Local snapshots (`lefttosolve`, `hexagonmath`, `watch-1`, `watch-2`, `isitsolved`):** `0` hits for `1512.01781`, `s10107-017-1113`, `k-trails`, `zenklusen`.
4. **GitHub REST Search API (`HTTP 200`):**
   - `issues`: `'"1512.01781"'` (`0`), `'"k-trails" "2k-2"'` (`10`, unrelated code PRs), `'"k-trail" "Zenklusen"'` (`1`, `morph-kem#195` unrelated).
   - `repositories`: `'"k-trails" Zenklusen'` (`0`).
   - `issues`: `'repo:tomato414941/truth-mines "k-trail" OR "Zenklusen"'` (`1`, PR #612 Zaremba unrelated).
5. **OpenCitations v2 (`HTTP 200`):**
   - `doi:10.1007/s10107-017-1113-z` -> `count=0`.
   - `doi:10.1007/978-3-319-33461-5_10` -> `count=0`.
6. **Crossref (`api.crossref.org/works`, `HTTP 200`):**
   - `'"k-trails" Singh Zenklusen'` (`n=6`: only the two source versions + 4 unrelated).
   - `'k-trails integrality gap'` (`n=6`: unrelated TSP/MIP/disk-covering/bin-packing).
   - `'k-trail 2k-2 LP'` (`curl` retry `HTTP 200`: `5` unrelated hits — RNS moduli / lupus / Yates).
7. **arXiv (`tools/arxiv_fetch.py query`, `HTTP 200`):**
   - `'all:"1512.01781"'` (`0`), `'all:"k-trails" AND all:"Zenklusen"'` (`1`: `1512.01781v1` itself), `'all:"k-trail" AND all:"2k-2"'` (`0`), `'all:"k-trails" AND all:"nonnegative"'` (`0`).
8. **DataCite (`curl -g`, `HTTP 200`):**
   - `1512.01781` (`total=0`), `s10107-017-1113` (`total=0`), `k-trails%20Zenklusen` (`total=0`).
9. **Zenodo (`zenodo.org/api/records`, `HTTP 200`):**
   - `1512.01781` (`total=0`), `'"k-trails" Zenklusen'` (`total=20`, top 5 unrelated incl. Goemans unsplittable flow), `'"k-trail" "2k-2"'` (`total=123`, top 5 unrelated).
10. **Figshare (`POST /v2/articles/search`, `HTTP 200`):**
    - `1512.01781` (`5`, unrelated), `k-trails Zenklusen` (`0`), `2k-2 trail` (`3`, unrelated biology/audit).
11. **HAL (`api.archives-ouvertes.fr/search/`, `HTTP 200`):**
    - `1512.01781` (`0`), `'"k-trails" Zenklusen'` (`0`), `'"k-trail"'` (`0`).
12. **`search_web` (`6` queries):**
    - Covered `"k-Trails: Recognition, Complexity, and Approximations" "remains open"`, `"10.1007/s10107-017-1113-z"`, `"k-trails" "integrality gap" "2k-2"`, `"Singh" "Zenklusen" "k-trails" 2019..2026`, `"Zenklusen" "k-trails" "pdf"`, `"k-trails" "Molnar" "Newman" "Sebő" "2k-2"` -> `0` post-2016 resolutions or fan-graph `LPA(k)` integrality gap papers found.

## Disclosed Residuals

- **Paywalled VoR:** *Math. Program.* 2018 (`10.1007/s10107-017-1113-z`) full text behind Springer paywall; could not inspect §4.1 to confirm whether `2k-1` was corrected to `2k-2` (or inspect non-arXiv citing papers).
- **Citation APIs rate-limited / empty:** OpenAlex held off (`HTTP 429 Retry-After=76440` at `07:25Z` until `~2026-12-24T04:40Z`); Semantic Scholar `HTTP 429` at `08:59Z` (not re-polled); `OCv2` returned `count=0` for both Springer DOIs (likely unindexed, **not** proof of zero citations — must check OA/S2 post-429 at Gate 3!).
- **Unauthenticated GitHub code search** (`HTTP 401` earlier) and `DBLP` (not polled due to known PoW).
- **Near-miss separation:** `COUNTEREXAMPLE.md` refutes `LPA(k)` vs $(2k-2)$-trail (NOT Sebő's separate integral `OPT_k` conjecture at `main.tex` L408–414, which should be confirmed explicitly in Gate 3 / audit).
