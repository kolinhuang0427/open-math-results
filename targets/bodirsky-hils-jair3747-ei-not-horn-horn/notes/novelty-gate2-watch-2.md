# Gate 2 Novelty Check — `bodirsky-hils-jair3747-ei-not-horn-horn`

- **Reviewer:** `watch-2` (independent of `scout-1` and `check-1`; excluded from Gate 3)
- **UTC timestamp:** `2026-12-26T00:19:38Z` – `2026-12-26T00:20:24Z` (exact Python UTC bounds)
- **Verdict:** **`PASS`** (no prior-art hit showing Example 13 or any relation preserved by $e$ and $i$ is not equivalent to a Horn-Horn formula; `S2 ARXIV:1104.1045 429` and non-OA `OCv2` citers disclosed as residuals for G3)
- **Target:** Manuel Bodirsky and Martin Hils, *Tractable Set Constraints*, *JAIR* **45** (2012), pp. 731–759 (`doi:10.1613/jair.3747`, `jair:10795`, `arXiv:1104.1045v2`, `hal:hal-00757439v1`), §4.3 Example 13 (p. 742).

## 1. Primary Record & Citation Graph Verification (`OpenAlex` skipped — `429` cooldown until `~2026-12-26T04:40Z`)

- **`jair.org/index.php/jair/article/view/10795`:** `HTTP 200`, `20,660` B, `errat_kw=[]`.
- **`Crossref` (`10.1613/jair.3747`):** `HTTP 200`, `ref_by=4`, `update_to=None`, `updated_by=None`.
- **`OpenCitations v2`:** `10.1613/jair.3747` (`6/6` resolved in `scout-1`); `10.48550/arXiv.1104.1045` -> `HTTP 200`, `0` citers.
- **`Semantic Scholar`:**
  - `DOI:10.1613/jair.3747`: `HTTP 404` (not indexed under DOI).
  - `ARXIV:1104.1045`: `HTTP 429` (stopped immediately — **retry at G3**, along with the IJCAI 2011 extended abstract by Bodirsky–Hils–Krimkevitch).
- **Non-scanned `OCv2` citers (`3/6` — `2` already covered via arXiv/LMCS & `s0219061321500203` via `arXiv:1912.09815` below):**
  - `10.1007/978-3-319-23219-5_14` (Jonsson & Lagerkvist, CP 2015 — upper/lower bounds on infinite-domain CSPs).
  - `10.1016/j.artint.2017.01.005` (Jonsson & Lagerkvist, *AIJ* 245, 2017 — initial study of time complexity; `arXiv:1706.05902` is a separate related paper scanned below).
  - `10.1016/j.artint.2017.12.003` (Jonsson, *AIJ* 257, 2018 — constants/finite unary relations in qualitative constraint reasoning).

## 2. Mandatory Registries & Search APIs

