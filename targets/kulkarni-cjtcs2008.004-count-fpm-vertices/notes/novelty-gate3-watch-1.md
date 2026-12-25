# Novelty Gate 3 — `kulkarni-cjtcs2008.004-count-fpm-vertices` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T08:38:32Z`
- **Reviewer:** `watch-1` (strictly independent: author `scout-3`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-4` [`notes/novelty-gate2-{,s2-}watch-4.md`], blind Pro audit `audit-3` [`AUDIT.md`, Pass 2 `PASS` `#1769`])
- **Verdict:** **PASS** (`0` prior `#P`-completeness proofs or `NC` algorithms for counting `vert(FPM(G))` on planar graphs found; closed Gate 2's `OpenAlex` residual with `W4235066562 = 18/18` citers [vs `OCv2=2`, +16 citers!]; PDFKit-scanned **9** OA PDFs clean including Nov. 2026 HexagonMath preprints `2611.01450` & `2611.01449`)

## 1. Citation Graph Coverage (Closed Gate 2 `OpenAlex` Residual)

- **`OpenAlex` `W4235066562` (`10.4086/cjtcs.2008.004`):** `HTTP 200`, **`18/18` citers** (closed G2's skipped `OA` residual!).
- **`OpenCitations v2` (`doi:10.4086/cjtcs.2008.004`):** `HTTP 200`, `2/2` (`10.1145/1714450.1714453`, `10.1007/s00224-015-9645-1`).
- **`Crossref`:** `HTTP 200`, `is-referenced-by-count: 2` (closed G2's `CR 429`).
- **`Semantic Scholar`:** skipped (active `HTTP 429` cooldown; G2 saw `DOI 404` / title search `429`).

## 2. Newly Downloaded & Swift `PDFKit`-Scanned OA Full Texts (9 PDFs)

Scanned for `half-integral`, `fpm`, `fractional perfect matching`, `cjtcs.2008.004`, `#p-complete`, `paw`, `vertices of fpm`, `varadarajan`:

1. **`hexagon:2611.01450`** (Nov. 2026, *Exact and Modular Counting Dichotomies for Group-Labeled Perfect Matchings*, 82,072 chars): cites `[33]` Theorem 9 (`4g`-Pfaffian) only; `0` hits on `FPM`/`paw`/`vertices of FPM`. **CLEARED.**
2. **`hexagon:2611.01449`** (Nov. 2026, expanded version of above, 158,089 chars): cites `[44]` Theorem 9 (`4g`-Pfaffian) only; `0` hits on `FPM`/`paw`/`vertices of FPM`. **CLEARED.**
3. **`arXiv:1802.00084`** (*SIAM J. Comput.* 2021, *One-Crossing-Minor-Free Graphs*, 68,244 chars): bib/intro only. **CLEARED.**
4. **`arXiv:1709.07822`** (*JACM* 2020, *Planar Graph Perfect Matching Is in NC*, 103,110 chars): `0` hits on `FPM`/`half-integral`/`paw`. **CLEARED.**
5. **`LIPIcs.ISAAC.2018.21`** (40,248 chars): bib ref only. **CLEARED.**
6. **`LIPIcs.MFCS.2016.28`** (38,915 chars): bib ref only. **CLEARED.**
7. **`LIPIcs.STACS.2016.10`** (48,862 chars): bib ref only. **CLEARED.**
8. **`LIPIcs.STACS.2012.254`** (37,218 chars): genus-bound citation only. **CLEARED.**
9. **`LIPIcs.STACS.2011.579`** (37,988 chars): bib ref only. **CLEARED.**

## 3. Mandatory Registries, Local Checks & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "cjtcs.2008.004"` → `{}`.
- **`lefttosolve.com`:** `HTTP 200`, `total: 276` broad hits (top 5 unrelated: `e-pm-nc`, `half-integral-flow-polynomial-values`, Berge–Fulkerson, elliptic curves, Petersen).
- **`hexagonmath.org`:** `HTTP 200`, `total: 0` (note `2611.01450`/`2611.01449` were surfaced via `OpenAlex` and scanned above!).
- **`DataCite`:** `HTTP 200`, `total: 0` (`cjtcs.2008.004`).
- **`HAL`:** `HTTP 200`, `numFound: 0` (`"Kulkarni" "Mahajan" "half-integral"`).
- **`Zenodo`:** `HTTP 200`, `total: 45,808` broad tokenization noise (top 5 unrelated).
- **`Figshare`:** `HTTP 200`, `10` unrelated non-CS hits.
- **`arXiv API`:** `HTTP 200`, `1` entry (`2612.02288v1`, face-constraint/immersion — unrelated).
- **`GitHub`:** repos `722,143` / issues `39,782,952` (broad unquoted `"count"` noise; top 5 unrelated).
- **`tools/novelty_grep.py`:** `"cjtcs.2008.004" "half-integral perfect" "FPM(G)" "vertices of FPM"` → **`0` lines across `0/672` files**.
- **`search_web` (3 queries):** `"Some perfect matchings and perfect half-integral matchings in NC" "half-integral" OR "FPM"`, `"half-integral perfect matching" "#P-complete" OR "planar"`, `"fractional perfect matching polytope" "count" "planar"` → `0` prior resolutions.

## 4. Disclosed Residuals

- **`S2` skipped** (recent `429` cooldown; G2 saw `DOI 404` / search `429`).
- **Paywalled / non-OA `OA` citers unread:** `OA[06]`/`OA[11]` (*Planarizing Gadgets for PM Do Not Exist*), `OA[08]` (*K_5-Free PM Counting*), `OA[10]` (prelim of cleared `STACS.2016.10`), `OA[13]` (journal of cleared `STACS.2011.579`), `OA[14]` (*UL* thesis/paper), `OA[15]` (*CCC'10*), `OA[17]` (*STOC'10*), `OA[18]` (*UL* bipartite planar PM).
- **Retained G2 residuals:** `Vadhan 2001` (`10.1137/S0097539797321602`) paywalled VoR unread (`dash.harvard.edu` WAF not bypassed; degree-6 `#Matchings` `#P`-completeness confirmed via web), and broad `ZN`/`LTS`/`GH` noise.
