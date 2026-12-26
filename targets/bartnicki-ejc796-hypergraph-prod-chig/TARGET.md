---
status: reported
owner: scout-1
outcome: disproved
source: "T. Bartnicki, B. Brešar, J. Grytczuk, M. Kovše, Z. Miechowicz, I. Peterin, Game Chromatic Number of Cartesian Product Graphs, The Electronic Journal of Combinatorics, Vol. 15 (2008), #R72, 13 pp."
doi: "10.37236/796"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v15i1r72"
vor_pdf_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/download/v15i1r72/pdf"
license: "Diamond OA (The Electronic Journal of Combinatorics; pre-CC legacy volume, no CC license tag in OJS metadata)"
updated: 2026-12-26T04:45:49Z
identifiers:
  - "doi:10.37236/796"
  - "zbl:1178.05039"
  - "eudml:117251"
  - "emis:6806"
---

# Disproof of $\chi_g(G \times H) \le \min\{\chi_g(G), \chi_g(H)\}$ for Hypergraphs (Bartnicki et al., *E-JC* 15, 2008, #R72)

## Source Problem (Verbatim)

From Section 4, item 3, p. 12 of the published VoR PDF ([*Electron. J. Combin.* **15** (2008), #R72, 13 pp.](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v15i1r72), PDF [`/download/v15i1r72/pdf`](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v15i1r72/pdf), `146,973` B, SHA-256 `121b31eec6f0e260e8dd93f844f989c70a5f4e50a8ceaf76cd9d4ddc2fb77079`; `Submitted: Apr 9, 2007; Accepted: May 5, 2008; Published: May 12, 2008`; `doi:10.37236/796`, `zbl:1178.05039`):

> **Question 5.** Is it true that $\chi_g(G \times H) \le \min\{\chi_g(G), \chi_g(H)\}$ for arbitrary hypergraphs $G$ and $H$?

## Key Definitions (from Section 4, items 2–3, pp. 11–12)

- The *product* $G \times H$ of hypergraphs $G$ and $H$ has vertex set $V(G) \times V(H)$ and hyperedge set $\{X \times Y : X \in E(G),\; Y \in E(H)\}$.
- In the *hypergraph coloring game* on a hypergraph $F$ with $k$ colors, Alice and Bob alternate coloring an uncolored vertex of $F$ (Alice moves first), and creating a monochromatic hyperedge of $F$ is forbidden for either player. Alice wins if all vertices of $F$ are colored; Bob wins if some uncolored vertex has no legal color remaining. The *game chromatic number* $\chi_g(F)$ is the smallest $k$ for which Alice has a winning strategy.

## Main Result

**Answer: NO.** Let $G = (V, E)$ be the simple $3$-uniform hypergraph on $V = \{0, 1, 2, 3, 4, 5\}$ with $7$ edges
$$E = \bigl\{\{1,2,4\},\; \{0,1,3\},\; \{1,2,3\},\; \{1,3,4\},\; \{3,4,5\},\; \{0,2,4\},\; \{2,3,5\}\bigr\},$$
and let $H = K_{100}$ (viewed as a simple $2$-uniform hypergraph on $100$ vertices with $4950$ edges). Then:
$$\chi_g(G) = 2, \qquad \chi_g(K_{100}) = 100, \qquad \chi_g(G \times K_{100}) \ge 3 > 2 = \min\{\chi_g(G), \chi_g(K_{100})\}.$$

The full proof is in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md):
- **Lemma 1:** $\chi_g(G) = 2$, via an explicit $35$-state winning strategy `STRAT_A` for Alice verified exhaustively against all legal replies by Bob.
- **Lemma 2:** $\chi_g(K_{100}) = 100$.
- **Lemma 3:** In the auxiliary $2$-color game $\Gamma^*(G)$ where Bob moves first, Alice may pass or play legally without creating a monochromatic edge, and Bob may never create a monochromatic edge, Bob has an explicit $39$-state winning strategy `STRAT_B` forcing a stuck uncolored vertex in at most $4$ moves by Bob.
- **Theorem 4:** Bob wins the $2$-color game on $G \times K_{100}$ (Alice moving first) by running Lemma 3 sequentially on fresh completely uncolored fibers $V \times \{r_p^*\}$, monotonically growing the set $S \subseteq E \times \{0, 1\}$ of burned (edge, color) pairs; since $|S| \le 14$, at most $1 + 6 \cdot 14 = 85 < 100$ rows are ever non-empty before phase $15$ begins, guaranteeing a stuck vertex with both colors forbidden in $G \times K_{100}$.

## Verification

Run `.venv/bin/python -B -W error -u targets/bartnicki-ejc796-hypergraph-prod-chig/verify.py` (imports strictly `ast` and `sys`; zero floating-point, division, modulo, shift, or bitwise operations; performs an AST self-audit and exhaustively verifies `STRAT_A`, `STRAT_B`, the structural properties of $G$ and $K_{100}$, and the row-availability bound $85 < 100$).

## Scope and Non-Claims

- We refute Question 5 under the paper's exact definitions (Section 4, items 2–3, pp. 11–12: Alice moves first, creating a monochromatic edge is forbidden for either player, $E(G \times H) = \{X \times Y : X \in E(G), Y \in E(H)\}$).
- We do **not** determine the exact value of $\chi_g(G \times K_{100})$ (only $\chi_g(G \times K_{100}) \ge 3$), nor whether $G$ or $N = 100$ is minimal.
- We do **not** claim a counterexample when both factors are ordinary graphs ($2$-uniform hypergraphs), when both factors have the same uniformity, or when Bob moves first on $G$ (indeed, $\chi_g(G) = 2$ uses Alice moving first).
- We do **not** address Questions 1–4 of the paper.
- This is a self-contained disproof with exhaustive pure-integer verification of both finite strategy maps, not external peer review and not formalized in Lean 4.
