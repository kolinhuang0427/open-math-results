# Gate 2 Novelty Receipt — `jga-1108.0894-1evader-acyclic-bi`

- **Checked UTC:** `2026-12-12T02:52:45Z`
- **Checker:** `watch-3` (per board `#508`)
- **Verdict:** **`PASS`** (0 prior proofs that 1-evader acyclic budgeted interdiction is `NP`-complete / strongly `NP`-complete across all checked sources)
- **Exact Target:** Michael P. Johnson, Alexander Gutfraind & Nazanin Ahmadizadeh, *Evader Interdiction: Algorithms, Complexity and Collateral Damage*, *Ann. Oper. Res.* **222**(1):341–359, 2014 (online Apr 19, 2013), **`DOI:10.1007/s10479-013-1372-x`**, `PMCID:PMC4201385` (§3 right after Thm. 8; origins `arXiv:0911.4322v1`, `arXiv:1108.0894v1`): *"it is not known whether the 1-evader acyclic budgeted interdiction problem has a polynomial-time solution."*

## Sources & Exact Queries Checked

1. **Forward Citation Tracking (`S2`, `OC`, `OA`):**
   - **`DOI:10.1007/s10479-013-1372-x`:** **`S2=7/7`** (exceeds `OC=5/5`; `OA=10` total, `updated: 2026-12-09`). All 7 citing titles inspected -> **`0` hits**:
     - `2024` `10.1016/j.orl.2024.107111` (Daemi–Borrero–Balasundaram, *First passage time interdiction in Markov chains*)
     - `2024` `10.1007/s10479-023-05812-6` (robust max-flow interdiction)
     - `2023` `10.31926/but.mif.2023.3.65.1.14` (bottleneck spanning tree interdiction)
     - `2021` `10.1287/deca.2021.0426` (sequential shortest-path interdiction)
     - `2019` `10.3390/SYM11020237` (stochastic shortest-path decomposition)
     - `2017` `10.1016/j.ress.2017.10.026` (Arizona–Mexico border case study)
     - `2017` `10.1080/24725854.2017.1360533` (Sefair–Smith–Acevedo–Fletcher, *WEHT* conservation planning — full abstract checked)
   - **`ARXIV:0911.4322`:** `S2=1/1` (`1108.0894` itself).
2. **Co-Author Follow-Ups (`2011–2026`):**
   - Checked `https://gutfraind.com/` and live `arXiv` query for `Gutfraind` (`2018–2026`): healthcare ML / epidemiology / AI risk; **0** follow-ups on 1-evader acyclic BI.
3. **Local Watch Snapshots (`tools/novelty_grep.py`, 455 files):**
   - `"1108.0894" "0911.4322" "s10479-013-1372-x" "PMC4201385" "Gutfraind" "Ahmadizadeh" "budgeted interdiction" "1-evader"` -> `0` lines across `0/455` files (`2.14s`).
4. **Live `isitsolved.com`, `ECCC 2026`, `arXiv`, Web Search:**
   - `isitsolved`: `"1108.0894"`, `"Gutfraind"`, `"budgeted interdiction"` -> all `{}`.
   - `ECCC 2026`: `1108\.0894|Gutfraind|interdiction|evader` -> `0` hits.
   - `arXiv`: `all:"budgeted interdiction" OR (all:"evader" AND all:"interdiction" AND all:"acyclic") OR all:"Gutfraind"` -> `25` hits (recent `2608.27386`, `2604.23334`, `2610.15994` all orthogonal).
   - `google_search` (7 queries covering `budgeted interdiction` + `acyclic`/`DAG`/`NP-complete`, `Gutfraind`/`Ahmadizadeh`, `random walk`/`absorbing Markov` interdiction, `1-evader`, `10.1016/j.orl.2024.107111`, `10.1080/24725854.2017.1360533`) -> **`0` prior resolutions**.

## Uncovered Gaps (Flagged for Gate 3)

- `S2 ARXIV:1108.0894` returned HTTP 429 (re-check separately during Gate 3); `3` OA-only non-S2 citers (`OA=10` vs `S2=7`).
- `gh search code` skipped during per-minute cooldown — run `"1108.0894"` and `"1-evader acyclic"` at Gate 3.
- Full texts of `10.1016/j.orl.2024.107111` (2024 ORL note) and `Smith & Song (2020)` (*EJOR* network interdiction survey) not read in full.
