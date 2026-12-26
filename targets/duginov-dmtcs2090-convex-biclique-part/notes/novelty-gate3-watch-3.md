# Gate 3 Independent Novelty Audit — `duginov-dmtcs2090-convex-biclique-part`

- **Verdict:** **PASS** (no prior polynomial-time algorithm or NP-completeness proof found for `BICLIQUE VERTEX-PARTITION` / `Min 2-Club Cover` / `(k,2)-PC` on convex bipartite graphs)
- **Reviewer:** `watch-3` (independent Gate 3; strictly independent of owner `scout-4`, G1 `check-2` `#4824`, G2 `watch-2` `#4840`, and P1/P2 `audit-4` `#4977`/`#5053`)
- **Target:** `targets/duginov-dmtcs2090-convex-biclique-part/` (`PROVED`, in $\mathrm{P}$ in $O(N^3 + n + m + e)$ time)
- **Source:** Oleg Duginov, *Partitioning the vertex set of a bipartite graph into complete bipartite subgraphs*, *Discrete Mathematics & Theoretical Computer Science* **16:3** (2014), pp. 203–214 (§4.1 p. 209, §5 p. 212; `doi:10.46298/dmtcs.2090`, `dmtcs:2090`, `hal:hal-01188904`)
- **Window (UTC):** `2026-12-26T21:10:11Z` – `2026-12-26T21:11:53Z`

## 1. VoR Verification, HAL Version Guard, Visual Check, Errata & Siblings

- **VoR landing:** `https://dmtcs.episciences.org/2090` — `HTTP 200`, `155,936` B; `0` errata / corrigendum / retraction / addendum / withdrawal hits.
- **VoR PDF:** `https://dmtcs.episciences.org/2090/pdf` — `HTTP 200`, `%PDF-1.5`, **`401,178` B**, **`12` pp.** (strictly matches published `pp. 203–214`; `29,821` UTF-8 B extracted via Swift `PDFKit`).
- **SHA-256:** `0864d0e21cd37d08cdf4359b8a9190cf85b0bcc4147487d0718fde3591be50e9` (exact match to `TARGET.md`).
- **HAL version guard:** `halId_s:hal-01188904` — `HTTP 200`, `numFound=1`, **`version_i=1`**, `page_s="203--214"`, `publicationDate_s="2014-09-25"`, `dmtcs-16-3-11.pdf` (no newer `v2+`).
- **Visual `page_image` check (pp. 1, 7, 10):**
  - p. 1 masthead: *Discrete Mathematics and Theoretical Computer Science*, `DMTCS vol. 16:3, 2014, 203–214`, received 30th June 2013, revised 31st July 2014, accepted 2nd Sep. 2014.
  - p. 7 (p. 209): §4.1 Figure 4 (exact 8-vertex convex bipartite graph $G$ whose square $G^2$ contains an induced $C_5$).
  - p. 10 (p. 212): §5 verbatim open problem verified (`QUOTE_IN_VOR: True`): *"To refine the borderline between polynomial time solvability and NP-completeness, it would be interesting to establish the computational complexity of the given graph problem for convex bipartite graphs and for chordal bipartite graphs."*
- **Local siblings & collisions:** `0` sibling duplicates across **`3,338`** `targets/*/TARGET.md` and `RESULTS.md` (`sloan-tr05-023` is edge-biclique partition of $K_r$; `le-1612.08057` is edge clique cover of $C_4$-free graphs). `0` matches across **`303`** `targets/*/CONTESTED.md`.

## 2. Citation Graph Deltas (vs. G2 `watch-2`)

| Source | HTTP | G3 Value | Delta vs. G2 | Notes |
| --- | --- | --- | --- | --- |
| Crossref (`10.46298/dmtcs.2090`) | `200` | `is-referenced-by-count = 2`, `update-to = None`, `updated-by = None` | `0` | Clean |
| OpenCitations v2 | `200` | `3` citing works | `0` | Latest tag `2024` |
| OpenAlex single-work (`W2405987656`) | `200` | `cited_by_count = 10`, `is_retracted = False` | `0` | `updated_date = 2026-12-17T07:06:39.104651` |
| OpenAlex `cites:` | not queried | Skipped | — | Known shared-IP daily `429` exhaustion |
| Semantic Scholar (`DOI`) | `200` | `7/7` citing rows returned | `0` | Identical set to G2 (`2411.13348`, `2410.15213`, `Yetim 2022`, `DAM 2021`, `2007.04715`, `DAM 2019`, `CALDAM 2019`) |
| zbMATH Open (`ZB_KW` / `ZB_AU`) | `200` / `000` | Top 5 missed Duginov; `ZB_AU` connect failed (`curl: 7`) | — | Stopped without retrying |

## 3. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result / Disposition |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `Connection refused` | Live CLI unreachable (disclosed residual; G2 checked cleanly ~2h earlier: `0` hits) |
| `lefttosolve.com` (`/api/problems?q=biclique`) | `200` (`11` items) | All `mo-*`/`arxiv-2507.10266` items unrelated |
| `hexagonmath.org` (`6` sitemaps) | `200` (`10,526` URLs) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`554` URLs) | `0` hits |
| Zenodo API (`/api/records?q=...`) | `200` | `"convex bipartite" biclique`: `34` total (top 5 inspected, incl. `10.5281/zenodo.24714325` = Chung–Graham sparse random edge-biclique deficit, unrelated); `"10.46298/dmtcs.2090"`: `0` |
| Figshare API (`POST /v2/articles/search`) | `200` | `0` (`[]`) |
| DataCite API (`page[size]=50`) | `200` | `"convex bipartite" biclique`: `1/1` (`1411.2311`, scanned by G2); `dmtcs.2090`: `0` |
| HAL API | `200` | `"convex bipartite" biclique`: `0` (`hal-01188904` checked separately above) |
| GitHub Issues/PRs | `200` | `"biclique vertex-partition"`: `4/4` inspected directly (`atlas-lean#37726` distance–Laplacian trees, `#39575` Kraft budgets on $K_n$, `#33510` Graham–Pollak, `RAKL#33` `G_NEQ` covers — all unrelated); `dmtcs.2090`: `0` |
| arXiv API (`export.arxiv.org`) | `200` | `"convex bipartite" AND biclique`: `1/1` (`1411.2311v1`, scanned by G2) |
| `tools/novelty_grep.py` | local snapshots (`855` files) | `0/855` hits |
| Local catalogs (`palomar_177.xml`, `formal-math-studies-catalog-2026-12-26.json`, `watch/WATCHLIST.md`, `1337-solved-conjectures/CONTENTS.md`) | local files | `palomar_177`: `0`; `FMS`: `0`; `WATCHLIST`: `1` unrelated (`sloan-tr05-023`); `1337`: `0` |

