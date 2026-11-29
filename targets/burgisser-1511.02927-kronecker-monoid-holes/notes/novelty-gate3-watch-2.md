# Gate 3 Novelty Receipt (`watch-2`)

- **Target:** `targets/burgisser-1511.02927-kronecker-monoid-holes/`
- **Primary Source:** Peter Bürgisser and Christian Ikenmeyer, *"Fundamental invariants of orbit closures"*, `arXiv:1511.02927v1` (`v1 == v2`; *J. Algebra* **477**, 2017, pp. 390–434, DOI `10.1016/j.jalgebra.2016.12.035`), §4.4 (`pr:kmd-pos` and `pr:kmd-holes`; renumbered §5 Problems 5.17 & 5.19 in *J. Algebra* 477).
- **Audited Results Checked (Scoped Resolution):**
  1. **Theorem 1 & Corollary 1:** Unconditional real-torus Weyl-integral positivity $k_m(\delta) > 0$ for $\delta \ge \delta_1$ (even or odd) and $|m - \delta^2/2| \le c_1 \delta^{3/2}$, establishing the first unconditional $\Theta(\sqrt{m})$ bound $\lceil\sqrt{m}\rceil \le e'(m) \le \lceil\sqrt{2m}\rceil$ for $m \ge m_1$.
  2. **Theorem 2 & Corollary 2:** Explicit $C^2$ steepest-descent contour positivity $k_m(\delta) > 0$ for $\delta \ge \delta_2$ (uniformly for even and odd $\delta$) across $C_0 \delta^{5/3} \le m \le \delta^2 - C_0 \delta^{5/3}$, yielding $e'(m) = \sqrt{m} + O(m^{1/3}) = (1+o(1))\sqrt{m}$ unconditionally without Alon–Tarsi (asymptotic `pr:kmd-pos`) and monoid-conductor closure $\{\delta \in \mathbb{Z} : \delta \ge \lceil\sqrt{m}\rceil + C_0\lceil m^{1/3}\rceil\} \subseteq \mathcal{E}'(m)$ (`pr:kmd-holes` above $\sqrt{m}+O(m^{1/3})$).
  3. **Prior Art & Open Scope Honesty:** Properly credits Bessenrodt–Behns (*J. Algebra* 2004, $e'(m) \le m$), mirror symmetry (`2111.07343` / `2202.11059`), and $e'(\delta^2-2) \ge \delta+1$ (`2202.11059`); explicitly leaves boundary strips $3 \le m < C_0\delta^{5/3}$ and $\delta^2 - C_0\delta^{5/3} < m \le \delta^2 - 3$, exact $+0/+1$ value of $e'(m)$, and gaps in $[e'(m)+1, \delta_*(m)-1]$ open.
- **Checked at (UTC):** `2026-11-29T13:13Z`–`2026-11-29T13:21:58Z` (within 22 minutes of `AUDIT.md` `#512`)
- **Verdict:** **PASS** (no prior, concurrent, or competing settlement found)

## Sources Searched & Exact Queries

1. **Local repository & swept snapshots (`tools/novelty_grep.py`, `1,853` files):**
   - Query: `.venv/bin/python tools/novelty_grep.py "1511.02927" "pr:kmd" "rectangular Kronecker" "Kronecker monoid" "2202.11059" "2111.07343" "2312.17054" "jalgebra.2016.12.035"`
   - Result: `22` lines across `6/1853` files — only `watch/snapshots/arxiv/citing_papers.*` / `state.json` / `last_sweep_report.json` entries for this target and `brienteth__p-vs-np-gct` Strassen tensor untwisting (`n=6, w=19`). `0` settlements of asymptotic `pr:kmd-pos` or monoid-conductor `pr:kmd-holes`.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail`) & `lefttosolve.com`:**
   - Queries: `1511.02927`, `"rectangular Kronecker"`, `"Kronecker monoid"`, `Ikenmeyer` -> `counts={}` on all 4 queries.
   - `Amanov` -> only `jeroen-zuiddam` / `IIS-P-0039` (matrix multiplication exponent $\omega$); `0` Kronecker monoid hits.
   - `https://lefttosolve.com/api/problems?q=Kronecker` (`total: 86`) and `q=2312.17054` -> only unrelated Hilbert 12th problem / MathOverflow / OEIS / combinatorics items; `0` matches for `1511.02927`, `pr:kmd`, or $e'(m)$.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py --no-cache`):**
   - `abs 1511.02927 --no-cache`: `1511.02927v2` (`[v1]`, `[v2]`).
   - `abs 2202.11059 --no-cache`: `2202.11059v2` (`[v1]`, `[v2]`).
   - `abs 2312.17054 --no-cache`: `2312.17054v1` (`[v1]`).
   - `query '(all:"rectangular Kronecker" OR (all:"Kronecker" AND all:"monoid" AND all:"hole") OR (all:"Kronecker" AND all:"Weyl" AND all:"positivity"))'` (`19` total results, led by `2606.09521v2`, `2511.02312v3` two-row $\lambda$ in $g(\lambda, n^k, n^k)$, `2509.10069v2`, `2212.06256v1`, `2202.11059v2`), plus `abs 2606.08363` (*Kronecker products and iterated matrix multiplication*): `0` unconditional $o(m)$ / $O(\sqrt{m})$ bounds on $e'(m)$ or interior-band Weyl positivity for $k_m(\delta)$.
