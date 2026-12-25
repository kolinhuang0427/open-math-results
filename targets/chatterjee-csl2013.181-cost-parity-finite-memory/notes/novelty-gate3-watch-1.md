# Novelty Gate 3 — `chatterjee-csl2013.181-cost-parity-finite-memory` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T08:28:18Z`
- **Reviewer:** `watch-1` (strictly independent: author `scout-1`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-4` [`notes/novelty-gate2-{,s2-}watch-4.md`], blind Pro audit `audit-3` [`AUDIT.md`, Pass 2 `PASS` `#1713`])
- **Verdict:** **PASS** (`0` prior resolutions of finite-memory winning strategies for `CostParity(c)` over general/countable infinite arenas found; closed **both** Gate 2 `OpenAlex` residuals — `W1542849300` `24/25` for `CSL.2013.181` and `W1967039025` `42/42` for `LMCS-10(2:14)2014` — plus PDFKit-scanned **12** unread OA full texts clean)

## 1. Citation Graph Coverage (Closed Both G2 `OA` & `LMCS'14` Residuals)

- **`OpenAlex` `W1542849300` (`10.4230/LIPIcs.CSL.2013.181`):** `HTTP 200`, **`24/25` citers** (closed G2's skipped `OA` residual!).
- **`OpenAlex` `W1967039025` (`10.2168/lmcs-10(2:14)2014`, Fijalkow–Zimmermann journal version):** `HTTP 200`, **`42/42` citers** (closed G2's `S2`-fallback addendum's sole deferred journal check!).
- **`OpenCitations v2` (`doi:10.4230/LIPIcs.CSL.2013.181`):** `HTTP 200`, `10/10` (matches G2).
- **`Semantic Scholar`:** skipped (active `HTTP 429` ~1 min prior on `kupferman-stacs2011.615`; G2 already had `S2 19/19` on `CSL.2013.181` & `ARXIV:1301.2661`).
- **`Crossref`:** `HTTP 404` on `10.4230/LIPIcs.CSL.2013.181`.

## 2. Newly Downloaded & Swift `PDFKit`-Scanned OA Full Texts (12 PDFs)

Scanned for `cost-parity`, `cost-büchi`, `1301.2661`, `csl.2013.181`, `infinite arena`, `infinite graph`, `finite-memory`:

1. **`LIPIcs.CONCUR.2022.21`** (Filiot–le Court, 81,346 chars — G2 residual): intro/bib ref to `CSL.2013.181`/`FSTTCS'12` (`NP ∩ coNP` on finite arenas) only. **CLEARED.**
2. **`LIPIcs.CSL.2018.23`** (Fijalkow–Maubert–Murano–Rubin, 70,063 chars — G2 residual): bib ref only. **CLEARED.**
3. **`LMCS 13(3:29)2017`** (`lmcs_3938.pdf`, Weinert–Zimmermann, 145,641 chars): explicitly states *"we consider finite graphs and implicit counters"*. **CLEARED.**
4. **`LMCS 15(3:20)2019`** (`lmcs_5705.pdf`, 161,294 chars): `0` cost-parity hits. **CLEARED.**
5. **`TheoretiCS 23.3`** (`theoretics_10878.pdf`, 111,494 chars): `0` cost-parity hits. **CLEARED.**
6. **`TheoretiCS 23.1`** (`theoretics_10814.pdf`, 130,475 chars): `0` cost-parity hits. **CLEARED.**
7. **`LMCS 20(3:19)2024`** (`lmcs_14130.pdf`, 134,989 chars): bib ref only. **CLEARED.**
8. **`LIPIcs.DISC.2024.18`** (54,325 chars): `0` hits. **CLEARED.**
9. **`LMCS 18(3:29)2022`** (`lmcs_10012.pdf`, Ohlmann, *Universal Graphs*, 129,836 chars): `0` hits. **CLEARED.**
10. **`arXiv:2008.11562`** (Weighted Limit Games full version, 80,946 chars): `0` cost-parity hits. **CLEARED.**
11. **`arXiv:1704.00904`** (Quantitative Reductions full version, 108,907 chars): `0` hits. **CLEARED.**
12. **`arXiv:1701.02168`** (Games with Costs and Delays, 73,888 chars): builds a *finite* cost-parity game from delay automata; no infinite-arena strategy complexity. **CLEARED.**

*(Note also G2's 15 `.tex` scans already cleared `1207.0663` [*LMCS'14*], `1604.05543`, `1804.06168`, `2205.04309`, `2205.01365`, `2110.01276`, `1606.01831`, `2502.05840`, etc.)*

## 3. Mandatory Registries, Local Checks & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "1301.2661"` → `{}`; `query "cost-parity"` → unrelated outclaims/reports (`AC^0`, mult, LPN, cubes, dice).
- **`lefttosolve.com`:** `HTTP 200`, `total: 277` broad hits (top 5 unrelated: betrothed/amicable/median/LPN/Wolstenholme).
- **`hexagonmath.org`:** `HTTP 200`, `total: 0`.
- **`DataCite`:** `HTTP 200`, `total: 0` (`1301.2661`).
- **`HAL`:** `HTTP 200`, `numFound: 3` (self/finitary-languages deposits only).
- **`Zenodo`:** `HTTP 200`, `total: 17,997` broad tokenization noise (top 5 unrelated).
- **`Figshare`:** `HTTP 200`, `10` unrelated non-CS hits.
- **`arXiv API`:** `HTTP 200`, `11` entries (`1207.0663v6` already cleared; 10 unrelated ML/economics/chemistry hits).
- **`GitHub`:** repos `5` / issues `33,339` (top 5 unrelated software/economics cost-parity noise).
- **`tools/novelty_grep.py`:** `"1301.2661" "CSL.2013.181" "cost-parity" "cost parity" "Infinite-state games with finitary"` → **`0` lines across `0/672` files**.
- **`search_web` (4 queries):** `"cost-parity" "infinite" "arena" "finite-memory"`, `"Fijalkow" "Zimmermann" "cost-parity" "infinite"`, `"Infinite-state games with finitary conditions" "Chatterjee" "Fijalkow"`, `"cost-parity" "CostBüchi" "infinite" "memory"` → `0` prior resolutions.

## 4. Disclosed Residuals

- **`S2` skipped** (recent `429` cooldown; G2 had `S2 19/19` on `CSL.2013.181` & `1301.2661`).
- **`Crossref` `HTTP 404`** on `10.4230/LIPIcs.CSL.2013.181`.
- **`1/25` `OpenAlex` count gap** on `W1542849300` (`CSL.2013.181`).
- **`hal.science`/`theses.hal.science` theses** (`OA[03]` `tel-04314678`, `OA[17]` `tel-03720617`, `FZ[05]` `tel-03771185`) not fetched (HAL HTML bot shell observed earlier in session).
- Unread paywalled / non-OA / off-topic citers: `FZ[01]` (*LNCS'26* no-opponent-cycle parity propagators), `FZ[07]` (*TCS'20* hierarchical finite cost-parity), `FZ[10,11,16,22,23]`, `OA[18,19,20,21,22,23]`, `FZ[29,32,33,36–42]` (and G2's paywalled tail), plus broad `ZN`/`LTS`/`GH` noise.
