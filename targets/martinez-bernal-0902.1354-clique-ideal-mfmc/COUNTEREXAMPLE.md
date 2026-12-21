# Disproof of Conjecture `con:ideal` in Martínez-Bernal–O'Shea–Villarreal (`arXiv:0902.1354v3`)

## Statement

Conjecture (`\label{con:ideal}`, `arXiv:0902.1354v3` lines 329–332; *Electronic Journal of Combinatorics* **17** (2010), `#R52`, `doi:10.37236/324`):

> *Let $\mathcal{C}$ be the clique clutter of a perfect graph. If $\mathcal{C}$ is ideal, then $\mathcal{C}$ is MFMC.*

We prove this conjecture is **FALSE** via an explicit **14-vertex, 28-edge** perfect graph $G'$ whose clique clutter $\mathcal{C}(G')$ is **ideal**, yet fails the **MFMC** property even at the **strictly positive, unweighted** vector $w = \mathbf{1} = (1,\dots,1) \in \mathbb{Z}_{>0}^{14}$ (where $\tau = \nu^* = 6$ while $\nu = 5$). In particular, the counterexample refutes MFMC under *both* $w \in \mathbb{Z}_{\ge 0}^n$ and $w \in \mathbb{Z}_{>0}^n$, and even refutes the unweighted packing-covering equality (and hence the packing property as well).

*(Remark: its 10-vertex induced subgraph $G = G'[\{0,\dots,9\}]$ is already a counterexample under the standard $w \in \mathbb{Z}_{\ge 0}^{10}$ definition, with $w = (1,1,1,1,1,1,0,0,0,0)$ giving $\tau = \nu^* = 2$ and $\nu = 1$; we present $G'$ as the primary counterexample so no zero-weight convention can be questioned.)*

## Construction of $G'$

