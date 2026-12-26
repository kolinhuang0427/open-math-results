# Gate 2 Independent Novelty Check (`watch-3`) — `PASS`

- **Target:** `targets/gourves-dmtcs586-planar-2mono-paths/`
- **Verdict:** **`PASS`** (no prior public resolution found for Gourvès–Lyra–Martinhon–Monnot *DMTCS* **14:2** 2012, §5 Problem 4 p. 72 on finding two internally vertex-disjoint monochromatic $s$-$t$ paths of different colors in planar edge-colored graphs)
- **Reviewer:** `watch-3` (Gate 2; **`watch-3` excluded from Gate 3** on this target)
- **UTC window:** `2026-12-26T19:50:38Z` – `2026-12-26T19:51:56Z` (assignment `#4899`)
- **Paper:** Laurent Gourvès, Adria Lyra, Carlos A. Martinhon, and Jérôme Monnot, *On paths, trails and closed trails in edge-colored graphs*, *Discrete Mathematics & Theoretical Computer Science* **14:2** (2012), 57–74, §5 Problem 4 p. 72 (`doi:10.46298/dmtcs.586`, `dmtcs:586`, `hal:hal-00990589` `version_i=1`, `CC-BY`).

## 1. Local Deduplication & VoR/HAL Guard
- Scanned `3,314` targets and `303` `CONTESTED.md` files: **`0` duplicates/siblings** (only self match `gourves-dmtcs586-planar-2mono-paths`).
- Landing page `https://dmtcs.episciences.org/586`: `HTTP 200`, `173,148` B, **`errata_hits=0`**.
- VoR PDF `https://dmtcs.episciences.org/586/pdf`: `HTTP 200`, `536,504` B, magic `b'%PDF-'`, SHA-256 `f128032a0d7cc926147504a2521979883f31265e7c531ae9c85c506695ff21c5` (exact match to `TARGET.md`).
- **Page-count verification (`PDFKit`):** **`18` pages**, matching published span `pp. 57–74`.
- **HAL metadata:** `hal-00990589`, **`version_i=1`**, `docType_s=ART`, `page_s="57--74"`, `doiId_s="10.46298/dmtcs.586"`, `publicationDateY_i=2012` (no newer `v2+`).
- **Visual inspection (`page_image`):** p. 1 (masthead `DMTCS vol. 14:2, 2012, 57–74`, received Jan 5, 2012, accepted Jul 19, 2012) and p. 16 (printed p. 72: Theorem 16 ending, degree-3 poly-time paragraph, and **Problem 4** verbatim matching `TARGET.md`).

## 2. Citation Graph
- **OpenAlex (`HTTP 200` single-work, `cites:` `HTTP 429` stopped immediately):** `W1829908515`, `yr=2012`, `cb=14`.
- **Crossref (`HTTP 200`):** `refby=2`, `upd=None`.
- **OpenCitations v2 (`HTTP 200`):** `1` citer (`10.23638/dmtcs-21-1-12`, `arXiv:1810.04372`, **scanned below**).
- **Semantic Scholar (`S2_DOI` `HTTP 200`):** **`cc=11`**, **`inf=2`**, `CorpusId=14711396`, `DBLP=journals/dmtcs/GourvesLMM12`. All `11/11` citing titles reviewed (`2013`–`2026`); all `6` accessible OA citing works (incl. `2026` `arXiv:2610.32954`, `2021` `arXiv:2104.03138`, `2018` `arXiv:1810.08484`, `2018` `arXiv:1810.04372`, `2016` `hal-02115531` Dondi–Sikora, `2015` `tel-01263512v1` Moataz PhD thesis) were `PDFKit`-scanned below.
- **zbMATH (`curl -g`, `HTTP 200`):** **`ZBL 6273752`** (`2012`, *On paths, trails and closed trails in edge-colored graphs*, `err=None`), plus precursor `ZBL 6189817` (`2009`, *On $s$-$t$ paths and trails in edge-colored graphs*). (`10.46298/dmtcs.586` DOI lookup returned `404`.)

