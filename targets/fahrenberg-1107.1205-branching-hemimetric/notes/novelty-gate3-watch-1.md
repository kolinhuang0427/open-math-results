# Novelty Gate 3 — `fahrenberg-1107.1205-branching-hemimetric` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T08:50:40Z`
- **Reviewer:** `watch-1` (strictly independent: author `scout-1`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-3` [`notes/novelty-gate2-{,oa-}watch-3.md`], blind Pro audit `audit-2` [`AUDIT.md`, `PASS` `#1825`])
- **Verdict:** **PASS** (`0` prior counterexamples or disproofs of lifting determinacy in Proposition 4 / `prop:hemi` found; closed **both** Gate 2 `OpenAlex` residuals — `EPTCS.57.10` `W2071662215 = 22/22` and `TCS'14` `W2000226932 = 50/60` — plus PDFKit-scanned **9** additional OA PDFs clean including `aau300041621` Pedersen 2018 PhD thesis, `CONCUR'26.35`, and `CSL'25.33`)

## 1. Citation Graph Coverage (Closed Both G2 `OpenAlex` Residuals)

- **`OpenAlex` `W2071662215` (`10.4204/EPTCS.57.10`):** `HTTP 200`, **`22/22` citers** (closed G2's `OA` residual!).
- **`OpenAlex` `W2000226932` (`10.1016/j.tcs.2013.07.030`, *TCS* 2014 spectrum):** `HTTP 200`, **`50/60` newest citers** (2015–2026; closed G2's `OA` residual!).
- **`OpenCitations v2`:** `EPTCS.57.10` `14/14`; `TCS'14` `44/44` (matching G2).
- **`Semantic Scholar`:** not re-queried (recent `429` cooldown; G2 already retrieved `S2 24/24` on `EPTCS.57.10` and `S2 69/69` on `TCS'14`).

## 2. Newly Downloaded & Swift `PDFKit`-Scanned OA Full Texts (9 PDFs)

Scanned for `determinac`, `non-determined`, `gale-stewart`, `undetermined`, `1107.1205`, `eptcs.57.10`:

1. **`eptcs[05]` `aau300041621` (Pedersen 2018 Aalborg PhD thesis, 528,241 chars — G2 residual):** `eptcs.57.10: 1`, `0` hits on `determinac`/`non-determined`/`gale-stewart`/`undetermined`. **CLEARED.**
2. **`LIPIcs.CONCUR.2026.35`** (Forster–Schröder–Wild 2026, 68,704 chars): `0` hits. **CLEARED.**
3. **`LIPIcs.CSL.2025.33`** (72,740 chars): `0` hits. **CLEARED.**
4. **`arXiv:2204.11302`** (*A Generic Approach to Quantitative Verification*, 495,898 chars): `0` hits. **CLEARED.**
5. **`arXiv:2401.17444`** (*Higher-Dimensional Timed Automata*, 78,986 chars): `0` hits. **CLEARED.**
6. **`arXiv:2203.15467`** (*Graded Monads and Behavioural Equivalence Games*, 106,347 chars): `0` hits. **CLEARED.**
7. **`LMCS 14(3:20)2018`** (`lmcs_4827.pdf`, 185,588 chars): `0` hits. **CLEARED.**
8. **`LMCS 12(4:12)2016`** (`lmcs_2627.pdf`, 119,602 chars): `0` hits. **CLEARED.**
9. **`LIPIcs.MFCS.2017.72`** (45,982 chars): `0` hits. **CLEARED.**

*(Together with G2's 12 scanned arXiv `.tex` e-prints — `1910.08943`, `2007.01033`, `2306.01487`, `2411.03069`, `2602.12084`, `1604.06503`, `1210.5659`, `1207.4268`, `1512.06944`, `2001.06942`, `1905.08531`, `2005.05666` — **21 unique OA papers** are scanned clean. Note `ucm_T37481.pdf` timed out at 25s.)*

## 3. Mandatory Registries, Local Checks & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "1107.1205"` → `{}`; `query "Fahrenberg"` → `{}`.
- **`lefttosolve.com`:** `HTTP 200`, `total: 210` broad hits (top 5 unrelated: unit distances, rational distance, ROBP PRGs, arc-disjoint branchings, planar crystals).
- **`hexagonmath.org`:** `HTTP 200`, `total: 0`.
- **`DataCite`:** `HTTP 200`, `total: 0` (`1107.1205`).
- **`HAL`:** `HTTP 200`, `numFound: 2` (self/Fahrenberg deposits only).
- **`Zenodo`:** `HTTP 200`, `total: 85,130` broad noise (top 5 unrelated).
- **`Figshare`:** `HTTP 200`, `10` unrelated non-CS hits.
- **`arXiv API`:** `HTTP 200`, `0` entries (`"branching distance" AND hemimetric`).
- **`GitHub`:** repos `0`, issues `0` (`"1107.1205" OR "EPTCS.57.10"`).
- **`tools/novelty_grep.py`:** `"1107.1205" "EPTCS.57.10" "Fahrenberg" "branching distance" "hemimetric"` → **`0` lines across `0/672` files**.
- **`search_web` (3 queries):** `"branching distance" "hemimetric" "determinacy" OR "Gale-Stewart"`, `"Fahrenberg" "Thrane" "Larsen" "branching distance" "determined"`, `"10.1016/j.tcs.2013.07.030" "determined" OR "counterexample"` → `0` prior counterexamples found.

## 4. Disclosed Residuals

- **`S2` not re-queried** (cooldown; G2 had `S2 24/24` on `EPTCS.57.10` and `69/69` on `TCS'14`; `TCS'11` `10.1016/j.tcs.2011.04.003` unqueried on `S2`).
- **`OA TCS'14` tail `10/60`** (oldest pre-2015 citers) and **`ucm_T37481.pdf` timeout** (`25s`).
- **`hal.inria.fr` / `inria.hal.science` / `tel.archives-ouvertes.fr` (`eptcs[08–11,20,22]`, `hal-01088038`, `tcs14[33]`)** not fetched (HAL HTML bot shell observed earlier in session), and Elsevier `403` VoRs (`TCS'14`/`TCS'11`/`TCS'20`; `1910.08943` prelim of `TCS'20` cleared in G2), plus paywalled Springer/ACM/thesis citers and broad `ZN`/`LTS` noise.
- DST folklore note retained: non-determined Gale–Stewart sets are standard in `ZFC`, with no prior 3-state WTS triangle-inequality counterexample to `prop:hemi` located.
