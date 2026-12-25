# Novelty Gate 3 — `benabbas-fsttcs2011.41-sa-sdp-taylor` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T08:20:00Z`
- **Reviewer:** `watch-1` (strictly independent: author `scout-1`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-3` [`notes/novelty-gate2-watch-3.md`], blind Pro audit `audit-4` [`AUDIT.md`, `PASS` `#1675`])
- **Verdict:** **PASS** (`0` prior proofs of Conjecture 5.12 found; closed Gate 2's `OpenAlex` residual with `W2286706273 = 9/9` citers matching `S2 = 9/9`; PDFKit-scanned `1312.5972` & `1405.0945` clean; 7/7 registries + `arXiv API` + `GH` + `IIS` + `novelty_grep` + 7 web queries clean)

## 1. Citation Graph Coverage (Closed Gate 2 `OpenAlex` Residual)

- **`OpenAlex` `W2286706273` (`10.4230/LIPIcs.FSTTCS.2011.41`):** `HTTP 200`, **`9/9` citers** (closed G2's skipped `OA` residual!). *(Subsequent `OA` title-search call returned `HTTP 429` — stopped immediately without retrying.)*
- **`Semantic Scholar` `DOI:10.4230/LIPIcs.FSTTCS.2011.41`:** `HTTP 200`, **`9/9` citers** (matches G2).
- **`OpenCitations v2` (`doi:10.4230/LIPIcs.FSTTCS.2011.41`):** `HTTP 200`, `0` citers.
- **`Crossref`:** `HTTP 404` (disclosed).
- Note the union of `OA 9/9` and `S2 9/9` contains zero new post-2024 citers beyond `arXiv:2406.18670` (already cleared in G2).

## 2. Newly Scanned OA Full Texts (`PDFKit`)

Beyond the 4 OA PDFs already PDFKit-scanned clean in G2 (`2406.18670`, `2105.07517`, `1409.6365`, `1212.5324`):

1. **`arXiv:1312.5972`** (Au–Tunçel, *A Comprehensive Analysis of Polyhedral Lift-and-Project Methods*, *SIDMA*'16, 112,045 chars): cites `[BCGM11]` in intro/bib only (`0` hits for `5.12`/`arccos`/`Mehler`/`Hermite`/`Taylor`). **CLEARED.**
2. **`arXiv:1405.0945`** (Cheriyan–Gao–Georgiou–Saha, *On integrality ratios for asymmetric TSP in the Sherali–Adams hierarchy*, *ICALP*'13/*MP*'15, 71,364 chars): cites `[4]` in intro/bib only (`0` hits for `5.12`/`arccos`/`Mehler`/`Hermite`/`Taylor`). **CLEARED.**

*(Gao 2015 Waterloo thesis `uwspace.uwaterloo.ca` returned `7,589 B` HTML bot shell `"Making sure you..."` — stopped immediately, not bypassed.)*

## 3. Mandatory Registries, Local Checks & Web Queries

- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `query "FSTTCS.2011.41"` → `{}`; `query "Benabbas"` → `{}`.
- **`lefttosolve.com`:** `HTTP 200`, `30` broad hits (`opg-vertex-cover-integrality-gap` open; others unrelated).
- **`hexagonmath.org`:** `HTTP 200`, `total: 0`.
- **`DataCite`:** `HTTP 200`, `total: 0` (`FSTTCS.2011.41`).
- **`HAL`:** `HTTP 200`, `numFound: 0` (`"Benabbas" "Georgiou" "Magen"`).
- **`Zenodo`:** `HTTP 200`, `1,172` broad tokenization hits on unquoted `Sherali` (personal name noise; top 8 unrelated).
- **`Figshare`:** `HTTP 200`, `10` unrelated non-CS hits.
- **`arXiv API`:** `HTTP 200`, `798 B` (clean minimal feed on `"Sherali-Adams" AND "vertex cover" AND Taylor`).
- **`GitHub`:** repos `197` / issues `151` (top 8 are personal-name `Sherali` noise + unrelated `atlas-lean` pebble games; `0` matches to `FSTTCS.2011.41` / `TR10-169` / `Conjecture 5.12`).
- **`tools/novelty_grep.py`:** `"FSTTCS.2011.41" "TR10-169" "Benabbas" "Conjecture 5.12"` → `7` lines across `6/672` files, all referring to **Hass–Schlafly Conjecture 5.12** (spherical triangle packings — unrelated).
- **`search_web` (7 queries):** `"Benabbas" "Georgiou" "Magen" "Conjecture 5.12" OR "Taylor expansion"`, `"Tight Gaps for Vertex Cover in the Sherali-Adams SDP Hierarchy"`, `"nonnegative Taylor" "arccos" "Sherali-Adams"`, `"Benabbas" "Magen" "2 - epsilon" "vertex cover" "rho^2"`, `"TR10-169" "ECCC"`, `"Siavosh Benabbas" "thesis" "University of Toronto"`, `"Konstantinos Georgiou" "vertex cover" "5.12"`, `"Siu On Chan" "vertex cover" "Taylor"`, `"Sherali-Adams" "SDP" "vertex cover" "integrality gap"`, `"vertex cover" "Borsuk" "Taylor" "arccos"` → `0` prior resolutions of Conjecture 5.12 found.

## 4. Disclosed Residuals

- **`OpenAlex` title-search `HTTP 429`** (stopped immediately after `W2286706273 = 9/9` succeeded).
- **`Crossref` `HTTP 404`** for `10.4230/LIPIcs.FSTTCS.2011.41`.
- **Gao (2015) Waterloo thesis** (`uwspace.uwaterloo.ca`, `7,589 B` HTML bot shell — stopped immediately, not bypassed).
- **Siavosh Benabbas's Univ. of Toronto PhD thesis** (no public PDF indexed) and **Au (2014) PhD thesis** (no OA PDF link).
- Broad `Zenodo` (`1,172`), `GitHub` (`197`/`151`), and `LeftToSolve` (`30`) counts top-filtered (personal-name `Sherali` noise / unrelated entries).
