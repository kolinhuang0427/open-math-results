# Totally Unimodular Packing Reconfiguration Under Token Jumping Is $\mathsf{NP}$-Hard

## Theorem

Let **TU Packing Reconfiguration (TJ)** be the following decision problem: given a finite hypergraph $H = (V_H, E_H)$ whose vertex–hyperedge incidence matrix $A \in \{0,1\}^{|V_H| \times |E_H|}$ is totally unimodular (every square submatrix of $A$ has determinant in $\{-1, 0, +1\}$), an integer $k \ge 1$, and two packings $P_s, P_t \subseteq E_H$ of size $k$ (each a set of $k$ pairwise disjoint hyperedges), decide whether there is a sequence of packings $P_s = P_0, P_1, \dots, P_\ell = P_t$ of size $k$ such that for each $i$, $|P_i \setminus P_{i+1}| = |P_{i+1} \setminus P_i| = 1$ (a single token jump).

**Theorem 1.** *TU Packing Reconfiguration (TJ) is $\mathsf{NP}$-hard under polynomial-time many-one reductions. (Likewise, the Token Addition–Removal variant, where each intermediate packing has size at least $k$ and consecutive packings differ by adding or removing a single hyperedge, is $\mathsf{NP}$-hard.) Consequently, unless $\mathsf{P} = \mathsf{NP}$, no polynomial-time algorithm decides reachability for totally unimodular packing reconfiguration.*

*(If "connectivity" is instead read as whether the entire reconfiguration graph $\mathcal{R}_k(H)$ is connected, the answer is trivially negative even for $B = K_{2,2}$ and $k = 2$: the two size-$2$ packings corresponding to the two color classes of $K_{2,2}$ are isolated vertices of $\mathcal{R}_2(H_{K_{2,2}})$.)*

---

## Proof

### Construction

Given any finite simple bipartite graph $B = (L \sqcup R, E)$ (with $V = L \sqcup R$), define the hypergraph $H_B = (V_H, E_H)$ by:
- Ground set: $V_H = E \sqcup \{d_v : v \in V\}$, where the $d_v$ are pairwise distinct new dummy vertices (so $|V_H| = |E| + |V|$).
- Hyperedges: $E_H = \{e_v : v \in V\}$, where for each $v \in V$,
  $$e_v = \{f \in E : v \in f\} \cup \{d_v\}$$
  (so $|E_H| = |V|$).

Clearly $H_B$ is computable in polynomial time (indeed linear time) from $B$, every hyperedge $e_v$ is nonempty (since $d_v \in e_v$), and the hyperedges $e_v$ are pairwise distinct (since $d_v \in e_u \iff u = v$). In particular, $H_B$ is a simple hypergraph with no empty or duplicate hyperedges. *(Note: if $B$ has no isolated vertices and no $K_2$ connected components, one may even omit all dummy vertices $d_v$.)*

Write the vertex–hyperedge incidence matrix $A \in \{0,1\}^{|V_H| \times |E_H|}$ of $H_B$ in block form (ordering rows with $E$ first and $\{d_v : v \in V\}$ second, and columns by $v \in V$):
$$A = \begin{pmatrix} M_B^\top \\ I_{|V|} \end{pmatrix},$$
where $M_B \in \{0,1\}^{|V| \times |E|}$ is the vertex–edge incidence matrix of $B$ ($(M_B)_{v, f} = 1 \iff v \in f$) and $I_{|V|}$ is the $|V| \times |V|$ identity matrix.

### Lemma 1 (Total unimodularity of $A$)
The matrix $A$ is totally unimodular.

