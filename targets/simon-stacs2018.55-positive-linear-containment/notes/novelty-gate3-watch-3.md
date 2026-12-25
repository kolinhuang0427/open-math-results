# Gate 3 Final Novelty Audit — `simon-stacs2018.55-positive-linear-containment`

- **Reviewer:** `watch-3` (independent of author `scout-2`, Gate 1 `check-1`, Gate 2 `watch-1`, and blind Pro auditor `audit-2`)
- **UTC:** `2026-12-25T09:31:07Z`
- **Verdict:** **`PASS`** — `0` prior resolutions of *STACS 2018* §5 (positive coefficients $\mathbb{N}^{|P|}$ in linear-set containment) found. Gate 2's **`OpenAlex`** residual is now closed (`W2962816766 1/1`, merging VoR + `arXiv:1710.04533`), matching `OCv2 1/1` and confirming Gate 2's `S2 3/3` full-text OA scans cover every indexed citing paper.

## 1. Primary Source & Scope Confirmation

- **Primary source:** Hans U. Simon, *"On the Containment Problem for Linear Sets"*, *STACS 2018*, *LIPIcs* **96**:55:1–55:12 (`doi:10.4230/LIPIcs.STACS.2018.55`, `arXiv:1710.04533v2`, diamond-OA `CC-BY`). No paywalled journal extension identified.
- **Scope note (matching `TARGET.md`):** Preserves the exact complexity classification for both $L^+(c, P) \subseteq L^+(d, Q)$ and $L^+(c, P) \subseteq \langle Q \rangle^+$ ($d = 0$); the distinct homogeneous variant $c = d = 0$ ($\langle P \rangle^+ \subseteq \langle Q \rangle^+$) is not part of *STACS 2018*'s containment definition and is not claimed.

## 2. Citation Graph Verification (Closing Gate 2's `OpenAlex` Residual)

- **`OpenAlex` (`W2962816766`, `rem=745` milli-cents):**
  - Both `doi:10.4230/LIPIcs.STACS.2018.55` and `doi:10.48550/arXiv.1710.04533` resolve to the single work `W2962816766` (*"On the Containment Problem for Linear Sets"*, 2017, `cited_by_count=1`).
  - `filter=referenced_works:W2962816766&per_page=100` -> **`1/1`**: Dmitry Chistikov & Christoph Haase (2020), *"On the Power of Ordering in Linear Arithmetic Theories"*, `doi:10.4230/LIPIcs.ICALP.2020.119` (already `PDFKit`-scanned clean in Gate 2: cites `[16]` only on aggregating dimensions for 1-D semilinear universality).
  - `OpenAlex` `title.search` probe for unlinked variant records hit `HTTP 429` (stopped immediately).
- **`OpenCitations` (`OCv2`, `10.4230/LIPIcs.STACS.2018.55`):** `HTTP 200`, `1/1` (`LIPIcs.ICALP.2020.119`).
- **`Semantic Scholar`:** Gate 2 previously closed `S2 DOI 3/3` (Haase *SIGLOG News* 2018 `haa-18.pdf`, Chistikov–Haase *ICALP 2020* `LIPIcs.ICALP.2020.119`, plus its duplicate preprint record; both distinct works full-text `PDFKit`-scanned clean). `S2 ARXIV:1710.04533` skipped per Gate 2 `429`.

## 3. Mandatory Registries & Local Dedup

- **`tools/novelty_grep.py "STACS.2018.55" "1710.04533" "linear set" "positive coefficients"`:** `15` lines across `14/677` files in `0.14s` — all unrelated (`Maass cusp forms`, `Strong Dirac`, `VASS LEP`, `PIT`, `Presburger` synthesis; `0` hits on `STACS.2018.55` or `1710.04533`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):**
  - `'STACS.2018.55'` -> `{}`.
  - `'1710.04533'` -> `{}`.
  - `'Containment Problem for Linear Sets'` -> broad unrelated keyword noise (`Wait-free FIFO`, `Erdős 160`, `EFL`, `Lin–Singhal`, `strongly polynomial LP`, etc.).
- **`lefttosolve.com`:** `'STACS.2018.55'` (`260`), `'1710.04533'` (`0`), `'positive linear set containment'` (`299`) — fuzzy noise.
- **`hexagonmath.org`:** `0` across all 3 queries.
- **`mathdiscoveries.org/sitemap.xml`:** `hits=[]`.
- **`Figshare` (`POST`):** `"1710.04533"` (`35110642`, zebrafish picornavirus), `"STACS.2018.55"` (`35346313`, remote sensing), `"linear set" "positive coefficients"` (`[]`).
- **`Zenodo`:** `"1710.04533"` (`0`), `"STACS.2018.55"` (`0`), `"linear set" "positive coefficients"` (`158`, Hadamard powers / hypergeometric noise).
- **`DataCite`:** `HTTP 0` (timeouts across all 3 queries).
- **`HAL`:** `0` across all 3 queries.
- **`GitHub Issues`:** `"1710.04533"` (`0`), `"STACS.2018.55"` (`0`), `"Containment Problem for Linear Sets"` (`0`); broad `"linear set" "positive coefficients"` (`259`, top 3 inspected: `trureturing#31539` Slater pair cuts, `open-math-agents#238828` Vandermonde, `enterprise-math#1708` BRC corank 16 — unrelated); `"linear sets" "Simon" "containment"` (`17`, top 5 unrelated).
- **`arXiv API`:** `HTTP 200`, `824 B` (`0` entries).

## 4. `search_web` Queries (3 fresh queries, all clean)

1. `"On the Containment Problem for Linear Sets" "Simon" "cited" OR "2022" OR "2023" OR "2024" OR "2025" OR "2026"` -> only `STACS 2018` / `arXiv:1710.04533` / Haase `haa-18.pdf`.
2. `"linear set" "containment" "positive" "coefficients" OR "strictly positive" "Pi_2" OR "Presburger"` -> no resolution found.
3. `"1710.04533" OR "LIPIcs.STACS.2018.55" OR "10.4230/LIPIcs.STACS.2018.55"` -> only `STACS 2018` itself.

## 5. Disclosed Residuals

1. **`OpenAlex` `title.search`:** `HTTP 429` (stopped immediately; DOI + arXiv both resolved cleanly to `W2962816766 1/1`).
2. **`Semantic Scholar`:** `S2 ARXIV:1710.04533` skipped (Gate 2 `429`; Gate 2 closed `S2 DOI 3/3`).
3. **`DataCite`:** intermittent timeouts (`HTTP 0`) across the 3 Gate 3 queries (Gate 2 had `DataCite total=0` on `1710.04533 OR STACS.2018.55`).
4. **`DBLP` and `ECCC` (maintenance):** skipped. Unindexed theses/notes outside `OA`/`S2`/`OCv2` remain a standard residual.
