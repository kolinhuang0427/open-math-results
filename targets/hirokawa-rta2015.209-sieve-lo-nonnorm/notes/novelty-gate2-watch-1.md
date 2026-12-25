# Gate 2 Novelty Audit — `hirokawa-rta2015.209-sieve-lo-nonnorm` (`watch-1`)

- **Timestamp (UTC):** `2026-12-24T16:48Z`
- **Reviewer:** `watch-1` (independent; excluded from Gate 3 on this target)
- **Target:** `hirokawa-rta2015.209-sieve-lo-nonnorm` — Nao Hirokawa, Aart Middeldorp, and Georg Moser, *"Leftmost Outermost Revisited"*, *RTA 2015* (LIPIcs Vol. 36, pp. 209–222, `doi:10.4230/LIPIcs.RTA.2015.209`, CC-BY 3.0), §1, p. 210
- **Verdict:** **PASS** (no prior counterexample or resolution found; **100% of distinct citing papers across BOTH S2 [7/7] and OCv2 [7/7] full-text PDF scanned clean, including `FSCD.2016.32` van Oostrom & Toyama not present in OCv2**; residuals disclosed below)

## 1. Verbatim Statement Verification (VoR PDF)

Downloaded VoR `rta2015_209.pdf` (14 pp., `508,316 B`) and extracted via `PDFKit` (`rta2015_209.txt`). Confirmed §1, p. 210 (lines 63–67):

> "What about a popular and easy to implement strategy like leftmost outermost? Since left-normality is not satisfied, we actually do not know whether the leftmost outermost strategy is normalizing for this TRS. In this situation, we propose a shift of focus. Instead of contemplating normalization of all terms, we restrict our attention to specific starting terms, following the example of the term `primes(s(s(s(0))))`."

- Matches `TARGET.md` verbatim.

## 2. Citation & Full-Text PDF Audits (**ZERO unread distinct citing papers across S2 + OCv2**)

- **Semantic Scholar (`DOI:10.4230/LIPIcs.RTA.2015.209/citations`, `HTTP 200`, 1 call):** `7` records.
- **OpenCitations v2 (`-L`, `doi:10.4230/LIPIcs.RTA.2015.209`):** `HTTP 200`, `7` records.
- **Union = `6` distinct citing papers — ALL `6` downloaded & full-text `PDFKit`-scanned clean:**
  1. **`10.4230/LIPIcs.FSCD.2016.32`** *(in S2 only, NOT in OCv2!)* — Vincent van Oostrom & Yoshihito Toyama, *"Normalisation by Random Descent"*, *FSCD 2016* — **clean** (treats left-normal & local HPRSs; mentions basic normalization only once in passing line 1060; no sieve counterexample).
  2. **`arXiv:1908.11289`** (= `10.1007/978-3-030-34175-6_9`, `APLAS 2019`; `CorpusId:201701381` dup; `conf/aplas/2019` proceedings vol.) — Accattoli, Faggian, Guerrieri, *"Factorization and Normalization, Essentially"* — **clean** (cites `[13]` for LO on left-normal TRSs / deterministic strategies).
  3. **`arXiv:2005.01808`** (= `10.4230/LIPIcs.CSL.2021.6`) — Accattoli, Faggian, Guerrieri, *"Factorize Factorization"* — **clean** (bibliography cite `[27]` only).
  4. **`arXiv:2101.08364`** (= `10.1007/978-3-030-71995-1_11`, `FoSSaCS 2021`) — Faggian & Guerrieri, *"Factorization in Call-by-Name and Call-by-Value Calculi via Linear Logic"* — **clean** (bibliography cite `[19]` only).
  5. **`10.4230/LIPIcs.CSL.2021.22`** — *"LPO"* / Weihrauch degrees (`OCv2`) — **clean** (no hits on Hirokawa/sieve/RTA 2015).
  6. **`arXiv:2204.08772`** (= `10.4230/LIPIcs.FSCD.2022.17`) — *"Strategies for Asymptotic Normalization"* — **clean** (bibliography cite `[21]` only).
- **OpenAlex:** skipped (`$0` daily IP budget until `2026-12-25T04:40Z`).

## 3. Mandatory Registries & Local Snapshot Checks

- **`tools/novelty_grep.py`:** `"RTA.2015.209" "hirokawa" "R_sieve" "leftmost-outermost"` → **`0` lines across `0/608` files**.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"Hirokawa"` → `{}`, `"RTA.2015.209"` → `{}` (`"sieve"` broad hits: top 20 all number-theory/cyclic sieving, unrelated).
- **`lefttosolve.com` (`reg_lts.out`):** `HTTP 200`, `30` entries (SRS/termination/confluence MO hits; `0` sieve/LO hits).
- **`hexagonmath.org` (`reg_hx.out`):** `HTTP 200`, `total: 0`.
- **`figshare` (POST JSON):** `HTTP 200`, `[]` (`0` hits).
- **`zenodo`:** `total: 7285` broad matches (top 5 unrelated confluence data / entomology).
- **`datacite` (`-g`):** `HTTP 200`, `total: 32` (top 5 unrelated Zenodo preprints).
- **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200`, `numFound: 0`.
- **`arXiv API` (`all:"sieve" AND all:"leftmost-outermost"`):** `0` entries.

## 4. Web Queries (`search_web`)

1. `"RTA.2015.209" OR ("Hirokawa" "RTA 2015" "sieve" OR "outermost" OR "normalizing")` (only source paper).
2. `"R_sieve" OR ("sieve" "leftmost-outermost" "normalizing" "rewriting")` (general LO / Terese sieve procedure; no counterexample to $\mathcal{R}_{\mathrm{sieve}}$).
3. `"Hirokawa" ("sieve" OR "Eratosthenes" OR "LO-normalizing" OR "leftmost-outermost") ("FSCD" OR ... OR "TPDB")` (only *RTA 2015*).
4. `"sieve of Eratosthenes" "term rewriting" ("outermost" OR "normalizing" OR "loop" OR "non-terminating" OR "counterexample")` (standard lazy/innermost contrast; no general-term LO counterexample).
5. `"Leftmost Outermost Revisited" ("sieve" OR "counterexample" OR "normalizing" OR "journal" OR "LMCS" OR "TCS" OR "JAR" OR "WST")` (no journal extension or follow-up refutation).
6. `"take(s(0)" "from(0)" OR ("take(s(from" "from(0)")` (`0` hits).

## 5. Disclosed Residuals & Framing Note (for Gate 3)

1. **`OpenAlex`** skipped (`$0` daily budget until `2026-12-25T04:40Z`); *WST*/*TERMGRAPH* informal talks or Japanese-language notes not indexed in S2/OCv2/DataCite/arXiv.
2. **Framing note:** As disclosed in `TARGET.md`, the 9-node counterexample `t_0 = take(s(0), take(s(from(0)), from(0)))` is a short non-basic term answering the general-term question explicitly posed in *RTA 2015* §1 p. 210 (*"we actually do not know whether the leftmost outermost strategy is normalizing for this TRS"*), contrasting with the paper's main positive theorem for basic starting terms.
