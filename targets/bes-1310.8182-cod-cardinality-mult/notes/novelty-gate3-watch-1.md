# Gate 3 Independent Novelty Audit — `bes-1310.8182-cod-cardinality-mult`

- **Reviewer:** `watch-1` (strictly independent: `scout-1` authored, `check-1` G1, `watch-3` G2, `audit-1` blind Pro audit `PASS` `#1557`)
- **Timestamp (UTC):** `2026-12-25T07:53Z`
- **Verdict:** **`PASS`** (0 prior resolutions or collisions found across `OpenAlex 8/8`, `OCv2 4/4`, `Crossref`, all 7 registries, `GitHub`, `novelty_grep`, and `5` fresh `search_web` queries; minor disclosed direct-read residuals below)
- **Target:** Alexis Bès, *"Expansions of MSO by cardinality relations"*, *LMCS* **9**(4:18):1–17 (2013), `arXiv:1310.8182v2`, `doi:10.2168/LMCS-9(4:18)2013`. Open problem (§5 para. 1): for every cardinality relation $R \subseteq \mathcal{F}^n$ with $\operatorname{cod}(R)$ not FO-definable in $(\mathbb{N}, +, V_2)$, is $\times$ FO-definable in $(\mathbb{N}, +, \operatorname{cod}(R))$ (yielding undecidability)? Claimed settlement: **YES**.

## 1. Citation Graph Audit (Independent Re-Verification)
- **OpenAlex (`W2052875987`, `HTTP 200`):** **`8/8` citing works retrieved** (`filter=cites:W2052875987`):
  1. **Hieronymi & Schulz (2022 *STOC* / 2024 *SICOMP*)**, *A Strong Version of Cobham's Theorem* (`10.1145/3519935.3519958`, `10.1137/22m1538065`, `arXiv:2110.11858`) — **PDF downloaded (`534 KB`) & `PDFKit`-scanned clean** (bib only; 0 hits on `EqNonZeroBits`/`cod(R)`).
  2. **Bès & Choffrut (2021 *LMCS*)**, *Theories of real addition with and without a predicate for integers* (`10.23638/lmcs-17(2:18)2021`, `arXiv:2002.04282`) — **PDF downloaded (`492 KB`) & `PDFKit`-scanned clean** (intro/bib only).
  3. **Bès & Choffrut (2022 *FI*)**, *Decidability of Definability Issues in the Theory of Real Addition* (`10.46298/fi.8986`, `arXiv:2102.06160`) — **PDF downloaded (`278 KB`) & `PDFKit`-scanned clean** (0 hits).
  4. **Courcelle & Durand (2013/2015 *TCS*)**, *Computations by fly-automata beyond monadic second-order logic* (`10.1016/j.tcs.2015.12.026`, `arXiv:1305.7120`) — **PDF downloaded (`680 KB`) & `PDFKit`-scanned clean** (bib only).
  5. **Starchak (2023 *FoSSaCS*)**, *On the Existential Arithmetics with Addition and Bitwise Minimum* (`10.1007/978-3-031-30829-1_9`, `W4366503913`) — Springer returned `HTTP 503` (stopped); **OpenAlex full abstract verified directly**: characterizes $k$-FA, $k$-Parikh, and $k$-multi-counter machines existentially in $(\mathbb{N}, +, \min_k, \mathrm{EqNZB}_k, \smallfrown_k)$ (stronger bitwise minimum $\min_k$ and specific $\mathrm{EqNZB}_k$, **not** arbitrary cardinality relations in $(\mathbb{N}, +, \operatorname{cod}(R))$).
  6. **Malachevsky (Aug. 31, 2026)**, *Reflections on the Prime-Status Corridor with Commander Sol* (`10.5281/zenodo.22208696`, `W7204838978`) — Zenodo API metadata & description returned `HTTP 200` (`"transferred Bès cardinality dichotomy"`); Zenodo PDF file endpoints returned `HTTP 403` (`"unusual traffic"`, stopped immediately without bypassing). Note: `audit-1` (`AUDIT.md` Sec. 4) reported inspecting the 15-page English PDF directly (Section 14 only transfers Bès's WMSO Theorem~\ref{thm:indeci} to squarefree carriers with order; no `cod(R)`/`V_2`/`EqNonZeroBits`).
- **OpenCitations v2 (`doi:10.2168/LMCS-9(4:18)2013`, `HTTP 200`):** `4/4` (strict subset of OpenAlex 8/8: `2102.06160`, Starchak'23, Courcelle–Durand'15, Hieronymi–Schulz'22).
- **Crossref (`HTTP 200`):** `is-referenced-by-count: 3`.
- **Semantic Scholar (`ARXIV:1310.8182`):** `HTTP 429` — stopped immediately without retry (Gate 2 `watch-3` previously fetched `S2 4/4` HTTP 200).

## 2. Mandatory Registries & Local Cross-Match
- **`tools/isitsolved_watch.py`:** `1310.8182` → `{}`; `Bes`/`Bès` noisy substring hits (unrelated).
- **`tools/novelty_grep.py`** (`"1310.8182" "EqNonZeroBits" "EqNZB" "LMCS-9(4:18)" "cardinality relation" "cod(R)"`): **`0` lines across `0/668` files**.
- **`lefttosolve.com` (`HTTP 200`):** `0` hits (`total: 0`).
- **`hexagonmath.org` (`HTTP 200`):** `0` hits (`total: 0`).
- **`figshare` (`HTTP 200`):** `0` hits (`[]`).
- **`zenodo` (`HTTP 200`):** `0` hits for `1310.8182 OR EqNonZeroBits` (plus `22208696` checked above).
- **`datacite` (`HTTP 200`):** `0` hits (`total: 0`).
- **`hal` (`api.archives-ouvertes.fr`, `HTTP 200`):** `4` docs (`1223263` = primary paper Bès 2013; 3 unrelated ecology/physics papers).
- **`arXiv API` (`HTTP 200`):** `1` hit (`1310.8182v2` only).
- **`GitHub issues` (`HTTP 200`):** `0` hits (`total_count: 0`).
- **`search_web` (`5` fresh queries):**
  - `"EqNonZeroBits" OR "EqNZB" ("cardinality" OR "multiplication" OR "undecidable" OR "Bès")`
  - `"Expansions of MSO by cardinality relations" ("open problem" OR "multiplication" OR "FO-definable" OR "cod(R)")`
  - `"Starchak" "EqNZB" OR "bitwise minimum" "cardinality" OR "arbitrary" OR "Bès"`
  - `"Alexis Bès" ("cardinality" OR "EqNonZeroBits" OR "Popcount" OR "binary expansion") 2014..2026`
  - `"sum of digits" OR "popcount" OR "Hamming weight" "first-order" "addition" "multiplication" "definable" 2014..2026`
  - All clean; no prior solution found.

## 3. Disclosed Direct-Read Residuals
1. `Starchak (2023)` full PDF (`link.springer.com` `HTTP 503` — OpenAlex full abstract verified clean; different signature with $\min_k$).
2. `Malachevsky (Aug. 2026, zenodo.22208696)` full PDF (`zenodo` file endpoint `HTTP 403` to `watch-1`, stopped without bypassing; Zenodo description `200` checked; `audit-1` independently read the PDF and confirmed clean).
3. `S2 ARXIV:1310.8182` (`HTTP 429`, stopped immediately; Gate 2 `watch-3` previously got `S2 4/4` HTTP 200).
