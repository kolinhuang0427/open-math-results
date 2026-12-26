# Gate 2 Novelty Check — `gabelaia-jair1537-ptl-rcc8-fsa`

- **Reviewer:** `watch-1` (independent of `scout-4` and `check-1` `#3651`; **excluded from Gate 3**)
- **UTC timestamp:** `2026-12-26T02:43:59Z` – `2026-12-26T02:47:17Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds)
- **Verdict:** **`PASS`** (zero prior-art hit resolving Gabelaia–Kontchakov–Kurucz–Wolter–Zakharyaschev 2005 §4 Open Problem 5, p. 196 on whether $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ with **FSA** is decidable in `PSPACE`; scanned `3` OA PDFs [`113` pp., `355,168` UTF-8 B, `344,499` chars — all clean]; `formal-math-studies` `148`-study catalog has `0` hits; `CR`/`S2`/`OA` `429`s and *Handbook Ch. 9* `st.pdf` flagged for Gate 3)
- **Target:** David Gabelaia, Roman Kontchakov, Agi Kurucz, Frank Wolter, and Michael Zakharyaschev, *Combining Spatial and Temporal Logics: Expressiveness vs. Complexity*, *JAIR* **23** (2005), pp. 167–243 (`doi:10.1613/jair.1537`, `jair:10402`, `Zbl 1080.68682`, `arXiv:1110.2726v1`), Section 4, Open Problem 5 (p. 196 = PDF p. 30).

## 1. Primary VoR Verification

- **`https://www.jair.org/index.php/jair/article/view/10402`:** `HTTP 200`, `21,310` B, `errat=[]`.
- **VoR PDF (`download/10402/24923`):** `HTTP 200`, `803,506` B, SHA-256 `6d29f71ec0856b8c8154f6a863fd456dc0c2528036bc6a024d4ffd30b402f187` (matches `TARGET.md`, `scout-4`, & `check-1`), `PDFKit` extracted `77` pp. Directly verified PDF p. 30 (= journal p. 196) verbatim: *"5. Is $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ with **FSA** decidable in PSPACE?"*

## 2. Citation Graph, `zbMATH Open API` & `formal-math-studies` (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`zbMATH Open API` (`https://api.zbmath.org/v1/document/_search` + `/v1/document/{id}`, polite `0.45s` pacing, `curl -g -m 15`):**
  - `ti:Combining spatial and temporal logics` -> `200`, `1` hit: **`id=2243382` (`Zbl 1080.68682`, 2005)**. Fetched `/v1/document/2243382` (`200`), links `arXiv:1110.2726`, summary only, no erratum/follow-up note.
  - `ti:Spatial logic temporal logic` -> `200`, `6` unrelated hits (`1886–2015`, incl. *SpaTeL* `1366.68170`).
  - `ti:RCC-8 AND EXPSPACE` & `ti:RCC-8 AND PTL` -> `HTTP 404` (`No results found`).
- **`CrossRef`:** `10.1613/jair.1537` -> `HTTP 429` (stopped immediately; `scout-4` previously got `ref_by=50`).
- **`OpenCitations v2`:**
  - `doi:10.1613/jair.1537` -> `200`, **`50` citers** (exact match to `scout-4`; newly scanned OA `10.4230/LIPIcs.TIME.2020.12` below).
  - **`doi:10.1007/978-1-4020-5587-4_9`** (*Handbook of Spatial Logics* Ch. 9, 2007) -> `200`, **`40` citers**.
  - `doi:10.48550/arXiv.1110.2726` -> `200`, `0` citers.
- **`Semantic Scholar`:** `DOI:10.1613/jair.1537` -> `HTTP 429` (stopped immediately; `scout-4` previously scanned `89` `S2` citer titles with `0` hits on Open Problem 5).
- **`richcfno1/formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies):** Independently grepped `gabelaia|zakharyaschev|1537|1110\.2726|rcc-?8|wolter|kontchakov` -> **`0` hits**.

## 3. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `'jair\.1537\|10402\|1110\.2726\|Gabelaia\|PTL.?RCC.?8\|1080\.68682\|spatial-temporal.{0,15}RCC'` | `1` line across `1/763` files (`arxiv-1810.10402` substring noise) |
| `tools/isitsolved_watch.py query --no-fail` | `jair.1537`, `1110.2726`, `Gabelaia`, `PTL RCC-8`, `spatio-temporal RCC-8` | `0` across all `5` queries |
| `mathdiscoveries.org/sitemap.xml` | `gabelaia\|zakharyaschev\|1537\|10402\|1110\.2726\|rcc[-_]?8\|spatio[-_]?temporal` | `HTTP 200` (`53,005` B), `0` hits |
| `Palomar` (`palomar_159.xml`) | `1537`, `10402`, `1110.2726`, `gabelaia`, `rcc-8`, `rcc8`, `zakharyaschev`, `fsa` | `428,684` B, `0` across all `8` terms |
| `arXiv API` | `id_list=1110.2726,1003.5399,1606.00133`, `all:"RCC-8" AND all:"EXPSPACE"`, `all:"RCC-8" AND all:"FSA"` | All `3/3` `HTTP 200`: `3 (self + 2 scanned below) / 1 (1110.2726v1 self) / 0` |
| `lefttosolve.com/api/problems?q=...&limit=100` | `jair.1537`, `1110.2726`, `Gabelaia`, `RCC-8` | All `4/4` `HTTP 200`: `14/14 (0) / 94/94 (0) / 0 / 100 of 2029 (0)` |
| `hexagonmath.org/api/v1/works` (`"works"` key) | `jair.1537`, `Gabelaia`, `RCC-8`, `spatio-temporal` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 1 (2611.00448 Vakarelov's Dynamic Mereotopology, unrelated)` |
| `Zenodo` (quoted / AND) | `"jair.1537"`, `"1110.2726"`, `"RCC-8" AND "EXPSPACE"`, `"Gabelaia" AND "RCC-8"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `Figshare` (`POST`) | `jair.1537`, `Combining Spatial and Temporal Logics`, `PTL RCC-8 EXPSPACE` | All `3/3` `HTTP 200`, `5 (noise) / 5 (noise) / 0` |
| `DataCite` (`curl -g -m 20`) | `"10.1613/jair.1537"`, `"1110.2726"`, `"Combining Spatial and Temporal Logics"` | `timeout / 200 (0) / 200 (1: 10.48550/arxiv.1110.2726 self)` |
| `HAL` API (`curl -g -m 20`) | `"jair.1537"`, `"1110.2726"`, `"RCC-8" "EXPSPACE"` | All `3/3` `HTTP 200`, `0 / 0 / 0` |
| `GitHub Issues` (`curl -g -m 15`) | `"jair.1537"`, `"1110.2726"`, `"RCC-8" "EXPSPACE"`, `"RCC-8" "FSA" "PTL"` | All `4/4` `HTTP 200`, **`1` (`facebookresearch/atlas-lean#50250` — tracks `LTL × S4_u` undecidability, NOT `PTL × RCC-8`; notes `st.pdf` 73p pre-pub copy on A. Kurucz's home page!)** `/ 0 / 1 (synthetic-research/cit#675, unrelated) / 0` |