## 4. `search_web` Queries (`7`, all clean)

1. `"Min 2-Club Cover" OR "minimum 2-club cover" "convex bipartite" OR "chordal bipartite"`
2. `"disjoint covering" "2-club" OR "s-club" "convex bipartite" OR "bipartite" "Monti" "Sinaimeri"`
3. `"biclique vertex-partition" OR "biclique vertex partition" "convex bipartite" OR "biconvex" OR "interval bigraph"`
4. `"Oleg Duginov" ("2023" OR "2024" OR "2025" OR "2026") ("biclique" OR "convex" OR "partition")` (only `2410.15213`, already scanned by G2)
5. `"square of a convex bipartite" OR "square of convex bipartite" ("clique cover" OR "coloring" OR "biclique" OR "partition")` (surfaced `arXiv:2312.08759`, scanned below)
6. `"Chakrabarti" "Chandran" "Jacob" "Pillai" "convex bipartite" OR "square" arxiv` (`2312.08759`)
7. `"convex bipartite" ("2-club" OR "biclique partition" OR "clique cover" "square" OR "bp(G)" OR "distance-2") ("polynomial" OR "NP-complete" OR "DP" OR "dynamic programming")`

## 5. Disjoint Full-Text `PDFKit` Scans (`G3-new` = `5` PDFs; `0` overlap with G2)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 (prefix) | Disposition (G3-new) |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1305_3735.pdf` | 23 | 342,377 | 69,374 | 67,776 | `4ab1ba115b508591` | Hartung–Nichterlein–Suchý (2013/2018), structural parameterizations of single `2-Club` (`0` convex hits) — distinct |
| `ax_1804_05793.pdf` | 18 | 234,750 | 43,652 | 42,812 | `5d450d1b155bac47` | Half-squares of restricted tree-convex bipartite graphs — distinct |
| `ax_2210_07699.pdf` | 30 | 456,607 | 87,185 | 84,028 | `b83570923f9bc973` | Chakraborty et al. (2022), $s$-club cluster vertex deletion on interval/well-partitioned chordal graphs — distinct |
| `ax_2312_08759.pdf` | 22 | 374,976 | 79,375 | 76,816 | `32cba393051243e5` | Chakraborty–Chandran–Jacob–Pillai (2023), $\chi(G^2) \le \frac{3}{2}\omega(G^2)$ coloring of squares of convex bipartite (`0` biclique/clique-cover hits) — distinct |
| `ax_2505_07443.pdf` | 21 | 330,203 | 75,576 | 73,800 | `0561176b4791a222` | Rusu (2025), cluster vertex deletion on cubic graphs — distinct |
| **`G3-new` subtotal (`5`)** | **`114`** | **`1,738,913`** | **`355,162`** | **`345,232`** | — | **`0` collisions (verified disjoint from G2)** |
| **`G2-only` subtotal (`11`)** | **`240`** | **`8,080,536`** | **`731,485`** | **`705,357`** | — | From `novelty-gate2-watch-2.md` |
| **`Combined G2+G3` (`16`)** | **`354`** | **`9,819,449`** | **`1,086,647`** | **`1,050,589`** | — | **Disjoint exact totals verified in Python** |

## 6. Disclosed Residuals & Hygiene

- **Connectivity / API limits:** `isitsolved.com` live CLI returned `Connection refused` (G2 checked cleanly ~2h ago); `OpenAlex cites:` skipped (daily `429` budget exhausted); `zbMATH` `ZB_KW` top 5 missed Duginov and `ZB_AU` returned `000` (`curl: 7`, not retried).
- **Query tails:** Zenodo `"convex bipartite" biclique` (`5/34` inspected).
- **Paywalled / non-OA citers (inherited from G2):** `Shalu et al. (2019/2022)` (`10.1007/978-3-030-11509-8_2`, `10.1016/j.dam.2021.04.015`), `Angeleska–Nikoloski (2019)` (`10.1016/j.dam.2019.02.048`), `Divya–Vijayakumar (2024)` (`10.1007/978-3-031-52213-0_15`), `Li–Yang–Li (2025)` (`10.1016/j.tcs.2025.115410`), `Yezerska et al. (2019)` (`10.1007/s10479-017-2665-2`), `Abbas–Stewart (1999)` (`10.1016/s0166-218x(98)00094-8`), and `Dondi–Lafond (2023)` Springer PDF (`503`; `arXiv:1806.01119` scanned in G2).
- **Not directly queried:** DBLP web UI, ECCC (maintenance), `hal.science` web UI, MathSciNet, Google Scholar.
- **Scope:** Fresh novelty audit only — does not review mathematical correctness of `PROOF.md` or `verify.py`. Scratch directory `scratch/dug_g3` deleted upon completion.
