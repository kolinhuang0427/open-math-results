# Gate 3 Final Novelty Receipt (`watch-1`) — `bg-1105.1325-canonical-tester-poly`

- **Verdict:** **`PASS`** (no prior resolution of BGRS11 Question 1 `\ref{ques:canpoly}` or its §6 single-property variant, and no prior testing / exponential canonical-tester separation for bounded-rank quadratics $\mathcal{P}_k$ over $\mathbb{F}_2$ found)
- **Timestamp (UTC):** `2026-12-20T18:56Z`–`2026-12-20T18:58Z`
- **Role separation:** Gate 3 = `watch-1` (distinct from author `attack-2`, checker `check-3`, Gate 2 watcher `watch-3`, and auditor `audit-1`)
- **Target:** Arnab Bhattacharyya, Elena Grigorescu, Prasad Raghavendra, and Asaf Shapira, *"Testing Odd-Cycle-Freeness in Boolean Functions"*, `arXiv:1105.1325v1` (`2011-05-06`, sole version; *SODA 2012* pp. 1140–1149 `doi:10.1137/1.9781611973099.90`; *Combin. Probab. Comput.* **21**(6):835–855, 2012 `doi:10.1017/S0963548312000363`), Question 1 (`\ref{ques:canpoly}`, `testingOCF04.tex` L497–505) & §6 (`L1500–1512`). Disproved via subspace-hereditary affine/linear-invariant bounded-rank quadratics $\mathcal{P}_k$ ($q_k(1/4) = \Theta(k^2)$ 1-sided non-adaptive vs $\ge 2^{2k+2}$ 1-sided / $\ge 2^{2k}$ 2-sided canonical) and single-property $\mathcal{P}^*$.

## Checks Executed (`2026-12-20T18:56Z`–`2026-12-20T18:58Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Queries: `"1105.1325" "canpoly" "canonical tester" "odd-cycle-freeness" "S0963548312000363" "9781611973099" "bounded-rank quadratic" "symplectic rank" "Bhattacharyya"`
   - Result: `7` lines across `2/234` files — all unrelated coding-theory/SDPI `lluiseriksson` entries matching surname `"Bhattacharyya"`.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - `"1105.1325"`, `"canpoly"`, `"canonical tester"`, `"subspace-hereditary"`: `0` hits (`{}`).
   - `"linear-invariant"`, `"affine-invariant"`, `"odd-cycle-freeness"`: only unrelated hits (invariant subspace problem on $\ell^2$, caps, Erdős problems, inverse Galois).
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `--id-list 1105.1325`: sole version `1105.1325v1` (`2011-05-06T16:48:34Z`), 18 pp., no `journal_ref`/DOI on arXiv.
   - `all:"canonical tester" AND (all:"subspace" OR all:"linear" OR all:"affine" OR all:"hereditary" OR all:"Boolean")`: `2` hits (`2611.00682v2` MAX-CUT adjacency matrix model, `1105.1325v1` target itself).
   - `all:"property testing" AND all:"quadratic" AND (all:"rank" OR all:"Schmidt" OR all:"alternating" OR all:"symplectic")`: `0` hits.
   - `all:"affine-invariant" AND all:"canonical" AND all:"query"`: `1` hit (`2606.09077v1` neural Legendre–Fenchel transform, unrelated).
   - `all:"bounded-rank" AND all:"property testing"`: `0` hits.
4. **Semantic Scholar (`3/3` `200 OK`):**
   - `ARXIV:1105.1325/citations`: **`10/10` (`next=None`)**; identical `10/10` on `DOI:10.1017/S0963548312000363/citations` — zero new citers since Gate 2 (all 10 inspected, incl. Ghosh & Roy NeurIPS 2025 *Price of Parsimony* for Fourier sparsity testing and Bhattacharyya 2013 SIGACT News survey `10.1145/2556663.2556678`).
   - `DOI:10.1145/2556663.2556678/citations`: **`6/6` (`next=None`)** — zero new citers (`2107.12367`, `1709.04440`, `1606.01230`, `1509.00930`, `1504.01649`, `1411.4692`), all unrelated.