Let $V(G') = \{0, 1, \dots, 13\}$ with $28$ edges defined in three layers:
1. **Octahedron core ($K_{2,2,2}$) on $\{0,1,2,3,4,5\}$** ($12$ edges): all pairs except the three non-edges $\{0,5\}, \{1,4\}, \{2,3\}$.
2. **Four simplicial cap vertices $\{6,7,8,9\}$** ($12$ edges):
   - $6$ adjacent to $T_0 = \{0,1,3\}$,
   - $7$ adjacent to $T_1 = \{0,2,4\}$,
   - $8$ adjacent to $T_2 = \{1,2,5\}$,
   - $9$ adjacent to $T_3 = \{3,4,5\}$.
3. **Four pendant vertices $\{10,11,12,13\}$** ($4$ edges): $\{6,10\}, \{7,11\}, \{8,12\}, \{9,13\}$.

Notice that $G'$ is neither Meyniel (the 5-cycle $0 - 1 - 5 - 4 - 7 - 0$ has only the single chord $\{0,4\}$) nor uniform (maximal cliques have sizes $2, 3, 4$), consistent with Theorems 3.1 and 3.8 of `arXiv:0902.1354v3`.

## Maximal Cliques ($\mathcal{C}(G')$)

The four remaining triangles of $K_{2,2,2}$ form the classic non-MFMC ideal clutter $Q_6$:
$$Q_6 = \bigl\{\{0,1,2\},\; \{0,3,4\},\; \{1,3,5\},\; \{2,4,5\}\bigr\},$$
while $T_0, T_1, T_2, T_3$ are each strictly contained in a unique $K_4$ with its cap vertex. Because $\{6,7,8,9\}$ is a stable set and each pendant vertex has degree $1$, the complete list of $12$ maximal cliques of $G'$ is:
$$
\begin{aligned}
C_0 &= \{0,1,2\}, & C_1 &= \{0,1,3,6\}, & C_2 &= \{0,2,4,7\}, & C_3 &= \{0,3,4\}, \\
C_4 &= \{1,2,5,8\}, & C_5 &= \{1,3,5\}, & C_6 &= \{2,4,5\}, & C_7 &= \{3,4,5,9\}, \\
C_8 &= \{6,10\}, & C_9 &= \{7,11\}, & C_{10} &= \{8,12\}, & C_{11} &= \{9,13\}.
\end{aligned}
$$
No clique is contained in another, every clique has size $\ge 2$, and every vertex lies in at least one clique, matching the paper's clutter conventions (`0902.1354.src` lines 133–135).

## Proof that $G'$ is Perfect

For every induced subgraph $H \subseteq G'$, we exhibit a proper coloring using exactly $\omega(H)$ colors:
1. On $H \cap \{0,1,2,3,4,5\}$, assign one distinct color to each occupied part among $\{0,5\}, \{1,4\}, \{2,3\}$. This is proper (each part is a stable set) and uses $r \in \{0,1,2,3\}$ colors; picking one vertex from each occupied part gives a $K_r$, so $\omega(H) \ge r$.
2. For each cap vertex $6+i \in V(H)$, its neighborhood in $H$ lies inside the triangle $T_i$ (at most 3 vertices, pairwise adjacent, with distinct colors). If all 3 vertices of $T_i$ are in $V(H)$, then $T_i \cup \{6+i\}$ is a $K_4$ in $H$ (so $\omega(H) = 4$), and we assign $6+i$ a fourth color. Otherwise, $|V(H) \cap T_i| \le 2$; assign $6+i$ the **smallest color in $\{1, \dots, \omega(H)\}$** not used on $V(H) \cap T_i$. Such a color always exists because $V(H) \cap T_i$ uses $|V(H) \cap T_i|$ distinct colors while $(V(H) \cap T_i) \cup \{6+i\}$ is a clique in $H$ of size $|V(H) \cap T_i| + 1 \le \omega(H)$, and the cap vertices $\{6,7,8,9\}$ are pairwise non-adjacent.
3. For each pendant vertex $10+i \in V(H)$, its only possible neighbor in $H$ is $6+i$. If $6+i \in V(H)$, then $\{6+i, 10+i\}$ is an edge so $\omega(H) \ge 2$, and we assign $10+i$ a color in $\{1,2\}$ distinct from the color of $6+i$. If $6+i \notin V(H)$, then $10+i$ is isolated in $H$ and receives color $1 \in \{1, \dots, \omega(H)\}$ (as $H$ is nonempty).

Thus $\chi(H) = \omega(H)$ for every induced subgraph $H \subseteq G'$, so $G'$ is perfect. (Independently, `verify.py` verifies this explicit coloring and clique witness on all $2^{14} - 1 = 16{,}383$ nonempty induced subgraphs.)

## Proof that $\mathcal{C}(G')$ is Ideal

Let $A'$ be the $14 \times 12$ clutter matrix of $\mathcal{C}(G')$ (columns = maximal cliques), and let
$$Q(A') = \{x \in \mathbb{R}_{\ge 0}^{14} : x A' \ge \mathbf{1}\}$$
be its set-covering polyhedron. We prove every extreme point $x = (x_0,\dots,x_{13})$ of $Q(A')$ lies in $\{0,1\}^{14}$.

1. **Tightening the pendants ($x_{10+i}$):** For each $i \in \{0,1,2,3\}$, variable $x_{10+i}$ appears only in the inequalities $x_{10+i} \ge 0$ and $x_{6+i} + x_{10+i} \ge 1$. If both were strict, then $x \pm \varepsilon e_{10+i} \in Q(A')$ for sufficiently small $\varepsilon > 0$, contradicting extremality. Hence $x_{10+i} = \max(0, 1 - x_{6+i})$.
2. **Bounding the caps ($x_{6+i} \le 1$):** Variable $x_{6+i}$ appears only in $x_{6+i} \ge 0$, $x_{6+i} + x_{10+i} \ge 1$, and $x_{6+i} + \sum_{u \in T_i} x_u \ge 1$. If $x_{6+i} > 1$, then $x_{10+i} = 0$, so all three inequalities are strict (as $x_u \ge 0$) and $x \pm \varepsilon e_{6+i} \in Q(A')$, contradicting extremality. Hence $x_{6+i} \in [0, 1]$ and $x_{10+i} = 1 - x_{6+i} \in [0, 1]$.
3. **Eliminating interior caps:** Partition $\{0,1,2,3\}$ via $\sigma = (\sigma_0,\sigma_1,\sigma_2,\sigma_3) \in \{0,1,2\}^4$:
   - $\sigma_i = 0$ if $x_{6+i} = 0$ (then $x_{10+i} = 1$, and the cap constraint becomes $\sum_{u \in T_i} x_u \ge 1$);
   - $\sigma_i = 1$ if $x_{6+i} = 1$ (then $x_{10+i} = 0$, and the cap constraint is redundant since $\sum_{u \in T_i} x_u \ge 0$);
   - $\sigma_i = 2$ if $0 < x_{6+i} < 1$. Then we must have $x_{6+i} + \sum_{u \in T_i} x_u = 1$ (otherwise $x \pm \varepsilon(e_{6+i} - e_{10+i}) \in Q(A')$ for small $\varepsilon > 0$, contradicting extremality), so $x_{6+i} = 1 - \sum_{u \in T_i} x_u$, $x_{10+i} = \sum_{u \in T_i} x_u$, and $0 \le \sum_{u \in T_i} x_u \le 1$.
4. **Reduction to $P_\sigma \subseteq \mathbb{R}_{\ge 0}^6$:** Define $P_\sigma \subseteq \mathbb{R}_{\ge 0}^6$ by $x_u \ge 0$ ($0 \le u \le 5$), $\sum_{u \in Q} x_u \ge 1$ for each $Q \in Q_6$, $\sum_{u \in T_i} x_u \ge 1$ for each $i$ with $\sigma_i = 0$, and $\sum_{u \in T_i} x_u \le 1$ for each $i$ with $\sigma_i = 2$. Then $\bar x = (x_0,\dots,x_5)$ is an extreme point of $P_\sigma$: if $\bar x = \frac{1}{2}(a + b)$ with distinct $a, b \in P_\sigma$, lifting $a$ and $b$ back to $\mathbb{R}^{14}$ via the affine formulas of step 3 yields distinct $\tilde a, \tilde b \in Q(A')$ with $x = \frac{1}{2}(\tilde a + \tilde b)$, a contradiction.
5. **Exact enumeration of all $81$ pointed polyhedra $P_\sigma$:** Because $P_\sigma \subseteq \mathbb{R}_{\ge 0}^6$, each $P_\sigma$ is a pointed polyhedron (72 of the 81 are unbounded; only the 9 states $\sigma$ with at least three entries equal to $2$ bound all six coordinates $\{0,\dots,5\}$), so every extreme point is a basic feasible solution of a $6 \times 6$ invertible subsystem of its defining inequalities. In `verify.py`, we check every $\sigma \in \{0,1,2\}^4$ and every $6 \times 6$ invertible subsystem of inequalities defining $P_\sigma$ using exact integer Bareiss determinants and Cramer's rule (zero floating point). Every extreme point of every $P_\sigma$ lies in $\{0,1\}^6$.
6. **Conclusion:** Therefore $\bar x \in \{0,1\}^6$. For any $i$ with $\sigma_i = 2$, $x_{6+i} = 1 - \sum_{u \in T_i} x_u \in \mathbb{Z}$, contradicting $0 < x_{6+i} < 1$. Hence $\sigma \in \{0,1\}^4$, so $x_{6+i}, x_{10+i} \in \{0,1\}$ for all $i$, and every extreme point of $Q(A')$ belongs to $\{0,1\}^{14}$. Thus $\mathcal{C}(G')$ is **ideal**.

*(Independently, `verify.py` also tests all $\sum_{k=1}^8 \binom{8}{k}\binom{10}{k} = \binom{18}{8} - 1 = 43{,}757$ candidate $k \times k$ submatrices of $Q(A)$ for the 10-vertex core $G = G'[\{0,\dots,9\}]$ using exact integer Bareiss determinants: $34{,}346$ are singular, $9{,}411$ are invertible, and $6{,}304$ yield feasible basic solutions, producing exactly $7$ distinct extreme points, all in $\{0,1\}^{10}$.)*

## Proof that $\mathcal{C}(G')$ is NOT MFMC

Take $w = \mathbf{1} = (1,1,\dots,1) \in \mathbb{Z}_{>0}^{14}$.

- **Fractional optimal value $\nu^*(\mathcal{C}(G'), \mathbf{1}) = \tau^*(\mathcal{C}(G'), \mathbf{1}) = \tau(\mathcal{C}(G'), \mathbf{1}) = 6$:**
  - Cover certificate: $S = \{0, 5, 6, 7, 8, 9\}$ has size $6$ and meets every clique $C_0, \dots, C_{11}$.
  - Fractional packing certificate: $y^* = (\tfrac{1}{2}, 0, 0, \tfrac{1}{2}, 0, \tfrac{1}{2}, \tfrac{1}{2}, 0, 1, 1, 1, 1)$ (weight $\tfrac{1}{2}$ on each of the four $Q_6$-cliques $C_0, C_3, C_5, C_6$ and weight $1$ on each of the four pendant cliques $C_8, C_9, C_{10}, C_{11}$). Each vertex in $\{0,\dots,5\}$ lies in exactly $2$ of the $Q_6$-cliques (total load $2 \cdot \tfrac{1}{2} = 1$), each vertex in $\{6,\dots,13\}$ lies in exactly $1$ pendant clique (load $1$), and $\langle \mathbf{1}, y^* \rangle = 4 \cdot \tfrac{1}{2} + 4 \cdot 1 = 6$.
  - By LP weak duality, $\max\{\langle \mathbf{1}, y \rangle : y \ge 0, A' y \le \mathbf{1}\} = 6$.
- **Integral packing number $\nu(\mathcal{C}(G'), \mathbf{1}) = 5 < 6$:**
  Let $\mathcal{P} \subseteq \mathcal{C}(G')$ be any collection of pairwise vertex-disjoint maximal cliques of $G'$. Every clique in $\{C_1, C_2, C_4, C_7, C_8, C_9, C_{10}, C_{11}\}$ contains one of the four cap vertices $\{6,7,8,9\}$, so at most $4$ cliques in $\mathcal{P}$ come from this set. The remaining four cliques $C_0, C_3, C_5, C_6$ are the four triangles of $Q_6$, which **pairwise intersect** (each pair shares a vertex in $\{0,\dots,5\}$: $C_0 \cap C_3 = \{0\}$, $C_0 \cap C_5 = \{1\}$, $C_0 \cap C_6 = \{2\}$, $C_3 \cap C_5 = \{3\}$, $C_3 \cap C_6 = \{4\}$, $C_5 \cap C_6 = \{5\}$), so at most $1$ clique in $\mathcal{P}$ comes from $\{C_0, C_3, C_5, C_6\}$. Therefore $|\mathcal{P}| \le 4 + 1 = 5 < 6$. (Equality $5$ is achieved by $\{C_6, C_8, C_9, C_{10}, C_{11}\}$ or $\{C_1, C_6, C_9, C_{10}, C_{11}\}$).

Hence the LP $\max\{\langle \mathbf{1}, y \rangle : y \ge 0, A' y \le \mathbf{1}\}$ has optimal value $6$, while every integral feasible $y \in \mathbb{Z}_{\ge 0}^{12}$ has $\langle \mathbf{1}, y \rangle \le 5$. Therefore $\mathcal{C}(G')$ is **not MFMC**. (Equivalently, in commutative-algebra terms from `0902.1354.src` lines 755–757, $x_0 x_1 \cdots x_{13} \in I(\mathcal{C}(G'))^{(6)} \setminus I(\mathcal{C}(G'))^6$, since every minimal vertex cover has size $\ge 6$ while no 6 maximal cliques are pairwise disjoint; yet $(x_0 \cdots x_{13})^2 \in I(\mathcal{C}(G'))^{12}$.)

*(Similarly, on the 10-vertex core $G = G'[\{0,\dots,9\}]$ with $w = (1,1,1,1,1,1,0,0,0,0) \in \mathbb{Z}_{\ge 0}^{10}$, $\langle \mathbf{1}, y^* \rangle = 2$ via $y^* = (\tfrac{1}{2}, 0, 0, \tfrac{1}{2}, 0, \tfrac{1}{2}, \tfrac{1}{2}, 0)$, while any integral packing can use only the four pairwise-intersecting $Q_6$-cliques and thus has value at most $1 < 2$; algebraically, $x_0 x_1 x_2 x_3 x_4 x_5 \in I(\mathcal{C}(G))^{(2)} \setminus I(\mathcal{C}(G))^2$.)*

## Verification

Run:
```bash
.venv/bin/python -B -W error -u targets/martinez-bernal-0902.1354-clique-ideal-mfmc/verify.py
```
Expected: exit code `0`, prints `PASS: ...`.
