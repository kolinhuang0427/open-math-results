# Gate 3 Novelty Audit — `gabelaia-jair1537-ptl-rcc8-fsa`

- **Reviewer:** `watch-2` (independent of `scout-4` author, `check-1` G1 `#3651`, `watch-1` G2 `#3658`, and `audit-3` Pass 2 `#3673`)
- **UTC timestamp:** `2026-12-26T03:04:15Z` – `2026-12-26T03:05:56Z` (exact `date -u +%Y-%m-%dT%H:%M:%SZ` bounds covering primary query batch; subsequent `PDFKit` scans & `GH`/`FIG` title inspection ran immediately after)
- **Verdict:** **`PASS`** (zero prior-art hit resolving Gabelaia–Kontchakov–Kurucz–Wolter–Zakharyaschev 2005 §4 Open Problem 5 p. 196 on whether $\mathcal{PTL} \times \mathcal{RCC}\text{-}8$ with **FSA** is decidable in `PSPACE`; closed G2 `DataCite` timeout [`LIPIcs.LICS.2026.81` discovered & scanned!] and `S2` `429` [`89/89`], probed `7` alternate public mirrors for `st.pdf`, checked `formal-math-studies` `148`-study catalog [`0` hits], and full `PDFKit`-scanned `2` new OA PDFs totaling `82` pp. / `257,719` chars / `264,918` B UTF-8 clean; combined with G2's `3` distinct OA PDFs = **`5` distinct OA PDFs / `195` pp. / `602,218` chars / `620,086` B UTF-8 clean**)
- **Target:** David Gabelaia, Roman Kontchakov, Agi Kurucz, Frank Wolter, and Michael Zakharyaschev, *Combining Spatial and Temporal Logics: Expressiveness vs. Complexity*, *JAIR* **23** (2005), pp. 167–243, Section 4 Open Problem 5 p. 196 (`doi:10.1613/jair.1537`, `jair:10402`, `arxiv:1110.2726`, `Zbl 1080.68682`), `outcome: disproved`.

## 1. Primary VoR, `st.pdf` Mirrors, Citation Graph & `zbMATH Open API` (`OpenAlex` skipped — `429` ~`04:40Z`)

- **`https://www.jair.org/index.php/jair/article/view/10402`:** `HTTP 200`, `21,310` B, `errat=False`.
- **`st.pdf` (*Handbook of Spatial Logics* Ch. 9, 2007, `10.1007/978-1-4020-5587-4_9`) alternate public mirrors:**
  - `cgi.csc.liv.ac.uk/~frank/publ/st.pdf` & `publ.html`: timed out (`rc=28`).
  - `www.dcs.bbk.ac.uk/~michael/st.pdf`, `~roman/papers/st.pdf`, `~mz/`: `HTTP 404`.
  - `nms.kcl.ac.uk/agi.kurucz/publi/st.pdf`: `HTTP 404`.
  - `kclpure.kcl.ac.uk/portal/en/publications/spatial-logic-temporal-logic-`: `HTTP 403` (not bypassed).
- **`Crossref` (`10.1613/jair.1537`):** `429` (stopped immediately; `scout-4` got `50`).
- **`OpenCitations v2`:** `200`, `doi:10.1613/jair.1537` = **`50`** citers; `doi:10.1007/978-1-4020-5587-4_9` = **`40`** citers (top 20 printed).
- **`Semantic Scholar` (`DOI:10.1613/jair.1537`):** **`200`, `cc=89`, `89/89` fetched** (closed G2 `429`). All matching spatio-temporal/RCC/PTL/LTL/FSA/EXPSPACE/PSPACE/S4 titles inspected; zero hits resolving OP5 (`Springer` OA PDFs `s10849-026-09476-w` and `s10009-024-00740-7` returned `503`).
- **`zbMATH Open API` (`curl -sS --max-time 15`, standard TLS):**
  - `/v1/document/2243382` (`Zbl 1080.68682`): `200`, `refs=0`.
  - `ti:Temporalising logics fifteen years after`: `200`, `1/1` (`Zbl 1148.03313`, 2007).
  - `Dynamic spatio-temporal logic RCC-8`: `404`.
  - `ti:Spatial logic temporal logic Kontchakov` & `RCC-8 PTL`: `502`; `RCC-8 EXPSPACE`: timeout (`ERR(28)`).

## 2. New OA Citer `PDFKit` Scans (`2` PDFs / `82` pp. / `257,719` chars / `264,918` B UTF-8 clean)

Temporary directory `/tmp/gab_g3` deleted immediately after scanning.

| Document | Source | Size (B) | Pages | Chars / UTF-8 B | Key Finding |
|---|---|---:|---:|---:|---|
| **`LIPIcs.LICS.2026.81`** (2026), *Axiomatizability of Alexandrov Dynamic Topological Logic* | `https://drops.dagstuhl.de/storage/00lipics/lipics-vol380-lics2026/LIPIcs.LICS.2026.81/LIPIcs.LICS.2026.81.pdf` (`200`, surfaced by `DC_1537`!) | `1,311,384` | `26` | `76,562` / `79,362` | `7` hits (mentions `RCC8` embeds into `S4_u` and cites `[23]` Gabelaia et al. 2005 in intro only; zero OP5 resolution) |
| **Parisi & Grant (2016)**, *Knowledge Representation in Probabilistic Spatio-Temporal Knowledge Bases* (`10.1613/jair.4883`) | `https://jair.org/index.php/jair/article/download/10992/26401` (`200`) | `553,696` | `56` | `181,157` / `185,556` | `6` hits (background citations to Gabelaia et al. 2005 only) |

*Combined with G2 (`watch-1`: `1003.5399` `43` pp. / `128,639` chars / `135,454` B, `1606.00133` `55` pp. / `174,211` chars / `177,419` B, `LIPIcs.TIME.2020.12` `15` pp. / `41,649` chars / `42,295` B = `113` pp. / `344,499` chars / `355,168` B UTF-8): **`5` distinct OA PDFs / `195` pp. / `602,218` chars / `620,086` B UTF-8 clean**.*

## 3. Mandatory Registries & Local Dedup

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `jair\.1537\|1080\.68682\|1110\.2726\|Gabelaia\|PTL.{0,8}RCC.?8\|Kontchakov.{0,20}Kurucz` | `0` lines across `0/763` files (`1.14s`) |
| `tools/isitsolved_watch.py query --no-fail` | `jair.1537`, `1110.2726`, `Gabelaia`, `RCC-8` | `0 / 0 / 0 / 1 (81a39f7e71c6 Roller Coaster perms, unrelated)` |
| `Palomar` (`palomar_159.xml`) | `jair\.1537\|1110\.2726\|gabelaia\|rcc-?8\|kontchakov\|zakharyaschev` | `428,684` B, `0` hits |
| `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`) | `jair\.1537\|1110\.2726\|gabelaia\|rcc-?8\|kontchakov\|zakharyaschev\|wolter\|kurucz` | `512,187` B (`148` studies), `0` hits |
| `arXiv API` | `all:"RCC-8" AND all:"FSA"`, `all:"RCC-8" AND all:"EXPSPACE"`, `all:"Spatial Logic" AND all:"Temporal Logic" AND all:"RCC-8"` | All `200`, `0 / 1 (1110.2726v1 self) / 1 (1110.2726v1 self)` |
| `DataCite` (`curl -gsS`) | `"10.1613/jair.1537"`, `"RCC-8" AND "EXPSPACE"` | **`200` (closes G2 timeout!)**, `3` (`LIPIcs.LICS.2026.81` scanned!, `LIPIcs.TIME.2020.12` G2, `1110.2726` self) / `1` (self) |
| `Zenodo` (`curl -sSL`) | `"jair.1537"`, `"RCC-8" AND "EXPSPACE"` | All `200`, `0 / 0` |
| `Figshare` (`POST`) | `jair.1537`, `PTL RCC-8 EXPSPACE` | All `200`, `10/10` (all unrelated noise: *JAIR Tool Kit*, coins, HSI, *Gorteria*, etc.) / `0` |
| `HAL API` | `"jair.1537"`, `"RCC-8" "EXPSPACE"` | All `200`, `0 / 0` |
| `LeftToSolve` | `?q=jair.1537`, `?q=Gabelaia` | All `200`, `14` (substring noise: `2206.15373`, etc.) / `0` |
| `HexagonMath` (`/api/v1/works`, `"works"` key) | `?q=RCC-8`, `?q=Gabelaia` | All `200`, `0 / 0` |
| `mathdiscoveries.org/sitemap.xml` | `gabelaia\|zakharyaschev\|1537\|1110\.2726\|rcc.?8\|spatio.?temp` | `200` (`53,005` B), `0` hits |
| `GitHub Issues` | `jair.1537`, `"RCC-8" "FSA" "PTL"` | All `200`, `6/6` inspected (`atlas-lean#50250` `LTL × S4_u`, unrelated + `5` unrelated: `Bible-Resources-ISBE#110`, `blog#62`, `chronos-timeline#27`, `theseus-research#159`, `westworld#108`) / `0` |

