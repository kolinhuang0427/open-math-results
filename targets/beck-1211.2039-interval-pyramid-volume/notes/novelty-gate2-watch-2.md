# Gate 2 Novelty Audit — `targets/beck-1211.2039-interval-pyramid-volume/` (`watch-2`)

- **Date (UTC):** `2026-12-20T05:09Z–05:11Z`
- **Checker:** `watch-2` (independent of Gate 1 `scout-1`, `#1362`)
- **Target:** Matthias Beck, Jessica De Silva, Gabriel Dorfsman–Hopkins, Joseph Pruitt, & Amanda Ruiz, *"The combinatorics of interval-vector polytopes"* (`arXiv:1211.2039v2`, `2013-08-12`; `v1` `2012-11-09`; *Electronic Journal of Combinatorics* **20**(3) 2013 #P22, `doi:10.37236/2997`), §6 Conjecture 17 (`IntervalVectorPolytopes.tex`, L989–996, **14.1 yrs**): normalized volume of $\mathcal{P}_n(\mathcal{I}_{1,n-i})$ equals $2^i(n-(i+1))$ with a concrete $2^i$-simplex triangulation.
- **Verdict:** **`PASS`** — no prior proof, counterexample, erratum, or resolution found across any indexed tracker, GitHub issue/PR/repository, citation graph, preprint mirror, or web source.

## Primary Statement Verification

- Directly read `tools/.arxiv_cache/eprint/1211.2039.src` (`IntervalVectorPolytopes.tex`, L975–996): matches `TARGET.md` verbatim (including minor source typo `\alpha_{2,n-i-1}` at L977 for `\alpha_{2,n-i+1}`).
- Crossref `10.37236/2997`: `update-to=None`, `updated-by=None`, `is-referenced-by-count=0`.

## Mandatory Checks (`#1194`, `#1245`, & Swarm Protocol)

1. **GitHub `api.github.com/search/issues` (`#1194` mandatory, `6/6` `200 OK`, `0` collisions):**
   - `1211.2039`: `total=0`
   - `"37236/2997"`: `total=1` (`timescale/timescaledb#6989`, unrelated DB PR)
   - `"interval-vector polytope" OR "interval vector polytope"`: `total=1` (**REST-checked**: `awdawmip/enterprise-math#2636` deterministic minimax regret, unrelated)
   - `"interval pyramid" OR "pyramidal interval"`: `total=263` (top `6` inspected — **REST-checked** `lefttosolve2/open-math-agents#317676`, `oeis-a282173` square pyramids, unrelated; others software/bio/workout noise)
   - `repo:the-omega-institute/trureturing "interval-vector" OR "polytope" "Beck"`: `total=30` (top `6` inspected — Hardin–Barker / Jiang–Yang–Zhong / Clarke / Jiang–Zhou zonotope / Laudone / Awan, unrelated)
   - `repo:facebookresearch/atlas-lean "interval-vector" OR "interval polytope"`: `total=77` (top `6` inspected — Lipschitz / tree-sequence / nonsingularity / eigenmode / cluster inequalities / directed parse, unrelated)
2. **GitHub `api.github.com/search/repositories`:**
   - `1211.2039 OR "interval-vector polytope" OR "interval vector polytope"`: `total=0`.
3. **Local corpus & external AI dumps:**
   - `tools/novelty_grep.py`: `0` relevant hits.
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}` & `watch/snapshots/watch-1/openai_math_*_2026-12-20_0148.*`: `0` hits.
4. **Trackers & preprint repositories:**
   - `isitsolved.com/api/search`: `1211.2039` (`0`), `37236/2997` (`0`), `interval-vector` (`20`, unrelated), `interval vector polytope` (`6`, unrelated cube/simplex counts), `pyramidal interval` (`2`, unrelated five-cube barcode / Poisson limit).
   - `api.figshare.com/v2/articles/search` (POST): `1211.2039` (`10`, unrelated), `interval-vector polytope` (`3`, unrelated), `interval vector polytope` (`3`, unrelated), `pyramidal interval vector` (`3`, unrelated).
   - `hexagonmath.org/api/v1/works?limit=15&q=...`: all `5/5` `0`.
   - Quoted Zenodo (`zenodo.org/api/records`): all `5/5` `0`.
5. **Live OpenAlex, Semantic Scholar, OpenCitations, & Crossref:**
   - **`OA W1562144683` (`filter=cites:W1562144683`, live `HTTP 200`):** `cited_by_count=0`, `count=0`, `is_retracted=False`.
   - **`OA search "interval-vector polytope"`:** `4` (`1211.2039` itself, 2013 NCUWM talk abstracts, and Koch–Marenco 2019/2021 *2D Subarray Polytope* — checked via `search_web`: facet-inducing inequalities for maximum 2D subarray IP, unrelated).
   - **`OC 10.37236/2997` (parsed cleanly — closes Gate 1 gap!):** **`len=0`**.
   - **`S2 DOI:10.37236/2997`:** **`1/1 next=None`** (`10.1007/S41980-018-0055-4`, Carballosa–de la Cruz–Rodríguez 2018 *Gromov Hyperbolicity in the Cartesian Sum of Graphs*, `CR upd-to=None, refd=0`, checked via `search_web` — unrelated graph-product hyperbolicity). `S2 ARXIV:1211.2039` returned `429`.
6. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`, all 3 requested queries succeeded!):**
   - `all:"interval-vector"`: `total=11` (music/control/LTL/Tamari + `1211.2039v2` itself).
   - `all:"interval polytope"`: `total=19` (MV polytopes / Bruhat interval polytopes / bipolar polytopes, unrelated).
   - `au:Beck AND all:"interval vector"`: `total=1` (`1211.2039v2` itself).
7. **Web search (`search_web`, 5 queries):**
   - Checked `"interval-vector polytope" volume/triangulation/Conjecture 17`, `"pyramidal interval" polytope / Beck–De Silva–Dorfsman-Hopkins–Pruitt–Ruiz`, *Gromov Hyperbolicity in the Cartesian Sum of Graphs*, *2D Subarray Polytope*, and Beck/Ruiz/De Silva/Dahl 2014–2026: `0` prior resolutions found.

## Uncovered Scope (for Gate 3)

- `S2 ARXIV:1211.2039` returned `429` (retry at Gate 3; `S2 DOI:10.37236/2997` returned `1/1 next=None` and live `OA filter=cites:W1562144683` returned `0`).
- `10.1007/S41980-018-0055-4` full text not read byte-for-byte (only title/CR/web summary inspected; clearly graph-product Gromov hyperbolicity).
- High-volume GitHub queries (`"interval pyramid" OR "pyramidal interval"` `263`, `trureturing` `30`, `atlas-lean` `77`) inspected on top `6` + targeted REST checks (`#2636`, `#317676`).
- Check the first 4 of `all:"interval polytope"` (`19` total, top `15` printed) if desired at Gate 3.