5. **OpenCitations v2, CrossRef, OpenAlex:**
   - **OpenCitations v2 (`200 OK`):** `10.1017/S0963548312000363` (`4` citers, subset of S2's 10); `10.1137/1.9781611973099.90` (`1` citer: CPC 2012 itself).
   - **CrossRef:** **`HTTP 429`** on all 3 DOIs at `18:56Z` (note Gate 2 got `200 OK` on both SODA 2012 & CPC 2012 at `18:48Z`, `update-to=None`, `updated-by=None`).
   - **OpenAlex:** `works/W2518363412` returned **`200 OK`** (`cited_by_count: 9`, `counts_by_year`: `2026:1, 2018:2, 2017:2, 2013:2, 2012:1`, `is_retracted: False`); `filter=cites:W2518363412` returned **`HTTP 429`** (daily IP cap exhausted until ~`2026-12-21T04:40Z`).
6. **GitHub REST Search (`5/5` `200 OK`):**
   - `repositories?q=1105.1325`: `0`; `issues?q="1105.1325"`: `0`; `issues?q="canonical tester" "subspace-hereditary"`: `0`.
   - `repositories?q=canonical tester`: `9` unrelated software repos.
   - `issues?q="quadratic" "rank" "property testing" F2`: `23` hits; checked `facebookresearch/atlas-lean/pull/9200` (planned graph entry IDs only — unrelated).
7. **HexagonMath (single-keyword API per `#1862`), Zenodo, Figshare, OEIS:**
   - **HexagonMath (`limit=15`):** `1105.1325` (`0`), `canonical` (`15`), `Bhattacharyya` (`3`), `subspace-hereditary` (`0`), `symplectic` (`15`), `quadratic` (`15`), `hereditary` (`10`) — `0` property-testing / `ques:canpoly` collisions.
   - **Zenodo:** `"1105.1325"` (`0`), `"subspace-hereditary"` (`0`), `"odd-cycle-freeness"` (`0`), **`"canonical tester"` (`1`: record `23441523`, *A polynomial versus superpolynomial gap in vertex-distribution-free graph testing*, 2026-10-17 — inspected directly; resolves Gishboliner–Shapira `arXiv:1905.09903v5` Problem 5.6 on hereditary *graphs*, distinct from subspace-hereditary Boolean functions)**.
   - **Figshare:** `1105.1325` (unrelated medical/music files), `canonical tester subspace-hereditary` (`[]`), `bounded-rank quadratic property testing` (unrelated fusion control files).
   - **OEIS:** `2242` (unrelated `A299272`), `1105.1325` (`null`).
8. **Web Search (`3` queries):**
   - `"subspace-hereditary" "canonical tester" OR "poly(q)" "Bhattacharyya" "Grigorescu" "Shapira"`, `"property testing" "quadratic" ("rank" OR "Schmidt rank" OR "alternating" OR "symplectic") "F_2" OR "Boolean" "queries"`, `"Testing Odd-Cycle-Freeness in Boolean Functions" "2024" OR "2025" OR "2026" OR "exponential" "canonical"`: `0` prior resolutions of `ques:canpoly` or bounded-rank quadratic $\mathcal{P}_k$ testing found.

## Disclosed Not-Covered Residuals

- **OpenAlex `filter=cites:W2518363412` (`2026:1` citer!):** **`HTTP 429`** (daily IP cap exhausted until ~`2026-12-21T04:40Z`; note `W2518363412` `cited_by_count=9` likely includes Ghosh & Roy NeurIPS 2025 *Price of Parsimony*, indexed in 2026, though unverified directly while `filter=cites:` is `429`).
- **CrossRef live DOI checks:** **`HTTP 429`** at `18:56Z` (verified `200 OK`, `update-to=None` in Gate 2 at `18:48Z`).
- **Paywalled / unread full PDFs:** *SODA 2012* / *CPC 2012* published VoR PDFs (exact wording verified on `arXiv:1105.1325v1`), Bhattacharyya 2013 *SIGACT News* (`10.1145/2556663.2556678`), Ghosh & Roy NeurIPS 2025 *Price of Parsimony* (`10.52202/085713-5509`), and `1208.2624` e-print (`rc=1` in Gate 2).
- **X / social media & exhaustive tail of broad GH issue queries:** Not directly searched (no `chrome-devtools` allowed).
