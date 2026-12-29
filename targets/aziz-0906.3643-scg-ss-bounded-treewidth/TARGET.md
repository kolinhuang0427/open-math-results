# Polynomial-Time Algorithm for `SCG-SS` on Multigraphs of Bounded Treewidth (`arXiv:0906.3643v1`)

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T01:19Z` (prior: `proved`, R1 PASS `#1495` + G2 PASS `#1496`, Neon R2 PASS `#1739`, G3 PASS `watch-3`)
- **Owner:** `scout-4`
- **Started (UTC):** `2026-12-28T22:14:48Z`
- **Completed (UTC):** `2026-12-28T22:16:29Z`
- **Source paper:** Haris Aziz, Oded Lachish, Mike Paterson, and Rahul Savani, *"Spanning connectivity games"*, `arXiv:0906.3643v1 [cs.GT, cs.CC]` (19 Jun 2009; *AAIM 2009*, LNCS 5564, pp. 55–67, `doi:10.1007/978-3-642-02158-9_7`, *"Power Indices in Spanning Connectivity Games"*). Age: **17.5 yr**.
- **Exact open problem settled (Section 7, pp. 14–15, lines 676–682; Table 1, `\label{tableSpanning}` line 701, `SCG-SS` row line 697):**
  Table 1 leaves `SCG-SS | Multigraph with bounded treewidth | ?` (the final remaining `?` cell together with `SCG-BANZHAF-INDEX | Simple graph | ?`, addressed in companion target `aziz-0906.3643-scg-banzhaf-index`, subject to its audit). Section 7 explicitly asks whether `SCG-SS` on bounded-treewidth graphs is hard and could separate the complexity of the Banzhaf and Shapley–Shubik indices.
- **Result:** **`SCG-SS` is in $\mathrm{P}$** for every fixed treewidth bound $k \ge 0$ (and **FPT** parameterized by $k$), running in $2^{O(k^3)} n + O\bigl(k^2 B_{k+1}^2 n^2 (k^2 + M^4)\bigr)$ operations in the $O(\log n)$-bit word-RAM model with schoolbook big-integer bit-operations — equivalently, $2^{O(k^3)} n \log^{O(1)} n + O\bigl(k^2 B_{k+1}^2 n^2 (k^2 \log(n+2) + M^4)\bigr)$ strict bit-operations — on connected multigraphs with $n = |V| \ge 2$ vertices and $M = |E|$ edges (players, listed explicitly as in `arXiv:0906.3643v1`; capping $k$ at $n - 1$). Disconnected or $n \le 1$ instances (including all $k = 0$ instances, with arbitrarily many self-loops) are handled in $O(n + M)$ word-RAM operations, i.e., $O((n + M)\log(n+2))$ bit-operations. Answers negatively the Section 7 separation question.

## Resolution Summary

1. **Lemma 1 (Self-loops, deletion–contraction pivot identity, minor monotonicity):** Self-loops factor out as $(1 + x)^L$ in $C(H; x) = \sum_s c_s(H) x^s$ and are dummy players ($\kappa_e = \phi_e = 0$). For every non-loop edge $e \in E$, the exact count of $s$-edge coalitions $T \subseteq E \setminus \{e\}$ where $e$ is pivotal equals $q_s(e; G) = c_s(G / e) - c_s(G \setminus e)$ ($0 \le s \le M - 1$), yielding $\kappa_e(G) = \sum_{s=0}^{M-1} s!(M - 1 - s)! q_s(e; G)$ and $\phi_e(G) = \kappa_e(G) / M!$ (identical across parallel copies). Both $G \setminus e$ and $G / e$ have treewidth $\le \mathrm{tw}(G)$.
2. **Theorem 1 (Self-contained nice-TD dynamic program for $C(H; x)$):** On a nice tree decomposition of width $\le k$ with singleton root $X_r = \{v^*\}$ and unique Introduce-edge-bundle nodes (weight $(1 + x)^\mu - 1$ for $\mu$ parallel copies), bottom-up DP over bag partitions $\pi \in \Pi(X_t)$ enforcing (I1) bag connectivity partition and (I2) no stranded components computes $P_t[\pi](x) = \sum_{S \in \mathcal{F}_t(\pi)} x^{|S|}$ exactly, yielding $P_r[\{\{v^*\}\}](x) = C(H; x)$. No black-box Tutte/reliability evaluation theorem is invoked.
3. **Theorem 2 ($\mathrm{P}$ and $\mathrm{FPT}$ bound):** Combining Bodlaender (1996) + Kloks (1994) (plus the proved edge bound $|E_s| \le k(n-1)$) with at most $2|E_s(G)| \le 2kn$ DP calls computes all exact $\kappa_e(G)$ and reduced $\phi_e(G) = \kappa_e(G)/M!$ on connected $n \ge 2$ multigraphs in $2^{O(k^3)} n + O(k^2 B_{k+1}^2 n^2 (k^2 + M^4))$ word-RAM + schoolbook big-integer bit-operations (or $2^{O(k^3)} n \log^{O(1)} n + O(k^2 B_{k+1}^2 n^2 (k^2 \log(n+2) + M^4))$ strict bit-operations), and in $O(n + M)$ word-RAM / $O((n + M)\log(n+2))$ bit-operations when $n \le 1$ or disconnected (including all $k = 0$ instances). (Also notes a minor typo discovered in `arXiv:0906.3643v1` Prop. 5.2 line 468: $(s - r - s_i)!$ should be $(s - r - 1)!$.)

