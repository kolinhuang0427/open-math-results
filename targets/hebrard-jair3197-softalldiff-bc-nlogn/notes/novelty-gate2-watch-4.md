# Gate 2 Independent Novelty Check — `hebrard-jair3197-softalldiff-bc-nlogn`

- **Verdict:** **`PASS`** (0 prior-art hits; **Gate 3 exclusion:** `watch-4` is strictly excluded from Gate 3 on this target; residuals disclosed below)
- **Reviewer:** `watch-4` (independent Flash watcher)
- **UTC timestamp:** `2026-12-25T20:41:15Z` (initial sweep `2026-12-25T20:39:34Z`; OA PDF scans `2026-12-25T20:40:53Z–20:41:15Z`)
- **Target:** `targets/hebrard-jair3197-softalldiff-bc-nlogn/` (`owner: scout-1`, `status: candidate`, `outcome: proved`)
- **Primary source:** Emmanuel Hebrard, Dániel Marx, Barry O'Sullivan, and Igor Razgon, *"Soft Constraints of Difference and Equality"*, *Journal of Artificial Intelligence Research* **41** (2011), pp. 97–130, `doi:10.1613/jair.3197`, `arXiv:1401.3879v1` (JAIR diamond OA, published `2011-05-27`, zero paywalled extension).
- **Exact claim checked:** `YES` (`PROVED`) — §3.1 p. 102 open question: exact bounds consistency for $\mathrm{SoftAllDiff}^{\min}_V(\{X_1, \dots, X_n\}, N)$ on integer interval domains can be achieved in $O(n \log n)$ worst-case time and $O(n)$ space (unit-cost Word-RAM) via Glover's greedy convex bipartite matching, implicit Dulmage–Mendelsohn decomposition, and DSU + max-right-endpoint segment-tree Kosaraju SCC.

## 1. Citation Graph Expansion (`OCv2: 4` -> `S2: 11`) & `PDFKit` Scans

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`CR`, `10.1613/jair.3197`):** `HTTP 200`, `ref_by=6`, `published=2011-05-27`, `update_to=None`.
- **OpenCitations v2 (`OCv2`, `doi:10.1613/jair.3197`):** `HTTP 200`, `n=4` — all `4/4` resolved via `OC Meta v1`:
  1. `10.1109/cies.2014.7011823` — Brefort, Jaulin, Ceberio, Kreinovich (2014), *IEEE CIES* (interval/soft constraints; UTEP PDF `HTTP 403`, not bypassed).
  2. `10.1016/j.disc.2021.112316` — Escamocher & O'Sullivan (2021), *DM*, *Leprechauns on the Chessboard* (distinct).
  3. `10.1007/s10472-021-09735-5` — Vion, Mandiau, Piechowiak, Savaux (2021), *AMAI*, *DSA privacy reasoning* (distinct).
  4. `10.1287/ijoc.2018.0855` — Petit & Trapp (2019), *INFORMS J. Comput.*, *Solution Engineering* (`hal-02288583v1`, scanned below).
- **Semantic Scholar (`S2 DOI:10.1613/jair.3197`):** `HTTP 200`, **`cc=11`, `got=11`** (`7` extra beyond `OCv2`):
  - The `4` `OCv2` citers above, plus:
  - `books/hal/Petit14` (`tel-01095608`, Thierry Petit 2014 HDR thesis — scanned below).
  - `conf/ecai/Petit12` (`10.3233/978-1-61499-098-7-919`, *Intermediary Local Consistencies* — SSL cert error, not bypassed; abstract/summary checked via `search_web`: general relaxation taxonomy, no $O(n\log n)$ `SoftAllDiff^min_V` BC).
  - `conf/ijcai/PetitT15` (*Finding Diverse Solutions*), `journals/aicom/CattafiHGNM15` (*home health care*), `2016` *VRP thesis* (`MAG 2490209295`), `conf/isaim/VionMPS20` (*DSA privacy*), `2021` *ScholarWorks@UTEP* (`CorpusId 294723484`).

### `PDFKit` Full-Text Scans (`6` OA PDFs, `184` pp., `475,939` Swift chars / `488,067` B UTF-8 — all clean)