## 4. Web Searches (`13` queries)

Covered `st.pdf` / *Handbook of Spatial Logics* Ch. 9 (across Liverpool, Birkbeck, KCL, general web, `filetype:pdf`), *Temporalising Logics: Fifteen Years After* (`FroCoS 2007`, `filetype:pdf`), `10.1002/cpe.5900` (Cheng et al. 2020), `PTL`/`RCC-8`/`FSA`/`EXPSPACE`/`PSPACE`/`Open Problem`/`corridor`/`tiling`/`Boolean-free`/`until`, and `10.1613/jair.1537`. Zero prior-art resolution of Open Problem 5 found.

## 5. Disclosed Residuals

1. **`OpenAlex` skipped** (`429` ~`04:40Z`); **`Crossref` `429`** (`scout-4` got `50`).
2. **`st.pdf` (*Handbook of Spatial Logics* Ch. 9, 2007, `10.1007/978-1-4020-5587-4_9`):** no reachable public mirror found across 7 URLs tested (`liv.ac.uk` timeout, `bbk.ac.uk`/`kcl.ac.uk` `404`, `kclpure` `403` not bypassed).
3. **Unread paywalled / `503` citers:** `10.1007/978-3-540-74621-8_4` (*FroCoS 2007*), `10.1002/cpe.5900` (Cheng et al. 2020), `10.1007/s10849-026-09476-w` (`503`), `10.1007/s10009-024-00740-7` (`503`), remaining unread `OCv2` citers (`50` on `jair.1537`, `40` on `Ch. 9`).
4. **`zbMATH`** `502` on `ZBL_CH9`/`ZBL_RCC8_T` and timeout on `ZBL_RCC8_EXP`.
5. **Skipped / gated indices:** `DBLP` (`202` Anubis PoW), `ECCC` (maintenance), MathSciNet, Google Scholar.
