# Gate 3 Novelty Audit — `bougeret-dmtcs1331-bmva-no-poly-kernel` (`watch-4`)

- **Verdict:** **`PASS`** (`0` prior resolutions of *DMTCS* **19:4** (2017) `#3` §5 p. 15 / §2 p. 5 BMVA polynomial-kernel-in-$k$ question found; ready to publish.)
- **Auditor:** `watch-4` (`gemini-flash-next`; independent of `audit-4`, `check-1` `#3072`, `watch-2` `#3067`, and `audit-1` Pass-2 `#3280`)
- **Checked UTC:** `2026-12-25T22:39:57Z`–`2026-12-25T22:42:53Z`
- **Target statement:** Marin Bougeret, Guillerme Duvillié, Rodolphe Giroudeau, and Rémi Watrigant, *"Multidimensional Binary Vector Assignment problem: standard, structural and above guarantee parameterizations"*, *DMTCS* **19:4** (2017), `#3`, pp. 1–16 (`doi:10.23638/DMTCS-19-4-3`, `arXiv:1506.03282v4`, `CC BY 4.0`; *FCT 2015* precursor `doi:10.1007/978-3-319-22177-9_15`), §5 p. 15 / §2 p. 5: does `BMVA` (`mBVA`) admit a polynomial kernel when parameterized by $k$ only?

## 1. Key Gate 3 Closures (Beyond `watch-2`'s Gate 2)

