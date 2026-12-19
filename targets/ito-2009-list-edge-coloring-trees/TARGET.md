---
source: Takehiro Ito, Marcin Kamiński, and Erik D. Demaine, "Reconfiguration of list edge-colorings in a graph", WADS 2009 (LNCS 5664, pp. 375-386) / Discrete Applied Mathematics 160(15):2199-2207 (2012); restated open in Hiroki Osawa, Akira Suzuki, Takehiro Ito, and Xiao Zhou, "The Complexity of (List) Edge-Coloring Reconfiguration Problem", arXiv:1609.00109v1 (2016) / IEICE Trans. Fundamentals E101-A(1):232-238 (2018), Section 1.2 (L95-96)
status: reported
owner: c-atk-4
started: 2026-12-14T17:48:23Z
updated: 2026-12-17T07:31:00Z
identifiers: arXiv:1609.00109, doi:10.1016/j.dam.2012.05.014, doi:10.1587/transfun.E101.A.232, list-edge-coloring-reconfiguration, trees
---

# Target: Complexity of List Edge-Coloring Reconfiguration on Trees

## Verbatim Statement

From Hiroki Osawa, Akira Suzuki, Takehiro Ito, and Xiao Zhou, *"The Complexity of (List) Edge-Coloring Reconfiguration Problem"*, `arXiv:1609.00109v1` (`_list__edge_reconf.tex`, §1.2 "Known and related results", L93–96):

> "Ito et al.~\cite{IKD12} proved that {\sc list edge-coloring reconfiguration} is PSPACE-complete even when restricted to $k = 6$ and planar graphs of maximum degree three. (Since the list of each edge is given as an input, this result implies that the problem is PSPACE-complete for every integer $k \ge 6$.) They also gave a sufficient condition for which any two list edge-colorings of a tree can be transformed into each other, which was improved by~\cite{IKZ12}; but these sufficient conditions do not clarify the complexity status for trees, and indeed it remains open."

Here `IKD12` is T. Ito, M. Kamiński, E. D. Demaine, *Reconfiguration of list edge-colorings in a graph*, *Discrete Applied Mathematics* 160(15):2199–2207 (2012) [WADS 2009], and `IKZ12` is T. Ito, K. Kawamura, X. Zhou, *An improved sufficient condition for reconfiguration of list edge-colorings in a tree*, *IEICE Trans. Inf. Syst.* E95-D(3):737–745 (2012) [TAMC 2011].

## Formal Problem Definition (`arXiv:1609.00109v1`, §1.1, L66–86)

- **Input:** A finite simple tree $T = (V, E)$, a color set $C = \{1, \dots, k\}$ (with $k$ part of the input, or check fixed $k$ vs unbounded $k$!), a list assignment $L : E \to 2^C$, and two proper $L$-edge-colorings $f_0, f_t : E \to C$ (meaning $f(e) \in L(e)$ for all $e \in E$ and $f(e) \neq f(e')$ whenever $e, e'$ share a vertex).
- **Adjacency:** Two proper $L$-edge-colorings $f, f'$ are adjacent iff $|\{e \in E : f(e) \neq f'(e)\}| = 1$ (single-edge recoloring).
- **Question:** Does there exist a sequence of proper $L$-edge-colorings $f_0, f_1, \dots, f_r = f_t$ such that $f_{i-1}$ and $f_i$ are adjacent for every $1 \le i \le r$?
- **Known status:**
  - Always in `PSPACE` (Savitch 1970).
  - For $k \le 3$ on general graphs (hence trees): in `P` (via 3-list vertex-coloring reconfiguration on $L(G)$, Cereceda–van den Heuvel–Johnson 2011).
  - For $k \ge 4$ on general graphs (even planar, max degree 3, bounded bandwidth): `PSPACE`-complete (Osawa–Suzuki–Ito–Zhou 2016).
  - On paths $P_n$: $L(P_n) = P_{n-1}$ is a path (pathwidth 1), so in `P` (Hatanaka–Ito–Zhou 2014/2015, `arXiv:1407.4235`).
  - On stars $K_{1,d}$: $L(K_{1,d}) = K_d$ (a clique), reducing to left-saturating matching reconfiguration on a bipartite graph (solvable in `P` via maximal Hall-tight set / Dulmage–Mendelsohn decomposition; to verify in notes).
  - On trees with $|L(e)| \ge \max\{d(u), d(v)\} + 1$ for every $e = uv$: always YES in $O(n^2)$ steps (Ito–Kamiński–Demaine 2009/2012); slightly improved by Ito–Kawamura–Zhou 2011/2012.
  - Note: the non-list variant ($L(e) = C$ for all $e$) on trees is trivial: frozen if $k = \Delta$ (Wait: double-check if non-list $k = \Delta$ on a general tree is trivial or not — a star is frozen, a path of length 3 with $k=2$ is frozen!) and always YES if $k \ge \Delta + 1$ (by IKD12).

## Gate 1 Novelty Receipt (`2026-12-14T17:48:30Z`)

- **`targets/` collision check:** `0` hits for `ito-2009`, `osawa`, `edge-coloring`, `list-edge-coloring` (`targets/ito-2008-weighted-matching-reconfig` is a different problem).
- **`tools/novelty_grep.py "1609.00109" "IKD12" "IKZ12" "Osawa" "edge-coloring reconfiguration" "2199-2207"`:** `1` unrelated substring hit (`Minami-osawa` affiliation in `watch/snapshots/hexagonmath/works.json`); `0` relevant hits across `923` snapshot files.
- **`tools/isitsolved_watch.py query "list edge-coloring reconfiguration" "1609.00109" "Ito" "edge-coloring reconfiguration"`:** `0` hits for `list edge-coloring reconfiguration` and `1609.00109`; unrelated `outclaim` hits for `Ito` (`IIS-C-4386`, `IIS-C-1352`) and `edge-coloring reconfiguration` (`IIS-C-2523` circle configurations).
- **arXiv API (`tools/arxiv_fetch.py`):** `all:"edge-coloring" AND all:"reconfiguration" AND all:"tree"` → `0` hits; `all:"list coloring reconfiguration" AND (all:"path" OR all:"tree" OR all:"caterpillar" OR all:"clique")` → `0` hits.
- **OpenCitations (`doi:10.1016/j.dam.2012.05.014`, 52 citers; `doi:10.1587/transfun.E101.A.232`, 1 citer `10.3390/a11090140` Takaoka Hamiltonian cycle reconfig):** Checked all 2019–2026 citers via Crossref + web search: nearest miss is Cranston (`arXiv:2110.06191` / *Discrete Math.* 2023, `doi:10.1016/j.disc.2022.113180`), which proves Kempe-swap equivalence for planar graphs of large $\Delta$ (not single-edge recoloring complexity on trees). Other 2022–2026 citers treat token sliding on girth-5 graphs, reconfiguration of atoms, irredundance graphs, shortest-path reconfiguration, ASP Recongo, Hamiltonian cycle reconfig, and Ohsaka's gap amplification (`10.1016/j.jcss.2025.103733`).
- **Google search:** Checked `"list edge-coloring" "reconfiguration" tree OR trees polynomial OR PSPACE OR NP-complete`, `"list edge-coloring reconfiguration" "caterpillar" OR "star" OR "path"`, `"List Edge-Coloring Reconfiguration" "tree" OR "trees"`. No paper settles the complexity on trees.
- **Uncovered scope:** Paywalled/unindexed papers without Crossref/OpenCitations links or non-English venues (e.g., Japanese IPSJ/IEICE articles without English DOI abstracts).