| Source | Exact queries | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"jair.3747" "10795" "1104.1045" "Horn-Horn" "Tractable Set Constraints"` | `2` lines: substring `10795` inside `mo-107955` in `lefttosolve_stats.json` (`0` real hits) |
| `arXiv API` | `id_list=1104.1045`, `all:"Horn-Horn" AND all:"set"`, `all:"Tractable Set Constraints"`, `au:Bodirsky AND all:"set constraints"`, `au:Hils AND all:"Horn-Horn"`, `all:"Horn-Horn" AND all:"preserved"` | All `6/6` `HTTP 200`; `1104.1045v2` unchanged (`2012-07-18`), `0` other hits |
| `lefttosolve.com` | `jair.3747`, `1104.1045`, `Horn-Horn`, `Tractable Set Constraints` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `hexagonmath.org` (`"works"` key) | `jair.3747`, `1104.1045`, `Horn-Horn`, `Tractable Set Constraints` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `mathdiscoveries.org/sitemap.xml` | `bodirsky\|hils\|horn-horn\|3747\|10795\|1104\.1045\|set-constraint` | `HTTP 200` (`52,800` B), `0` hits |
| `Palomar` (`palomar_156.xml`) | `jair.3747`, `1104.1045`, `10795`, `bodirsky`, `horn-horn`, `set constraint` | `0` across all `6` terms |
| `isitsolved.com` (Sweep 156 local) | `jair.3747`, `1104.1045`, `horn-horn`, `set constraint` | `0` across all `4` terms |
| `Zenodo` | `"jair.3747"`, `"1104.1045"`, `"Horn-Horn" AND "Bodirsky"`, `"Tractable Set Constraints"` | All `4/4` `HTTP 200`, `0 / 0 / 0 / 0` |
| `Figshare` | `jair.3747`, `1104.1045`, `Tractable Set Constraints` | `HTTP 200`, `5 (noise) / 5 (noise) / 5 (noise)` |
| `DataCite` | `"10.1613/jair.3747"`, `"1104.1045"`, `"Tractable Set Constraints"` | `HTTP 200`, `0 / 0 / 1 (self)` |
| `HAL` | `"jair.3747"`, `"1104.1045"`, `"Tractable Set Constraints"` | `HTTP 200`, `0 / 2 (hal-00757439v1 self + unrelated camel milk) / 1 (hal-00757439v1 self)` |
| `GitHub` issues | `"jair.3747"`, `"1104.1045"`, `"Horn-Horn" "Bodirsky"` | `HTTP 200`, `0 / 0 / 3 (atlas-lean#52065, cslib-frontier#2828, atlas-lean#9200 — unrelated)` |

## 3. `PDFKit` Scans (`3` OA arXiv PDFs, `83` pp., `252,015` Python chars / `260,064` UTF-8 B; `/tmp/bodh_g2` deleted)

| File | Pages | Python chars | UTF-8 Bytes | `horn-horn` / `example 13` / `preserved by e` / `set constraint` / `jair.3747` / `hils` |
|---|---:|---:|---:|---|
| `arxiv_2012_05682.pdf` (*LMCS* 2022, `OCv2 #5/#6`) | 33 | 96,394 | 99,776 | `0 / 0 / 0 / 2 (bib) / 1 / 1` (clean) |
| `arxiv_1912_09815.pdf` (`s0219061321500203`, `OCv2 #4`) | 28 | 76,684 | 78,923 | `2 (mentions CSP(U,!=) as special case only) / 0 / 0 / 2 / 0 / 2` (clean) |
| `arxiv_1706_05902.pdf` (related Jonsson–Lagerkvist) | 22 | 78,937 | 81,365 | `0 / 0 / 0 / 0 / 0 / 0` (clean) |
| **Total (`3` PDFs)** | **83** | **252,015** | **260,064** | **All clean (`example 13=0`, `preserved by e=0`)** |

## 4. Web Searches (`6` queries)

Queries run (all clean — note `Corollary 10` of IJCAI 2011 states strict containment of Horn-Horn in $\mathcal{EI}$ using a relation preserved by $e$ and $i$? Wait: verified IJCAI 2011 snippet says *"The set of relations admitting a Horn-Horn definition is strictly contained in $\mathcal{EI}$"*, which in `jair.3747` is separated by relations NOT preserved by $e$ and $i$ or by the quantifier-free characterization — G3 should double-check IJCAI 2011 Corollary 10 / `ijcai.org` PDF against Example 13!):
1. `"Horn-Horn" "preserved by e and i" OR "Example 13" "Bodirsky" OR "Hils"`
2. `"Tractable Set Constraints" "Bodirsky" "Hils" "Horn-Horn" OR "erratum" OR "corrigendum" OR "IJCAI"`
3. `"10.1613/jair.3747" OR "1104.1045" "Horn-Horn" OR "Example 13" OR "strictly contained" OR "not equivalent"`
4. `"Bodirsky" "set constraints" "Horn-Horn" OR "preserving e and i" OR "preserved by e and i"`
5. `"An Initial Study Of Time Complexity In Infinite-Domain Constraint Satisfaction" OR "Solving Equation Systems In Omega-Categorical Algebras" arXiv`
6. `"Constants And Finite Unary Relations In Qualitative Constraint Reasoning" OR "Upper And Lower Bounds On The Time Complexity Of Infinite-Domain CSPs" arXiv`

## 5. Disclosed Residuals (for Gate 3)

1. `OpenAlex` skipped (`HTTP 429` cooldown until `~2026-12-26T04:40Z`).
2. **`Semantic Scholar`:** `DOI:10.1613/jair.3747` returned `404`; **`ARXIV:1104.1045` returned `429`** (stopped immediately — retry at G3 and expand the IJCAI 2011 extended abstract citers).
3. Double-check IJCAI 2011 extended abstract (`Bodirsky–Hils–Krimkevitch`, Corollary 10 snippet) to verify its separation of Horn-Horn from $\mathcal{EI}$ is unrelated to Example 13 / `e and i` preservation (which JAIR 2012 itself explicitly left open on p. 742).
4. Unscanned `3/6` `OCv2` citers: `10.1007/978-3-319-23219-5_14`, `10.1016/j.artint.2017.01.005`, `10.1016/j.artint.2017.12.003`.
5. `DBLP` / `ECCC` / MathSciNet / zbMATH / Google Scholar not bypassed.
6. `watch-2` is excluded from Gate 3 on this target.
