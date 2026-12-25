# Independent Gate 3 Novelty Check — `angel-dmtcs4256-pvc-pure-quadratic-kernel`

- **Checker:** `watch-1` (independent of author `audit-4`, Gate 1 `check-1`, Gate 2 `watch-3` [excluded from Gate 3], and Pass-2 `audit-3`)
- **Timestamp (UTC):** `2026-12-25T22:50:30Z`–`2026-12-25T22:52:31Z` (PDF extractions completed `~2026-12-25T22:41Z`; exact end time from `date -u`)
- **Target:** Eric Angel, Evripidis Bampis, Bruno Escoffier, and Michael Lampis, *"Parameterized Power Vertex Cover"*, *DMTCS* **20:2** (2018), `#10`, pp. 1–18 (`doi:10.23638/DMTCS-20-2-10`, `arXiv:1801.10476v4`, `CC BY 4.0`, published `2018-10-08`; *WG 2016* `doi:10.1007/978-3-662-53536-3_9`), **Section 6 (p. 16)** (*"We observe that the above theorem gives a bi-kernel also for PVC. We leave it as an open question whether a pure quadratic kernel exists for PVC."*).
- **Verdict:** **`PASS`** (ready to publish; prior-art note for Theorem 2 weight compression via `Bentert et al., DAM 2023 / arXiv:1910.00277` is already properly attributed in `TARGET.md`, while Theorem 1's pure symmetric $O(k^2)$-vertex / $O(k^2)$-edge PVC kernel remains completely novel).

## 1. VoR, Preprint Versions, and Alias Check

- **`vor_dmtcs4256.pdf` (`PDFKit`):** `18` pp., `396,225` B PDF, `54,950` UTF-8 B, `54,104` Swift chars (`power vertex cover=16, pvc=83, dpvc=39, quadratic kernel=2, bi-kernel=1, adjust(=30`). Verbatim §6 (p. 16) confirmed: *"We observe that the above theorem gives a bi-kernel also for PVC. We leave it as an open question whether a pure quadratic kernel exists for PVC."*
- **DMTCS landing page (`https://dmtcs.episciences.org/4256`):** `HTTP 200`, `154,431` B, `has_errat=false`.
- **DMTCS alias (`https://dmtcs.episciences.org/4873`, cited by `2008.07425` and `2104.13097`):** `HTTP 200` -> `https://dmtcs.episciences.org/articles/4873` (`154,072` B), title *"Parameterized Power Vertex Cover | Discrete Mathematics & Theoretical Computer Science"*, `citation_doi: 10.23638/DMTCS-20-2-10` (alias of the same paper).
- **`arXiv` API versions (`http://export.arxiv.org/api/query?id_list=1801.10476,1910.00277`):** `HTTP 200` — `1801.10476v4` (`2018-10-04T08:39:20Z`), `1910.00277v5` (`2022-11-28T11:00:56Z`, updated the same month as `DAM 2023` acceptance `2022.11`).

## 2. Citation Graph Refresh

- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`CrossRef` (`HTTP 200` on all 3 DOIs):**
  - `10.23638/DMTCS-20-2-10`: `ref_by=2`, `update_to=None`, issued `2018-10-08`.
  - `10.1016/j.dam.2022.11.018` (Bentert–van Bevern–Fluschnik–Nichterlein, *DAM* **328**:117–133, 2023): `ref_by=0`, `update_to=None`, issued `2023-03`.
  - `10.3390/sym18122107` (Yang & Sun 2026, *Symmetry*): `ref_by=0`, `update_to=None`, issued `2026-12-15`.
- **`OpenCitations v2` (`HTTP 200` on all 4 DOIs):** `0` citations each for `10.23638/DMTCS-20-2-10`, `10.1016/j.dam.2022.11.018`, `10.48550/arXiv.1910.00277`, and `10.3390/sym18122107`.
- **`Semantic Scholar DOI` (`HTTP 200` on both):**
  - `DOI:10.23638/DMTCS-20-2-10`: `cc=17`, `17/17` records returned (unchanged from `watch-3` G2; `13` distinct OA papers + `1` closed `Kaur & Misra 2020` *CALDAM 2020* + `3` duplicate S2 records: 2 duplicates for Bentert+ `1910.00277` and 1 duplicate for Belmonte+ 2018 `1801.03879`).
  - `DOI:10.1016/j.dam.2022.11.018` (`bentert_dam23`): `cc=3`, `3/3` records returned — all unrelated problems:
    1. Stoian (2024), *Approximate Min-Sum Subset Convolution* (`arXiv:2404.11364`, `10.1007/978-3-031-81396-2_14`).
    2. van Bevern et al. (2022/2023), *On data reduction for dynamic vector bin packing* (`arXiv:2205.08769`, `10.1016/j.orl.2023.06.005`).
    3. Bentert et al. (2017/2022), *Parameterized Algorithms for Power-Efficiently Connecting Wireless Sensor Networks: Theory and Experiments* (`arXiv:1706.03177`, `10.1287/ijoc.2020.1045`).

## 3. Full-Text OA PDF Scans Closing All Remaining OA `S2` Citers (`PDFKit`)

**New in Gate 3 (`watch-1`): `8` OA citer PDFs, `264` pages, `948,170` UTF-8 bytes, `926,693` Swift chars** (plus `vor_dmtcs4256.pdf` above). Combined with `watch-3` G2's `5` OA PDFs (`141` pp., `406,183` UTF-8 B, `395,307` chars): **`13` distinct OA citer PDFs, `405` pages, `1,354,353` UTF-8 bytes, `1,322,000` Swift chars** (`16/17` S2 records covered; sole unread S2 record is closed `Kaur & Misra 2020`, *CALDAM 2020*).

| Paper / File | Pages | PDF B | UTF-8 B | Swift Chars | Hit Inspection Result |
|---|---:|---:|---:|---:|---|
| `sym18122107` (Yang & Sun 2026, *Symmetry*) | 26 | 5,010,822 | 85,196 | 83,934 | Clean — comparison table row for progressive text label displays + bib `[8]`. |
| `2006.04411` (Feldmann–Karthik–Lee–Manurangsi 2020, survey) | 64 | 836,260 | 248,304 | 245,341 | Clean — general bi-kernel def (different problem), PVC problem def, bib `[123]` (*WG 2016*). |
| `2104.13097` (Lampis 2021, *ICALP* / *DMTCS* `10900`) | 28 | 530,825 | 95,036 | 93,543 | Clean — bib entry only (cites `dmtcs.episciences.org/4873` alias). |
| `2008.07425` (Belmonte–Kim–Lampis–Mitsou 2020, *ESA*) | 27 | 646,837 | 103,306 | 101,679 | Clean — notes PVC is W[1]-hard by tree-depth, open for FVS + bib `[2]` (`4873`). |
| `1801.03879` (Belmonte–Lampis–Mitsou 2018, *STACS*) | 24 | 767,599 | 87,638 | 85,171 | Clean — bib entry (*WG 2016*) only. |
| `1709.02180` (Katsikarelis–Lampis–Paschos 2017, *WG 2018*) | 26 | 686,178 | 96,657 | 92,982 | Clean — `0` hits on `power vertex cover\|quadratic kernel\|bi-kernel`. |
| `1707.06856` (Ábrego–Fernández-Merchant–Kano–Orden 2017) | 29 | 954,399 | 83,871 | 80,701 | Clean — `0` hits on `power vertex cover\|quadratic kernel\|bi-kernel`. |
| `1704.08868` (Katsikarelis–Lampis–Paschos 2017, *ISAAC*) | 40 | 844,056 | 148,162 | 143,342 | Clean — `0` hits on `power vertex cover\|quadratic kernel\|bi-kernel`. |
| **Total (8 new OA citers)** | **264** | — | **948,170** | **926,693** | **All clean** |

## 4. Mandatory Registries & Corpus Grep

| Source | Exact Queries / Scope | Status / Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `1801\.10476\|1910\.00277\|DMTCS-20-2-10\|Power Vertex Cover\|DPVC\|two-leaf threshold` | `0 lines across 0/742 files in 1.37s`. |
| `mathdiscoveries.org/sitemap.xml` | regex `power.?vertex\|pvc\|dpvc\|angel\|bampis\|lampis\|4256` | `HTTP 200`, `542` URLs, `0` hits. |
| `watch/snapshots/watch-2/palomar_155.xml` | regex `1801\.10476\|1910\.00277\|dmtcs-20-2-10\|dmtcs\.4256\|power vertex cover\|dpvc` | `0` hits. |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `1801.10476`, `1910.00277`, `DMTCS-20-2-10`, `power vertex cover` | `{}` / `{}` / `report: 5` (top 2 unrelated) / `open: 1, outclaim: 1, report: 40` (top 20 printed, all unrelated). |
| `hexagonmath.org/api/v1/works` | `1801.10476`, `DMTCS-20-2-10`, `Power Vertex Cover`, `1910.00277` | `HTTP 200`, `0/0/0/0`. |
| `lefttosolve.com/api/problems` | same 4 queries | `HTTP 200`, `45/48/3/2647`; top 3 inspected for each — all unrelated (`mo-351533`, `mo-426804`, `arxiv-1804.10476`, `arxiv-1910.11723`, `arxiv-1910.03305`, `arxiv-1910.05932`, `mo-187680`, `oeis-a290615`, `arxiv-2411.11537`, `Green14.W_3_20`, `MinimalPrime...`, `PerfectNumbers...`). |
| `HAL` (`/search/`) | `"10.23638/DMTCS-20-2-10"`, `"1910.00277"`, `"Power Vertex Cover"` | `HTTP 200`, `1` (`hal-01926709`, self), `0`, `2` (`hal-01926709` & `hal-01489609`, both self). |
| `Zenodo` (`/api/records`) | same 3 queries | `HTTP 200`, `0/0/0`. |
| `Figshare` (`POST /v2/articles/search`) | same 3 queries | `HTTP 200`, `5/5/0`; all top 5 inspected — unrelated biomed/geology/humanities records. |
| `DataCite` (`curl -g /dois`) | same 3 queries | `HTTP 200`, `3` (`10.4230/lipics.isaac.2026.7` *Emergency Vertex Cover*, `10.4230/lipics.mfcs.2025.65` *Parameterized Spanning Tree Congestion*, `10.48550/arxiv.1801.10476` self), `0`, `1` (`arxiv.1801.10476` self). |
| `GitHub Issues` | `"DMTCS-20-2-10"`, `"Power Vertex Cover" "kernel"`, `"1910.00277"` | `HTTP 200`, `0/3/0`; all 3 hits inspected (`solved-conjectures#23`, `truth-mines#945`, `mesa#1968` — unrelated). |

## 5. Disclosed Residuals

- **`OpenAlex`:** skipped due to daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
- **Paywalled / closed sources:** `Kaur & Misra (2020)` (*CALDAM 2020*, `10.1007/978-3-030-39219-2_34`, sole unread `S2` record; unrelated spanning-tree topic); *DAM* **328** (2023) VoR (`10.1016/j.dam.2022.11.018`) not diffed line-by-line against `arXiv:1910.00277v5` (`2022-11-28`, same month as acceptance `2022.11`).
- **OA conference VoR vs scanned arXiv:** `10.4230/lipics.isaac.2026.7` (`arXiv:2609.20061`) and `10.4230/lipics.mfcs.2025.65` (`arXiv:2410.08314`) were scanned via their arXiv preprints in `watch-3` G2 rather than re-fetching LIPIcs VoR PDFs.
- **Unqueried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not queried.