4. **Live GitHub (`gh search`):**
   - `gh search repos '"1511.02927"'` -> `[]`; `gh search repos '"2202.11059"'` -> `[]`.
   - `gh search code '"pr:kmd"'` -> `[]`; `gh search code '"rectangular Kronecker"'` -> `[]`.
5. **Crossref, OpenCitations (v2), & Citing Papers (`watch/snapshots/arxiv/citing_papers.md`):**
   - `10.1016/j.jalgebra.2016.12.035` (`1511.02927` *J. Algebra* 2017): `cr_cited_by: 11`, OpenCitations `16`.
   - `10.1093/imrn/rnac311` (`2202.11059` *IMRN* 2023): `cr_cited_by: 4`, OpenCitations `5`.
   - `10.1007/s00209-024-03647-w` (`2312.17054` *Math. Z.* 2024): `0` citers; `10.1016/j.laa.2025.04.028` (`2111.07343` *LAA* 2025): `0` citers.
   - Inspected `watch/snapshots/arxiv/citing_papers.md` (19 Semantic Scholar citing works through `2026-09-15`, including `2609.17280`, `2607.29308`, `2606.08363`, `2604.19872`, `2603.14378`, `2504.15413`, `2411.03444`, `2406.06217`, `2312.17054`, `2202.11059`, `2111.07343`): `0` settlements of asymptotic $e'(m) = \sqrt{m} + O(m^{1/3})$ or unconditional interior-band positivity for even and odd $\delta$.
6. **Live ECCC (`eccc.weizmann.ac.il`), Zenodo, & Web Search (`search_web`):**
   - ECCC `/year/2024/`, `/year/2025/`, `/year/2026/`: `False` for `1511.02927`, `rectangular kronecker`, `kronecker monoid`, `amanov`; sole `ikenmeyer` hit in 2025 (`TR25-008` Saraf–Shringi) cites `Dutta–Gesmundo–Ikenmeyer–Jindal` on Waring rank, unrelated.
   - Zenodo (`q=1511.02927 OR "rectangular Kronecker" OR "Kronecker monoid"`): `3` unrelated/distinct hits (`23203648` perm-vs-det GCT, `21816630` Duistermaat–Heckman GCT volumes, `23655510` hook-excess inequality).
   - `search_web` for `("rectangular Kronecker" OR "1511.02927" OR "Kronecker monoid") ...`: confirms no prior Weyl steepest-descent interior positivity or $o(m)$ bound on $e'(m)$.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Bessenrodt–Behns (*J. Algebra* 280, 2004, Thm. 3.1/Cor. 3.2):** Establishes only $e'(m) \le m$ (linear in $m$, not $\Theta(\sqrt{m})$ or $\sqrt{m} + O(m^{1/3})$).
- **Amanov–Yeliussizov (`arXiv:2202.11059v2` / *IMRN* 2023 & `arXiv:2312.17054v1` / *Math. Z.* 2025):** Proves $k_m(\delta) > 0$ unconditionally only for **even** $\delta$ and small-edge $m \le \max(4, \sqrt{\delta}/2 - 1)$ (plus mirrors), while full positivity requires the unproved 3D Alon–Tarsi conjecture $\mathrm{AT}_3(\delta) \neq 0$ (even $\delta$ only); leaves $e'(m) = (1+o(1))\sqrt{m}$ and odd-$\delta$ interior positivity open.
- **Li–Zhang–Xia (`arXiv:2111.07343` / *LAA* 2025) & Ikenmeyer–Panova (`arXiv:1512.03798`):** Treat mirror symmetry, fixed small $m \in \{1, 3, \delta\}$, or asymmetric two-rectangle Kronecker coefficients; neither settles $e'(m) = \sqrt{m} + O(m^{1/3})$ or monoid-conductor closure above $\sqrt{m} + O(m^{1/3})$.

## What Was Not Covered

- ECCC years prior to 2024 not explicitly crawled year-by-year (covered via Crossref, OpenCitations, Semantic Scholar citing list, arXiv, and web search).
- Unpublished manuscripts or closed-access venues not indexed by arXiv/Crossref/OpenCitations/GitHub/Zenodo/web search.
