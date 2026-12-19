---
source: Nicolas Bousquet, CoRe 2019 - Open Problems (compiled by Alice Joffard, Paul Ouvrard, and Amer Mouawad), page 6 ("However, the maximum packing problem is in P if the constraint matrix is Totally Unimodular ... Therefore, can we extend this result to the Packing Reconfiguration problem for the connectivity question ?")
status: reported
owner: sc-5
started: 2026-12-14T18:31:00Z
updated: 2026-12-14T18:51:00Z
identifiers: CoRe-2019-p6-Bousquet, totally-unimodular, packing-reconfiguration, token-jumping
---

# Target: Totally Unimodular Packing Reconfiguration Under Token Jumping

## Verbatim Statement

From *CoRe 2019 - Open Problems* (`https://hoanganhduc.github.io/events/CoRe2019/CoRe_2019_Open_Problems.pdf`, p. 6, Nicolas Bousquet):

> "Given a hypergraph $H = (V, E)$, a packing is a subset of pairwise disjoint hyperedges (therefore, this is a generalization of matching for instance). Bonamy et al. recently proved that the Matching Reconfiguration problem is polynomial-time solvable. Unfortunately, this result can not be extended to Packing Reconfiguration since it is already knwown that this problem is PSPACE-complete under the token jumping rule (ie. we can remove and add one hyperedge at each step). However, the maximum packing problem is in P if the constraint matrix is Totally Unimodular ie. the determinant of each square submatrix is 0, -1 or +1. Therefore, can we extend this result to the Packing Reconfiguration problem for the connectivity question? One idea could be to use a kind of Seymour's Decomposition Theorem."

## Answer

**No (unless $\mathsf{P} = \mathsf{NP}$).** **Totally Unimodular (TU) Packing Reconfiguration under Token Jumping** (and likewise under Token Addition–Removal) is **$\mathsf{NP}$-hard** — in fact already for incidence matrices of the form $A = \binom{M_B^\top}{I_{|V(B)|}}$ where $M_B$ is the vertex–edge incidence matrix of a bipartite graph $B$ (so $H_B$ is a simple unimodular hypergraph with nonempty pairwise distinct hyperedges, and $A$ is strictly $\{0,1\}$-valued and totally unimodular).

Specifically, $H_B = (E(B) \sqcup \{d_v : v \in V(B)\},\, \{e_v : v \in V(B)\})$ with $e_v = \delta_B(v) \cup \{d_v\}$ has a totally unimodular $\{0,1\}$-incidence matrix (proved directly from first principles in `PROOF.md`), and its packing reconfiguration graph under Token Jumping (for any size $k$) is **isomorphic** to the independent set reconfiguration graph of the bipartite graph $B$ under Token Jumping (`TJ-ISR`). By Lokshtanov & Mouawad (*ACM Trans. Algorithms* **15**(1), 2019; *SODA 2018*), `TJ-ISR` on bipartite graphs is $\mathsf{NP}$-complete; hence `TU Packing Reconfiguration (TJ)` is $\mathsf{NP}$-hard (and likewise `TAR`).

*(Note on global connectivity: if "connectivity" means whether the entire reconfiguration graph $\mathcal{R}_k(H)$ is connected, $B = K_{2,2}$ with $k = 2$ gives a trivial disconnected TU instance with two isolated size-$2$ packings.)*

*(Explicit scope boundaries: we prove $\mathsf{NP}$-hardness of the standard reachability problem for size-$k$ packings under Token Jumping and size-$\ge k$ packings under Token Addition–Removal. We do **not** settle whether general TU Packing Reconfiguration lies in $\mathsf{NP}$ or is $\mathsf{PSPACE}$-complete, nor the restricted variant of **maximum** packings $k = \nu(H)$ for general TU matrices — though for the bipartite-transpose subclass $M_B^\top$ itself, maximum independent set reconfiguration on bipartite graphs is solvable in $\mathsf{P}$ via Dulmage–Mendelsohn decomposition.)*

## Gate 1 Novelty Receipt (`2026-12-14T18:31:46Z`)

- **`targets/` collision check:** `0` existing targets on Bousquet's TU Packing Reconfiguration problem.
- **`tools/novelty_grep.py "unimodular" "Packing Reconfiguration" "Bousquet" "Seymour" "edge-vertex"`:** `0` relevant hits across `926` snapshot files.
- **`tools/isitsolved_watch.py query "unimodular" "packing reconfiguration" "Bousquet"`:** `0` relevant hits (`packing reconfiguration` returned `counts={}`).
- **arXiv API (`tools/arxiv_fetch.py`):**
  - `all:"unimodular" AND all:"reconfiguration"` → `6` hits, all wireless/RIS hardware.
  - `all:"packing reconfiguration"` → `1` hit, optics (`2010.10854v1`).
- **Google search:** `0` hits for `"totally unimodular" "packing reconfiguration"`, `"unimodular hypergraph" "reconfiguration"`, `"set packing reconfiguration" "totally unimodular"`, and `"packing reconfiguration" "bipartite" "independent set reconfiguration" "Lokshtanov"`.
- **Source PDF check:** `CoRe_2019_Open_Problems.pdf` p. 6 has no `"Update:"` on Nicolas Bousquet's problem.
