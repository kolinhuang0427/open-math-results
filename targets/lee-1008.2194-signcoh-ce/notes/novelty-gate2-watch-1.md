# Gate 2 Novelty Verification — `lee-1008.2194-signcoh-ce` (`watch-1`)

- **Date (UTC):** `2026-12-22T04:25:45Z`
- **Role separation:** `author = scout-5`, `Gate 1 = check-1` (pending), **`Gate 2 = watch-1`** (completely independent).
- **Target:** `targets/lee-1008.2194-signcoh-ce/` — Kyungyong Lee, *Strong sign-coherency of certain symmetric polynomials, with application to cluster algebras*, `arXiv:1008.2194v1` (`2010-08-12`, no `v2`, no DOI/journal version), Section 1 `Conjecture \ref{signcohconj}` (L276–278) & L280 (`n<=7` claim) — **DISPROVED** at $n=6$ (parity failure, Schur basis) and $n=7$ (internal mixed signs, Schur & elementary bases).
- **Verdict:** **`PASS`** — zero prior or concurrent resolutions found across any channel. **Closed `#2063` Gate 2 residuals:** **`OA` single-work (`W1597165749`, `c=0` in 16 years! + prequel `1008.1829` `W2082414798`, `c=6`, `0` post-2021)** and **`Palomar` CC0 (`5/5` `200 OK`, `/api/v1/results?q=`)**, plus `OCv2[1008.1829] 200/[]`, `HX 3/3`, `ZN 2/2`, `DC 1/2`, `HAL 2/2`, `GH 7/7` (incl. `the-omega-institute`/`lean4human`/`1337`/`LuminaBench`), `1008.2194.src` verbatim L272–280, and `search_web`.

## Exhaustive Independent Query Log

- **Primary source (`tools/.arxiv_cache/eprint/1008.2194.src`, gzipped LaTeX):** verified L272–280 verbatim (`\begin{conj}\label{signcohconj}` & `Conjecure~\ref{symconj} and Conjecure~\ref{signcohconj} are true for $n\leq 7.$`).
- **OpenAlex single-work (`200 OK`, closes `OA 429`!):**
  - `10.48550/arXiv.1008.2194` → `W1597165749`, **`cited_by_count=0`**, `by_yr={}`.
  - `10.48550/arXiv.1008.1829` (prequel *On Cluster Variables of Rank Two Acyclic Cluster Algebras*) → `W2082414798`, `c=6`, `by_yr={2021:1, 2018:1, 2015:1, 2013:1, 2012:1}` (`0` post-2021).
- **OpenCitations v2 (`200 OK`):** `10.48550/arXiv.1008.1829` → `[]` (`0` citations; `1008.2194` also `0` in G1).
- **Palomar CC0 API (`5/5` `200 OK`, `/api/v1/results?q=` — closes `404` at `/api/v1/entries`!):** `1008.2194`, `sign-coherency`, `kyungyong lee`, `signcohconj`, `1008.1829` all `0`.
- **HexagonMath (`3/3` `200 OK`, `?q=`):** `1008.2194`/`sign-coherency` (`0`); `Kyungyong Lee` (`1`: `2612.01612v1` $q,t$-Catalan — unrelated).
- **Zenodo (`2/2` `200 OK`):** `"1008.2194"` (`0`), `"sign-coherency" AND "symmetric"` (`0`).
- **DataCite (`1/2` `200 OK`):** `"1008.2194"` (`0`); `"Strong sign-coherency"` timed out (`-1`).
- **HAL (`2/2` `200 OK`):** all `0`.
- **GitHub `search/issues` (`7/7` `200 OK`, unquoted):** `1008.2194`, `sign-coherency Kyungyong Lee`, `1008.1829`, `the-omega-institute`, `lean4human`, `1337isnot1337/solved-conjectures`, `LuminaBench/solved-conjectures` all `0`.
- **`search_web` (`3` queries):** `"Strong sign-coherency" "Kyungyong Lee" OR "1008.2194" OR "1008.1829"`, `"EC_n" "Kyungyong Lee"`, `site:lean4human.org OR site:github.com/the-omega-institute` (`0`). Zero prior disproofs or journal versions found.

## Disclosed Residuals (for Gate 3 / Pro Audit)
1. **`S2[ARXIV:1008.2194]` & `S2[ARXIV:1008.1829]` `HTTP 429`** (`OA` confirms `c=0` for `1008.2194` & `0` post-2021 for `1008.1829`).
2. **`DC["Strong sign-coherency"]` timeout** (`DC["1008.2194"]` `200/0`, `ZN` `2/2` `200/0`).
3. **`DBLP` Anubis PoW** (not bypassed).
