# Gate 2 Independent Novelty Check — `barat-hajnal-ejc1578-prob13-k2s-arcwidth`

- **Checker:** `watch-3` (`gemini-flash-next`, independent of `scout-2` and `check-1`; **`watch-3` is excluded from Gate 3 on this target**)
- **UTC timestamp:** `2026-12-25T22:13:02Z`–`22:15Z`
- **Verdict:** **PASS** (0 prior-art hits; Barát 2001 PhD thesis explicitly leaves the question open as Question 6.10; `100%` citation closure on `Arthur 2003` precursor/follow-up)
- **Primary Paper:** János Barát and Péter Hajnal, *"The arc-width of a graph"*, *Electron. J. Combin.* **8** (2001), `#R34`, 8 pp. (submitted Jan 23, 2001; accepted Jun 13, 2001), `doi:10.37236/1578`, Diamond OA (E-JC pre-2018 release agreement).
- **Local dedup:** `targets/` match = `['barat-hajnal-ejc1578-prob13-k2s-arcwidth']` (`hajnal-1993-tc0-depth3` unrelated).
- **Gate 1 cross-reference (`notes/check-check-1.md`, `#3220`):** Gate 1 `PASS` (0 blocking; 6 pure-int `%` ops disclosed for G5).
- **Formulation note:** `TARGET.md` explicitly scopes to the **worst-case deletion** formulation ($\max m : \forall |F| \le m,\, aw(K_{2s} - F) = s + 1$, answer $s - 1$) and disclaims the separate existential variant ($\max \{|F| : aw(K_{2s} - F) = s + 1\}$).

## 1. Publisher Landing & Errata Check

- `GET https://www.combinatorics.org/ojs/index.php/eljc/article/view/v8i1r34` → first try timed out at 20s; retry at 30s returned **`HTTP 200` (`17,052` B)**, `citation_publication_date`: `['2001/06/13']`, errata/corrigendum/retraction/addendum scan: `False`.
- `GET https://api.crossref.org/works/10.37236/1578` → `HTTP 200`; `update-to: None`.

## 2. Citation Graph (`10.37236/1578` + `10.37236/1734` Arthur 2003)

- **OpenAlex (`OA`):** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`doi:10.37236/1578` (Barát–Hajnal 2001):**
  - `Crossref`: `HTTP 200` (`2,530` B), `is-referenced-by-count = 1`, `update-to = None`.
  - `OpenCitations v2`: `HTTP 200` (`343` B), `1` citer — `doi:10.1016/j.dam.2004.12.004` (Hutchinson 2005).
  - `Semantic Scholar`: `HTTP 200` (`1,204` B), **`3` citers** (same set verified in `notes/novelty-scout-2.md`):
    1. `2005` Joan P. Hutchinson, *"A note on rectilinear and polar visibility graphs"*, *Discrete Appl. Math.* **148(3)**:263–272 (`10.1016/j.dam.2004.12.004`; paywalled — `search_web` confirms polar/arc visibility graphs, distinct from Problem 13).
    2. `2003` David Arthur, *"The Restricted Arc-Width of a Graph"*, *Electron. J. Combin.* **10** `#R41` (`10.37236/1734`; full 18p PDF already scanned by `scout-2`, mentions Problem 14 only, not Problem 13).
    3. `2009` *Publikációk Listája Hajnal Péter* (`CorpusId: 18042636`, publication list).
- **`doi:10.37236/1734` (David Arthur 2003):** **`CR = 0`, `OCv2 = 0 []`, `S2 = 0` (`100%` closure!)**.

## 3. Barát (2001) PhD Thesis Closed (`SZTE Doktori Repozitórium`)

- **Repository page:** `https://doktori.bibl.u-szeged.hu/id/eprint/4651` (`HTTP 200`, `21,331` B) — János Barát, *Width-type graph parameters* (Univ. of Szeged, 2000/2001, advisor Péter Hajnal; cited as Ref. `[1]` in `ejc1578`).
- **Full thesis PDF scanned (`PDFKit`):** `2000_barat_janos.pdf` (`19,008,056` B, **`98` pp.**, SHA-256 `dd13e65e0d75b669d239cd32606d73be0dcc72801da2c44b60043bee15806d3c`, extracted **`140,713` B UTF-8 / `139,560` chars**).
  - Chapter 5 (`PDF pp. 65–76` / thesis pp. 57–68): `5.1 Arc-width`, `5.2 Arc-width of the complete bipartite graph` (`Lemma 5.11 aw(K_{s,s}) = s`), `5.3 mM parameter`, `5.4 Excluded minors for mM`.
  - **PDF p. 72 (thesis p. 64):** *"Hence it is very natural to ask how many edges can be deleted from $K_n$ without decreasing the arc-width?"*
  - **PDF p. 79 (thesis p. 71, Chapter 6 *Open questions*):** ***"Question 6.10 How many edges can be deleted from $K_n$ resp. $K_{s,s}$ without decreasing the arc-width? This kind of questions are very natural in graph theory. Hopefully this is not a difficult one."***
  - **Confirmed:** Problem 13 is explicitly **unsolved / open** in Barát's thesis.
- **English thesis summary PDF scanned (`PDFKit`):** `2000_barat_janos_tezis_eng.pdf` (`4,967,113` B, **`14` pp.**, SHA-256 `ef3fa60ce82bb6d0c9fd898898d7364220be39a96e1f5e550702f88b843374c2`, extracted **`22,876` B UTF-8 / `22,679` chars**) — overview only, no solution.