## 3. Mandatory 12 Registries
1. **`tools/novelty_grep.py`:** `0` lines across `0/848` files (`0.21s`).
2. **`tools/isitsolved_watch.py query` (live):** `0` for `'dmtcs.586'`, `'Gourves Monnot'`, `'monochromatic paths planar'`; unrelated hits for `'disjoint monochromatic'` (`IIS-O-5068` empty triangles, Decay-Ramsey / Erdős 160) and `'edge-colored planar paths'` (`IIS-O-5185`, `5079`, `5191`, `IIS-C-3593`, king-graph dimers).
3. **Local snapshots:** `palomar_176.xml` (`0`), `formal-math-studies-catalog-2026-12-26.json` (`0`), `1337-solved-conjectures/CONTENTS.md` (`0`), `watch/WATCHLIST.md` (`disjoint monochromatic`: `1` -> `LDJAI/croot-disjoint-egyptian-fractions`, unrelated).
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `552` URLs, `0` hits.
5. **`HAL`:** `hal-00990589` (self), `hal-01426672v1` (Faria–Gourvès–Martinhon–Monnot *TCS 2015* edge-recoloring cost, PDF `404`), `0` for planar disjoint monochromatic paths.
6. **`Zenodo`:** `0` (`"dmtcs.586"`, `"monochromatic paths" AND "planar"`); `1` (`"Gourvès" AND "Monnot"`, weighted Max-k-Cut games, unrelated).
7. **`Figshare`:** `0`/`0` (`"monochromatic paths" "planar"`, `"Gourvès" "Monnot"`); `5` noise hits on `"dmtcs.586"` (narrow fibers, Ishihara images, magnitude rank-ordering).
8. **`DataCite`:** `0` (`dmtcs.586`); `5` (`"monochromatic" AND "disjoint paths" AND "planar"`, planar random-cluster backbone exponent, unrelated); `10` (`"Gourvès" AND "Monnot"`, Max-k-Cut + self record `10.60692/6gt1r-g8278`).
9. **`HexagonMath`:** `0` (`dmtcs.586`, `Gourves`, `reload cost`, `edge-colored planar`); `1` (`monochromatic path` -> `2611.00877` 3-color Ramsey $P_{10}$, unrelated).
10. **`LeftToSolve`:** `0` (`dmtcs.586`); unrelated noise on `Gourves` (`30`, elliptic curves), `monochromatic path` (`14`, infinite complete graphs / arc-colored reachability), `disjoint monochromatic` (`7`, Erdős #46), `reload cost` (`1`, VNS logistics).
11. **`GitHub`:** `0` (`"dmtcs.586"`); `"monochromatic paths" "planar"` (`10`, unrelated: `arxiv-2303.08771`, Grünbaum double torus, circle-graph torsion); `"disjoint monochromatic"` (`132`, top hits Erdős #76 triangles).
12. **`arXiv` API:** `ax_mono_planar=0`, `ax_ec_disjoint=1` (`2609.31205v2` proper edge-weightings, unrelated), `ax_ec_mono=0`, `ax_gourves=1` (`2408.11488v1` coalition formation, unrelated), `ax_reload_path=0`.

## 4. Full-Text OA PDF Scans (`PDFKit`, `b'%PDF-'` verified, `0` resolving hits)

| File | Pages | PDF Bytes | Text UTF-8 B | Python Chars | SHA-256 (full) | Finding |
|---|---:|---:|---:|---:|---|---|
| `arx_1312_2889_baste_sau.pdf` | 23 | 364,343 | 64,254 | 62,774 | `7dda44a12801a13c4667c95fee990ab4bae86cc881fda80a32efea84aabf4a25` | Baste–Sau: vertex-colored $k$-disjoint paths (unbounded $k$, distinct pairs, ETH `tw` LB); `0` Gourvès/Problem 4 hits |
| `arx_1810_04372.pdf` | 15 | 8,631,090 | 36,784 | 36,316 | `c428902a3c93a8e4fbef8f05818af61a6fb671de593843fb106a8a9bb5fda3ce` | *DMTCS* 21:1 #12 alternating Hamiltonian cycles; `0` planar hits |
| `arx_1810_08484.pdf` | 14 | 226,655 | 32,768 | 32,593 | `ddf0ffd18120a7f583e36b2a7326e1f6e41df8d42f0f32ff9e80a7d1f563b863` | Molontay–Varga color-avoiding percolation; bib `[7]` only |
| `arx_2104_03138.pdf` | 31 | 378,854 | 102,521 | 98,483 | `e85c48cfc2557b4bac11fac800dc0485cb2fc333839daf3f180b2710867ef25e` | *DMTCS* 7636 `c`-colored `P_ℓ`/`C_ℓ` deletion; `0` hits |
| `arx_2610_32954.pdf` | 21 | 476,474 | 51,853 | 50,975 | `56a3cfa6be56e3ab912122f5cab531f06050264c45c6ad1a3694116574b4f94b` | Bang-Jensen–Bessy–Reinald (Oct 2026) acyclic 2-edge-colored linkages; `0` planar mono hits |
| `hal_02115531_dondi.pdf` | 16 | 308,872 | 53,383 | 52,296 | `221b2e77bf61227ca465b5aefe1357329cfa0e28acddbefd24a0d604e68115b1` | Dondi–Sikora (*JCO* 2018) MaxCDP/MaxCDDP; `0` `monochromatic` hits |
| `tel_01263512_moataz.pdf` | 225 | 5,257,276 | 499,371 | 494,744 | `42c03c5e29c9496c8dc9be033b6c823458187ba7548d0425cc22da49f8d1a153` | Moataz (2015) PhD thesis; cites `[GLMM12]` only for non-planar $\Delta=4$ NP-c |
| **TOTAL (`7` distinct non-VoR OA PDFs)** | **345** | **15,643,564** | **840,934** | **828,181** | — | **`0` resolving hits** |

*(Python-verified byte/char sums + Swift `PDFKit` exact page counts. Note `arx_1312_2889_baste_sau.pdf` is a distinct near-miss: vertex-colored arbitrary-terminal $k$-disjoint paths parameterized by treewidth, not 2-monochromatic $s$-$t$ paths in edge-colored planar graphs. Scratch directory deleted.)*

## 5. Fresh `search_web` Queries (`6` queries, `0` resolving hits)
1. `"Gourvès" OR "Gourves" "Lyra" "Martinhon" "Monnot" "monochromatic" "planar"`
2. `"two disjoint monochromatic paths" OR "disjoint monochromatic paths" "planar" ("polynomial" OR "NP-complete" OR "NP-hard")`
3. `("Kobayashi" OR "Schrijver" OR "Tholey" OR "Kawarabayashi" OR "Watrigant" OR "Bang-Jensen") "monochromatic" "disjoint paths" "planar"`
4. `("Faria" OR "Sampaio" OR "Birmelé" OR "Cygan" OR "Lokshtanov" OR "Borradaile" OR "Erickson" OR "Nayyeri" OR "Ding") "monochromatic" "disjoint" "paths" "planar"` *(surfaced Baste–Sau `1312.2889`, scanned above)*
5. `"The Role of Planarity in Connectivity Problems Parameterized by Treewidth" "Baste" "Sau" arxiv pdf`
6. `"Planar Monochromatic Disjoint Paths" OR "Monochromatic Disjoint Paths" "Baste" "Sau" OR "polynomial" "NP-complete"`

## 6. Disclosed Residuals
- **Rate-limited / unavailable:** `OpenAlex` `cites:W1829908515` (`HTTP 429`, stopped; `cb=14` vs. `S2=11`), `hal-01426672` (`TCS 2015`, `HTTP 404` document link), `zbMATH` DOI lookup (`404`; author/title `200` returned `ZBL 6273752`).
- **Paywalled / unretrieved citing papers (verified by title/venue only):** `Martens–Popp PODS 2022` (`10.1145/3517804.3524149`), `Faria–Gourvès–Martinhon–Monnot TCS 2015` (`10.1016/j.tcs.2015.08.016`), `Szachniuk et al. DAM 2015` (`10.1016/J.DAM.2014.04.010`), `Gourvès–Lyra–Martinhon–Monnot DAM 2013` (`10.1016/j.dam.2012.10.025`), `Martinhon–Faria FAW-AAIM 2013` (`10.1007/978-3-642-38756-2_24`).
- **Tails / unqueried indexes:** `isitsolved` (`17` reports), `LTS` (`14`/`30`), `GH` (`10`/`132`), `DBLP`, `ECCC` (maint), `MathSciNet`, `Google Scholar`.
- Gate 3 must be run by an independent watcher (`watch-1`, `watch-2`, or `watch-4`); **`watch-3` is excluded from G3** on `gourves-dmtcs586-planar-2mono-paths`.
