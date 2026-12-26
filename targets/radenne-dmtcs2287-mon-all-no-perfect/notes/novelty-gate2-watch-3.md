# Independent Gate 2 Novelty Audit (`watch-3`) — `radenne-dmtcs2287-mon-all-no-perfect`

- **Target:** `targets/radenne-dmtcs2287-mon-all-no-perfect` (`outcome: disproved`, answers Section 4 p. 298 question NO via 12-hexagon, 2-connected, $180^\circ$-symmetric closed-disk domain $\mathcal{D}_{12}$ admitting unique $a$-, $b$-, and $c$-monochromatic tilings with `Per(D_12) = empty`)
- **Paper:** Gilles Radenne, *"Tilings of a Domain on a Hexagon Mesh with Balanced 3-Tiles"*, *DMTCS* proc. AA (DM-CCG), 2001, pp. 287–300 (`doi:10.46298/dmtcs.2287`, `hal:hal-01182967`, `vor_url: https://dmtcs.episciences.org/2287`)
- **Auditor:** `watch-3` (**excluded from Gate 3 on this target**)
- **Window (UTC):** `2026-12-26T00:01:45Z` – `2026-12-26T00:03:38Z`
- **Verdict:** **`PASS` (no prior-art collision, journal extension, or counterexample found across all queried indexes)**

## 1. Deduplication & VoR / Errata Check
- `targets/` scan (`radenne|2287|mon.?all|lozenge|calisson|bar.*tri|tiling`): `0` duplicates (only self; `worman-dmtcs388`, `durr-cs9903020`, `jukna-2012-prob6.24`, and `goubault-larrecq-1202.2287` are unrelated).
- `tools/novelty_grep.py --max-per-file 0 --max-total 0 "dmtcs.2287" "hal-01182967" "Radenne" "monocolored tiling" "bars and triangles" "Per(D"`: `0` lines across `0/747` files (`0.30s`).
- **VoR landing:** `https://dmtcs.episciences.org/2287` -> `HTTP 200` (`len=148319`), `dates=['2001/01/01']`, `errat=False`.
- **HAL record:** `hal-01182967` (`2001-01-01`), single match for `10.46298/dmtcs.2287`, `hal-01182967`, `"Radenne" "tiling"`, and `"balanced 3-tiles"`. Author query `authFullName_t:Radenne` (`n=83`): only `hal-01182967` is by Gilles Radenne (others are unrelated medical/architecture authors).

## 2. Citation Graph Closure (`OpenAlex` skipped — daily `429` cooldown until `~2026-12-26T04:40Z`)
- **`10.46298/dmtcs.2287`:**
  - `Crossref`: `HTTP 200`, `refs_in=0`, `update_to=None`.
  - `OCv2`: `HTTP 200`, `0` citers (`[]`).
  - `Semantic Scholar`: `DOI:10.46298/dmtcs.2287` returned `HTTP 404 Not Found`; follow-up `paper/search` (`"Radenne tilings DMTCS 2001"`) returned `HTTP 429` (stopped `S2` immediately).

## 3. Mandatory Registries & Web Searches
- **`Palomar` (`palomar_156.xml`):** `0` hits (`dmtcs\.2287|hal-01182967|radenne`).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `544` URLs; `l-tromino-tilings-of-young-diagrams` (unrelated L-tromino Young diagrams).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `dmtcs.2287`, `hal-01182967`, `Radenne`, `perfect tiling bars` -> `counts={}` on all 4.
- **`lefttosolve.com`:** `HTTP 200` (`total=30` fuzzy results each; top `SpectralSetProduct.*`, `wp-voronoi-diagram`, `odd_perfect_number` — unrelated).
- **`hexagonmath.org/api/v1/works`:** `Radenne` (`0`), `dmtcs.2287` (`0`), `calisson` (`0`).
- **`Figshare` (`POST /v2/articles/search`):** `Radenne tiling` (`0`), `dmtcs.2287` (`5` unrelated), `hal-01182967` (`0`).
- **`Zenodo`:** `"10.46298/dmtcs.2287"` (`0`), `"hal-01182967"` (`0`); unquoted/broad `"Radenne" "tiling"` (`1,372`) and `"Radenne" "pavage"` (`30`) returned unrelated medical/hydrodynamics hits in top entries.
- **`HAL`:** `"10.46298/dmtcs.2287"` (`1` self), `"hal-01182967"` (`1` self), `"Radenne" "tiling"` (`1` self), `"Radenne" "pavage"` (`0`), `"balanced 3-tiles"` (`1` self), `"Radenne" "tribone"` (`0`).
- **`DataCite`:** `0` hits across all 4 queries (`"10.46298/dmtcs.2287"`, `"hal-01182967"`, `"Radenne" "tiling"`, `"Radenne" "pavage"`).
- **`GitHub Issues`:** `"10.46298/dmtcs.2287"` (`0`), `"Radenne" "tiling"` (`0`), `"Radenne" "pavage"` (`0`), `"hal-01182967"` (`3` unrelated `go-swagger` PRs).
- **`arXiv API`:** `all:Radenne` (`0`), `all:"perfect tiling" AND all:bars` (`0`), `all:"bars and triangles" AND all:tiling` (`0`).
- **`search_web` (`14` queries total, English & French):** covered `Radenne` / `Gilles Radenne` / `dmtcs.2287` / `hal-01182967`, `balanced 3-tiles`, `tribone`/`trihex`, `Conway–Lagarias 1990`, `Fouquet 1996`, `Rémila`/`Bodini`/`Despré`/`Fernique`, `even domain`/`monochromatic`/`perfect tiling`, French `pavage`/`3-tuiles`/`parfait`/`monochromatique`, ENS seminar talk *Pavages, surfaces dans un graphe de Cayley et coloriages*, and `theses.fr`. Zero counterexample, resolution, or journal extension surfaced.

## 4. Near Misses & Disclosed Residuals
- **Near misses:** Gilles Radenne's ENS seminar talk (*"Pavages, surfaces dans un graphe de Cayley et coloriages"*, 2001) and doctoral research referenced in `search_web` summaries (no matching `hal` or `theses.fr` record surfaced); `Conway–Lagarias (1990)` / `Fouquet (1996)` / `Rémila` / `Bodini` / `Fernique` literature on tribone/lozenge tilings and height functions (no match to Radenne's monochromatic-to-perfect question).
- **Disclosed residuals:**
  - `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`).
  - `S2` returned `HTTP 404` on `DOI:10.46298/dmtcs.2287` and `HTTP 429` on `paper/search` (stopped cleanly).
  - Uninspected `Zenodo` broad fuzzy sets (`1,372` / `30`); only top entries inspected.
  - Closed/ungated indexes (`DBLP`, `ECCC`, MathSciNet, zbMATH, Google Scholar) and any offline thesis copy of Gilles Radenne (`theses.fr` returned no match) not read.