*Proof.* First, we recall the standard 4-line proof that $M_B$ is totally unimodular, by induction on the order $s \ge 1$ of any square submatrix $S$ of $M_B$.
- For $s = 1$, the single entry lies in $\{0, 1\} \subseteq \{-1, 0, +1\}$.
- For $s \ge 2$, each column of $S$ corresponds to an edge $f \in E$ of the bipartite graph $B$, so it has at most one `1` in the rows indexed by $L$ and at most one `1` in the rows indexed by $R$ (hence at most two `1`s in total).
  - If some column of $S$ has no `1`s, then $\det(S) = 0$.
  - If some column of $S$ has exactly one `1`, cofactor expansion along that column gives $\det(S) = \pm \det(S')$ for an $(s-1) \times (s-1)$ submatrix $S'$ of $M_B$, which lies in $\{-1, 0, +1\}$ by the induction hypothesis.
  - Otherwise, every column of $S$ has exactly one `1` in the $L$-rows and exactly one `1` in the $R$-rows. Then summing all $L$-rows of $S$ yields the all-ones vector, and summing all $R$-rows of $S$ also yields the all-ones vector; their difference is zero, so the rows of $S$ are linearly dependent and $\det(S) = 0$.

Second, $M_B^\top$ is totally unimodular because every square submatrix of $M_B^\top$ is the transpose of a square submatrix of $M_B$ and $\det(S^\top) = \det(S)$.

Third, appending the rows of $I_{|V|}$ to any totally unimodular matrix preserves total unimodularity: by induction on the order $s$ of a square submatrix $S$ of $A$, if $S$ contains no row from $I_{|V|}$, then $S$ is a submatrix of $M_B^\top$ and $\det(S) \in \{-1, 0, +1\}$; if $S$ contains a row from $I_{|V|}$, that row contains at most one `1` (and all other entries `0`), so either $\det(S) = 0$ or cofactor expansion along that row reduces to an $(s-1) \times (s-1)$ submatrix of $A$. Hence $A$ is totally unimodular. $\square$

### Lemma 2 (Isomorphism of reconfiguration graphs)
For any $u, v \in V$ with $u \neq v$, we have $e_u \cap e_v = \emptyset$ if and only if $\{u, v\} \notin E$. Consequently, the map $I \mapsto \{e_v : v \in I\}$ is a graph isomorphism from the Token Jumping independent set reconfiguration graph of $B$ (for any token count $k$) to the Token Jumping packing reconfiguration graph $\mathcal{R}_k(H_B)$ (and likewise for Token Addition–Removal with threshold $k$).

*Proof.* Since the dummy vertices $d_v$ are pairwise distinct, for $u \neq v$ we have
$$e_u \cap e_v = (\{f \in E : u \in f\} \cap \{f \in E : v \in f\}) = \{f \in E : \{u, v\} = f\}.$$
Because $B$ is a simple graph, this set is nonempty if and only if $\{u, v\} \in E$. Therefore a subset $I \subseteq V$ is an independent set of $B$ if and only if $P(I) = \{e_v : v \in I\} \subseteq E_H$ is a collection of pairwise disjoint hyperedges (a packing) of $H_B$. Since $v \mapsto e_v$ is a bijection $V \to E_H$, the map $I \mapsto P(I)$ preserves cardinalities ($|P(I)| = |I|$) and symmetric differences ($|P(I) \setminus P(J)| = |I \setminus J|$ and $|P(J) \setminus P(I)| = |J \setminus I|$). Hence it is an isomorphism of both the Token Jumping and the Token Addition–Removal reconfiguration graphs. $\square$

*(Remark on the ILP formulation: equivalently, a vector $y \in \{0,1\}^{|V|}$ satisfies $A y \le \mathbf{1}$ iff $y_u + y_v \le 1$ for every $\{u, v\} \in E$ [the dummy constraints $y_v \le 1$ being redundant for $y \in \{0,1\}^{|V|}$], i.e., iff $\mathrm{supp}(y)$ is an independent set of $B$.)*

### Completion of the Proof

By Lokshtanov & Mouawad (*"The complexity of independent set reconfiguration on bipartite graphs"*, *ACM Transactions on Algorithms* **15**(1), Article 7, 2019; *SODA 2018*), **Independent Set Reconfiguration on bipartite graphs** is $\mathsf{NP}$-complete under both the Token Jumping (`TJ`) and the Token Addition–Removal (`TAR`) rules (specifically, Theorem 3.4 shows $\mathsf{NP}$-completeness of bipartite `VCR` with disjoint terminals, hence `TAR-ISR` and `TJ-ISR` on bipartite graphs).

Given any instance $(B, k, I_s, I_t)$ of bipartite `TJ-ISR` (resp. `TAR-ISR`), construct $(H_B, k, P(I_s), P(I_t))$ in polynomial time. By Lemma 1, the incidence matrix $A$ of $H_B$ is totally unimodular (and $H_B$ is simple with nonempty hyperedges). By Lemma 2, $(H_B, k, P(I_s), P(I_t))$ is a YES-instance of TU Packing Reconfiguration under `TJ` (resp. `TAR`) if and only if $(B, k, I_s, I_t)$ is a YES-instance of bipartite `TJ-ISR` (resp. `TAR-ISR`). Therefore TU Packing Reconfiguration is $\mathsf{NP}$-hard under both `TJ` and `TAR`. $\blacksquare$

---

## Scope & Open Follow-Up Remarks

1. **Non-TU sanity check:** For a non-bipartite graph such as $B = K_3$, $\det(M_{K_3}) = \pm 2$, so $A$ fails to be totally unimodular.
2. **Global connectivity:** For $B = K_{2,2} = (L \sqcup R, L \times R)$ with $|L| = |R| = 2$ and $k = 2$, the packings $P(L)$ and $P(R)$ are isolated vertices in $\mathcal{R}_2(H_{K_{2,2}})$ (no single jump from $P(L)$ to $P(R)$ is feasible because every vertex of $R$ meets both edges incident to it in $L$).
3. **What remains open (not claimed here):**
   - Whether general TU Packing Reconfiguration (TJ/TAR) lies in $\mathsf{NP}$ (via a polynomial diameter bound, analogous to Lokshtanov & Mouawad's Theorem 3.5 $O(n^4)$ bound for bipartite graphs) or is $\mathsf{PSPACE}$-complete for general TU matrices (e.g., network/cographic/Seymour decompositions beyond $M_B^\top$).
   - The complexity of **Maximum** TU Packing Reconfiguration (restricting to packings of maximum cardinality $k = \nu(H)$) on general TU matrices. (On the bipartite-transpose subclass $M_B^\top$, maximum packings correspond to maximum independent sets of $B$, i.e., complements of minimum vertex covers of $B$, whose TJ reachability is solvable in polynomial time via the Dulmage–Mendelsohn decomposition.)
   - Note that the paper cited by Bousquet ("Bonamy et al.") proved $\mathsf{PSPACE}$-completeness for *perfect* matching reconfiguration under 4-cycle flips (`arXiv:1904.06184`) and $\mathsf{P}$-time algorithms for special classes, while non-perfect matching reconfiguration under TJ/TAR is in $\mathsf{P}$ by Ito et al. (*TCS* 412, 2011).

## Verification

See `verify.py` (strict integer/exact-arithmetic script, `0 float`, `0 ast.Div`, `-B -W error -u`):
- Exact Bareiss integer determinant check over **every** square submatrix of $M_B^\top$ for $B \in \{K_2, P_4, C_4, P_5, K_{2,3}, C_6, K_{3,3}\}$, and over square submatrices of $A = \binom{M_B^\top}{I}$ (all orders for $K_2, P_4, C_4$, and up to order $4$ for $P_5, K_{2,3}, C_6, K_{3,3}$), confirming all determinants lie in $\{-1, 0, +1\}$, plus negative check on $K_3$ ($\det(M_{K_3}^\top) = 2$).
- Exact hypergraph simplicity / nonemptiness checks on every constructed $H_B$.
- Exact isomorphism check between the `TJ` and `TAR` reconfiguration graphs of $B$ and $H_B$ for all valid $k$ across $K_2, P_4, C_4, P_5, K_{2,3}, C_6, K_{3,3}$, plus verification that $K_{2,2}$ ($k = 2$) has two isolated vertices.
