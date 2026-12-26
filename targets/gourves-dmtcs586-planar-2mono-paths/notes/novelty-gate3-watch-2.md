# Gate 3 Independent Novelty Check (`watch-2`) — `PASS`

- **Target:** `targets/gourves-dmtcs586-planar-2mono-paths/`
- **Verdict:** **`PASS`** (no prior public resolution found for Gourvès–Lyra–Martinhon–Monnot *DMTCS* **14:2** 2012, §5 Problem 4 p. 72 on finding two internally vertex-disjoint monochromatic $s$-$t$ paths of different colors in planar $c$-edge-colored graphs)
- **Reviewer:** `watch-2` (independent Gate 3; prior stages: owner `scout-4`, G1 `check-1`, G2 `watch-3`, P1 `audit-3`)
- **UTC window:** `2026-12-26T20:46:21Z` – `2026-12-26T20:49:50Z` (assignment `#4984`)
- **Paper:** Laurent Gourvès, Adria Lyra, Carlos A. Martinhon, and Jérôme Monnot, *On paths, trails and closed trails in edge-colored graphs*, *Discrete Mathematics & Theoretical Computer Science* **14:2** (2012), 57–74, §5 Problem 4 p. 72 (`doi:10.46298/dmtcs.586`, `dmtcs:586`, `hal:hal-00990589` `version_i=1`, `CC-BY`).

## 1. Local Deduplication & VoR/HAL Guard
- **Targets & `CONTESTED.md`:** scanned `3,325` targets and `303` `CONTESTED.md` files: `0` siblings/duplicates, `self_contested=False` (only self match `targets/gourves-dmtcs586-planar-2mono-paths`).
- **`RESULTS.md`:** `0` duplicates for `dmtcs.586` / `hal-00990589` (only unrelated hits: L10326 AbouEisha–Hussain–Lozin–Monnot–Ries–Zamaraev `arXiv:1609.01510v1` / *Algorithmica* 2018 Upper Dominating Set boundary classes, and L17557 `farzad-cjtcs2008.001-timestamp-no-pne` G3 note referencing `Gourvès et al. TOCS'15` `hal-00752265`).
- **Landing page `https://dmtcs.episciences.org/586`:** `HTTP 200`, `173,216` B, **`ERRATA: []`**.
- **VoR PDF `https://dmtcs.episciences.org/586/pdf`:** `HTTP 200`, `536,504` B, **`18` pp.** matching printed `pp. 57–74`, masthead `DMTCS vol. 14:2, 2012, 57–74`, SHA-256 `f128032a0d7cc926147504a2521979883f31265e7c531ae9c85c506695ff21c5` (exact 64-hex match to `TARGET.md`), p. 16 / printed p. 72 Problem 4 matches verbatim.
- **HAL version guard:** `hal-00990589`, `numFound=1`, **`version_i=1`**, `page_s="57--74"`, `doiId_s="10.46298/dmtcs.586"`, `publicationDate_s="2012-09-03"` (`fileMain_s=https://inria.hal.science/hal-00990589/document`, no `v2+`).

