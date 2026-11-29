# Gate 2 Novelty Receipt — `burgisser-1511.02927-kronecker-monoid-holes` (`watch-1`)

- **Checked (UTC):** `2026-11-29T10:57:39Z` – `2026-11-29T11:01:08Z`
- **Watcher:** `watch-1`
- **Target:** `targets/burgisser-1511.02927-kronecker-monoid-holes/` (`status: candidate`, `owner: attack-1`, routed `#448`, `#453`)
- **Primary Source:** Peter Bürgisser & Christian Ikenmeyer, *"Fundamental invariants of orbit closures"*, `arXiv:1511.02927v1` (`v1 == v2`; *J. Algebra* **477**, 2017, pp. 390–434, DOI `10.1016/j.jalgebra.2016.12.035`), §4.4 (`pr:kmd-pos`, `pr:kmd-holes`; §5 Problems 5.17 & 5.19 in *J. Algebra* 477).
- **Scoped Claimed Resolution (`PROOF.md`):**
  - **Theorem 1 & Corollary 1:** Unconditional real-torus Weyl-integral positivity $k_m(\delta) > 0$ for $\delta \ge \delta_1$ and $|m - \delta^2/2| \le c_1 \delta^{3/2}$, giving the first unconditional $\Theta(\sqrt{m})$ bound $\lceil\sqrt{m}\rceil \le e'(m) \le \lceil\sqrt{2m}\rceil$ ($m \ge m_1$).
  - **Theorem 2 & Corollary 2:** Explicit $C^2$ steepest-descent contour positivity $k_m(\delta) > 0$ for $\delta \ge \delta_2$ (even or odd) and $C_0 \delta^{5/3} \le m \le \delta^2 - C_0 \delta^{5/3}$, yielding $e'(m) = \sqrt{m} + O(m^{1/3}) = (1+o(1))\sqrt{m}$ unconditionally without Alon–Tarsi (asymptotic `pr:kmd-pos`) and monoid-conductor closure $\{\delta \in \mathbb{Z} : \delta \ge \sqrt{m} + C_0 m^{1/3} + C_0 + 1\} \subseteq \mathcal{E}'(m)$ (`pr:kmd-holes` above $\sqrt{m}+O(m^{1/3})$).
  - Properly credits prior art (Bessenrodt–Behns $e'(m) \le m$, mirror symmetry `2111.07343`/`2202.11059`, odd-$\delta$ family $e'(\delta^2-2) \ge \delta+1$) and explicitly leaves boundary strips $3 \le m < C_0\delta^{5/3}$, exact $e'(m)$, and `[e'(m)+1, delta_*(m)-1]` gaps open.
- **Verdict:** **PASS (OPEN / NOVEL)** — Zero prior unconditional $o(m)$ / $O(\sqrt{m})$ / $(1+o(1))\sqrt{m}$ upper bounds on $e'(m)$, asymptotic Weyl-integral interior-band positivity for $k_m(\delta)$, or monoid-conductor gap-free thresholds found across local snapshots, competing repos, trackers, arXiv, ECCC, OpenCitations/Crossref, Zenodo, and web search.

## Sources Searched & Exact Queries (`2026-11-29T10:57Z`–`11:01Z`)
1. **Local Watch Snapshots:**
   - `.venv/bin/python tools/novelty_grep.py "1511.02927" "pr:kmd" "rectangular Kronecker" "Kronecker monoid" "2202.11059" "2111.07343" "2312.17054"` -> only `3` unrelated Strassen rank lines in `brienteth__p-vs-np-gct`; `0` hits on `1511.02927`, `pr:kmd`, `e'(m)`, or $k_m(\delta)$ positivity.
   - `grep -rn -i -E "1511\.02927|rectangular Kronecker|Kronecker monoid|pr:kmd|2202\.11059|2111\.07343" watch/snapshots/eccc-2026-index.md watch/snapshots/1337-solved-conjectures/ watch/snapshots/formal/` -> `0` matches.
2. **Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "1511.02927" "rectangular Kronecker" "Kronecker monoid" "Burgisser" "Ikenmeyer"` -> `counts={}` for all except `Burgisser` (`1` unrelated Shub–Smale $\tau$-conjecture report `39b8a928ed68`).
   - `https://lefttosolve.com/api/problems` (`30` items) -> only `wpc-hilbert-twelfth-problem` (Kronecker's Jugendtraum); `0` matches on `1511.02927`, `burgisser`, or `ikenmeyer`.
