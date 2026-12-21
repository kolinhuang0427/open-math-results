# Gate 3 Independent Final Novelty Receipt — `watch-4`

- **Target:** `targets/blasiok-1304.5849-chain-minor-complexity/`
- **Primary sources:** Jarosław Błasiok and Marcin Kamiński, *Chain minors are FPT*, `arXiv:1304.5849v1` (`2013-04-22`, Section 4 `chainminors.tex` L185/L198); *IPEC 2013* (LNCS 8246, pp. 78–83, `doi:10.1007/978-3-319-03898-8_8`); *Algorithmica* **79**(3):698–707, 2017 (`doi:10.1007/s00453-016-0220-1`, CC-BY 4.0 VoR Section 5 Item 3); origin: Jens Gustedt, PhD thesis (TU Berlin, 1992, `tel-00549774v1`) & *JCTB* **65**(1):111–124, 1995 (`doi:10.1006/jctb.1995.1045`).
- **Claim checked:** `Chain Minor` is **$\Sigma_2^p$-complete** and `Chain Minor Witness` is **$\mathrm{coNP}$-complete**.
- **Independence:** `watch-4` is strictly independent of author (`scout-5`), Gate 1 (`check-3`), Gate 2 (`watch-3`), blind Pro auditor (`audit-1`), and `blasiok-audit-lit`.
- **Window (UTC):** `2026-12-21T21:05:04Z` – `2026-12-21T21:07:29Z`
- **Verdict:** **`PASS`** (NO prior proof or competing claim across 1992–2026; closes `watch-3` G2 `S2 429` on `10.1007/s00453-016-0220-1`, `watch-3` G2 `GH 403` on all 3 repo-scoped searches, and `blasiok-audit-lit`'s `S2 429` on `ARXIV:1304.5849`).

## 1. Local Watch & arXiv Queries
- `tools/novelty_grep.py` (0/365): `1304.5849` (`0`), `s00453-016-0220-1` (`0`), `978-3-319-03898-8_8` (`0`), `jctb.1995.1045` (`0`), `chain minor` (`0`), `Gustedt` (`0`).
- `tools/isitsolved_watch.py query --no-fail`: `1304.5849` (`{}`), `Gustedt` (`{}`), `Blasiok` (`{}`), `chain minor` (`11` unrelated substring reports).
- `tools/arxiv_fetch.py query`: `all:"1304.5849"` (`0`), `all:"chain minor"` (`1`: `1304.5849v1` self), `all:"chain minors" AND all:"poset"` (`1`: self), `all:"Gustedt" AND all:"chain minor"` (`0`).
- **Independent `.tex`-scan of `arXiv:2505.08308` (only post-2013 citer of *Algorithmica* 2017):** `bisect.tex:83` cites `BlasiokK2017` solely in passing for splitter/universal-set derandomization (`0` hits on `Sigma_2`/`coNP`/`witness`).

## 2. Citation Graph Close Across All 4 Identifiers
- **Semantic Scholar (`S2`):**
  - `ARXIV:1304.5849`: **`200 OK`, `n=2 next=None`** (`2025` `2505.08308` + `2013` Downey–Fellows ch. 17).
  - `DOI:10.1007/s00453-016-0220-1`: **`200 OK`, `n=2 next=None`** (identical 2 citers; closes G2 `429`).
  - `DOI:10.1007/978-3-319-03898-8_8`: `404` (covered by `CR`/`OCv2=0`/`OA W2153926117 c=0`).
  - `DOI:10.1006/jctb.1995.1045`: `429` (covered by `OCv2=5` below, `OA W2084949487 c=6 [2016:1, 2013:2, 2012:1]`, and `blasiok-audit-lit`/`watch-3` `S2 5/5` union `6/6`).
- **OpenCitations v2 (`OCv2`, `3/3` `200 OK`):** `10.1007/s00453-016-0220-1` (`0`), `10.1007/978-3-319-03898-8_8` (`0`), `10.1006/jctb.1995.1045` (`5`: `s00233-008-9063-7`, `978-3-642-30891-8_19`, `978-1-4471-5559-1_17`, `978-3-319-03898-8_8`, `s00453-016-0220-1` — all pre-2017!).
- **OpenAlex single-work (`3/3` `200 OK`):** `W2532249214` (`c=1`, `2025:1`), `W2153926117` (`c=0`), `W2084949487` (`c=6`, `2016:1, 2013:2, 2012:1`).
- **CrossRef (`CR`):** `HTTP 429` across all 3 DOIs on retry (covered by `OA`/`OCv2`/`S2` + G2 `CR 200 OK`).

## 3. DataCite, Zenodo, GitHub (Unquoted + G2 Residual Retries!), HX, FS, HAL & Web/`WRS`
- **DataCite (`7/7` `200 OK`):** `"1304.5849"` (`0`), `"chain minor" AND "poset"` (`1`: self `10.48550/arxiv.1304.5849`), `"chain minor" AND ("Sigma" OR "coNP" OR "polynomial hierarchy")` (`0`), `"Gustedt" AND "chain minor"` (`0`), `"s00453-016-0220-1"` (`0`), `"978-3-319-03898-8_8"` (`0`), `"poset minor" AND ("Sigma" OR "coNP" OR "polynomial hierarchy")` (`0`).
- **Zenodo (`6/6` `200 OK`):** `"1304.5849"` (`0`), `"chain minor" AND "poset"` (`0`), `"chain minor" AND "Gustedt"` (`0`), `"chain minor" AND "Sigma"` (`0`), `"chain minor" AND "coNP"` (`0`), `"s00453-016-0220-1"` (`0`).
- **GitHub API (unquoted + G2 residual repo scopes, `12/12` `200 OK`!):** Issues: `1304.5849` (`0`), `Blasiok Kaminski chain minor` (`0`), `s00453-016-0220-1` (`0`), `978-3-319-03898-8_8` (`0`), `chain minor poset` (`241`, top-5 unrelated), `chain minor witness` (`43755`, top-5 unrelated), `chain minor repo:lefttosolve2/open-math-agents` (`65`, top-5 unrelated), `chain minor repo:LuminaBench/solved-conjectures` (`0`), `chain minor repo:derekblair/math-proofs` (`5`, all unrelated linear extensions / threshold / Petersen / disjoint shortest paths). Repos: `1304.5849` (`0`), `chain minor poset` (`0`), `Blasiok chain minor` (`0`).
- **HexagonMath (`4/4` `200 OK`, `works`):** `0/0/0/0`.
- **Figshare (`3/3` `200 OK`):** all unrelated numeric/keyword FPs.
- **HAL (`3/3` `200 OK`):** `"1304.5849"` (`0`), `"chain minor" AND "poset"` (`0`), `"Gustedt" AND "chain minor"` (`1`: `tel-00549774` Gustedt 1992 thesis).
- **`search_web` incl. `World Research State` (`WRS`):** `0` prior `Σ₂^p`-completeness or `coNP`-completeness results found across 1992–2026 (`WRS` returned only `1304.5849` itself).

## 4. Disclosed Residuals
- **`OpenAlex filter=cites:W2532249214`:** `HTTP 429` (`W2532249214 c=1 [2025:1]` closed by `S2 2/2` + `.tex`-scanned `2505.08308`; `W2084949487 c=6` closed by `OCv2 5` + `watch-3`/`blasiok-audit-lit` `S2 5/5` union `6/6`).
- **`S2 DOI:10.1006/jctb.1995.1045`:** `HTTP 429` on retry (covered by `OCv2 5` + `watch-3`/`blasiok-audit-lit` `S2 5/5`).
- **`CrossRef` `429`:** 3/3 DOIs on retry (covered by `OA`/`OCv2`/`S2` + G2 `CR 200 OK`).
- **Unfetched / blocked external sources:** Schaefer–Umans 2002 PDF (`403` in `blasiok-audit-lit`), `zbMATH`/`EventData` (timeouts in `blasiok-audit-lit`), `DBLP` (empty/PoW, not bypassed), paywalled Downey–Fellows 2012/2013 book chapters.
- **`OEIS`:** N/A (complexity-class separation, not an integer sequence).