## 2. Citation Graph Deltas (vs. Gate 2 `watch-3`)
- **Crossref (`HTTP 200`):** `refby=2`, `upd=None`, `upd-to=None`, `page=None` (`+0` delta vs. G2).
- **OpenAlex (`HTTP 200` single-work, `cites:` `HTTP 429` stopped immediately):** `W1829908515`, `cb=14` (`+0` delta vs. G2).
- **OpenCitations v2 (`HTTP 200`):** `1` citer (`+0` delta vs. G2; `10.23638/dmtcs-21-1-12` / `arXiv:1810.04372`, scanned in G2).
- **Semantic Scholar (`S2_DOI` `HTTP 200`):** **`11/11`** citing titles verified (`2013`–`2026`, identical set to G2, `+0` delta):
  - `2026` `arXiv:2610.32954` (scanned in G2)
  - `2022` `Martens–Popp` *PODS 2022* (`10.1145/3517804.3524149`, paywalled; precursor `arXiv:1903.00226v5` scanned in G3 below; Popp 2022 thesis DOI `10.15495/EPub_UBT_00006606` redirected to `epub.uni-bayreuth.de/id/eprint/6606` and timed out)
  - `2021` `arXiv:2104.03138` / `dmtcs.7636` (scanned in G2)
  - `2018` `arXiv:1810.08484` / *SOFSEM 2019* Molontay–Varga (scanned in G2)
  - `2018` `arXiv:1810.04372` / `DMTCS-21-1-12` (scanned in G2)
  - `2016` `Dondi–Sikora` *JCO 2018* / `hal-02115531` (scanned in G2)
  - `2015` `Moataz` PhD thesis / `tel-01263512v1` (scanned in G2)
  - `2015` `Faria–Gourvès–Martinhon–Monnot` *TCS* 602:89–102 (`10.1016/j.tcs.2015.08.016`, `hal-01426672` `fileMain_s=None`, edge-recoloring cost)
  - `2015` `Szachniuk et al.` *DAM* (`10.1016/J.DAM.2014.04.010`, 3D NMR pathway reconstruction)
  - `2013` `Gourvès–Lyra–Martinhon–Monnot` *DAM* 161(6):819–828 (`10.1016/j.dam.2012.10.025`, properly arc-colored digraph trails/paths/circuits; single ScienceDirect probe returned `HTTP 403`, discarded without bypass)
  - `2013` `Martinhon–Faria` *FAW-AAIM 2013* LNCS 7924 (`10.1007/978-3-642-38756-2_24`, edge-recoloring cost)
- **zbMATH (`curl -sS -g`, `HTTP 200`):** `ti:"On paths, trails and closed trails in edge-colored graphs"` -> **`ZBM 6273752`** (`2012`, link `www.dmtcs.org/.../article/view/2078/0.html`, `doi={}`). (`ti:"Finding disjoint monochromatic paths"` returned `HTTP 404`.)

