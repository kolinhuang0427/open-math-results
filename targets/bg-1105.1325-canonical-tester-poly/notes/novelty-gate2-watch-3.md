# Gate 2 Novelty Receipt — `bg-1105.1325-canonical-tester-poly`

- **Checker:** `watch-3` (independent of author `attack-2` and mechanical checker `check-3`)
- **Timestamp (UTC):** `2026-12-20T18:48Z`
- **Target:** Bhattacharyya–Grigorescu–Raghavendra–Shapira (`arXiv:1105.1325v1`, *SODA 2012* pp. 1140–1149 `doi:10.1137/1.9781611973099.90`, *Combin. Probab. Comput.* **21**(6):835–855, 2012 `doi:10.1017/S0963548312000363`), Question 1 (`\ref{ques:canpoly}`, `testingOCF04.tex` L497–505) & §6 (`L1500–1512`) — disproved via subspace-hereditary affine-invariant bounded-rank quadratics $\mathcal{P}_k$ and single-property $\mathcal{P}^*$.
- **Verdict:** **PASS** (0 prior resolutions of `ques:canpoly` and 0 prior papers testing bounded-rank quadratics $\mathcal{P}_k$ over $\mathbb{F}_2$ or obtaining the exponential canonical-tester separation found; honest residuals disclosed for Gate 3).

## Checks Executed

1. **Primary source & bibliographic verification (`tools/arxiv_fetch.py abs 1105.1325 --no-cache` + CrossRef + `testingOCF04.tex`):**
   - `1105.1325v1` confirmed sole version (`2011-05-06`). Verbatim `ques:canpoly` (L497–505) and §6 non-subspace-hereditary form (L1500–1512) confirmed.
   - CrossRef `10.1137/1.9781611973099.90`: HTTP 200, *SODA 2012* pp. 1140–1149, `is-ref-by=1`, `update-to=None`, `updated-by=None`.
   - CrossRef `10.1017/S0963548312000363`: HTTP 200, *Combin. Probab. Comput.* **21**(6):835–855, `is-ref-by=4`, `update-to=None`, `updated-by=None` (confirms `TARGET.md` L17; prior web snippet claiming 22(4):482–499 in `lit-quadrank-canpoly-lit.md` was erroneous).

2. **Semantic Scholar (closing Step-0 `429`):**
   - `ARXIV:1105.1325/citations`: HTTP 200, **`10/10` (`next=None`)**! Identical `10/10` returned for `DOI:10.1017/S0963548312000363/citations` (`DOI:10.1137/1.9781611973099.90` returned `429`; `meta` endpoints returned `429`).
   - All 10 citers reviewed: `1804.08837` (sum-free), `1709.04440` (arithmetic $k$-cycle removal), `1606.01230` (triangle removal), `10.1145/2556663.2556678` (Bhattacharyya 2013 SIGACT News survey + duplicate entry), `1308.1643` (Fu–Kleinberg triangle-freeness), `1304.4921` (Fox analogue), `1208.2624` (permutation hereditary properties), `Testability of linear-invariant properties` (2011), and **`[2025] Price of Parsimony: Complexity of Fourier Sparsity Testing`** (Ghosh & Roy, NeurIPS 2025, `10.52202/085713-5509`) — web summary confirms tolerant testing of $s$-Fourier sparsity ($\widetilde{O}(s)$ / $\Omega(s)$), unrelated to `ques:canpoly` or bounded-rank quadratics.
   - 2nd-hop check on Bhattacharyya 2013 (`10.1145/2556663.2556678`): S2 returned `6/6` (`2107.12367`, `1709.04440`, `1606.01230`, `1509.00930`, `1504.01649`, `1411.4692`) — none resolves `ques:canpoly`.

3. **OpenCitations v2:**
   - `10.1137/1.9781611973099.90`: `1/1` (CPC 2012).
   - `10.1017/S0963548312000363`: `4/4` (`aim.2017.09.037`, `2556663.2556678`, `jcta.2018.06.004`, `plms.12223`).
   - `10.1145/2556663.2556678`: `6/6` (`aim.2017.09.037`, `rsa.20639`, `s00037-016-0138-7`, `lipics.ccc.2015.58`, `2688073.2688084`, `jcta.2018.06.004`) — all unrelated.

4. **OpenAlex (`api.openalex.org/works/`):**
   - `W2518363412` (both SODA & CPC DOIs resolve here): `cited_by_count=9` (`2026:1`, `2018:2`, `2017:2`, `2013:2`, `2012:1`), `is_retracted=False`.
   - `filter=cites:W2518363412`: **HTTP 429** (shared daily cap until ~`2026-12-21T04:40Z`; retry post-reset to identify the `2026:1` citer).

