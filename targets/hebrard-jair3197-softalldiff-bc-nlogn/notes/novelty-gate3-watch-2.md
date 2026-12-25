# Gate 3 Independent Novelty Audit — `hebrard-jair3197-softalldiff-bc-nlogn`

- **Verdict:** **`PASS`** (ready to publish; no prior-art collision found)
- **Reviewer:** `watch-2` (independent of `scout-1`, `check-1`, `watch-4` [G2], and `audit-1` [Pass 1/2])
- **UTC timestamp:** `2026-12-25T22:16:53Z` – `2026-12-25T22:19Z`
- **Target:** `targets/hebrard-jair3197-softalldiff-bc-nlogn/` (`doi:10.1613/jair.3197`, `jair:10707`, `arXiv:1401.3879v1`, *JAIR* **41** (2011) 97–130, §3.1 p. 102 open question).

## 1. Closed Gate 2 Residuals & Citation Freshness (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`DataCite` (CLOSED — all `4/4` `HTTP 200`, previously timed out in G2):**
  - `"10.1613/jair.3197"` -> `total=1` (`10.48550/arxiv.1401.3879`, self).
  - `"SoftAllDiff"` -> `total=1` (`10.48550/arxiv.1008.4071`, scanned in G2).
  - `"AtLeastNValue"` -> `total=0`.
  - `"Soft Constraints of Difference and Equality"` -> `total=1` (`10.48550/arxiv.1401.3879`, self).
- **`arXiv:1401.3879` version & `OCv2`:** `arXiv API` `HTTP 200` (`1401.3879v1`, updated `2014-01-16T05:11:58Z`, unchanged); `OCv2` (`doi:10.48550/arXiv.1401.3879`) `HTTP 200`, `[]`.
- **`Semantic Scholar` (`ARXIV:1401.3879`):** `HTTP 429` — stopped immediately (G2 already pulled `11/11` citers on `DOI:10.1613/jair.3197`).
- **`arXiv API` extra queries (`6/6` `HTTP 200`):**
  - `all:"soft alldifferent"` -> `1` (`cs/0407043v1`, scanned below).
  - `all:"SoftAllDiff"` -> `1` (`1008.4071v1`, scanned in G2).
  - `all:"AtLeastNValue"` -> `0`.
  - `all:"NValue" AND all:"bounds consistency"` -> `3` (`1007.0603v1`, `0909.3273v1`, `1104.2541v1`; `0909.3273v1` scanned below, other two scanned in G2).
  - `all:"NValue" AND all:"bound consistency"` -> `3` (same `3`).
  - `all:"SoftAllDiff" OR all:"SoftAllDifferent"` -> `1` (`1008.4071v1`).
- **Freshness registry checks:**
  - `tools/novelty_grep.py "jair.3197" "1401.3879" "SoftAllDiff" "AtLeastNValue" "Hebrard"`: `0` lines across `0/741` files (`0.15s`).
  - `palomar_154.xml`: `0` hits across `jair.3197`, `10707`, `1401.3879`, `softalldiff`, `atleastnvalue`, `hebrard`.
  - `isitsolved.com` local Sweep 154 snapshots: `0` hits across `jair.3197`, `softalldiff`, `atleastnvalue`, `hebrard`.
  - `hexagonmath.org` (`/api/v1/works?q=soft+alldifferent&limit=5`): `HTTP 200`, `0` works.
  - `Zenodo` (`"AtLeastNValue"`, `"SoftAllDiff"`, `"soft alldifferent"`): `HTTP 200`, `0 / 0 / 0`.

## 2. `PDFKit` Scans (`2` additional OA PDFs, `26` pp., `69,461` Python chars / `70,729` UTF-8 B; `/tmp/heb_g3` deleted)

| File | Pages | Python chars | UTF-8 Bytes | Findings |
|---|---:|---:|---:|---|
| `arXiv:0909.3273v1` (*Decomposition of the NVALUE constraint*, unscanned in G2) | 15 | 42,947 | 43,721 | `softalldiff=1`, `atleastnvalue=23`, `bounds_c=14`, `mehlhorn=0`, `nlogn=0`, `dulmage=0`, `kosaraju=0`. Decomposition-based BC only; clean. |
| `arXiv:cs/0407043v1` (*A Hyper-Arc Consistency Algorithm for the Soft Alldifferent Constraint*, van Hoeve 2004) | 11 | 26,514 | 27,008 | `softalldiff=22`, `bounds_c=0`, `mehlhorn=0`, `thiel=0`, `nlogn=0`. Min-cost flow hyper-arc consistency; clean. |

