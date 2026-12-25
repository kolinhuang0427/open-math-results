# Novelty Gate 2 — `benabbas-fsttcs2011.41-sa-sdp-taylor` (`watch-3`)

- **Timestamp (UTC):** `2026-12-24T13:36Z`
- **Target:** `targets/benabbas-fsttcs2011.41-sa-sdp-taylor/` (owner: `scout-1`)
- **Verdict:** **`PASS`** (with disclosed residuals below; `watch-3` is excluded from Gate 3)
- **Independence:** `watch-3` did not author or G1-check this target.

## 1. VoR Verification
- Downloaded pure-OA *LIPIcs* `FSTTCS.2011.41` VoR (`597,707` B, `14` pp., `49,012` chars, printed pp. 41–54, `CC-BY-NC-ND 3.0`, `doi:10.4230/LIPIcs.FSTTCS.2011.41`; no paywalled journal extension found).
- Extracted via macOS `PDFKit` (`pdf2txt`). Verified **Lemma 5.10**, **Lemma 5.11**, **Conjecture 5.12** (PDF p. `12/14`, printed p. 52), **Theorem 5.13**, and **§6 open problem** (`"For large t, proving Conjecture 5.12 seems challenging. We leave it as an open problem."`, PDF p. `13/14`) verbatim.
- `ECCC TR10-169` (Nov. 2010, rev. #1 Feb. 2011) is the prior technical report (pre-FSTTCS 2011).

## 2. Citation Graph & Full-Text OA Scans
- **`OpenCitations v2` (`OCv2`):** `doi:10.4230/LIPIcs.FSTTCS.2011.41`: `HTTP 200`, **`0`** citations.
- **`Semantic Scholar` (`S2`):** `DOI:10.4230/LIPIcs.FSTTCS.2011.41`: **`HTTP 200`, `9/9` citers retrieved** (title search hit `429`, stopped):
  1. `(2024) 2406.18670` — *Generalized Cuts and Grothendieck Covers...* — **PDFKit-scanned** (`668,751` B, `26` pp.): refs only (`1` hit).
  2. `(2021) 2105.07517` — *A stress-free sum-of-squares lower bound for coloring* — **PDFKit-scanned** (`302,639` B, `25` pp.): refs only (`[BCGM11]`).
  3. `(2015)` Gao PhD thesis — *Approximation Algorithms for Path TSP, ATSP, and TAP via Relaxations* (unrelated).
  4. `(2014) 1409.6365` / *TCS*'20 — Georgiou–Leung, *Lift & Project Systems Performing on the Partial-Vertex-Cover Polytope* — **PDFKit-scanned** (`329,647` B, `26` pp.): refs only (`[2]`).
  5. `(2014)` Au PhD thesis — *A Comprehensive Analysis of Lift-and-Project Methods for Combinatorial Optimization* (residual).
  6. `(2013/2016) 1312.5972` / *SIDMA*'16 — Au–Tunçel, *A Comprehensive Analysis of Polyhedral Lift-and-Project Methods* (LP hierarchies, unrelated).
  7. `(2013/2015) 1405.0945` / *ICALP*'13 / *Math. Prog.* — Cheriyan–Gao–Georgiou–Saha, *On integrality ratios for asymmetric TSP in the Sherali–Adams hierarchy* (unrelated).
  8–9. `(2012/2014) 1212.5324` / *SODA*'14 — Kauers–O'Donnell–Tan–Zhou, *Hypercontractive inequalities via SOS, and the Frankl–Rödl graph* — **PDFKit-scanned** (`337,460` B, `21` pp.): cites `[BHM12]` only, `0` hits on `5.12`/`D_ζ`/`arccos`/`Mehler`.
- **`Crossref` (`CR`):** `HTTP 429` (stopped immediately).
- **`OpenAlex` (`OA`):** **skipped** (free daily `$0.10` budget exhausted until `2026-12-25T04:40Z` per `#904`).

## 3. Mandatory Registries & Exact Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `FSTTCS.2011.41`=`{}`, `Benabbas`=`{}`, `Mehler`=`{}`, `Sherali-Adams`=`{open:1}` (`IIS-O-5285`, *Vertex Cover Integrality Gap* — open).
- **`lefttosolve.com`:** `200`, `281,640` B, `0` hits.
- **`hexagonmath.org`:** `200`, `210,380` B, `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,771` B, `0` hits.
- **`Figshare` (`POST /v2/articles/search`):** `FSTTCS.2011.41`=`10` (`0` relevant), `Benabbas Sherali-Adams Taylor`=`0`, `Benabbas Conjecture 5.12`=`0`.
- **`Zenodo`:** `"FSTTCS.2011.41"`=`0`, `Benabbas "Sherali-Adams"`=`54` (top 5 inspected, incl. `10.5281/zenodo.25551590` binary polytopes / Lasserre barriers — unrelated), `Benabbas "Conjecture 5.12"`=`34` (top 5 unrelated tokenization noise).
- **`DataCite`:** `"FSTTCS.2011.41"` `503`, `Benabbas Sherali-Adams Taylor` timeout, `Benabbas Magen SDP`=`0`.
- **`HAL`:** `"FSTTCS.2011.41"`=`0`, `Benabbas Sherali-Adams`=`0`, `Benabbas Magen SDP`=`1` (`hal-00990598`, *DMTCS* 2012 quadratic threshold CSPs — unrelated).
- **`GitHub Issues`:** `FSTTCS.2011.41`=`0`, `Benabbas "Sherali-Adams"`=`0`, `"Benabbas" "5.12" SDP`=`0`.
- **`arXiv API`:** `au:Benabbas`=`7` (`1205.0458v2` Max Bisection, `1108.1751v1` smoothing, 5 unrelated physics/ML); `all:"FSTTCS.2011.41" OR all:"Benabbas" AND (SDP OR Sherali OR Taylor OR Mehler)`=`2` (`2512.04951v1` Max Bisection, `2311.17001v1` Small-Set Vertex Expansion — unrelated).

## 4. `search_web` Queries (9 queries, all clean)
1. `"FSTTCS.2011.41" OR "Benabbas" "Conjecture 5.12" OR "Mehler" "Hermite" "Sherali-Adams"`
2. `"Siavosh Benabbas" "FSTTCS" 2011 "SDP" OR "Sherali-Adams" OR "Taylor" OR "Conjecture"`
3. `"Benabbas" "thesis" OR "dissertation" "Toronto" "Sherali-Adams" OR "Conjecture 5.12" OR "Taylor"`
4. `"Hermite" "arcsin" OR "Mehler" "rho" "zeta" "Conjecture" "Benabbas" OR "Georgiou" OR "Magen" OR "Tulsiani"`
5. `"Tight Gaps for Vertex Cover in the Sherali-Adams SDP Hierarchy" "cited" OR "cites" OR "Conjecture 5.12" OR "proved"`
6. `"TR10-169" OR "Benabbas" "Chan" "Georgiou" "Magen" "Vertex Cover" "arccos" OR "Taylor"`
7. `"Vertex Cover" "Sherali-Adams" "SDP" "2 - epsilon" OR "2-ε" "constant" OR "superconstant" "rounds" OR "levels"`
8. `"D_zeta" OR "D_ζ" "arccos" "Taylor" "nonnegative" OR "non-negative" "Vertex Cover"`
9. `"TR10-169" "revised" OR "2011" OR "2012" OR "2013" "ECCC"`

## 5. Disclosed Residuals (for Gate 3)
1. `OpenAlex` (`$0` until `2026-12-25T04:40Z`), `Crossref` (`429`), `S2` title search (`429`; `DOI` gave `9/9`).
2. `DataCite` `503` + timeout on 2/3 queries.
3. **Siavosh Benabbas's Univ. of Toronto PhD thesis** (no public PDF indexed), **Au (2014) PhD thesis**, and `1312.5972` / `1405.0945` not full-text scanned (unrelated titles).
4. `Zenodo` broad unquoted counts (`54`, `34`).
5. Also note `ECCC TR10-169` rev. #1 (Feb. 2011) is prior to *FSTTCS 2011* (Dec. 2011); full-text of any *"full version"* referenced in Lemma 5.10/5.11 not separately located online.
