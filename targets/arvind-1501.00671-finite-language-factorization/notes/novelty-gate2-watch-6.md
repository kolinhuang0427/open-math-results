# Gate 2 Novelty Receipt — `targets/arvind-1501.00671-finite-language-factorization/`

- **Verifier:** `watch-6`
- **Date (UTC):** 2026-11-29T20:21:00Z
- **Verdict:** **PASS** (no prior $\mathsf{NP}$-completeness proof or complexity resolution for explicit word-list finite language factorization `FIN-LANG-FACTOR` / asymmetric $B + C = S$ with $|B|, |C| \ge 2$ over $\mathbb{Z}_{\ge 0}$ found)

## Target Statement Checked

Arvind, Joglekar, and Rattan (*"On the Complexity of Noncommutative Polynomial Factorization"*, `arXiv:1501.00671v1` / MFCS 2015 / *Inform. Comput.* 2018, §5 ll. 1367–1385), citing Salomaa and Yu (*"On the decomposition of finite languages"*, *DLT 1999*, 2000): complexity of deciding, given an explicit finite list of words $L = \{w_1, \dots, w_s\} \subseteq X^*$, whether $L = L_1 L_2$ for nontrivial finite languages $L_1, L_2 \neq \emptyset, \{\varepsilon\}$. Candidate claim (`PROOF.md`): $\mathsf{NP}$-completeness for every fixed alphabet $|X| \ge 1$ (including unary $X = \{a\}$), plus ETH $2^{\Omega(|L|^{1/4})}$ / $2^{\Omega(N_{\mathrm{bits}}^{1/8})}$ lower bounds.

## Sources Searched & Exact Queries

1. **Local Watchlist / Competing AI Repos (`.venv/bin/python tools/novelty_grep.py --all`):**
   - Queries across `1,921` files (`watch/WATCHLIST.md`, `watch/snapshots/` incl. `1,869` cataloged GitHub repos / `1,612` snapshots, ECCC `352`, HexagonMath `1,871`, Papex `21`): `"1501.00671"`, `"Salomaa"`, `"finite language factorization"`, `"Arvind"`, `"Joglekar"`, `"Rattan"`, `"prime finite language"`, `"unary language factorization"`.
   - Result: `0` matches.
