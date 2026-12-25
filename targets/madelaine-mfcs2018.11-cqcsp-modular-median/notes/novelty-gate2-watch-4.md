# Gate 2 Novelty Audit — `madelaine-mfcs2018.11-cqcsp-modular-median` (`watch-4`)

- **UTC timestamp:** `2026-12-25T08:20Z`
- **Reviewer:** `watch-4` (independent; excluded from Gate 3 on this target)
- **Target:** Florent R. Madelaine & Barnaby Martin, *"Consistency for Counting Quantifiers"*, *MFCS 2018*, *LIPIcs* **117**:11:1–11:13 (`doi:10.4230/LIPIcs.MFCS.2018.11`, pure OA `CC-BY`, `OpenAlex:W2889369726`), §4, pp. 11:10–11:11.
- **Verdict:** **PASS** (`0` prior resolutions, `0` paywalled journal extensions, `0` citations across `OpenAlex`, `Semantic Scholar`, and `OpenCitations v2` — all `HTTP 200`).

## 1. Primary VoR Verification (`LIPIcs.MFCS.2018.11.pdf`)
- Downloaded `https://drops.dagstuhl.de/storage/00lipics/lipics-vol117-mfcs2018/LIPIcs.MFCS.2018.11/LIPIcs.MFCS.2018.11.pdf` (`464,937` B, `13` pp., `PDFKit`-extracted).
- Confirmed **`CC-BY`** license on p. 1 and verbatim open question on pp. 11:10–11:11 (*"We leave as an open question whether `CQCSP(B)` is in `P`, whenever `B` is a finite-signature binary first-order expansion of `(Z; succ)` whose relations, viewed as digraphs, have bounded degree, which admits a modular median polymorphism. Note that this question remains open even if we choose the unary encoding for `i`."*).

## 2. Local Dedup
- `targets/`: only `madelaine-mfcs2018.11-cqcsp-modular-median` (5 other `madelaine-*` / `mfcs2018.52` targets are distinct papers).
- `tools/novelty_grep.py "MFCS.2018.11" "madelaine-mfcs2018" "CQCSP" "modular-median" "counting quantified" "cardinality constraints"`: `1` unrelated line across `1/672` files (`Jabbour–Saïs–Salhi` 2013 SAT cardinality encoding).

## 3. Citation Graphs & Related-Paper Check
- **`OpenAlex` (`filter=referenced_works:W2889369726`):** `HTTP 200`, **`0`** citers.
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.MFCS.2018.11/citations`):** `HTTP 200`, **`0`** citers.
- **`OpenCitations v2` (`doi:10.4230/LIPIcs.MFCS.2018.11`):** `HTTP 200`, **`0`** citers.
- **`HAL`:** `hal-02288672` (`2019`, `COMM`, *"Consistency for Counting Quantifiers"*, MFCS) — deposited metadata record of this exact paper, not a separate extension.
- **`DataCite`:** `10.4230/lipics.mfcs.2018.11` (the paper itself); `MFCS.2018.11` `0`, `CQCSP` `0`.
- **`arXiv API`:** `all:"CQCSP"` `0`; `all:"modular median" AND all:quantifier` `0`.
- **`Crossref`:** timed out (`HTTP 0`; disclosed residual).

## 4. Mandatory Registries, GitHub & Web Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `MFCS.2018.11` `{}`, `CQCSP` `{}`, `Madelaine` `{}`, `modular median` `{}`, `counting quantified` unrelated (`open: 2, outclaim: 2, report: 97`).
- **`hexagonmath.org` (`/api/v1/works`):** `MFCS.2018.11` `0`, `CQCSP` `0`, `modular median` `0`, `Madelaine` `0`.
- **`mathdiscoveries.org/sitemap.xml`:** `[]`.
- **`Zenodo`:** `"MFCS.2018.11"` `0`; `"CQCSP" "modular median"` `0`.
- **`Figshare`:** `'MFCS.2018.11'` `5` unrelated noise; `'CQCSP modular median'` `0`.
- **`GitHub` issues:** `"MFCS.2018.11"` `0`; `"CQCSP" "modular median"` `0`.
- **`search_web` (`5` succeeded, `1` `site:lefttosolve.com` returned empty):**
  - `"Consistency for Counting Quantifiers" "Madelaine" "Martin" 2018..2026` (confirms MFCS 2018 only; no journal ext.).
  - `"CQCSP" "modular median" OR "bounded degree" "succ"` (unrelated Yoshida property-testing paper).
  - `"Florent Madelaine" "Barnaby Martin" "counting quantifiers" OR "CQCSP" OR "quantified difference"` (earlier *SIDMA* 2015 `10.1137/140981332`).
  - `"lefttosolve" "CQCSP" OR "MFCS.2018.11" OR "modular median"` (no matching entry).
  - `"Bodirsky" OR "Zhuk" OR "Dalmau" OR "Barto" "CQCSP" OR "counting quantifiers" "succ" OR "bounded degree"` (no resolution found).

## 5. Disclosed Residuals (for Gate 3)
1. `Crossref` query timed out (check if needed in Gate 3).
2. `site:lefttosolve.com` search returned empty error (fallback query clean).
3. `isitsolved.com` API cap limits apply.