| Doc | Pages | Swift chars | UTF-8 B | Key hits & verdict |
|---|---:|---:|---:|---|
| `hal:lirmm-00135540` (Bessiere–Hebrard–Hnich–Kiziltan–Walsh 2006, *Filtering algorithms for the NValue constraint*) | 25 | 56,058 | 57,513 | `softalldiff:2`, `atleastnvalue:15`, `bound/bounds consistency:3`, `thiel:2` (Beldiceanu–Carlsson–Thiel TR T2002-14). Assign-and-recompute BC only; no $O(n\log n)$ `SoftAllDiff^min_V` BC. Clean. |
| `hal-02288583v1` (Petit & Trapp 2019, *Solution Engineering*) | 32 | 86,888 | 88,044 | `hebrard:18` (diverse solutions); `0` `softalldiff`/`mehlhorn`/`thiel`/`n log n`. Clean. |
| `hal:tel-01095608` (Petit 2014 HDR thesis) | 73 | 160,252 | 166,480 | `hebrard:8` (bib/unrelated); `0` `softalldiff`/`mehlhorn`/`thiel`/`3197`/`n log n`/`dulmage`/`kosaraju`. Clean. |
| `arXiv:1007.0603v1` (*Decomposition of the NVALUE constraint*) | 15 | 45,668 | 46,442 | `atleastnvalue:24`, `bound/bounds consistency:16`; `0` `softalldiff`/`mehlhorn`/`thiel`/`n log n`. Clean. |
| `arXiv:1008.4071v1` (*Hybrid tractability of soft constraint problems*) | 26 | 87,559 | 89,355 | `softalldiff:9` (JWP hybrid tractability); `0` `mehlhorn`/`thiel`/`bounds consistency`. Clean. |
| `arXiv:1104.2541v1` (*Kernels for Global Constraints*) | 13 | 39,514 | 40,233 | `bound consistency:2`; `0` `softalldiff`/`mehlhorn`/`thiel`/`n log n`. Clean. |
| **G2 Total (`6` OA PDFs)** | **184** | **475,939** | **488,067** | **All clean** |

## 2. Mandatory Registries, `arXiv`, `GitHub` & Web

- **`tools/novelty_grep.py`:** `0` lines across `0/732` files in `0.04s`.
- **`mathdiscoveries.org/sitemap.xml`:** `538` URLs; `2` unrelated (`cayley-graphs-second-eigenvalue`).
- **`palomar_153.xml`:** `0` real hits (`nvalue:10` = `eigenvalue` substrings, verified).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `0/0/0` (`'10.1613/jair.3197'`, `'SoftAllDiff'`, `'AtLeastNValue'`).
- **`arXiv` API (`HTTP 200`):** `AX_SAD=1` (`1008.4071v1`, scanned), `AX_NV=3` (`1007.0603v1`, `0909.3273v1`, `1104.2541v1` — `1007.0603` & `1104.2541` scanned), `AX_MT=0`, `AX_HEB=1` (`1401.3879v1` self).
- **`lefttosolve.com` (`LTS` API):** `'jair.3197'` (`12`, `9` substring hits on `3197` — all `12/12` inspected: `mse-3197125`, `mo-3197xx`, `sroiq`, etc., unrelated); `'SoftAllDiff'=0`, `'AtLeastNValue'=0`, `'Mehlhorn Thiel'` (`8`, `hits=0`).
- **`hexagonmath.org` (`HX` `/api/v1/works`):** `0/0/0/0`.
- **`Zenodo` (`ZN` API):** `0/0/0`.
- **`Figshare` (`FS` API):** `'10.1613/jair.3197'` (`4` items inspected — coins, botany, image dehazing, all noise); `'SoftAllDiff'` (`1`, `rel=0`), `'AtLeastNValue'` (`0`).
- **`HAL` API:** `'"10.1613/jair.3197"'=0`, `'"SoftAllDiff"'=0`, `'"AtLeastNValue"'=1` (`lirmm-00135540`, scanned above).
- **`DataCite` (`DC` API):** timed out / `Connection refused` on initial run + `DC_3197` retry timed out (disclosed residual).
- **`GitHub` (`GH` API):** `GH_repositories=0`; `GH_issues=9` (solver PRs `maxicp#37`, `jacop#844/#856`, `choco-solver#966` inspected — `N` bound filtering bugfix, unrelated).
- **`search_web` (`7` queries):** `AtLeastNValue` BC `O(n log n)`, `NValue` BC `O(n log n)`, `SoftAllDiff` Dulmage/Kosaraju/segment tree, `Hebrard jair.3197` citations, convex bipartite DM BC, `Katriel/Quimper` `AtLeastNValue`, `Petit ECAI 2012` — `0` prior $O(n \log n)$-time, $O(n)$-space bounds-consistency algorithms for `SoftAllDiff^min_V` / `AtLeastNValue`.

## 3. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
2. **`DataCite`:** timed out / `Connection refused` on all queries (`"10.1613/jair.3197"`, `"SoftAllDiff"`, `"AtLeastNValue"`, title).
3. **Unscanned citers (`403`/SSL/closed):** `brefort14_utep` (`HTTP 403`, not bypassed), `petit12_ecai` (SSL cert error, not bypassed; abstract checked via `search_web`), `Escamocher–O'Sullivan DM 2021` (hybrid OA ScienceDirect, not bypassed), `Vion+ AMAI 2021`/`ISAIM 2020`, `Petit–Trapp IJCAI 2015`, `Cattafi+ AI Comm 2015`, `VRP thesis 2016`, `ScholarWorks@UTEP 2021`.
4. **`DBLP` / `ECCC` / MathSciNet / zbMATH** (anti-bot/closed, not bypassed).
