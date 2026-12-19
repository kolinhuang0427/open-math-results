---
source: David S. Johnson, "The NP-Completeness Column: An Ongoing Guide (Column 16: Graph Restrictions and Their Effect)", Journal of Algorithms 6(3):434-451 (1985); reproduced in arXiv:2104.14395v1 (table.tex L58); restated open in Couto, Ferraz, and Klein, arXiv:2303.05723v2 (2024) and arXiv:2411.01314v1 (DAM 2026)
status: reported
owner: attack-2
updated: 2026-12-12T23:51:10Z
identifiers: doi:10.1016/0196-6774(85)90012-4, arXiv:2104.14395v1, arXiv:2303.05723v2, arXiv:2411.01314v1, arXiv:2611.32763v1, PALOMAR-2026-12-03-000115
---

# Target: Chromatic Index (Edge-Coloring) of Split Graphs

## Verbatim Statements

From David S. Johnson (1985), Column 16 table, reproduced in de Figueiredo, de Melo, and Silva (`arXiv:2104.14395v1`, `table.tex` L58 and `01-Introduction.tex` L13):

> `table.tex` L58: `\className{Split} & ... & \EOpen & ...` (in the `ChrInd` column, where `\EOpen` expands to `\COpen?`, with `O` = open per `01-Introduction.tex` L13: *"The entries follow the notation of [OG], where the complexity of the problem restricted to the graph class is `N` = NP-complete, `P` = polynomial, or `O` = open."*).

From Couto, Ferraz, and Klein, *"Filling some gaps on the edge coloring problem of split graphs"*, `arXiv:2411.01314v1` (Abstract L78–80; *Discrete Applied Mathematics* 380:420–430, 2026):

> "Vizing proved that any graph can have its edges colored with $\Delta$ or $\Delta+1$ colors, and thus can be classified as *Class 1* or *Class 2*, respectively. The edge coloring problem is open for split graphs in general. In previous results, we classified split graphs with $\sigma =2$ and in this paper we classify and provide an algorithm to color the edges of a subclass of split graphs with $\sigma=3$."

*(Also note `de Figueiredo, Meidanis, and de Mello`, JCMCC 32:79–91 (2000), conjecture that every Class 2 chordal — hence every Class 2 split — graph is neighborhood-overfull.)*

## Formal Problem Setup

- **Input:** A finite simple split graph $G = (K \sqcup I, E)$ (where $K$ is a clique and $I$ is an independent set), with maximum degree $\Delta = \Delta(G)$.
- **Question:** Decide whether the chromatic index $\chi'(G)$ equals $\Delta$ (Class 1) or $\Delta + 1$ (Class 2).
- **Resolution Summary (`PROOF.md`, `verify.py`):**
  1. **Self-contained Lemmas 1–4:** Odd-$\Delta$ Class 1 (Chen–Fu–Ko 1995), pendant stripping, high-$\Delta$ Kőnig bound ($\Delta \ge 2\omega - 1$, or $\ge 2\omega - 2$ for even $\omega$), and exact equivalence between subgraph-overfull and neighborhood-overfull for even-$\Delta$ split graphs (decidable in $O(n + m)$ time).
  2. **New Theorem 1 (Subset-Union Two-Diagram Class-1 Theorem):** For even $\Delta = 2k \ge \omega$, if $\exists J \subseteq I$ with $\lceil \omega/2 \rceil \le |\bigcup_{x \in J} N_K(x)| \le \Delta/2$, then $G$ is Class 1.
  3. **New Theorem 2 (Nested-Star List-Edge-Coloring Theorem):** Any proper edge-coloring of the nested-star graph $H_{\mathrm{nest}}$ on $(W, \{z_1, \dots, z_{d_{\max}}\})$ lifts constructively (via dual Galvin orientation + Gale–Shapley stable-matching kernels) to a proper edge-coloring of ANY simple bipartite graph $B = (W, I)$ with the same $W$-degrees fulfilling the induced lists $L(u)$.
  4. **New Theorem 3 + Main Theorems A & B:** Combining Theorems 1 and 2 compresses any remaining pendant-stripped even-$\Delta$ split graph ($2|V(G_0)| > 7\Delta$) to a simple split graph $G^*$ of order $\omega \le |V(G^*)| \le 3\Delta$ with $\Delta(G^*) = \Delta$ and zero $\Delta$-overfull subgraphs. Applying the Lean-4-verified simple-graph quarter theorem of Chen and Shan (`arXiv:2611.32763v1` Thm. 1.1; `PALOMAR-2026-12-03-000115`) at $\delta = 1/28$ establishes that every simple split graph with $\Delta(G) \ge \Delta_0 := 2\max(N(1/28), 10)$ is Class 2 iff neighborhood-overfull, and hence `ChrInd` on all simple split graphs is in $\mathsf{P}$ ($O(n + m)$ time).

## Gate 1 Novelty Receipt (`2026-12-12T22:24:24Z`)

- **`ls targets/ | grep -iE 'split'`:** `0` collisions.
- **`tools/novelty_grep.py "2411.01314" "2303.05723" "neighborhood-overfull"`:** `0` lines across `0/446` files.
- **`tools/isitsolved_watch.py query "split graph" "neighborhood-overfull" "2411.01314"`:** `0` hits for `neighborhood-overfull` / `2411.01314`; `split graph` hits are all unrelated (sandpile, toughness, Erdős–Hajnal, domination polynomials, designs, graphons, etc.).
- **`tools/arxiv_fetch.py query 'all:"split graphs" AND (all:"chromatic index" OR all:"edge coloring" OR all:"edge-coloring")'`:** Confirms `2303.05723v2` (2024) and `2411.01314v1` (2024 / DAM 2026) only solve partial subclasses (`σ = 2` and a subclass of `σ = 3`).
- **`gh search code "edge coloring" "split graphs" "open"` & `google_search`:** Confirmed open in general as of 2026; note `arXiv:2611.32763` (Nov 25 2026, `PALOMAR-2026-12-03-000115`) solves the $\Delta > r(2\lfloor(n-1)/8\rfloor - 1)$ regime for all sufficiently large multigraphs (covering $\Delta \ge n/4$ for simple split graphs, NOT $\Delta < n/4$).
- **Uncovered scope:** Paywalled journals / non-English papers not indexed by Google/arXiv.
