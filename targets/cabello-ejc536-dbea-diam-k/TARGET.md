---
source: "Sergio Cabello and Primož Lukšič, 'The complexity of obtaining a distance-balanced graph', The Electronic Journal of Combinatorics 18 (2011), #P49, pp. 1–10 (doi:10.37236/536), Section 4 (Conclusions), Bullet 1 (p. 9)"
status: reported
owner: audit-1
updated: "2026-12-25T15:53:00Z"
doi: "10.37236/536"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p49"
license: "Diamond OA (The Electronic Journal of Combinatorics, author-retained copyright)"
identifiers:
  - doi:10.37236/536
---

# Complexity of Distance-Balanced Edge Addition (`DBEA`) for Constant Diameter $D \ge 3$

## Primary Metadata

- **Primary journal (final VoR, diamond OA):** *The Electronic Journal of Combinatorics* (*E-JC*), vol. **18** (2011), **#P49**, pp. 1–10 (PDF header: Submitted: Jul 20, 2010; Accepted: Feb 18, 2011; Published: Feb 28, 2011; no paywalled journal extension).
- **Title:** *The complexity of obtaining a distance-balanced graph*
- **Authors:** Sergio Cabello and Primož Lukšič (Faculty of Mathematics and Physics, University of Ljubljana, and Institute of Mathematics, Physics and Mechanics, Ljubljana, Slovenia)
- **Mathematics Subject Classification:** 05C12
- **DOI:** `10.37236/536` | **VoR:** `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p49` | **PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v18i1p49/pdf`
- **License:** Diamond OA (*E-JC*, author-retained copyright).

## Verbatim Definitions and Open Problem

From Cabello and Lukšič (*E-JC* **18**, 2011, #P49), Sections 1–2 (pp. 1–4):

- All graphs are finite, simple, unweighted, and connected. Let $d_G(u, v)$ denote the shortest-path distance between vertices $u$ and $v$ in $G$, and let $d_G(v) = \sum_{u \in V(G)} d_G(u, v)$.
- A connected graph $G$ is *distance-balanced* if for every edge $uv \in E(G)$,
  $$|\{x \in V(G) \mid d_G(x, u) < d_G(x, v)\}| = |\{x \in V(G) \mid d_G(x, v) < d_G(x, u)\}|.$$
  As recalled on p. 2 (citing Balakrishnan et al., 2009), a connected graph $G$ is distance-balanced if and only if it is *self-median*, meaning $d_G(v)$ is constant over all $v \in V(G)$.
- A connected graph $G$ is *strongly distance-balanced* if for every edge $uv \in E(G)$ and every integer $k$,
  $$|\{x \in V(G) \mid k = d_G(x, u) = d_G(x, v) - 1\}| = |\{x \in V(G) \mid k = d_G(x, v) = d_G(x, u) - 1\}|.$$
  As recalled on p. 2 (citing Kutnar et al., 2006), a connected graph $G$ is strongly distance-balanced if and only if it is *distance-degree regular* (DDR), meaning that for every integer $r$ there exists $d_r$ such that $|\{x \in V(G) \mid d_G(v, x) = r\}| = d_r$ for all $v \in V(G)$. Every strongly distance-balanced graph is distance-balanced.
- **Decision problems (p. 3):**

> `DBEA` (Distance-balanced edge addition)
> *Input:* Graph $G = (V, E)$ and an integer $k$.
> *Output:* Can we obtain a distance-balanced graph from $G$ by adding at most $k$ edges?
>
> `STRONG-DBEA`
> *Input:* Graph $G = (V, E)$ and an integer $k$.
> *Output:* Can we obtain a strongly distance-balanced graph from $G$ by adding at most $k$ edges?

- Cabello and Lukšič prove that both `DBEA` and `STRONG-DBEA` are solvable in polynomial time for graphs of diameter $2$ (Theorem 2.2, p. 4) and are NP-complete for graphs of diameter $3$ (Theorem 3.2 and Corollary 3.3, p. 8).

- **Section 4 (Conclusions), Bullet 1 (p. 9, verbatim):**

> We have shown that there is dichotomy for the problem DBEA: it is polynomially solvable for graphs of diameter 2 but NP-hard for graphs of diameter 3. It seems that our technique does not show that DBEA is NP-hard for other natural families of graphs or related problems. We pose the following questions:
>
> - Is DBEA NP-hard for graphs of diameter 4? More generally, we conjecture that, for every constant $k \neq 1, 2$, the problem DBEA is NP-hard for graphs of diameter $k$.

*(Note on diameter parameter notation and $k = 0$: To avoid colliding with the edge-addition budget and dominating-set bound $k$, we denote the fixed target diameter by $D$. Among finite connected graphs, diameter $0$ occurs only for the single-vertex graph $K_1$ and diameter $1$ occurs only for complete graphs $K_n$ with $n \ge 2$, both of which are trivially already strongly distance-balanced; diameter $2$ is in $\mathrm{P}$ by Theorem 2.2. Thus the nontrivial content of Section 4, Bullet 1 is every constant integer diameter $D \ge 3$.)*

## Verdict Summary

**`YES` (PROVED)** — Both `DBEA` and `STRONG-DBEA` are **NP-complete** for finite connected graphs of fixed constant diameter $D$, for **every** integer $D \ge 3$ (in particular, for diameter $D = 4$).

Specifically, for every fixed integer $D \ge 3$, we construct a polynomial-time many-one reduction from `Dom3` (Dominating Set on cubic graphs) to `DBEA` and `STRONG-DBEA` restricted to connected graphs of exact diameter $D$. Given a nontrivial `Dom3` instance $(G, k)$ with $n = |V(G)| \ge 6$ even and $2 \le k \le n/2$:

1. We build an even-order diameter-$3$ core $H^{\mathrm{even}}(G, k)$ on $N = 8n - 2k + 6$ vertices partitioned into equal halves $L^- \uplus L^+$ ($|L^-| = |L^+| = N/2$) with $V(G) \cup V(G') \subseteq L^-$ and $z \in L^+$, together with an explicit $(2n + 5)$-regular diameter-$2$ circulant $R(n, k)$ on $\mathbb{Z}_N$ partitioned by parity into equal halves where every vertex has a cross-parity neighbor.
2. We form the sign-split Hamming blow-up $\widetilde{\Gamma}_D(G, k)$ over the Hamming graph $Q = K_M^{\square(D - 1)}$ with $M = 2(n + k) + 2$, placing $H^{\mathrm{even}}(G, k)$ at $q_0 = (0, \dots, 0)$ and $R(n, k)$ at every $q \neq q_0$, with complete bipartite joins along $E(Q)$ between matching sign halves ($L_q^+ \leftrightarrow L_{q'}^+$ and $L_q^- \leftrightarrow L_{q'}^-$) and no inter-layer edges between opposite signs. The resulting graph has exact diameter $D$, order $M^{D - 1} N = \Theta(n^D)$, and edge count $\Theta(n^{D + 2})$ — strictly polynomial in $n$ for every fixed constant $D \ge 3$.
3. If $G$ has a dominating set of size at most $k$, adding $n + k$ edges inside $L_{q_0}$ makes $\widetilde{\Gamma}_D(G, k) + F^*$ **strongly distance-balanced** (DDR) of diameter $D$. Conversely, if adding any set $F$ of at most $n + k$ edges anywhere in $\widetilde{\Gamma}_D(G, k)$ produces a distance-balanced graph, a three-line **Shield Lemma** locks a distant vertex $w^* \in L_{q^*}^+$ at its original distance-sum $d^*$, forcing $F$ entirely into $\{q_0\} \times (\{z\} \cup V(G) \cup V(G'))$, where exact distance-sum counting recovers a dominating set of $G$ of size at most $k$.

Full proof in [PROOF.md](PROOF.md); exact pure-integer verification script in [verify.py](verify.py).

## Scope and Non-Claims

- This result resolves **Section 4, Bullet 1 (p. 9)** of Cabello and Lukšič (*E-JC* **18**, 2011, #P49) for every fixed constant integer diameter $D \ge 3$ (settling both the diameter-$4$ question and the general constant-diameter conjecture, for both `DBEA` and `STRONG-DBEA`).
- For diameter $D = 0$ ($K_1$) and diameter $D = 1$ ($K_n$, $n \ge 2$), every connected graph is already strongly distance-balanced, so `DBEA` and `STRONG-DBEA` are trivially decidable in $O(1)$ time (YES iff the budget is nonnegative); diameter $D = 2$ is solvable in polynomial time by Theorem 2.2.
- The construction size $M^{D - 1} N = \Theta(n^D)$ is polynomial in $n$ for every **fixed constant** $D \ge 3$ (matching the conjecture's exact quantifier *"for every constant $k \neq 1, 2$"*); we do not claim a polynomial-size reduction when $D$ grows with $n$.
- The other open questions in Section 4 of Cabello and Lukšič (p. 9) — Bullets 2–4 concerning trees, fixed-parameter tractability in the edge budget $k$, and edge-deletion / edge-editing variants — are outside the scope of this result and remain unaddressed here.
- This is an internally audited mathematical proof with exact pure-integer computational verification of the construction, distance formulas, Shield Lemma, and small-instance witnesses; it is not formalization in a proof assistant and not external peer review.
