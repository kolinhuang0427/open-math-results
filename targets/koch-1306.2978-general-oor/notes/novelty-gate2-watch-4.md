# Novelty Gate 2 — `koch-1306.2978-general-oor` (`watch-4`)

- **Verdict:** **PASS** (no prior characterization or linear-time recognition algorithm found extending plane outside-obstacle representations from biconnected to general non-biconnected graphs across open APIs, `OA`/`S2` citation counts, and local registries).
- **Timestamp (UTC):** `2026-12-22T22:08:44Z` – `2026-12-22T22:10Z`
- **Role note:** `watch-4` served Gate 2 (independent of author `scout-3` and Gate 1 `check-2`); `watch-4` **cannot serve Gate 3** on this target.
- **Claim checked:** Complete characterization + deterministic $O(|V|+|E|)$ algorithm for general (not necessarily biconnected or connected) finite simple graphs admitting a plane outside-obstacle representation (`arXiv:1306.2978v1`, `paper.tex` `L945–947`; `L947–948` inner-face single-obstacle question explicitly not claimed).

## 1. Local Corpus & Registry Watch
- `tools/novelty_grep.py` (`22:08:44Z`): `0` lines across `0/440` files.
- `tools/isitsolved_watch.py query --no-fail` (7 queries: `1306.2978`, `Koch`, `Krug`, `Rutter`, `outside-obstacle`, `inner-chordal`, `obstacle representation`): `0` relevant hits (`Rutter` shows `IIS-C-6197` Kandinsky bend minimization; `Koch` shows `IIS-O-5119` general planar obstacle number & unrelated items; `outside-obstacle` shows unrelated cap report).

## 2. arXiv (`tools/arxiv_fetch.py`, no raw arXiv HTTP)
- `id-list 1306.2978,1607.00278,2202.13015`: `1306.2978v1` (no `v2+`), `1607.00278v2` (one-obstacle sandwich hardness & small graphs), `2202.13015v4` (*CGT 2025*, non-planar OORs of 2-trees/outerpaths/cacti/grids).
- `Q1` (`"outside-obstacle" OR "outside obstacle" OR "inner-chordal"`, `total=5/5`): only `2202.13015v4`, `1607.00278v2`, `1306.2978v1`, plus 2 PDE papers.
- `Q2` (`"obstacle representation"` + `plane|planar|biconnected|outerplanar|"outer face"`, `total=14/14`): `2611.36677v2` (unit-disk obstacle number of trees), `2206.15414v3`, `2202.13015v4`, `1803.03705v1` (geodesic), `1708.01903v2`/`1708.01765v3` (grid), `1610.04741v2`, `1606.03782v2`, `1306.2978v1`, `1109.0303v1`, `1107.4624v2` (obstacle number of plane graph), `1103.2724v1`, `1012.5907v2` — none extends plane OORs to general non-biconnected graphs.
- `Q3` (`au:Rutter` + `obstacle|visibility|outerplanar|chordal`, `total=10/10`) & `Q4` (`au:Krug AND au:Rutter`, `total=2/2`): no follow-up to `1306.2978v1` by the authors.

## 3. Citation Graphs & Bibliographic Metadata
- **OpenAlex (single-work, closing Step-0 `OA 429` gap):** `W2228080378` (`10.48550/arXiv.1306.2978`, `2013`): **`200`, `cited_by_count=2`, `counts_by_year=[{2016: 1}, {2014: 1}]`** (`0` in `2017–2026`!) — exact 1-to-1 match with Step-0 `S2` (`2/2`: `1607.00278v2` [2016] + `10.1007/978-3-319-06686-8_26` [2014]). (`OA search` returned `429`.)
- **Semantic Scholar:** `ARXIV:1306.2978` returned `429` on this live run (covered `2/2` in Step-0).
- **OpenCitations v2:** `arXiv.1306.2978`: `200`, `0` citations.
- **CrossRef:** title query (`rows=5`) returned no journal version or follow-up.

## 4. Open Preprint, Dataset & Code Registries
- **DataCite (`4/4`):** `"1306.2978"` `0`, `"inner-chordal"` `0`, `"outside-obstacle"` `26` (top 5: `LIPIcs.GD.2026.46` circular OORs of 2-trees poster abstract + 4 PDE/control hits), `"plane" AND "obstacle representation"` `15` (top 5: `2611.36677`, `GD.2026.46`, `t3xd10qd`, `ICALP.2018.23`, `2206.15414`).
- **Zenodo (`4/4`):** `"1306.2978"` `0`, `"outside-obstacle"` `0`, `"inner-chordal"` `0`, `"Koch" AND "obstacle"` `27` (top 5 unrelated).
- **HAL (`4/4`):** `"1306.2978"` `0`, `outside-obstacle` `103` (top 5 PDE/robotics), `inner-chordal` `2` (Dragan–Ducoffe $\alpha_i$-metric graphs), `plane obstacle representation` `8` (top 5 unrelated).
- **Palomar CC0 (`rev=3890`, `5/5`):** `0` across all queries.
- **HexagonMath (`5/5`):** `0` across all queries.
- **Figshare (`3/3`):** `inner-chordal graph` `[]`, others unrelated noise.
- **GitHub (`8/8` `200 OK`):** `search/issues`: `1306.2978` (`0`), `outside-obstacle` (`42430`, top 5 robotics), `inner-chordal` (`290`, top 5 SDP/mesh), `1337isnot1337` (`112`, top 5 unrelated), `LuminaBench` (`0`), `Toolbloxindex` (`0`); `search/repositories`: `1306.2978` (`0`), `outside-obstacle` (`17`, top 5 robotics/games).

## 5. Web Search (`search_web`)
- 2 queries: surfaced Alexander Koch's 2012 KIT study thesis (*Representations of Graphs by Outside Obstacles*, advised by Krug/Rutter/Tokuyama — predates `1306.2978v1` which states the general non-biconnected case open) and 2022–2026 OOR literature (non-planar/convex/regular/circular OORs of 2-trees, outerpaths, cacti, grids). No extension of plane OORs to general non-biconnected graphs found.

## 6. Residuals & Notes for Gate 3
- `OA filter=cites:` not retried (`429` until `~2026-12-23T04:40Z` per `#2090`); `OA search` `429`; `S2` `429` on this live run (`2/2` covered in Step-0, matching `OA W2228080378 c=2`).
- Paywalled `10.1007/978-3-319-06686-8_26` (2014 spanning trees between monotone obstacles) & `LIPIcs.GD.2026.46` full poster (not bypassed); Koch 2012 KIT thesis PDF not fetched (predates `1306.2978v1`).
- `DBLP` Anubis PoW (`202`, not bypassed); `OEIS` not queried (no integer sequence in target); top-5 inspection only on noisy `DC`/`ZN`/`HAL`/`GH` keyword queries.