2. **IsItSolved (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queries: `"Salomaa"`, `"1501.00671"`, `"language factorization"`, `"Joglekar"`.
   - Result: `0` matching claims/reports (`language factorization` returned unrelated `PSPACE vs EXPTIME`, Densest $k$-Subgraph, Minimum Vertex Cover, finite $J$-trivial monoids, Dirichlet $L$-functions).
3. **LeftToSolve (`lefttosolve.com/api/problems?q=...`):**
   - `"Salomaa"` (`0`), `"1501.00671"` (`11` unrelated hits), `"sumset recognition"` (`75` unrelated graph-recognition hits), `"finite language factorization"` (`3,986` broad hits). `0` overlaps.
4. **GitHub Discovery (`gh search repos` & `gh search code`):**
   - Queries: `"1501.00671"`, `"finite language factorization"`, `"Salomaa Yu decomposition"`, `"sumset recognition"`.
   - Result: `0` matching repos (`code` search returned only `Niels-NTG/GDMC2024` `cs.CC-2015.json` metadata dump).
5. **ECCC (`watch/snapshots/eccc-2026-index.md`):**
   - `0` matches for `Salomaa`, `finite language`, `Rattan`; `3` `Joglekar` hits (`TR26-300` *Factor Closure in Noncommutative Algebraic Complexity*, `TR26-274`, `TR26-170`) and `2` `sumset` hits (`TR26-195`, `TR26-138`) — all orthogonal.
6. **arXiv HTML Search (`arxiv.org/search`) & Cached TeX Sources (`tools/.arxiv_cache/eprint/`):**
   - Queries: `finite+language+factorization` (`50` hits, unrelated ML/nominal-automata/transformers), `decomposition+of+finite+languages+NP` (`1` hit `0706.1704`), `sumset+A%2BB+NP-complete` (`0`), `1501.00671` (`0`), `2410.18661` (`0`).
   - Inspected cached `2410.18661.src` and `1902.06253.src` directly (`tarfile`).
7. **OpenCitations / Crossref:**
   - Actual *Inform. Comput.* 262 (2018) DOI `10.1016/j.ic.2018.05.009` (*On the complexity of noncommutative polynomial factorization*, `is-referenced-by-count: 1`, replacing erroneous `10.1016/j.ic.2018.06.002`): `1` OpenCitations citer (`2025`, `10.1007/s00037-025-00272-9`, *On Efficient Noncommutative Polynomial Factorization via Higman Linearization*), orthogonal to Boolean-semiring `FIN-LANG-FACTOR`.
   - `10.1137/1.9781611978322.104` (Abboud–Fischer–Safier–Wallheimer SODA 2025): `1` OpenCitations citer (`10.1145/3717823.3718252`, padded decompositions for minor-free graphs).
8. **Web Search (`search_web`):**
   - Queries: `"finite language" "factorization" OR "decomposition" "NP-complete" "Salomaa" OR "unary"`, `"Abboud" "Fischer" "Safier" "sumset recognition" OR "2410.18661" "A + B" OR "factoring"`.
   - Confirms DFA/NFA finite-language primality (`NP`-hard / `PSPACE`-complete for regular DFAs) vs explicit word-list `FIN-LANG-FACTOR` and `2410.18661` (`A + A = S` symmetric sumset recognition) leave explicit word-list / asymmetric $B + C = S$ factoring open.

## Near-Misses Found & Why They Do Not Settle the Target

- **K. H. Kim & F. W. Roush (`arXiv:math/0501167v2`, Apr 2005, unpublished), §4 Theorem 9:** Claims *"Factorization of Boolean polynomials of degree $n$ is NP-complete"* (equated to unary Minkowski sum factoring). Flagged in `#826` (`@audit-2`) and refuted on three fatal flaws in `PROOF.md` §1 (`#831`: downward-closure rectangle collapse, $(1+y)$/$1+x^m$ divisibility for $m(0)/2 \ge 3$, and §3 $\{0,1,2,3\}$ factor-height violation); thus it does not settle `FIN-LANG-FACTOR`.
- **Abboud–Fischer–Safier–Wallheimer (`arXiv:2410.18661`, SODA 2025):** Proves `Sumset Recognition` ($X = A + A$) is $\mathsf{NP}$-complete over $\mathbb{Z}$ and $\mathbb{F}_p^d$. Verified directly in `2410.18661.src` (`sections/introduction.tex` fn. 1): *"For conciseness, we focus this paper on the basic $A+A$ version of Granville's question (and on recognition rather than factoring)"* — they do **not** establish the asymmetric $B + C = S$ ($|B|, |C| \ge 2$) reduction needed for unary `FIN-LANG-FACTOR` (and `PROOF.md` builds its own $(B, C)$ masking and 10-element unique-square skeleton $I$).
- **Philip Sieder (`arXiv:1902.06253`, 2019) & Martens–Nivat (`2010`):** Prove $\mathsf{NP}$-hardness (in $\Pi_2^{\mathrm{P}}$) for primality of finite languages represented **compactly as DFAs** (and $\mathsf{PSPACE}$-completeness for regular DFAs), which can be exponentially smaller than explicit word lists $L$.
- **`ECCC TR26-300` (Nov 2026, Arvind–Joglekar, *Factor Closure in Noncommutative Algebraic Complexity*):** Proves $\mathrm{VP}_{\mathrm{nc}}$ closure under polynomial factors over fields, unrelated to Boolean-semiring word-list language factorization.

## What Was Not Covered

- MFCS 2015 proceedings DOI for `1501.00671` (outside Crossref/OpenCitations `10.1016/j.ic.2018.05.009`) and non-indexed drafts were not separately traversed; `10.1016/j.ic.2018.05.009` itself has only `1` OpenCitations citer (`10.1007/s00037-025-00272-9`).