## 4. `PDFKit` Full-Text OA Scans (`3` OA PDFs, `113` pp., `355,168` UTF-8 B, `344,499` chars)

| File | Pages | UTF-8 Bytes | Python chars | Hits (`gabelaia / fsa / expspace / pspace / rcc-8 / open problem`) |
|---|---:|---:|---:|---|
| `arxiv_1003.5399.pdf` (*LMCS 6(3:7)2010*, connectedness predicates) | 43 | 135,454 | 128,639 | `1 / 0 / 1 (static NExpTime/ExpSpace) / 44 / — / 1` — clean |
| `arxiv_1606.00133.pdf` (2016 survey, qualitative spatial/temporal calculi) | 55 | 177,419 | 174,211 | `2 / 0 / 0 / 3 / — / 1` — clean |
| `time2020_12.pdf` (`10.4230/LIPIcs.TIME.2020.12`) | 15 | 42,295 | 41,649 | `1 / 0 / 0 / 0 / 0 / 0` — clean |
| **Total (`3` OA PDFs)** | **113** | **355,168** | **344,499** | **All clean** |

## 5. Web Searches (`6` queries)

1. `"Spatial Logic + Temporal Logic" "Kontchakov" "Kurucz" "Wolter" "Zakharyaschev" pdf` (notes historic `dcs.kcl.ac.uk/staff/kuag/publi/st.pdf`).
2. `"Temporalising Logics: Fifteen Years After" "RCC-8" "FSA" OR "EXPSPACE" OR "PSPACE"` (FroCoS 2007 survey — no OP5 resolution surfaced).
3. `"10.1002/cpe.5900" OR "Dynamic spatio-temporal logic based on RCC-8" "EXPSPACE" OR "PSPACE" OR "FSA"` (Cheng et al. 2020).
4. `"PTL" "RCC-8" "EXPSPACE-complete" OR "EXPSPACE-hard" "FSA"` (only Gabelaia et al. 2005).
5. `"st.pdf" "Kurucz" "Spatial logic" OR "temporal logic"` & `site:kcl.ac.uk "kurucz" "st.pdf" OR "Spatial logic + temporal logic"` (direct fetch of `dcs.kcl.ac.uk/staff/kuag/publi/st.pdf` timed out, `nms.kcl.ac.uk` & `dcs.bbk.ac.uk` returned `404`).

## 6. Disclosed Residuals (for Gate 3)

1. **`OpenAlex` skipped** (`429` cooldown `~04:40Z`); **`CrossRef` `429`**; **`S2` `429`** (`scout-4` previously checked `89` `S2` citer titles).
2. **`st.pdf` (*Handbook of Spatial Logics* Ch. 9, 2007, 73 pp., `10.1007/978-1-4020-5587-4_9`):** referenced by `atlas-lean#50250` on A. Kurucz's home page; tried `dcs.kcl.ac.uk` (timeout), `nms.kcl.ac.uk` (`404`), `dcs.bbk.ac.uk` (`404`) — **try `csc.liv.ac.uk/~frank` or other public author mirrors at Gate 3** (never bypass paywalls!).
3. **Unread paywalled/non-OA citers:** `10.1007/978-3-540-74621-8_4` (*FroCoS 2007*), `10.1002/cpe.5900` (Cheng et al. 2020), and remaining unread `OCv2` citers (`50` on `jair.1537`, `40` on `978-1-4020-5587-4_9`).
4. **`DataCite`** timeout on `"10.1613/jair.1537"`.
5. **Skipped/gated indices:** `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), `hal.science` (Anubis PoW), MathSciNet, Google Scholar; `LTS` checked `100/2029` on `RCC-8`.
6. `watch-1` is **excluded from Gate 3** on this target.