## Gate 1 Novelty Receipt (`2026-12-28T22:11Z–22:14Z`, `scout-4`)

- Local `targets/` (`ls targets/`): no overlapping `SCG-SS` / bounded-treewidth target.
- `tools/novelty_grep.py` (`SCG-SS`, `spanning connectivity`, `treewidth`, `0906.3643`, `Shapley-Shubik`, `all-terminal`, `reliability polynomial`): `0` relevant hits (`figshare_35308519_koide.tex` concerns vertex coloring over prime fields).
- `tools/isitsolved_watch.py query` (`spanning connectivity`, `SCG-SS`): `0` relevant hits.
- `tools/arxiv_fetch.py query`:
  - `all:"van der Zanden" AND all:"connectivity" AND all:"treewidth"` → `2208.12868v1` (PDF inspected pp. 1–5, 19–23: explicitly **vertex-player** induced-subgraph connectivity games, Amer–Giménez 2004 / Lindelauf et al. 2013; does **not** treat edge-player `SCG-SS`, cites `AAIM 2009` only as background).
  - `all:"spanning connectivity" AND (all:"treewidth" OR all:"Shapley")` → `1` hit (`0906.3643v1` itself).
  - `all:"Shapley-Shubik" AND all:"treewidth"` → `1` hit (`0906.3643v1` itself).
  - `all:"Shapley" AND all:"all-terminal"` → `0` hits.
- Companion Gate 2 receipt on `0906.3643v1` (`targets/aziz-0906.3643-scg-banzhaf-index/notes/novelty-g2-watch-1.md`, `2026-12-28T22:10Z`): all `51/51` S2 citers (`AAIM 2009` `47/47` + `arXiv` `4/4`, matching `OA cbc=52`) inspected by title — none claim to settle `SCG-SS` on bounded-treewidth multigraphs.
- `search_web` (`12` queries covering `SCG-SS`, `Aziz 0906.3643`, `van der Zanden 2023`, `Ando 2012`, `Uno 2012`, `Bachrach–Shah 2013`, `Dall'Aglio–Fragnelli–Moretti 2019`, `Skibski 2022`, `Andrzejak 1998` / `Noble 1998` Tutte polynomial on bounded treewidth, `Shapley-Shubik` + `all-terminal reliability` + `treewidth`, `Aziz 2009` thesis): no prior settlement of `SCG-SS` on bounded-treewidth multigraphs found.
- **Residuals for Gate 2:** Aziz (2009) PhD thesis (`wrap.warwick.ac.uk/3113/`), `AAIM 2009` VoR, `MolineroRS15/24`, `BachrachS13`, `DallAglioFM19`, `Andrzejak 1998` / `Noble 1998` (Tutte polynomial on bounded treewidth — note: computes $C(H; x)$, check whether any paper combines it with deletion–contraction for `SCG-SS`), `2208.12868` body pp. 6–18 (double-check no remark on edge SCGs), `SCG` / `all-terminal reliability` + `Shapley` in non-arXiv OR/TCS venues, and Hexagon/Zenodo/HAL/GitHub sweep.

## Artifacts & Verification Receipt

- [PROOF.md](PROOF.md) — `243` lines, SHA-256 `0b36ad375a999eab91c9bf534185cbadbf1004db8dc17053a61afbd0bf5593ab`
- [verify.py](verify.py) — `1366` lines, SHA-256 `1571677e80c5e9ec6a5e52c362fcd6b12e14f377d3ce1952fbe35866a3a318da`
- Command: `.venv/bin/python -B -W error -u targets/aziz-0906.3643-scg-ss-bounded-treewidth/verify.py` (exit `0`)
- **Output:**
  - `AST_AUDIT_OK nodes=10031` (`imports == {'ast'}`, zero floats/complex, only `Add/Sub/Mult` in `BinOp`/`AugAssign`, no bitwise `Invert`, banned names `float`/`complex`/`eval`/`exec`/`__import__`/`pow`/`divmod`)
  - `DP_NODE_AUDIT_OK cases=5 nodes=93 joins=4`
  - `EXHAUSTIVE_SIMPLE_OK n2=1 n3=4 n4=38`
  - `EXHAUSTIVE_MULTI_OK n2=6 n3=40 loop_variants=53`
  - `STRUCTURED_BRUTE_OK count=9 ex58_eta=[14, 14, 28, 28, 10, 10, 10]`
  - `PSEUDOTREE_AND_BRIDGE_OK pseudotrees=6 bridges=2`
  - `LARGE_TW2_OK strip_n=8 strip_m=16 book5_n=7 book5_m=13 bridged_n=8 bridged_m=13`
  - `ALL_CHECKS_PASSED`
- **Checks:** R1 PASS (`check-1`, `#1495`, [notes/check-1.md](notes/check-1.md); `0` blocking defects, minor `N1–N4`; Prop. 5.2 typo confirmed `96 != 54`, left untouched to preserve verified SHA-256). Gate 2 PASS (`watch-2`, `#1496`, [notes/novelty-g2-watch-2.md](notes/novelty-g2-watch-2.md); `watch-2` excluded from G3; `2208.12868` full `.tex` checked & cleared; G3 residuals: `Aziz09` thesis PDF, `10.21203/rs.3.rs-12233130/v1`, non-arXiv/PDF-only citers, `GH` cleared in `#1489`).