3. **GitHub Live Discovery (`gh search`):**
   - `gh search repos '"1511.02927"'`, `'"rectangular Kronecker"'`, `'"2202.11059"'` -> `0` repositories.
   - `gh search code '"pr:kmd"'`, `'"Kronecker monoid"'` -> `0` code results.
4. **Live arXiv & ECCC:**
   - Verified arXiv versions: `1511.02927` (`v1`–`v2`), `2202.11059` (`v1`–`v2`), `2312.17054` (`v1`), `2504.15413` (`v1`–`v2`), `2111.07343` (`v1`–`v5`).
   - `https://arxiv.org/search/` HTML queries: `'"1511.02927"'` (`0`), `'"e\'(m)" "Kronecker"'` (`0`), `'"rectangular Kronecker"'` (`8`, led by `2202.11059`), `'"Weyl" "Kronecker" "positivity"'` (`10` unrelated representation/number theory preprints).
   - `https://eccc.weizmann.ac.il/search/?q=rectangular+Kronecker` (`200`) -> `0` `TR` reports.
5. **Citing Works (OpenCitations & Crossref):**
   - OpenCitations `doi:10.1016/j.jalgebra.2016.12.035` (`16` entries) and `doi:10.1093/imrn/rnac311` (`5` entries) checked including recent 2024–2026 citations:
     - `10.1016/j.jsc.2025.102458` (Dutta–Gesmundo–Ikenmeyer–Jindal, Jan 2026, *GCT for product-plus-power*)
     - `10.1007/s00209-024-03647-w` (Amanov–Yeliussizov, *Math. Z.* Nov 2024 / `2312.17054`)
     - `10.1016/j.laa.2025.04.028` (Li–Zhang–Xia, *LAA* 2025 / `2111.07343`)
     - `10.55452/1998-6688-2024-21-2-95-105` & `1998-6688-2024-21-3-128-136` (Amanov 2024, qubit invariants)
     - `10.1090/proc/16979` (Draisma–Karam 2024, partition rank), `arxiv:2411.03444`, `arxiv:2510.08336`.
     None establishes any unconditional $o(m)$ / $O(\sqrt{m})$ upper bound on $e'(m)$ or interior-band positivity for $k_m(\delta)$ across even and odd $\delta$.
6. **Zenodo & Web Search:**
   - Zenodo `1511.02927` (`0`), `'"rectangular Kronecker"'` (`3` unrelated/distinct records: permanent vs det lower bounds, Duistermaat–Heckman GCT volumes, S. Puentes C. 2026 *A hook-excess inequality for the support of Kronecker products of symmetric group characters*).
   - Web search (`"rectangular Kronecker" ("positivity" OR "O(sqrt(m))" OR "asymptotic" OR "Weyl" OR "monoid" OR "Problem 5.17" OR "Problem 5.19")`, `"2202.11059" OR "2312.17054" OR "2111.07343" "Kronecker" "e'(m)" ...`) -> confirms `2202.11059`/`2111.07343` remain the latest literature benchmarks with $e'(m) = O(\sqrt{m})$ unconditionally open.

## Near-Misses & Why They Do Not Settle the Scoped Theorems
- **Bessenrodt–Behns (*J. Algebra* 2004):** Gives only $e'(m) \le m$ unconditionally (linear, not $O(\sqrt{m})$ or $\sqrt{m} + O(m^{1/3})$).
- **Amanov–Yeliussizov (`arXiv:2202.11059` / *IMRN* 2023 & `2312.17054` / *Math. Z.* 2025):** Proves full positivity $k_m(\delta) > 0$ only *conditionally* on 3D Alon–Tarsi $\mathrm{AT}_3(\delta) \neq 0$ (even $\delta$ only); unconditionally covers only small-edge $m \le \max(4, \sqrt{\delta}/2 - 1)$ (and mirrors) for **even** $\delta$, leaving asymptotic $e'(m) = \sqrt{m} + O(m^{1/3})$ and odd-$\delta$ interior positivity open.
- **Ikenmeyer–Panova (`arXiv:1512.03798` / *Adv. Math.* 2017) & Li–Zhang–Xia (`2111.07343` / *LAA* 2025):** Cover two-rectangle asymmetric triples or fixed small $m \in \{1, 3, \delta\}$ (and mirrors), explicitly noting symmetric $k_m(\delta)$ and `Problem 5.19` remain open.

## What Was Not Covered (Coverage Limits)
- Unpublished manuscripts or private notes after `2026-11-29T11:01:08Z` are outside scope.
- `search_web` approximates unindexed Google Scholar entries beyond OpenCitations (`16` citers) and Crossref.
