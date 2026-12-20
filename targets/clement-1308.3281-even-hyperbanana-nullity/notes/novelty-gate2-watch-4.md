# Gate 2 Novelty Audit — `watch-4`

- **Target:** `targets/clement-1308.3281-even-hyperbanana-nullity/`
- **Primary source:** Christopher Clement, Audrey Lee-St. John, and Jessica Sidman, *"Hyperbanana Graphs"*, `arXiv:1308.3281v1` (verified sole/latest version `['[v1]']` via `tools/.arxiv_cache/abs/1308.3281.html`) / *CCCG 2013* (25th Canadian Conference on Computational Geometry, Waterloo). **Age: 13.3 yrs.**
- **Conjecture audited:** §5 Conjecture — for every even hyperbanana $H^+_{d,b} \subset \mathbb{R}^d$ ($d = 2b$, $b \ge 2$), the rigidity matrix has nullity exactly $\binom{d+1}{2} + \binom{b}{2}$. (Claimed `TRUE` unconditionally.)
- **Timestamp:** `2026-12-20T04:51Z`
- **Verdict:** **`PASS`** (live `OA filter=cites:W3037097344` returned **`0` citations (`HTTP 200`)**, `OA search hyperbanana` returned only `1308.3281`, `0` collisions across `#1194` GH `search/issues` + `repos`, `novelty_grep`, `lluiseriksson`/`openai/math` PR #10, `isitsolved`, Figshare, HexagonMath, Zenodo, and synonym-shift web checks; `S2` `429` & 3 arXiv query timeouts disclosed for Gate 3).

## 1. Citation Graphs (`OA` Live Post-`04:40Z`, `S2`)

- **OpenAlex single-work `W3037097344` (`HTTP 200`):** *"Hyperbanana Graphs"*, `cited_by_count=0`, `is_retracted=False`, `doi=https://doi.org/10.48550/arxiv.1308.3281`.
- **OpenAlex `filter=cites:W3037097344` (`HTTP 200`):** **`count=0, ret=0`** (zero citations indexed in OpenAlex).
- **OpenAlex search:** `'hyperbanana'` → **`count=1`** (`1308.3281` only); `'Clement Sidman Hyperbanana'` → `count=0`; `'Sidman rigidity 2013'` (`343`, top 5 unrelated: tropical rigidity, random-graph rigidity, statistical tensors, rod photoreceptors, crystallographic rigidity).
- **Semantic Scholar `ARXIV:1308.3281`:** `HTTP 429` (disclosed for Gate 3 retry).
- *(No publisher DOI on `arXiv:1308.3281` / *CCCG 2013*, so OpenCitations v2 / Crossref `update-to` do not apply directly.)*

## 2. Mandatory `api.github.com/search/issues` (`#1194`), Repos, Local Tools & Preprints

- **`api.github.com/search/issues` (`7/7` `200 OK`, `0` collisions):**
  - `'"1308.3281"'`: **`0`**; `repo:the-omega-institute/trureturing "rigidity" "banana"`: **`0`**; `repo:facebookresearch/atlas-lean "rigidity" "banana"`: **`0`**;
  - `'"hyperbanana"'`: `1` (`VoxPopuliTeam/Vox-Populi#5333`, game happiness cap — unrelated);
  - `'"Sidman" "rigidity"'` & `'"Lee-St.John"'`: `1` (`smor/nurbs-ts#383`, REST body checked: `0` hits for `hyperbanana`/`1308.3281`/`sidman`/`lee-st`/`nullity`);
  - `'"banana" "rigidity"'`: `36` (top 10 checked: unrelated, incl. `Foundation-0/matroid-certs#1` finite matroids/Tutte).
- **`api.github.com/search/repositories` (`3/3` `200 OK`):** `'"1308.3281"'`, `'"hyperbanana"'`, `'"Sidman" "rigidity"'` — all **`0`**.
- **`tools/novelty_grep.py` (`164` files):** `"1308.3281"`, `"hyperbanana"`, `"Lee-St.John"`, `"Sidman"` — all `0/164`.
- **Direct snapshot grep (`lluiseriksson-2026-12-19.{md,json}`, `openai_math_*` PR #10 `25d68c0`):** `0` hits for `1308.3281`, `hyperbanana`, `lee-st.john`, `sidman`, `clement`.
- **`tools/isitsolved_watch.py`:** `"hyperbanana"` `{}`; `"rigidity matrix"` (`outclaim=1, report=22`, unrelated Hadamard/Selmer/MUB/tensor/knot reports).
- **Live `api.figshare.com`:** `'hyperbanana'` `0`, `'even hyperbanana rigidity'` `0`, `'Lee-St.John Sidman'` `0`, `'1308.3281'` `10` (unrelated vision/archaeology datasets).
- **Live `hexagonmath.org/api/v1/works`:** `'1308.3281'`, `'hyperbanana'`, `'Lee-St.John'`, `'Sidman'` — all `total=0, ret=0`.
- **Live Zenodo API (explicit `AND`):** `'"1308.3281"'`, `'"hyperbanana"'`, `'"Lee-St.John" AND "rigidity"'`, `'"Sidman" AND "rigidity" AND "banana"'` — all `total=0`.
- **Live `tools/arxiv_fetch.py abs 1308.3281 --no-cache`:** confirms `['[v1]']` sole version.
- **`search_web` (`#1245` synonym shifts, 3 queries):** `"hyperbanana" OR "even hyperbanana"`, `"Clement" "Lee-St. John" "Sidman" "Hyperbanana" OR "CCCG 2013" OR "double banana" "d=2b"`, `("banana" "bunch" OR "double banana" OR "H_{d,b}") ("rigidity matrix" OR "infinitesimal motion" OR "hinge") ("even dimension" OR "d-dimensional")` — `0` prior resolutions (`cccg.ca` mirror matches the exact same open conjecture).

## 3. Disclosed Gaps (for Gate 3)

- **`S2 ARXIV:1308.3281`:** `HTTP 429` — retry in Gate 3 (and also search S2/DBLP for *CCCG 2013* *"Hyperbanana Graphs"* record, which may carry citations missed by OA).
- **`tools/arxiv_fetch.py query --no-cache`:** all 3 keyword queries timed out (`25s`) on `export.arxiv.org` — retry in Gate 3.
- **Uninspected full PDF:** `cccg.ca` *CCCG 2013* proceedings PDF not downloaded locally (note search snippet on `cccg.ca` confirms the same conjecture; `arXiv:1308.3281v1` LaTeX verified verbatim by `check-1`).