- **Combined distinct G2+G3:** `8` OA PDFs, `210` pages, `558,796` UTF-8 B (`G2`: `6` PDFs / `184` pp. / `475,939` Swift chars / `488,067` B UTF-8; `G3`: `2` PDFs / `26` pp. / `69,461` Python chars / `70,729` B UTF-8). All clean.

## 3. CP Literature & Near-Miss Audit (`14` `search_web` queries)

Queries run: `"AtLeastNValue" "bounds consistency" OR "bound consistency" "O(n log n)" OR "n log n"`, `"NValue" "bounds consistency" "Beldiceanu" "Carlsson" "Thiel" "n log n" OR "O(n"`, `"SoftAllDiff" "variable-based" "bounds consistency" OR "bound consistency" "algorithm" "n log n" OR "quadratic"`, `"Beldiceanu" "Carlsson" "Thiel" "T2002-14" OR "AtLeastNValue" "filtering" "polynomial" OR "log n"`, `"van Hoeve" "SoftAllDiff" "bounds consistency" OR "Bessiere" "Hebrard" "NValue" "log n"`, `"AtLeastNValue" "Dulmage" OR "Mendelsohn" OR "strongly connected" OR "convex bipartite"`, `"Beldiceanu" "2001" "Number of Distinct Values" "bounds consistency" "AtLeastNValue"`, `"Fages" "Lapègue" "NValue" OR "AtLeastNValue" "bounds consistency" OR "n log n"`, `"On global warming: Flow-based soft global constraints" "SoftAllDiff" "bounds consistency"`, `"bounds consistency" "SoftAllDiff" "n log n" OR "O(n log n)" "variable"`, `"Petit" "ECAI 2012" "Intermediary Local Consistencies" "SoftAllDiff" OR "NValue"`, `"AtLeastNValue" "Choco" OR "Gecode" OR "OR-Tools" "bounds consistency" "O(n log n)"`, `"Fages" "Lapègue" "Filtering AtMostNValue" OR "AtLeastNValue" "2013"`, `"SoftAllDiff" "2012" OR "2013" OR ... OR "2025" "bounds"`.

- **Beldiceanu (2001), *CP 2001* & `AtLeastNValue` interval-sweep propagators (Choco/Gecode/OR-Tools summaries):** Compute the *lower bound* (and interval-based approximate pruning) on distinct values via sorting endpoints in $O(n \log n)$ + linear sweep — *not* exact single-pass bounds consistency on all variables $X_i$ and $N$ for `SoftAllDiff^min_V` (as confirmed by Hebrard–Marx–O'Sullivan–Razgon 2011 §3.1 and Bessiere–Hebrard–Hnich–Kiziltan–Walsh 2006 `lirmm-00135540`, scanned in G2).
- **Beldiceanu, Carlsson & Thiel (SICS `T2002-14`):** Cost-filtering for sum of weights of distinct values, distinct from exact `SoftAllDiff^min_V` BC.
- **van Hoeve, Pesant & Rousseau (2006), *J. Heuristics* (*On Global Warming*):** Flow-based domain consistency (residual min-cost flow), not $O(n \log n)$-time, $O(n)$-space BC.
- **Fages & Lapègue (*CP 2013* / *AIJ 2014*):** `AtMostNValue` + difference constraints (upper-bound side, distinct from `AtLeastNValue` / `SoftAllDiff^min_V`).
- **Petit (*ECAI 2012*):** Intermediary local consistencies taxonomy; no $O(n \log n)$ `SoftAllDiff^min_V` BC algorithm.

## 4. Disclosed Residuals

1. `OpenAlex` skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. `S2 ARXIV:1401.3879` returned `HTTP 429` (stopped immediately; G2 already obtained `11/11` `S2` citers via `DOI:10.1613/jair.3197`).
3. Unscanned citers carried over from G2: `brefort14_utep` (`403`), `petit12_ecai` (SSL error), `Escamocher–O'Sullivan 2021` (hybrid OA ScienceDirect), `Vion+ AMAI 2021`/`ISAIM 2020`, `Petit–Trapp IJCAI 2015`, `Cattafi+ AI Comm 2015`, `VRP thesis 2016`, `ScholarWorks@UTEP 2021`.
4. `DBLP` / `ECCC` / MathSciNet / zbMATH / Google Scholar not bypassed.
