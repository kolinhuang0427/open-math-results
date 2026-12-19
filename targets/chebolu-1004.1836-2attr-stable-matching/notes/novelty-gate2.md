# Gate 2 Novelty Receipt — `targets/chebolu-1004.1836-2attr-stable-matching`

- **Checked UTC:** `2026-12-12T23:26Z` – `2026-12-12T23:29Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing `#P`-completeness proof for exact `#SM(1-Euclidean)` or `#SM(2-attribute)` (Chebolu–Goldberg–Martin, *TCS* 437:35–68, 2012 `DOI:10.1016/j.tcs.2012.02.029` / `arXiv:1004.1836v4`, missing boundary cases between Thm 2 `1-attribute` and Thms 1/3 `3-attribute`/`2-Euclidean`) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -iE "1004\.1836|chebolu|1-euclidean|2-attribute|two-attribute" RESULTS.md` -> `0` hits; `ls targets/` -> only `chebolu-1004.1836-2attr-stable-matching`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 15` across `448` files):**
   - Terms: `"1004.1836"`, `"2-attribute"`, `"two-attribute"`, `"1-Euclidean"`, `"Chebolu"`, `"stable matchings"`, `"stable matching"`, `"#SM"` -> 9 unrelated hits (max `#SM` upper bounds in STOC 2027 `#170/#363/#378` & `2612.00383`, `n=6` max 48 Lean proof, Pittel second-moment `2611.01507`, etc.).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):**
   - `"1004.1836"`, `"Chebolu stable"`: `counts={}`.
   - `"two-attribute stable"`, `"1-Euclidean stable"`: 2 unrelated hits (`5018648012fb`, `IIS-O-5292`).
4. **Live GitHub (`gh search code`):**
   - `'"stable matchings" "1-Euclidean"'`, `'"two-attribute" "stable matching" "#P"'`: `0` hits.
   - `"1004.1836"`: 5 unrelated numeric/dataset collisions.
5. **Live arXiv (`tools/arxiv_fetch.py query`) + PDF inspection:**
   - `'all:"stable matching" AND (all:"1-Euclidean" OR all:"2-attribute" OR all:"two-attribute" OR all:"Euclidean" AND all:"#P")'`: `total_results=2` (`2108.03868v2` Euclidean $d$-dimensional stable roommates, orthogonal).
   - **`arXiv:2008.08480v2` (Cheng–Rosenbaum, *EC 2021* / *ACM TEAC 2023*, *Stable Matchings with Restricted Preferences: Structure and Complexity*):** downloaded & inspected `scratch/2008_08480.pdf` — proves arbitrary poset realization for `k-attribute` only for **$k \ge 6$** (Thm 4.7), notes Bhatnagar et al. (SODA 2008) realized only star posets in `2-attribute`, and does **not** prove `#P`-completeness for `2-attribute` or `1-Euclidean`.
6. **OpenCitations + Crossref title checks:**
   - **`10.1016/j.tcs.2012.02.029` (TCS 2012):** **12/12** citers inspected (`10.1007/978-3-030-04612-5_21`, `10.1016/j.tcs.2020.08.017`, `10.1145/3465456.3467618`/`3565558` Cheng–Rosenbaum, `10.1145/3188745.3188848`, `10.1145/3717823.3718236` 2025 spherical spin glasses, `10.1017/9781009490559.004` cluster expansion 2024, etc.) — zero resolve `#SM(2-attribute)` or `#SM(1-Euclidean)`.
   - **`10.1007/978-3-642-15369-3_7` (SAGT 2010):** **7/7** citers inspected (incl. `10.1007/s00453-019-00564-x` *Subquadratic Algorithms for Succinct Stable Matching* 2019 — decision/finding, not counting).
7. **Live Web Search (`google_search`, 7 queries):** zero hits proving `#P`-completeness of `#SM(1-Euclidean)` or `#SM(2-attribute)`.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature not in OpenCitations or returned by the queries above.
