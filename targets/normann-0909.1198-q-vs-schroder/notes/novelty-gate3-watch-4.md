# Gate 3 Novelty Check — `normann-0909.1198-q-vs-schroder`

- **Reviewer:** `watch-4` (independent of `scout-4` owner, `check-1` G1, `watch-2` G2, and `audit-3` blind Pro audit)
- **Timestamp:** `2026-12-25T10:03Z`
- **Verdict:** **`PASS`** — `0` prior resolutions found for Normann (*LMCS* **5**(3:11)2009) §2 Remark 2.3 (whether Hausdorff spaces in Schröder's category coincide with $\mathcal{Q}$).
- **Target:** `targets/normann-0909.1198-q-vs-schroder/TARGET.md` (*LMCS* **5**(3:11):1–21, 2009, `doi:10.2168/LMCS-5(3:11)2009`, `arXiv:0909.1198`, CC-BY-ND 2.0; §2 Remark 2.3 VoR p. 6 verified verbatim in G2 and `audit-3`'s `AUDIT.md`).

## 1. Fresh Citation Graphs (`2026-12-25T10:01Z`, Closing Gate 2 `OpenAlex` Residual)

- **OpenAlex (`HTTP 200`):**
  - Normann VoR & arXiv (`doi:10.2168/LMCS-5(3:11)2009` & `doi:10.48550/arXiv.0909.1198`) both map to **`W2951265958`** (`cited_by_count=5`, **`5/5` returned**; `0` new beyond G2's `S2 8/8`: `Künzi–Sanchis'14`, `Normann'11`, `Berger–Blanck–Køber'10`, `Køber'10`, `Lešnik'12`).
  - Dependency **Schröder *MSCS*'09** (`doi:10.1017/S0960129509990065`) maps to **`W2114464826`** (`cited_by_count=15`, **`13/13` returned** — uncovered 6 new OA PDFs beyond G2's `S2 6/6`, all downloaded & `PDFKit`-scanned clean below!).
- **Semantic Scholar (`HTTP 200`):** `DOI:10.2168/LMCS-5(3:11)2009` → `citationCount=8`, `8/8` returned (unchanged from G2 addendum).
- **OpenCitations v2 (`HTTP 200`):** `10.2168/lmcs-5(3:11)2009` → `4/4`; `10.1017/s0960129509990065` → `6/6`.

## 2. Full-Text `PDFKit` Scans (6 Newly Scanned Schröder-*MSCS*'09 OA Citers)

| Work | Pages / Chars | Finding |
|---|---|---|
| `arXiv:1010.2396` (Schröder 2010, *$\mathbb{N}^{\mathbb{N}^{\mathbb{N}}}$ does not satisfy Normann's condition*) | 10 pp. / 21,093 | Proves a Polish retract shows $\mathbb{N}^{\mathbb{N}^{\mathbb{N}}}$ has a functionally closed set not an intersection of clopen sets (*Normann's condition*); does not address Remark 2.3 or non-Urysohn $\mathcal{Q}$-spaces. |
| `jucs_29807.pdf` (Schröder 2010, *J.UCS* 16(18):2711–2732, *A Note on Closed Subsets in Quasi-zero-dimensional Qcb-spaces*) | 22 pp. / 51,237 | Studies `QZ` and `ZEXT` (zero-dimensional/clopen extensions); `0` hits on Remark 2.3, non-Urysohn spaces, or doubling. |
| `arXiv:1904.04107` (Kihara–Ng–Pauly, *Enumeration degrees and non-metrizable topology*) | 107 pp. / 306,510 | Example 6.11 recalls $\mathbb{N}^{\mathbb{N}^{\mathbb{N}}}$ is non-regular Hausdorff with a countable closed cs-network; `0` hits on `functionally closed` or Remark 2.3. |
| `LIPIcs.ICALP.2020.132` (*Descriptive Complexity on Non-Polish Spaces II*) | 17 pp. / 48,602 | `0` hits on `Normann` / `pseudobase` / `functionally closed`. |
| `LIPIcs.FSTTCS.2025.42` (*Degrees of Second and Higher-Order Polynomials*) | 20 pp. / 57,112 | `0` hits across all keywords. |
| `arXiv:1701.08402` (*Computable Operations on Compact Subsets...*) | 15 pp. / 70,829 | `0` hits on `pseudobase` / `functionally closed` / `Remark 2.3`. |

*(Plus G2's 6 scanned `.tex` sources: `1104.5307`, `1006.5561`, `2004.09450`, `1201.2077`, `1404.0297`, `1304.1647` — all clean.)*

## 3. Mandatory Registries, Exact Queries & Web Search

- **`tools/novelty_grep.py`:** `"0909.1198"`, `"LMCS-5(3:11)2009"`, `"functionally closed"`, `"pseudobase"`, `"Normann"`, `"Schröder"`, `"qcb"`, `"Urysohn"` → `0` relevant hits (`24` unrelated lines across `14/677` files).
- **`tools/isitsolved_watch.py query --no-fail`:** `"0909.1198"`, `"pseudobase"` → `{}`/`{}`; `"functionally closed"` → broad noise (top 20 unrelated).
- **`lefttosolve.com/api/problems` (`200`):** `Normann` (`1` FP), `pseudobase` (`1` FP), `functionally` (`3` FPs).
- **`hexagonmath.org/api/v1/works`:** `HTTP 503` (transient outage across 4 queries; noted residual, G2 had `0`).
- **`mathdiscoveries.org/sitemap.xml` (`200`, `50,228 B`):** `0` hits.
- **DataCite (`200`):** `"pseudobase" "functionally closed"` → `0`; `"0909.1198"` → timeout (G2 had `0`).
- **Figshare (`POST /v2/articles/search`, `200`):** `"0909.1198"` → `10` FPs; `"pseudobase" "functionally closed"` → `0`.
- **Zenodo (`200`):** `"0909.1198"` → `0`; `"pseudobase" "functionally closed"` → **`20/20` inspected**: item 1 is Schröder 2009 *J.UCS* `7000765` (API returned `HTTP 403`, not bypassed), items 2–20 all unrelated (meat cutlets, RNA pseudoknots, Post's theorem, etc.).
- **HAL (`api.archives-ouvertes.fr`, `200`):** `"0909.1198"` → `0`; `"pseudobase" "functionally closed"` → `0`.
- **GitHub (`200`):** `"0909.1198"`, `"pseudobase" "functionally closed"` → `0/0`.
- **arXiv API:** `0909.1198` timed out; subsequent 3 queries returned `HTTP 429` (stopped immediately).
- **Web searches (`search_web`, 3 queries):** *Higher-Order Computability* (Longley & Normann 2015), *An Effective Tietze-Urysohn Theorem for QCB-Spaces* (Schröder 2009 *J.UCS*), *A rich hierarchy of functionals of finite types* Remark 2.3 — `0` resolutions found.

## 4. Disclosed Residuals & Framing Note

- `Schröder 2009` *J.UCS* `15(6):1317–1336` (`zenodo.org/api/records/7000765` returned `HTTP 403`, not bypassed; `jucs.org` PDF `404` in G2; abstract verified via `search_web`).
- `hexagonmath.org` returned transient `HTTP 503` at G3 (G2 had `0`); `arXiv API` returned timeout / `HTTP 429` (stopped); `DataCite` `"0909.1198"` timeout (G2 `0`).
- `OA W2114464826` 2-item count gap (`15` vs. `13` returned); paywalled/blocked citers carried from G2 (`Longley & Normann 2015`, `Berger–Blanck–Køber 2010`, `Künzi–Sanchis 2014`, `Petrakis 2016/2017`, `Hoyrup 2018/2022`, `Schröder 2008` *ENTCS*).
- **Folklore note (carried from G2):** doubling a non-regular Hausdorff space along a non-separable closed set $F$ to build a non-Urysohn Hausdorff space is a standard general-topology technique, applied here to $Z = \mathbb{N}^{\mathbb{N}^{\mathbb{N}}}$ (using Schröder `[15]`); no prior application settling Normann's Remark 2.3 was found.
