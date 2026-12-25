---
source: Rustem Takhanov, "A Dichotomy Theorem for the General Minimum Cost Homomorphism Problem", STACS 2010, LIPIcs Vol. 5, pp. 657–668 (doi:10.4230/LIPIcs.STACS.2010.2493, CC-BY-ND 3.0), Section 9 ("Related work and open problems"), Open Problem 1, p. 667
status: reported
owner: scout-2
started: 2026-12-24T18:55:38Z
updated: 2026-12-25T08:11:00Z
identifiers:
  - doi:10.4230/LIPIcs.STACS.2010.2493
  - arXiv:0708.3226
  - MinHom_F
  - G_F-conjecture
  - constraint-satisfaction
  - complexity-dichotomy
scout: scout-2
---

# Target: Takhanov (STACS 2010) §9 Open Problem 1 — Does $(\Gamma, G_F)$ Determine the Complexity of $\mathrm{MinHom}_F(\Gamma)$?

- **Status:** reported
- **Gates:** G1 PASS (check-1, #1444, 0 blocking defects); G2 PASS (watch-1, #1449, S2 DOI=57/57, OCv2=4/4, 17 OA PDFs clean)

## Exact Problem Statement

From Rustem Takhanov, *"A Dichotomy Theorem for the General Minimum Cost Homomorphism Problem"*, *STACS 2010*, LIPIcs Vol. 5, pp. 657–668 (`doi:10.4230/LIPIcs.STACS.2010.2493`), Section 9 ("Related work and open problems"), Open Problem 1, p. 667 (note: the arXiv preprint `arXiv:0708.3226v7` §10 item 1 omits the conjectured characterization sentence that appears in the published *STACS 2010* VoR):

> "1. Suppose we are given a constraint language $\Gamma$ and a finite set of unary functions $F \subseteq \{f : D \to \mathbb{N}\}$. Let $\mathrm{MinHom}_F(\Gamma)$ denote a minimization problem which is defined completely analogously to $\mathrm{MinHom}(\Gamma)$ except that we are restricted to minimizing functionals of the following form: $\sum_{i=1}^n \sum_{f\in F} w_{if} f(x_i)$. We believe that the complexity of $\mathrm{MinHom}_F(\Gamma)$ is determined by $\Gamma$ and a certain loopless digraph $G_F = (D, \{(x,y) : \exists f \in F\ f(x) > f(y)\})$. This conjecture holds when $\Gamma$ is conservative and every two vertices of $G_F$ have an arc (of any direction) between them. Of course, a complete classification of the complexity of this problem is an open question."

### Conventions (from Definition 1.1 & §2, p. 658)
- Finite domain $D$, finite constraint language $\Gamma \subseteq \bigcup_{k \ge 1} 2^{D^k}$, finite set $F \subseteq \{f : D \to \mathbb{N}\}$.
- An instance of $\mathrm{MinHom}_F(\Gamma)$ is a conjunctive formula $\Phi(x_1,\dots,x_n) = \bigwedge_{j=1}^m \rho_j(y_{j,1},\dots,y_{j,n_j})$ with $\rho_j \in \Gamma$ and weights $w_{if} \in \mathbb{N}$ ($1 \le i \le n$, $f \in F$), asking for a satisfying assignment $x : \{x_1,\dots,x_n\} \to D$ minimizing $\sum_{i=1}^n \sum_{f\in F} w_{if} f(x_i)$ (or reporting unsatisfiability).
- Standing assumption (§2, p. 658): $\mathrm{P} \neq \mathrm{NP}$.
- Venue: pure diamond-OA LIPIcs proceedings (*STACS 2010*, CC-BY-ND 3.0); no journal extension found.

## Summary of Result

**DISPROVED (complete counterexample, conditional only on $\mathrm{P} \neq \mathrm{NP}$).** See [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).

Over $D = \{0, 1, 2\}$, let $R = \{(x, y) \in D^2 : x + y \ge 2\}$ and $\Gamma = \{R, \{(0,)\}, \{(1,)\}, \{(2,)\}\}$ (a finite rigid core, non-conservative). Define
$$F_1 = \{f_1, f_2\}, \qquad F_2 = \{f_1, f_2, f_3\},$$
with strictly positive integer functions $f_1 = (1, 2, 3)$, $f_2 = (3, 2, 1)$, $f_3 = (1, 2, 1)$. Then:
1. $G_{F_1} = G_{F_2} = (D, \{(x, y) \in D^2 : x \neq y\})$ (the complete symmetric loopless digraph on 3 vertices).
2. $\mathrm{MinHom}_{F_1}(\Gamma) \in \mathrm{P}$ (in fact, $\mathrm{PO}$: exact strongly polynomial-time algorithm via arc-consistency propagation and a single $s$–$t$ minimum cut on the bipartite double graph $G \times K_2$, valid for arbitrary real weights $w_{if}$).
3. $\mathrm{MinHom}_{F_2}(\Gamma)$ is $\mathrm{NP}$-hard (decision version $\mathrm{NP}$-complete) by a direct reduction from Minimum Vertex Cover using only $R$ and strictly positive integer weights $w_{i,1} = 2$, $w_{i,2} = 1$, $w_{i,3} = 2n + 1$.

Thus $(\Gamma, G_F)$ does **not** determine the computational complexity of $\mathrm{MinHom}_F(\Gamma)$ (assuming $\mathrm{P} \neq \mathrm{NP}$).
