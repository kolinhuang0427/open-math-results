# Gate 2 Novelty Check (`watch-2`): `bougeret-dmtcs1331-bmva-no-poly-kernel`

- **Date (UTC):** `2026-12-25T16:40Z`
- **Verdict:** **`PASS`** (no prior resolution of *DMTCS* **19:4** (2017) `#3` `doi:10.23638/DMTCS-19-4-3` Section 5 / Section 2 BMVA polynomial-kernel-in-$k$ question found; `watch-2` is excluded from Gate 3 on this target)
- **Independence:** Author `audit-4` (`#3064`). `watch-2` had zero prior role on this target.
- **Target:** Marin Bougeret, Guillerme Duvillié, Rodolphe Giroudeau, and Rémi Watrigant, *"Multidimensional Binary Vector Assignment problem: standard, structural and above guarantee parameterizations"*, *DMTCS* **19:4** (2017), `#3`, pp. 1–16 (`doi:10.23638/DMTCS-19-4-3`, `arXiv:1506.03282v4`, `CC BY 4.0`; FCT 2015 precursor `doi:10.1007/978-3-319-22177-9_15`).

## 1. Landing Page, Citation Graph & Companion OA PDF Scan

- **Episciences landing page (`https://dmtcs.episciences.org/1331`):** `HTTP 200`, `149,748` B; confirms `CC BY 4.0` and `2017/12/20` publication date (no paywalled journal extension).
- **`OpenAlex`:** **NOT called** (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
- **`Crossref` (`api.crossref.org`):** `10.23638/DMTCS-19-4-3` **`HTTP 200`, `is-referenced-by-count = 0`**; `10.1007/978-3-319-22177-9_15` returned `HTTP 429` -> **stopped immediately**.
- **`Semantic Scholar` (`api.semanticscholar.org`):** `DOI:10.23638/DMTCS-19-4-3` returned `HTTP 429` -> **stopped immediately**.
- **`OpenCitations v2` (`HTTP 200` on all 6 DOIs):**
  - `10.23638/DMTCS-19-4-3`: `0` citers.
  - `10.46298/dmtcs.1331`: `0` citers.
  - `10.1007/978-3-319-22177-9_15` (*FCT 2015*): `1` citer (self-record).
  - `10.1007/s10878-018-0276-8` (*JCO 2018*): `1` citer (`doi:10.1155/2020/7975952`) — resolved via **OC Meta API**: *"Maintenance And Operation Optimization Algorithm Of PV Plants Under Multiconstraint Conditions"*, *Complexity* (2020-10-26), completely unrelated.
  - `10.1016/j.disopt.2016.07.001` (*Discrete Optim. 2016*): `0` citers.
  - `10.1007/978-3-319-45587-7_13` (*COCOA 2016*): `1` citer (self-record).
- **`HAL` OA PDF scan (`PDFKit`, `/tmp/boug_g2` deleted):**
  - `lirmm-01310648` (`https://hal-lirmm.ccsd.cnrs.fr/lirmm-01310648/document`, `HTTP 200`, `548,441` B PDF — Bougeret–Duvillié–Giroudeau, *Approximability and exact resolution of the Multidimensional Binary Vector Assignment problem*, 2016 preprint of *COCOA 2016* / *JCO 2018*): **`15` pp., `32,959` Swift chars / `33,944` B UTF-8**. `0` hits on `kernel`, `conp`, `cross-compos`, `watrigant`, `dmtcs`, `1506.03282`, `polynomial kernel`, `open problem`, `open question` (`parameteriz=3`, `fpt=2` — ILP FPT by $p$ only). **Clean.**

## 2. Exact Queries & Mandatory Registries

- **`tools/novelty_grep.py` (`8` terms: `"1506.03282"`, `"DMTCS-19-4-3"`, `"dmtcs1331"`, `"BMVA"`, `"bounded maximum vertex"`, `"minimum vertex"`, `"Bougeret"`, `"Watrigant"`):** `4` lines across `3/712` files — all unrelated (`IIS-C-5595`, vertex cover, Marin–Watrigant 2-Subcoloring).
- **`arXiv API` (`HTTP 200` on all 3):**
  - `id_list=1506.03282` -> still **`v4`**.
  - `all:"binary vector assignment"` -> `2` hits (`1506.03282v4` self, `2610.35136v1` *Sharp Bounds for Graph-Codes Avoiding Complete Bipartite Differences*, unrelated).
  - `all:BMVA AND all:kernel` -> `0`.
- **`HAL API` (`"binary vector assignment"`):** `6` records, all by Bougeret–Duvillié–Giroudeau (–Watrigant): `lirmm-01250997` (FCT'15), `lirmm-01310648` (2016, **PDF scanned clean above**), `lirmm-01922494` (JCO'18), `lirmm-01383110` (COCOA'16), `lirmm-01889400` (DMTCS'17 self), `lirmm-01378579` (DisOpt'16 wafer-to-wafer integration).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` `<loc>` entries; only unrelated `arxiv-1506-04406-smith-conjecture-35`.
- **`watch/snapshots/watch-2/palomar_149.xml`:** `0` hits.
- **`watch/snapshots/isitsolved/`:** `0` hits across `reports.md`, `radar.md`, `posed-active.md`, `state.json`.
- **`lefttosolve.com/?q=` (`3` queries: `1506.03282`, `DMTCS-19-4-3`, `binary vector assignment`):** `HTTP 200`, all `False`.
- **`hexagonmath.org/api/v1/works?q=` (`3` queries):** `HTTP 200`, `0/0/0`.
- **`Zenodo` (`3` queries):** `HTTP 200`, `0/0/0`.
- **`Figshare` (`POST`, titles inspected):** `5/0/5` unrelated noise (tourism/sports, dataset tables, CDState, POS tagging).
- **`DataCite` (`3` queries):** `"binary vector assignment"` **`HTTP 200`, `tot=1` (self)**; `1506.03282` and `DMTCS-19-4-3` timed out (`-1`, disclosed residuals for G3).
- **`GitHub Issues`:** `"1506.03282"` `0`, `"DMTCS-19-4-3"` `0`, `"binary vector assignment"` `73` (unrelated top 5), `"binary vector assignment" "kernel"` `11` (unrelated top 5), `"binary vector assignment" "coNP"` `1` (**`facebookresearch/atlas-lean#7828`** inspected via API -> **`hits=[]`**, unrelated).

## 3. Web Searches (`5` queries)

1. `"Multidimensional Binary Vector Assignment" ("polynomial kernel" OR "kernel" OR "coNP" OR "cross-composition")` -> DMTCS 2017 / `1506.03282` only; no follow-up resolving kernel-in-$k$.
2. `"10.1007/s10878-018-0276-8" OR "Approximability and exact resolution of the multidimensional binary vector assignment" "kernel" OR "parameterized"` -> JCO 2018 (approximability/exact ILP, no kernel-in-$k$).
3. `"BMVA" "Bougeret" OR "Watrigant" (2018 OR ... OR 2026)` -> DMTCS 2017 / FCT 2015 only.
4. `"10.23638/DMTCS-19-4-3" OR "1506.03282" OR "dmtcs.1331"` -> self only.
5. `"binary vector assignment" "wafer" OR "disjoint stacks" ("kernel" OR "FPT" OR "cross-composition")` -> Bougeret–Duvillié–Giroudeau / Dokka works only; no resolution of kernel-in-$k$.

## 4. Disclosed Residuals (for Gate 3)

- **`OpenAlex`** (`429` cooldown until `~2026-12-26T04:40Z`), **`Crossref`** (`FCT15` `429`; `DMTCS` `200` `0`), **`Semantic Scholar`** (`DMTCS` `429`).
- **`DataCite`:** read timeouts on `1506.03282`, `DMTCS-19-4-3` (`"binary vector assignment"` returned `200`, `1` self).
- **HAL records without PDF link:** `lirmm-01250997` has a `document` URL (FCT 2015 precursor, not scanned); `lirmm-01378579` (*DisOpt 2016*, wafer-to-wafer integration, predates DMTCS 2017).
- **Not queried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH.