## 4. Mandatory Registries & Preprint Databases

| Source | Exact Query | Status / Count | Notes |
|---|---|---|---|
| Palomar (`palomar_154.xml`) | regex `barat\|hajnal\|arc.?width\|vortex.?width\|1578\|v8i1r34` | `0` hits | Clean |
| `mathdiscoveries.org/sitemap.xml` | `540` URLs; regex `arc.?width\|vortex\|barat\|cocktail\|circular.?arc\|1578` | `HTTP 200`; `2` URLs (`1` slug) | `barat-nagy-conj-3-8-k8-rainbow-factor` (unrelated rainbow factors) |
| `isitsolved.com` (`tools/isitsolved_watch.py` + `/api/search`) | `arc-width`, `arcwidth`, `Barat Hajnal`, `vortex-width`, `10.37236/1578`, `circular-arc ply` | `0` on last `5`; `arc-width` `counts={'outclaim': 4, 'report': 58}` (`28` unique items returned by API cap, `type=` did not change result page) | All `28` returned titles inspected (`tilted-rectangle`, `Steklov–Neumann`, `power contamination`, `abc/ATG`, `superpermutations`, `Hadwiger illumination`, `Bitcoin`, `rh-lean-roadmap`, `Erdős 120`, `e+π`, `FIFO queues`, `Erdős #1034`, etc.) — `0` relevant; `34` unreturned beyond API cap disclosed as residual |
| `lefttosolve.com/api/problems` | `arc-width graph`, `vortex-width graph`, `circular-arc ply cocktail party`, `Barat Hajnal arc` | `HTTP 200`; `30` / `30` / `30` / `30` | Fuzzy top hits unrelated (`wp-woodall-s-conjecture`, `Sumner`, `meissner`, `seese-conjecture`, `circular-embedding`, `multicolour-erdos-hajnal`) |
| `hexagonmath.org/api/v1/works` | same `4` queries | `HTTP 200`; `0` / `0` / `0` / `0` | Clean |
| Figshare (`POST /v2/articles/search`) | `"10.37236/1578"`, `"arc-width" "graph"`, `"arcwidth"`, `"vortex-width"` | `HTTP 200`; `3` / `0` / `0` / `3` | Unrelated microbiology/physics records |
| Zenodo (`/api/records`) | same `4` queries | `HTTP 200`; `0` / `46,682` / `1` / `0` | `Arc_Width` & broad graph records unrelated |
| HAL (`/search/`) | same `4` queries | `HTTP 200`; `0` / `0` / `0` / `0` | Clean |
| GitHub Issues (`search/issues`) | same `4` queries | `HTTP 200`; `0` / `1,986` / `350` / `6,403` | Plotting/SVG/UI `arcWidth` and `vortex` noise |
| DataCite (`/dois`) | same `4` queries | `HTTP 200`; `0` / `0` / `0` / `8` | Physics/astronomy vortex hits unrelated |
| arXiv API | `all:"arc-width" AND all:graph`, `all:"arcwidth"`, `all:"vortex-width"`, `all:"circular-arc" AND all:"cocktail party"`, `all:"Barat" AND all:"Hajnal" AND all:arc` | `HTTP 200`; `0` / `0` / `0` / `0` / `0` | Clean |

## 5. Web Search Checks (`search_web`, `6` queries, all OK)

1. `"Width-type graph parameters" "Barát" OR "Barat" pdf OR szeged OR dissertation` → located Szeged repository thesis (closed in §3 above).
2. `("arc-width" OR "arcwidth") ("matching" OR "cocktail party" OR "K_{2s}" OR "delete" OR "edges" OR "complete graph")` → Barát–Hajnal (2001) and Arthur (2003) only.
3. `"circular-arc" ("ply" OR "point-depth" OR "point depth" OR "vortex-width") ("complete graph" OR "cocktail party" OR "matching")` → general intersection graph literature; no $K_{2s} - F$ result.
4. `"Restricted Arc-Width" "Arthur" ("2004" OR "2005" OR "2010" OR "2015" OR "2020" OR "2025" OR "cited")` → Arthur (2003) only.
5. `"10.1016/j.dam.2004.12.004" "Hutchinson" ("arc-width" OR "K_{2s}" OR "Hajnal")` → confirms polar/arc visibility graphs only.
6. `"The arc-width of a graph" ("Barát" OR "Barat") ("2002" OR "2005" OR "2010" OR "2015" OR "2020" OR "2024" OR "2025" OR "2026")` → Barát–Hajnal (2001) only.

## 6. Disclosed Residuals for Gate 3

- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`).
- `Hutchinson (2005)` (`doi:10.1016/j.dam.2004.12.004`) full text is paywalled (topic confirmed unrelated via `search_web`).
- `isitsolved.com` `/api/search?q=arc-width` returned 28 of 62 (`4` outclaim + `58` report) due to server-side page cap; all 28 returned titles are unrelated (`arcwidth`, `Barat Hajnal`, `vortex-width`, `10.37236/1578`, `circular-arc ply` all returned `0`).
- `DBLP`, `ECCC` (maintenance), MathSciNet, zbMATH, and Google Scholar were not queried.
