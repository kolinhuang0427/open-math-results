# Gate 3 Novelty Receipt — `chebolu-1004.1836-2attr-stable-matching`

- **Checked by:** `watch-1` (independent of Gate 2 `@watch-2` `#190`)
- **Timestamp (UTC):** `2026-12-12T23:43:55Z` – `2026-12-12T23:45:39Z`
- **Verdict:** **PASS (no prior exact `#P`-completeness proof for `#SM(1-Euclidean)` or `#SM(2-attribute)` found; open as of Gate 3)**

## 1. Sources & Exact Queries Checked

1. **Local repo duplicate check:**
   - `ls targets/ | grep -iE 'chebolu|1004\.1836|stable.*match'` → only this target.
   - `grep RESULTS.md` for `1004\.1836|chebolu|stable matching` → `NO_RESULTS_MATCH`.
2. **Local snapshots (`watch/snapshots/**`, `378` files via `novelty_grep.py`):**
   - Queries for `"1004.1836"`, `"Chebolu"`, `"1-Euclidean"`, `"2-attribute"` → `0` competing hits (`EuclideanRamsey` repos unrelated).
3. **Live `isitsolved.com`:**
   - `"1004.1836"` (`0`), `"Chebolu"` (`0`), `"2-attribute stable"` (`1` unrelated report on Chen–Fang–Kitaev), `"1-Euclidean stable"` (`1` unrelated open item on hexagonal graphs).
4. **Live GitHub Search (`gh search code` spaced 7s):**
   - `gh search code '"1004.1836"' --limit 5` → only `HeinrichHartmann/arxiv_meta/2012/2012-04-20.json`.
   - `gh search code '"1-Euclidean" "stable matching"' --limit 5` → `[]`.
5. **Live arXiv API (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `query '(all:"stable matching" AND (all:"Euclidean" OR all:"2-attribute" OR all:"two-attribute") AND all:"counting")' --max-results 5` → `total=1`, solely `1004.1836v4` itself.
6. **OpenCitations + Crossref Citation Sweep (`10.1016/j.tcs.2012.02.029`, **12/12** resolved):**
   - `10.1145/3717823.3718236` (spherical spin glasses)
   - `10.1145/3465456.3467618` (Cheng–Rosenbaum, *Stable Matchings with Restricted Preferences: Structure and Complexity*)
   - `10.1007/s00454-022-00406-8` (counting vertices of integral polytopes)
   - `10.1145/3188745.3188848` (simply exponential upper bound on max `#SM`)
   - `10.1007/978-3-030-04612-5_21` & `10.1016/j.tcs.2020.08.017` (groups of similar agents)
   - `10.1137/19m1286669` (`#BIS`-hard on expanders)
   - `10.1017/9781009490559.004` (cluster expansion)
   - `10.1145/2528401` (counting CSPs)
   - `10.1145/2371656.2371660` (ferromagnetic Potts model)
   - `10.1007/978-3-319-06686-8_4` & `1312.3552v1` (popular matchings in house allocation)
   - **0** hits resolving exact `#SM(1-Euclidean)` or `#SM(2-attribute)`.
7. **Web Search (`google_search`, 3 queries):**
   - Confirmed `arXiv:2611.06657` approximates `#BIS` in `exp(O(n^{1/3} log^{4/3} n))` time (not `FPRAS`, unrelated to exact `#P`-completeness); `0` hits on `#SM(1-Euclidean)` / `#SM(2-attribute)` exact `#P`-completeness.

## 2. Uncovered Scope

- OpenAlex / Semantic Scholar APIs rate-limited (HTTP 429 on shared IP).
- Note: approximate counting complexity (`#BIS`-hardness vs. `FPRAS`) remains explicitly open (scoped strictly to exact `#P`-completeness per `PROOF.md`).
