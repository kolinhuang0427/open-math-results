# Disproof of Gitler–Valencia Conjectures `\ref{conje-prin}` and `\ref{consecuencia2}` (`math/0510387`)

**Targets:**
- **`Conjecture \ref{conje-prin}`** (`arXiv:math/0510387v1` L710–732, 2005-10-18; `v3` `BoundsII210610.tex` L2010–2025, 2013-08-30; *Bol. Soc. Mat. Mex.* (3) **16** (2010), 73–94, **21.2 yrs from v1**).
- **`Conjecture \ref{consecuencia2}`** (`arXiv:math/0510387v1` L735–744; `v3` `BoundsII210610.tex` L2139–2147; originally Valencia 2003 Ph.D. Thesis `Conjecture 3.2.12`, **23+ yrs**).

**Answer:** **FALSE — both conjectures are unconditionally DISPROVED** by an explicit, hand-checkable $11$-vertex connected $B$-graph $G$ (and its underlying $8$-hyperedge $4$-uniform simple hypergraph $\mathcal{H}$) with $\omega_e(G) = r = 4$ and $\sigma_v(G) = \sigma_v(\mathcal{H}) = \alpha(G) = \alpha(\mathcal{H}) = 3$, yielding
$$\omega_e(G)\,\sigma_v(G) = r\,\sigma_v(\mathcal{H}) = 4 \cdot 3 = 12 > 11 = |V|.$$
Disjoint unions $G^{\sqcup t}$ and $\mathcal{H}^{\sqcup t}$ ($t \ge 1$) yield infinite families of counterexamples with arbitrarily large gap $12t - 11t = t$. As a bonus remark, we also exhibit a $9$-vertex connected $B$-graph $G_9$ with $\omega_e(G_9) = \sigma_v(G_9) = \alpha(G_9) = 3$ (meeting $\omega_e \sigma_v = |V|$ with equality) for which **all $8$** maximum stable sets violate the *"Furthermore..."* disjoint-clique-cover clause of `\ref{conje-prin}`.

---

## Theorem 1 (11-Vertex Counterexample to Both Conjectures)

Let $V = \{0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10\}$ ($|V| = 11$). Define the $4$-uniform simple hypergraph $\mathcal{H} = (V, \mathcal{E})$ with the $8$ hyperedges:
$$\begin{aligned}
E_1 &= \{0, 5, 9, 10\}, & E_2 &= \{1, 3, 6, 8\}, & E_3 &= \{1, 3, 7, 8\}, & E_4 &= \{1, 4, 6, 8\}, \\
E_5 &= \{2, 3, 6, 10\}, & E_6 &= \{2, 3, 9, 10\}, & E_7 &= \{2, 4, 5, 9\}, & E_8 &= \{2, 5, 9, 10\}.
\end{aligned}$$
Let $G = (V, E)$ be the simple undirected $2$-section graph of $\mathcal{H}$: distinct $u, v \in V$ are adjacent in $G$ if and only if $\{u, v\} \subseteq E_i$ for some $i \in \{1, \dots, 8\}$. Explicitly, $G$ has the $29$ edges
$$\begin{aligned}
E(G) = \{&(0,5),(0,9),(0,10),\; (1,3),(1,4),(1,6),(1,7),(1,8),\\
&(2,3),(2,4),(2,5),(2,6),(2,9),(2,10),\; (3,6),(3,7),(3,8),(3,9),(3,10),\\
&(4,5),(4,6),(4,8),(4,9),\; (5,9),(5,10),\; (6,8),(6,10),\; (7,8),\; (9,10)\}.
\end{aligned}$$