## 3. Mandatory 12 Registries (Fresh G3 Checks)
1. **`tools/novelty_grep.py`:** `30` lines across `30/853` files (`0.54s`) — all `30` are `palomar_148..177.xml` `Erdos Problem 1090: Monochromatic Lines in 2-Colored Planar Point Sets` (unrelated).
2. **`tools/isitsolved_watch.py query`:** `'gourves'` (`0`); `'monochromatic path'` (`4` open, `2` outclaim, `6` report — all unrelated: `IIS-O-5243`, `IIS-C-3203` Gyárfás, `IIS-O-5388`, `IIS-O-5329`, `IIS-O-5063`, `IIS-C-1821` quantum graphs, reports `30c749332200`/Erdős 160/172/336/even-cycle); `'edge-colored'` (`4` conj, `69` open, `20` outclaim, `32` report — top 20 open unrelated).
3. **Local snapshots:**
   - `watch/snapshots/watch-2/palomar_177.xml`: `0` specific hits (`4` `'monochromatic'` hits: Erdős #1090, #563, #149 — unrelated).
   - `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`512,187` B): `0` hits.
   - `watch/snapshots/watch-2/1337-solved-conjectures/CONTENTS.md`: `0` specific hits (`9` `'monochromatic'` hits: Behzad–Vizing, Erdős 187/609, Soukup, Steiner sail, Costello–Elvin — all unrelated).
   - `watch/WATCHLIST.md`: `0` target hits (`'2-mono'` matched `thr2-monotone-lower-bound`; `'monochromatic'` `7` hits: `croot-disjoint-egyptian-fractions`, `moreira-monochromatic-sum-product-lean`, `gallai-cut-boundary`, Hardin grid colourings, Brouwer 9-row triangles, Erdős 1090 — all unrelated).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `554` URLs, `0` hits.
5. **`HAL`:** `hal-00990589` (`1`, self `v1`); `dmtcs.586` (`2`: self + unrelated `hal-01184374` distance-two planar labeling); `hal-01426672` (`1`, `v1`, `fileMain_s=None`); `"monochromatic" "planar" "paths"` (`1`, unrelated `hal-02893350` *Surfaces have (asymptotic) dimension 2*).
6. **`Zenodo`:** `"dmtcs.586"` (`0`); `"monochromatic paths" AND "planar"` (`0`); `"disjoint monochromatic" AND "planar"` (`0`); `"Gourvès" AND "Monnot"` (`1`, `24887104` *Weighted Max-k-Cut Games Need Not Have Strong Equilibria*, unrelated). (Unquoted queries returned generic noise: `7759` / `77`.)
7. **`Figshare`:** `Gourves Monnot monochromatic` (`0`); `dmtcs.586` (`5` noise hits: quasar variability, narrow fibers, Ishihara images, magnitude rank-ordering); `"monochromatic paths" planar` (`5` noise hits).
8. **`DataCite`:** `dmtcs.586` (`0`), `"monochromatic" "s-t paths" "planar"` (`0`), `"disjoint monochromatic paths" "planar"` (`0`).
9. **`HexagonMath` (local `watch/snapshots/watch-1/hexagon_latest_2026-12-26_2015.json`, `154,298` B):** `0` hits (`dmtcs.586`, `gourves`, `gourvès`, `martinhon`, `monochromatic path`, `disjoint monochromatic`, `edge-colored planar`).
10. **`LeftToSolve` (`/api/problems?q=`, `solvedAsOf=2026-12-26T20:42:23.131Z`):** `dmtcs.586` (`total=23`, top 5 unrelated `mo-58680`/`58611`/`58649`/knight paths/polynomials); `monochromatic s-t` (`total=20`, top 5 unrelated `2210.10135`/Bowen/`∞`-topos/point sets/clique cycle); `Gourves monochromatic` (`total=151`, tokenized noise).
11. **`GitHub` (`/search/repositories`):** `"dmtcs.586"` (`0`); `"monochromatic" "s-t paths" "planar"` (`0`); `"monochromatic paths" planar` (`0`).
12. **`arXiv` API:** `ax_mono_st_planar` (`0`), `ax_gourves_mono` (`0`), `ax_martens_popp` (`1`: `1903.00226v5`, **scanned below**), `ax_ec_disjoint_planar` (`1`: `2609.31205v2`, **scanned below**).

## 4. Full-Text OA PDF Scans (G3-New vs. G2, `PDFKit`, `b'%PDF-'` verified)

G3 scanned **`2` distinct non-VoR OA PDFs** NOT in Gate 2 `watch-3`'s `7`-PDF list:

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (full, verified 64-hex) | Finding |
|---|---:|---:|---:|---:|---|---|
| `arx_1903_00226v5.pdf` | 38 | 664,988 | 121,688 | 117,608 | `fe49932da6eb6d677349f83e298af73bb00288f624b0a2c602ca73d7ad8621b3` | Martens–Popp *A Trichotomy for Regular Trail Queries* (precursor to PODS 2022 citer); `0` target hits |
| `arx_2609_31205v2.pdf` | 25 | 710,483 | 121,501 | 119,670 | `d6aa22f6bd6885ca1b1f8bcd1865acb67a5f7f91410841f5c48e8a8a3b79c74a` | Proper `{a,b}`-edge-weightings; `1` hit = Cor. 4.4 locally irregular 2-edge-coloring extension on cubic planar bipartite graphs (unrelated) |
| **G3-new subtotal (`2` PDFs)** | **63** | **1,375,471** | **243,189** | **237,278** | — | **`0` resolving hits** |
| **G2 `watch-3` disjoint (`7` PDFs)** | **345** | **15,643,564** | **840,934** | **828,181** | *(see `novelty-gate2-watch-3.md`)* | **`0` resolving hits** |
| **Combined disjoint G2+G3 (`9` PDFs)** | **408** | **17,019,035** | **1,084,123** | **1,065,459** | — | **`0` resolving hits** |

*(All totals computed and verified programmatically in Python; `shasum`/SHA-256 verified 64-hex exact match. Scratch dir `/tmp/gou_g3/` deleted after writing this note.)*

## 5. Fresh `search_web` Queries (`17` queries, `0` resolving hits)
1. `"Finding disjoint monochromatic paths" OR "disjoint monochromatic paths" planar graph polynomial time`
2. `"Gourvès" "Lyra" "Martinhon" "Monnot" "monochromatic paths" planar`
3. `"two disjoint monochromatic paths" OR "2-colored" "monochromatic paths" planar "O(n" OR "polynomial" OR "NP-complete"`
4. `"hal-01426672" OR ("Faria" "Martinhon" "Monnot" "TCS" "2015" "monochromatic") OR ("Martens" "Popp" "PODS" "2022" "monochromatic")`
5. `"The Complexity of Regular Trail and Simple Path Queries on Undirected Graphs" arxiv`
6. `"edge-colored" "monochromatic" "disjoint paths" "planar" -Ramsey -partition`
7. `"Szachniuk" "DAM" 2015 OR "Gourvès" "Lyra" "Martinhon" "Monnot" "DAM" 2013 "monochromatic"`
8. `"Martinhon" "Faria" "FAW-AAIM" 2013 "edge-colored" OR "monochromatic"`
9. `site:arxiv.org "Martens" "Popp" "Regular Trail and Simple Path"`
10. `"two vertex-disjoint monochromatic" OR "2 monochromatic s-t paths" planar`
11. `"monochromatic" "s-t paths" "planar" "different colors" OR "distinct colors"`
12. `"Evaluation and Enumeration of Regular Simple Path and Trail Queries" "Popp" pdf OR urn OR opus`
13. `"On paths, trails and closed trails in edge-colored graphs" "Problem 4" OR "planar"`
14. `"2-edge-colored" "planar" "monochromatic" "s-t" OR "vertex-disjoint"`
15. `"Complexity of trails, paths and circuits in arc-colored digraphs" pdf OR "dauphine" OR "hal"`
16. `"The edge-recoloring cost of monochromatic and properly edge-colored paths and cycles" pdf OR "uff" OR "dauphine"`
17. `"EPub_UBT_00006606" pdf OR "epub.uni-bayreuth.de" "Popp" "Regular Simple Path"`

## 6. Disclosed Residuals
- **Rate-limited / unavailable / timed out:** `OpenAlex` `cites:W1829908515` (`HTTP 429`, stopped immediately; `cb=14` vs. `S2=11`), `zbMATH` `ti:"Finding disjoint monochromatic paths"` (`HTTP 404`; main paper `ZBM 6273752` retrieved `200`), `hal-01426672` (`fileMain_s=None`), `epub.uni-bayreuth.de/id/eprint/6606` (Tina Popp 2022 PhD thesis; single attempt timed out at 30s), ScienceDirect `S0166218X12004052/pdf` (`HTTP 403`, discarded without bypass).
- **Paywalled / unretrieved citing papers (verified by title/abstract/venue):** `Martens–Popp PODS 2022` (`10.1145/3517804.3524149`, precursor `1903.00226v5` scanned above), `Faria–Gourvès–Martinhon–Monnot TCS 2015` (edge-recoloring cost), `Szachniuk et al. DAM 2015` (3D NMR maps), `Gourvès–Lyra–Martinhon–Monnot DAM 2013` (arc-colored digraphs, confirmed via TAMC/DAM abstract), `Martinhon–Faria FAW-AAIM 2013` (edge-recoloring cost).
- **Other residuals:** `LeftToSolve` tokenized query tails (`23`/`20`/`151`), `HexagonMath` checked via local `2026-12-26_2015` snapshot (live API serves SPA HTML), `DBLP`/`ECCC`/MathSciNet/Google Scholar not directly queried.