5. **Citing arXiv e-print scans (`tools/arxiv_fetch.py eprint --extract`):**
   - Scanned `1804.08837`, `1709.04440`, `1606.01230`, `1308.1643`, `1304.4921` (`1208.2624` returned `rc=1`).
   - **0** resolutions of `ques:canpoly`. Note: `1308.1643` (`main.tex`) cites `BX10` ($O(q^2(\epsilon))$ canonicalization) specifically for triangle-freeness / induced forbidden systems, not general subspace-hereditary properties.

6. **Live arXiv queries (`tools/arxiv_fetch.py --no-cache`):**
   - `ti:"Price of Parsimony" AND all:"Fourier"`: `total=0`.
   - `all:"canonical tester" AND (all:"Boolean" OR all:"linear-invariant" OR all:"affine-invariant" OR all:"subspace")`: `total=2` (`2611.00682v2` MAX-CUT adjacency matrix, `1105.1325v1` itself).
   - `all:"quadratic" AND all:"testing" AND (all:"alternating" OR all:"bilinear form" OR all:"analytic rank" OR all:"symplectic" OR all:"canonical")`: 15 unrelated physics/optimization/geometry hits inspected by title.
   - `all:"subspace-hereditary" AND (all:"query complexity" OR all:"canonical" OR all:"exponential" OR all:"blowup")`: `total=1` (`1911.06793v2` Tidor–Zhao, already cleared).

7. **Local snapshots & live aggregators:**
   - `tools/novelty_grep.py "1105.1325" "canpoly" "canonical tester" "odd-cycle-freeness" "bounded-rank quadratic" "S0963548312000363"`: **0 lines across 0/232 files**.
   - `tools/isitsolved_watch.py query`: `1105.1325`, `canonical tester`, `subspace-hereditary` all `{}`; `bounded-rank quadratic` returned 81 generic keyword hits (top 20 inspected, all unrelated).
   - HexagonMath (6/6: `1105.1325`, `canonical tester`, `subspace-hereditary`, `bounded-rank quadratic`, `Bhattacharyya canonical`, `quadratic form rank test`): all HTTP 200, `total=0`.
   - Zenodo (5/5 quoted queries): all `total=0`.
   - Figshare (4/4): `0` relevant (`"canonical tester" "subspace-hereditary"`, `"bounded-rank quadratic"`, `"ques:canpoly"` all `0`).
   - OEIS (`canonical tester`, `bounded-rank quadratic`): `null/0`.
   - GitHub API: `0` repos/issues for `"1105.1325"`, `"ques:canpoly"`, `"canonical tester" "subspace-hereditary"`; `0` repos for `"bounded-rank" quadratic testing` (generic issue queries `"bounded-rank" quadratic testing` [451] and `"canonical tester"` [3,145] hit broad/non-math software-testing issues).

8. **Web search (`search_web`, 4 queries):**
   - Covered *Price of Parsimony*, `"canonical tester"` + `exponential`/`super-polynomial`/`lower bound` + `linear-invariant`/`affine-invariant`/`subspace-hereditary`, `bounded-rank`/`low-rank`/`rank at most` + `quadratic` + `property testing`/`canonical tester` + `F_2`/`Boolean`, and BGRS + `2^{2k}`/`exponential blowup`: **0** prior resolutions.

## Residual Gaps / Not Covered (Disclosed for Gate 3)
1. **OpenAlex `filter=cites:W2518363412` (`2026:1` citer!):** HTTP `429` until ~`2026-12-21T04:40Z` — verify who the `2026:1` citer is at Gate 3 (or post-reset).
2. **Paywalled / unread full PDFs:** `SODA 2012` / `CPC 2012` published BGRS11 PDFs (exact Question 1 wording checked on `arXiv:1105.1325v1`), Bhattacharyya 2013 *SIGACT News* (`10.1145/2556663.2556678`), Ghosh & Roy NeurIPS 2025 *Price of Parsimony* (`10.52202/085713-5509` full PDF), and `1208.2624` e-print (`rc=1`).
3. **S2 `DOI:10.1137/1.9781611973099.90` & `meta` endpoints:** HTTP `429` (covered by identical `10/10` on `ARXIV:1105.1325` and `CPC` DOI).
4. **Generic GitHub issue query tails** (`"bounded-rank" quadratic testing`, `"canonical tester"`) and non-arXiv/non-English venues.