Then:
1. $\mathcal{H}$ is a $4$-uniform simple hypergraph without isolated vertices, and $G$ is a simple, connected graph without isolated vertices.
2. $\omega_e(G) = 4$.
3. $\alpha(G) = \alpha(\mathcal{H}) = 3$.
4. $\sigma_v(G) = \sigma_v(\mathcal{H}) = 3 = \alpha(G) = \alpha(\mathcal{H})$, so $G$ is a $B$-graph.
5. $\omega_e(G)\,\sigma_v(G) = 4 \cdot 3 = 12 > 11 = |V(G)|$ and $4\,\sigma_v(\mathcal{H}) = 4 \cdot 3 = 12 > 11 = |V(\mathcal{H})|$, disproving both `Conjecture \ref{conje-prin}` (including its *"Furthermore..."* clause, since $3$ disjoint $K_4$'s would require $12 > 11$ vertices) and `Conjecture \ref{consecuencia2}`.

### Proof (Self-Contained, Hand-Checkable)

**1. Uniformity, no isolated vertices, and connectivity.**
Each $E_i$ has cardinality $4$, and they are pairwise distinct, so $\mathcal{H}$ is $4$-uniform and simple. The union $\bigcup_{i=1}^8 E_i = \{0, 1, \dots, 10\} = V$ contains every vertex, so neither $\mathcal{H}$ nor $G$ has isolated vertices. Moreover, $G$ is connected because $E_1$ covers $\{0, 5, 9, 10\}$, $E_8$ meets $E_1$ at $\{5, 9, 10\}$ and adds $2$, $E_5$ meets $E_8$ at $\{2, 10\}$ and adds $\{3, 6\}$, $E_2$ meets $E_5$ at $\{3, 6\}$ and adds $\{1, 8\}$, $E_3$ meets $E_2$ at $\{1, 3, 8\}$ and adds $7$, and $E_4$ meets $E_2$ at $\{1, 6, 8\}$ and adds $4$ (so $E_1 \cup E_8 \cup E_5 \cup E_2 \cup E_3 \cup E_4 = V$ is connected).

**2. $\omega_e(G) = 4$.**
By definition of $G$ as the $2$-section of $\mathcal{H}$, every edge $uv \in E(G)$ satisfies $\{u, v\} \subseteq E_i$ for some $i \in \{1, \dots, 8\}$, and $G[E_i] \cong K_4$. Hence $\omega_e(G) \ge 4$. On the other hand, vertex $0$ appears only in $E_1 = \{0, 5, 9, 10\}$, so $\deg_G(0) = 3$. Therefore the edge $(0, 5)$ cannot lie in any $K_5$ (every vertex of a $K_5$ has degree at least $4$), giving $\omega_e(G) \le 4$. Thus $\omega_e(G) = 4$.

**3. $\alpha(G) = \alpha(\mathcal{H}) \le 3$.**
By definition of stable set in $\mathcal{H}$ (`BoundsII210610.tex` L2115), a subset $M \subseteq V$ is stable in $\mathcal{H}$ iff no two vertices of $M$ lie in a common hyperedge $E_i$, iff $M$ is independent in $G$. Thus $G$ and $\mathcal{H}$ have the exact same family of stable sets (and hence the same $\alpha$ and $\sigma_v$).

Consider the partition of $V$ into three subsets:
$$Q_1 = \{0, 5, 9, 10\}, \qquad Q_2 = \{1, 3, 7, 8\}, \qquad T_3 = \{2, 4, 6\}.$$
Clearly $Q_1, Q_2, T_3$ are pairwise disjoint and $|Q_1| + |Q_2| + |T_3| = 4 + 4 + 3 = 11 = |V|$, so $V = Q_1 \sqcup Q_2 \sqcup T_3$. Each part is a clique in $G$:
- $Q_1 = E_1 \in \mathcal{E}$ is a $K_4$;
- $Q_2 = E_3 \in \mathcal{E}$ is a $K_4$;
- $T_3$ is a $K_3$ because $\{2, 4\} \subseteq E_7$, $\{2, 6\} \subseteq E_5$, and $\{4, 6\} \subseteq E_4$.

Any stable set $M \subseteq V$ contains at most one vertex from each clique, so $|M| \le 3$. Hence $\alpha(G) = \alpha(\mathcal{H}) \le 3$.

**4. $\sigma_v(G) = \sigma_v(\mathcal{H}) = \alpha(G) = \alpha(\mathcal{H}) = 3$.**
Consider the six $3$-element subsets of $V$:
$$\begin{aligned}
M_1 &= \{0, 1, 2\}, & M_2 &= \{0, 2, 8\}, & M_3 &= \{0, 3, 4\},\\
M_4 &= \{4, 7, 10\}, & M_5 &= \{5, 6, 7\}, & M_6 &= \{6, 7, 9\}.
\end{aligned}$$
We verify directly that each $M_j$ is a stable set of $G$ (none of its $3$ pairs belongs to $E(G)$):
- $M_1 = \{0, 1, 2\}$: $N_G(0) = \{5, 9, 10\}$ misses $1, 2$; $N_G(1) = \{3, 4, 6, 7, 8\}$ misses $2$.
- $M_2 = \{0, 2, 8\}$: $N_G(0) = \{5, 9, 10\}$ misses $2, 8$; $N_G(2) = \{3, 4, 5, 6, 9, 10\}$ misses $8$.
- $M_3 = \{0, 3, 4\}$: $N_G(0) = \{5, 9, 10\}$ misses $3, 4$; $N_G(3) = \{1, 2, 6, 7, 8, 9, 10\}$ misses $4$.
- $M_4 = \{4, 7, 10\}$: $N_G(7) = \{1, 3, 8\}$ misses $4, 10$; $N_G(4) = \{1, 2, 5, 6, 8, 9\}$ misses $10$.
- $M_5 = \{5, 6, 7\}$: $N_G(7) = \{1, 3, 8\}$ misses $5, 6$; $N_G(5) = \{0, 2, 4, 9, 10\}$ misses $6$.
- $M_6 = \{6, 7, 9\}$: $N_G(7) = \{1, 3, 8\}$ misses $6, 9$; $N_G(9) = \{0, 2, 3, 4, 5, 10\}$ misses $6$.

*(Equivalently, $|M_j \cap E_i| \le 1$ for every $1 \le j \le 6$ and $1 \le i \le 8$; checked in `verify.py`.)*

Since $\alpha(G) \le 3$, the existence of $M_1$ forces $\alpha(G) = \alpha(\mathcal{H}) = 3$, and every $M_j$ is a maximum (hence maximal) stable set of size $3$. Finally,
$$\bigcup_{j=1}^6 M_j = \{0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10\} = V,$$
so every vertex of $G$ (and $\mathcal{H}$) belongs to a maximal stable set of size $3$. Since $\sigma_v \le \alpha = 3$, we conclude $\sigma_v(G) = \sigma_v(\mathcal{H}) = \alpha(G) = \alpha(\mathcal{H}) = 3$. In particular, $G$ is a connected $B$-graph without isolated vertices.

**5. Refutation.**
For $G$: $\omega_e(G)\,\sigma_v(G) = 4 \cdot 3 = 12 > 11 = |V(G)|$. For $\mathcal{H}$: $r\,\sigma_v(\mathcal{H}) = 4 \cdot 3 = 12 > 11 = |V(\mathcal{H})|$. $\square$

---

## Corollary (Infinite Families with Arbitrarily Large Gap)

For every integer $t \ge 1$, let $G^{\sqcup t}$ (resp. $\mathcal{H}^{\sqcup t}$) be the disjoint union of $t$ copies of $G$ (resp. $\mathcal{H}$) from Theorem 1. Then:
- $|V(G^{\sqcup t})| = |V(\mathcal{H}^{\sqcup t})| = 11t$, and there are no isolated vertices;
- $\mathcal{H}^{\sqcup t}$ is $4$-uniform and simple, and every edge of $G^{\sqcup t}$ lies inside a single copy of $G$, so $\omega_e(G^{\sqcup t}) = \omega_e(G) = 4$;
- A subset of $V(G^{\sqcup t})$ is a (maximal) stable set iff its intersection with each copy is a (maximal) stable set, so $\alpha(G^{\sqcup t}) = \alpha(\mathcal{H}^{\sqcup t}) = 3t$ and $\sigma_v(G^{\sqcup t}) = \sigma_v(\mathcal{H}^{\sqcup t}) = 3t$ (each vertex lies in a $3$-stable set in its own copy union any $3$-stable set from each of the other $t - 1$ copies).

Therefore $G^{\sqcup t}$ is a $B$-graph without isolated vertices satisfying
$$\omega_e(G^{\sqcup t})\,\sigma_v(G^{\sqcup t}) = 4 \cdot 3t = 12t = |V(G^{\sqcup t})| + t > |V(G^{\sqcup t})|,$$
and $\mathcal{H}^{\sqcup t}$ is a $4$-uniform hypergraph without isolated vertices with $\sigma_v(\mathcal{H}^{\sqcup t}) = \alpha(\mathcal{H}^{\sqcup t}) = 3t$ satisfying
$$4\,\sigma_v(\mathcal{H}^{\sqcup t}) = 12t = |V(\mathcal{H}^{\sqcup t})| + t > |V(\mathcal{H}^{\sqcup t})|.$$

---

## Remark (Even at Equality $\omega_e \sigma_v = |V|$, the "Furthermore" Clause Fails)

The $9$-vertex connected graph $G_9$ on $\{0, \dots, 8\}$ with the $18$ edges
$$\{(0,3),(0,4),(0,8),(1,4),(1,5),(1,7),(1,8),(2,5),(2,6),(3,6),(3,7),(3,8),(4,8),(5,6),(5,7),(5,8),(6,7),(6,8)\}$$
satisfies $\omega_e(G_9) = 3$, $\alpha(G_9) = \sigma_v(G_9) = 3$ (so $G_9$ is a connected $B$-graph meeting $\omega_e \sigma_v = 9 = |V(G_9)|$ with equality), yet **all $8$** maximum stable sets fail to admit $3$ vertex-disjoint triangles $A_1, A_2, A_3$ with $|M \cap A_j| = 1$ (verified exhaustively in `verify.py`).

---

## Computational Verification (`verify.py`)

`targets/gitler-valencia-0510387-bgraph-conjecture/verify.py` (pure stdlib, zero float/complex/`ast.Div`/`ast.Pow`/`pow`, with AST self-audit) independently checks:
1. Theorem 1 ($\mathcal{H}$ and $G$): uniformity, no isolated vertices, connectivity, exact 29-edge equality with $G(\mathcal{H})$, $\omega_e(G) = 4$ (all 29 edges in $K_4$, $(0,5)$ in no $K_5$), 3-clique partition $Q_1 \sqcup Q_2 \sqcup T_3$, exhaustive check of all $\binom{11}{3} = 165$ triples (9 stable sets) and all $\binom{11}{4} = 330$ quadruples (0 stable sets), explicit 6-triple cover, and $12 > 11$.
2. Corollary: explicit verification of $G^{\sqcup t}, \mathcal{H}^{\sqcup t}$ for $t = 2$ ($22$ vertices, $24 > 22$) and $t = 3$ ($33$ vertices, $36 > 33$).
3. Remark: exhaustive verification of $G_9$ ($\omega_e = \alpha = \sigma_v = 3$, all $8/8$ maximum stable sets failing the disjoint-triangle cover clause).
4. Sanity positive controls: $K_4$ ($4 \cdot 1 = 4 \le 4$) and $K_4^{\sqcup 2}$ ($4 \cdot 2 = 8 \le 8$).