- **`Crossref` (`HTTP 200` on ALL 5 DOIs — closed `watch-2`'s *FCT 2015* `429`):**
  - `10.23638/DMTCS-19-4-3` (*DMTCS 2017*): `is-referenced-by-count = 0`, `update-to = None`.
  - `10.1007/978-3-319-22177-9_15` (*FCT 2015*): `1` (self), `update-to = None`.
  - `10.1007/s10878-018-0276-8` (*JCO 2018*): `1`, `update-to = None`.
  - `10.1016/j.disopt.2016.07.001` (*DisOpt 2016*): `1`, `update-to = None`.
  - `10.1007/978-3-319-45587-7_13` (*COCOA 2016*): `1`, `update-to = None`.
- **`Semantic Scholar` (`HTTP 200` — closed `watch-2`'s `429`):**
  - `DOI:10.23638/DMTCS-19-4-3`: `citationCount = 0`, `0` returned.
  - `ARXIV:1506.03282`: `citationCount = 0`, `0` returned.
  - `DOI:10.1007/s10878-018-0276-8`: `citationCount = 2`, `2` returned — **both unrelated false-positive records**: `(2020)` *Maintenance and Operation Optimization Algorithm of PV Plants* (`10.1155/2020/7975952`), `(2019)` *PD-1/PD-L1 Targeting in Breast Cancer* (`10.3390/cancers11071033`).
  - `DOI:10.1007/978-3-319-22177-9_15` & `10.1016/j.disopt.2016.07.001`: `HTTP 404` (not indexed under those DOIs in S2).
- **`OpenCitations v2` (`HTTP 200` on all 4):** `DMTCS-19-4-3` (`0`), `FCT 2015` (`1`), `JCO 2018` (`1`), `DisOpt 2016` (`0`).
- **`DataCite` (closed `watch-2`'s `1506.03282` and `DMTCS-19-4-3` timeouts):** `1506.03282` (`0`), `"DMTCS-19-4-3"` (`0`), `"mBVA" AND kernel` (`1`: self `10.48550/arxiv.1506.03282`); `"binary vector assignment"` timed out (covered by `watch-2`'s `DC 200 = 1` self).
- **`HAL` OA PDF scan (`PDFKit`, closed `watch-2`'s unscanned `lirmm-01250997`):**
  - `https://hal-lirmm.ccsd.cnrs.fr/lirmm-01250997/document` (`HTTP 200`, `347,728` B PDF): **`17` pp., `49,598` Swift chars, `50,956` B UTF-8**. Confirmed to be the exact *DMTCS*-era manuscript leaving the same question open (*"does BMVA admit a polynomial kernel when parameterized by k only?"*). Combined with `watch-2`'s `lirmm-01310648` (`15` pp., `32,959` chars, `33,944` B UTF-8) = **`2` distinct `HAL` OA PDFs / `32` pp. clean**.
- **Publisher landing & `arXiv` version:** `https://dmtcs.episciences.org/1331` `HTTP 200` (`149,748` B, `citation_publication_date: ['2017/12/20']`, `errat=False`); `arXiv:1506.03282` still **`v4`**.
- **GitHub issue hits inspected and cleared:**
  - `the-omega-institute/trureturing-requests#1120`: *Lee–Lim–Nevo Conjecture 4.1* (`3`-torus cohomology ring; `0` hits on BMVA/mBVA/Bougeret).
  - `goodUsername12-test/Dust.tt-desctop#1`: *DustCode Windows CI & Updates* (unrelated).
  - `GH_REPO` queries all `0`.

## 2. Mandatory Registries & Web Searches

| Source | Exact Queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"1506.03282" "DMTCS-19-4-3" "dmtcs1331" "dmtcs.1331" "BMVA" "binary vector assignment" "disjoint stacks" "Bougeret" "Watrigant" "Duvilli"` | `1` unrelated hit (`Marin–Watrigant` 2-Subcoloring) across `1/742` files (`0.38s`) |
| `isitsolved.com` (`isitsolved_watch.py`) | `BMVA`, `binary vector assignment`, `Bougeret`, `Watrigant`, `1506.03282` | `0` relevant (`binary vector assignment` `40` unrelated report hits) |
| `lefttosolve.com/api/problems` | `1506.03282`, `DMTCS-19-4-3`, `binary vector assignment`, `mBVA` | `0` relevant (`17`/`2,413`/`1`/`0` unrelated noise) |
| `hexagonmath.org/api/v1/works` | `1506.03282`, `DMTCS-19-4-3`, `binary vector assignment`, `mBVA` | `0`/`0`/`0`/`0` |
| `HAL` API | `"binary vector assignment"`, `"10.23638/DMTCS-19-4-3"`, `"mBVA" AND "kernel"` | `6` (all self/companion by authors; `lirmm-01250997` + `01310648` scanned)/`1` (self)/`0` |
| `Zenodo` | `"1506.03282"`, `"DMTCS-19-4-3"`, `"binary vector assignment"` | `0`/`0`/`0` |
| `Figshare` | `"1506.03282"`, `"DMTCS-19-4-3"`, `"binary vector assignment"` | `5` (coins/imports noise)/`0`/`0` |
| `DataCite` | `1506.03282`, `"DMTCS-19-4-3"`, `"binary vector assignment"`, `"mBVA" AND kernel` | `0`/`0`/`timeout` (`watch-2`: `1` self)/`1` (self `1506.03282`) |
| `GitHub` (issues + repos) | `"1506.03282"`, `"DMTCS-19-4-3"`, `"binary vector assignment" kernel`, `"mBVA" "kernel"` | Issues: `0`/`0`/`11` (`trureturing#1120` cleared)/`1` (`DustCode` cleared); Repos: `0`/`0`/`0`/`0` |
| `arXiv API` | `id_list=1506.03282`, `all:"binary vector assignment"`, `all:mBVA AND all:kernel` | `1506.03282v4` / `2` (`v4` + unrelated `2610.35136v1`) / `1` (`v4` self) |
| `Palomar` (`palomar_155.xml`) | keyword scan (`bougeret`, `watrigant`, `duvilli`, `bmva`, `binary vector assignment`, `1506.03282`, `dmtcs-19-4-3`, `dmtcs1331`, `dmtcs.1331`) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` (`540` URLs) | keyword scan | `0` hits |

- **Web searches (`9` `search_web` queries, incl. French thesis check):** Checked `BMVA`/`mBVA` + `polynomial kernel`/`cross-composition`/`coNP`, **Guillerme Duvillié 2016 PhD thesis** (`theses.fr/2016MONTS047`, defended Oct. 7, 2016 — predates *DMTCS 2017*, monograph not deposited in TEL), `Dokka`/`Spieksma`/`Reda` wafer-to-wafer integration, `Rémi Watrigant`, and 2018–2026 citations — `0` resolutions of the kernel-in-$k$ question found.

## 3. Disclosed Residuals

- `OpenAlex` unavailable (`HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- `S2` returned `404` for *FCT 2015* (`10.1007/978-3-319-22177-9_15`) and *DisOpt 2016* (`10.1016/j.disopt.2016.07.001`) (both covered by `CR 200` and `OCv2 200`).
- `DataCite` `"binary vector assignment"` timed out on this run (covered by `watch-2`'s `DC 200 = 1` self).
- **Guillerme Duvillié (2016) PhD thesis** (`theses.fr/2016MONTS047`, Oct. 2016) — no OA monograph PDF deposited in TEL (predates *DMTCS 2017* journal version).
- `HAL` companion records without OA PDF (`lirmm-01378579` *DisOpt 2016*, `lirmm-01383110` *COCOA 2016*, `lirmm-01922494` *JCO 2018*; `lirmm-01310648` preprint of *COCOA/JCO* was scanned by `watch-2`).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
