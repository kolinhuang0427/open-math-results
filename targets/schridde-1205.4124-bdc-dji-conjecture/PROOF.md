# Complete Settlement of Schridde (2012) Conjecture `tMain` (`arXiv:1205.4124v1`)

## 1. Statement and Complete Classification

Consider a finite weighted directed graph $\mathfrak{G}$ on $n$ vertices with adjacency matrix $A \in R^{n \times n}$ over a commutative ring $R$ (in particular $R = \mathbb{Z}$ or $R = \mathbb{Z}/p\mathbb{Z}$ for a prime $p > 2$; self-loops and parallel edges are allowed, with parallel edge weights summed into $A_{u,v}$). Let $\hat{\mathfrak{G}} = (R_{\text{vtx}} \sqcup L_{\text{vtx}}, E, w)$ be its bipartite double cover with $R_{\text{vtx}} = \{1', \dots, n'\}$, $L_{\text{vtx}} = \{1, \dots, n\}$, and an edge $\{u', v\}$ of weight $w(u', v) = A_{u, v}$ whenever $A_{u, v} \ne 0$. Fix distinct input indices $i_1 \ne i_2 \in [n]$ and distinct output indices $o_1 \ne o_2 \in [n]$ (so the four terminal vertices $a := i'_1, b := i'_2 \in R_{\text{vtx}}$ and $c := o_1, d := o_2 \in L_{\text{vtx}}$ in $\hat{\mathfrak{G}}$ are pairwise distinct even if $\{i_1, i_2\} \cap \{o_1, o_2\} \ne \emptyset$). Define the signature modulo $p$ as $S_{\mathfrak{G}} = (r_1, r_2, r_3, r_4, r_5, r_6)_p \in \{0, \dots, p-1\}^6$ with
$$r_1 \equiv \mathrm{perm}(A), \quad r_2 \equiv \mathrm{perm}(A^{i_1,i_2}_{o_1,o_2}), \quad r_3 \equiv \mathrm{perm}(A^{i_1}_{o_1}), \quad r_4 \equiv \mathrm{perm}(A^{i_2}_{o_2}), \quad r_5 \equiv \mathrm{perm}(A^{i_1}_{o_2}), \quad r_6 \equiv \mathrm{perm}(A^{i_2}_{o_1}) \pmod p,$$
where $A^I_O$ deletes rows $I$ and columns $O$ (with $\mathrm{perm}$ of the empty $0 \times 0$ matrix equal to $1$). *(Notation note: `schridde.tex` L194–196 deletes columns $I$ and rows $O$ in $A^I_O$, matching the top-right block of $\begin{pmatrix} 0 & A \\ A^\top & 0 \end{pmatrix}$ with $v \in L_{\text{vtx}}$ joined to $u' \in R_{\text{vtx}}$; this differs only by the harmless transpose $A \leftrightarrow A^\top$, and since $A_3$ and $A_4$ are symmetric, all signatures and BDCs coincide verbatim under both conventions.)* Let $\mu(r_i) = 0$ if $r_i = 0$ and $\mu(r_i) = 1$ if $r_i > 0$.

Schridde (`arXiv:1205.4124v1`, §5, Conjecture `tMain`) asserts that if $\hat{\mathfrak{G}}$ is circular planar with $\{a, b, c, d\}$ on a single face boundary:
- **(Part I — Main assertion):** Unless all $r_i > 0$,
  $$\mu(r_1) \mu(r_2) \equiv \mu(r_3) \mu(r_4) - \mu(r_5) \mu(r_6) \pmod 2. \qquad (\mathrm{djiEquation})$$
- **(Part II — Exception clause):** If all $r_i > 0$, then $\hat{\mathfrak{G}}$ is *"only `connectable`"* (cyclic order $(i'_1, o_1, i'_2, o_2)$), i.e., **never** `extendable` (cyclic order $(i'_1, i'_2, o_2, o_1)$).

**Theorem 1 (Complete Settlement of Conjecture `tMain`).**
1. **Part I is TRUE unconditionally** — for every weighted or unweighted directed graph $\mathfrak{G}$ (with or without self-loops or parallel edges), every prime $p > 2$, and every cyclic order of $(i'_1, i'_2, o_1, o_2)$ on the outer face of $\hat{\mathfrak{G}}$ (in fact, over any integral domain, and in particular over $\mathbb{Z}/p\mathbb{Z}$ for every prime $p > 2$, via the exact weighted Kuo condensation identities in Theorem 2 below). In particular, no circular-planar XOR-gadget over $\mathbb{Z}/p\mathbb{Z}$ (where $r_1 = r_2 = r_5 = r_6 = 0$ and $r_3, r_4 \ne 0$) exists for any prime $p > 2$.
2. **Part II is FALSE for every prime $p > 2$** — the $3$-vertex unweighted directed graph $\mathfrak{G}_3$ with adjacency matrix
   $$A_3 = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 1 & 1 \\ 0 & 1 & 1 \end{pmatrix}$$
   and terminals $(i_1, i_2) = (o_1, o_2) = (1, 3)$ (0-indexed: $(0, 2), (0, 2)$) has an **extendable** circular-planar bipartite double cover (cyclic order $(1', 3', 3, 1)$) and exact integer signature $(1, 1, 2, 1, 1, 1)$, so all six entries are nonzero modulo every prime $p > 2$.
3. **Sharp refinement explaining Schridde's example $(1, 2, 2, 2, 2, 2)_3$:** Theorem 2 gives exact necessary algebraic congruences separating the three cyclic orders:
   - `extendable` $(i'_1, i'_2, o_2, o_1)$ $\implies$ $r_1 r_2 + r_5 r_6 \equiv r_3 r_4 \pmod p$;
   - `extendable-reversed` $(i'_1, i'_2, o_1, o_2)$ $\implies$ $r_1 r_2 + r_3 r_4 \equiv r_5 r_6 \pmod p$;
   - `connectable` $(i'_1, o_1, i'_2, o_2)$ $\implies$ $r_1 r_2 \equiv r_3 r_4 + r_5 r_6 \pmod p$.
   In particular, Schridde's specific example $(1, 2, 2, 2, 2, 2)_3$ genuinely **cannot** be realized by any extendable (or reversed-extendable) gadget (since $1 \cdot 2 + 2 \cdot 2 = 6 \equiv 0 \not\equiv 1 \equiv 2 \cdot 2 \pmod 3$), whereas it **is** realized by a connectable gadget (e.g., $A = \mathrm{diag}(2, \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix})$ with $(i_1, i_2) = (o_1, o_2) = (2, 3)$, or unweighted $\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} \oplus \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$).

---

## 2. Self-Contained Weighted Kuo Condensation Theorem

For any finite weighted graph $H$, let $\mathcal{M}(H)$ denote the set of perfect matchings of $H$, and write $w(M) := \prod_{e \in M} w(e)$ and $P(H) := \sum_{M \in \mathcal{M}(H)} w(M) \in R$ (with $P(\emptyset) = 1$, and $P(H) = 0$ if $\mathcal{M}(H) = \emptyset$). Note that for the bipartite double cover $\hat{\mathfrak{G}}$ of a matrix $A \in R^{n \times n}$, $\mathcal{M}(\hat{\mathfrak{G}})$ is in weight-preserving bijection with $S_n$ (restricted to permutations using nonzero entries of $A$), so
$$P(\hat{\mathfrak{G}}) = \mathrm{perm}(A), \qquad P(\hat{\mathfrak{G}} - \{a, b, c, d\}) = \mathrm{perm}(A^{i_1,i_2}_{o_1,o_2}),$$
$$P(\hat{\mathfrak{G}} - \{a, c\}) = \mathrm{perm}(A^{i_1}_{o_1}), \quad P(\hat{\mathfrak{G}} - \{b, d\}) = \mathrm{perm}(A^{i_2}_{o_2}), \quad P(\hat{\mathfrak{G}} - \{a, d\}) = \mathrm{perm}(A^{i_1}_{o_2}), \quad P(\hat{\mathfrak{G}} - \{b, c\}) = \mathrm{perm}(A^{i_2}_{o_1}).$$

**Theorem 2 (Weighted Bipartite Kuo Condensation — Self-Contained).**
*(Attribution & novelty: Theorem 2 is the self-contained weighted form of the classical planar bipartite graphical condensation theorem of Eric H. Kuo (2004), "Applications of Graphical Condensation for Enumerating Matchings and Tilings," Theoretical Computer Science 319(1–3):29–57, `arXiv:math/0304090`, which Schridde (2012) did not cite. The new contribution here is applying all three cyclic-order cases over $\mathbb{Z}/p\mathbb{Z}$ to settle Part I of `tMain`, refuting Part II for every prime $p > 2$ via $A_3$, and algebraically diagnosing Schridde's connectable-only examples $(1,2,2,2,2,2)_3$ and $(1,2,2,2,1,1)_3$.)*
*Let $H = (R_{\text{vtx}} \sqcup L_{\text{vtx}}, E, w)$ be a finite bipartite graph with edge weights in a commutative ring $R$ (not necessarily connected), embedded in a closed disk $D \subset \mathbb{R}^2$ such that four distinct vertices $a, b \in R_{\text{vtx}}$ and $c, d \in L_{\text{vtx}}$ lie on the boundary $\partial D$. (By stereographic projection on $S^2$, any planar embedding with $a, b, c, d$ on a common face yields such a disk embedding.) Then:*
1. *If the cyclic order along $\partial D$ (up to reversal) is $(a, b, d, c)$ (`extendable`):*
   $$P(H) P(H - \{a,b,c,d\}) + P(H - \{a,d\}) P(H - \{b,c\}) = P(H - \{a,c\}) P(H - \{b,d\}).$$
2. *If the cyclic order along $\partial D$ (up to reversal) is $(a, b, c, d)$ (`extendable-reversed`):*
   $$P(H) P(H - \{a,b,c,d\}) + P(H - \{a,c\}) P(H - \{b,d\}) = P(H - \{a,d\}) P(H - \{b,c\}).$$
3. *If the cyclic order along $\partial D$ (up to reversal) is $(a, c, b, d)$ (`connectable`):*
   $$P(H) P(H - \{a,b,c,d\}) = P(H - \{a,c\}) P(H - \{b,d\}) + P(H - \{a,d\}) P(H - \{b,c\}).$$

*Proof.* We treat (1) and (3); (2) follows from (1) by swapping the labels $c \leftrightarrow d$. For any two matchings $(M, M')$ whose union (as an edge **multiset** $M \uplus M'$, keeping duplicate edges present in both $M$ and $M'$ as two parallel edges) covers every vertex in $V(H) \setminus \{a, b, c, d\}$ with degree $2$ and every vertex in $\{a, b, c, d\}$ with degree $1$, the multiset $M \uplus M'$ decomposes uniquely into vertex-disjoint even cycles (including $2$-cycles from shared edges) and exactly two vertex-disjoint simple paths in $D$ whose four endpoints are $\{a, b, c, d\}$, with edges along each path strictly alternating between $M$ and $M'$. Swapping the $M$- and $M'$-ownership of all edges along one such path $\pi$ (denoted $(M, M') \mapsto (M \triangle_\pi, M' \triangle_\pi)$) yields a new pair of matchings with the exact same edge multiset $M \uplus M'$, hence the exact same product weight $w(M) w(M')$ in $R$, while toggling whether each endpoint of $\pi$ is covered by $M$ or by $M'$.

Observe the two fundamental constraints on any such pair of vertex-disjoint paths in $(H, D)$:
- **Alternating-bipartite parity:** Because $H$ is bipartite with $a, b \in R_{\text{vtx}}$ and $c, d \in L_{\text{vtx}}$:
  - A path connects two vertices of **opposite** parts ($R_{\text{vtx}}$ to $L_{\text{vtx}}$) if and only if it has an **odd** number of edges, which holds if and only if **both** endpoints belong to the **same** matching ($M$ or $M'$).
  - A path connects two vertices of the **same** part ($a \leftrightarrow b$ or $c \leftrightarrow d$) if and only if it has an **even** number of edges, which holds if and only if its two endpoints belong to **different** matchings (one in $M$, one in $M'$).
- **Non-crossing in the disk $D$:** Because the two paths are vertex-disjoint curves in the closed disk $D$ with endpoints on $\partial D$, they cannot pair opposite vertices along the cyclic order on $\partial D$.

Write $\mathcal{M}_{I} := \mathcal{M}(H - I)$.

**Case 1: Cyclic order $(a, b, d, c)$.** Non-crossing forbids pairing $(a \leftrightarrow d,\; b \leftrightarrow c)$.
- On $\mathcal{A} := \mathcal{M}_\emptyset \times \mathcal{M}_{\{a,b,c,d\}}$: all four of $a, b, c, d$ are covered by $M_1$, so parity forbids $(a \leftrightarrow b,\; c \leftrightarrow d)$ and non-crossing forbids $(a \leftrightarrow d,\; b \leftrightarrow c)$. Thus the two paths in $M_1 \uplus M_2$ must be $(a \leftrightarrow c,\; b \leftrightarrow d)$. Define $\Phi_1(M_1, M_2)$ by swapping along the path $\pi_{ac}$ containing $a$ and $c$. This removes $a, c$ from $M_1$ and adds them to $M_2$, giving a weight-preserving injection $\Phi_1 : \mathcal{A} \hookrightarrow \mathcal{C} := \mathcal{M}_{\{a,c\}} \times \mathcal{M}_{\{b,d\}}$, whose image $\mathcal{C}_1$ consists precisely of all $(M_3, M_4) \in \mathcal{C}$ whose path from $a$ ends at $c$.
- On $\mathcal{C} = \mathcal{M}_{\{a,c\}} \times \mathcal{M}_{\{b,d\}}$: $a, c$ are covered by $M_4$ and $b, d$ by $M_3$. Non-crossing forbids $(a \leftrightarrow d,\; b \leftrightarrow c)$, so every pair lies either in $\mathcal{C}_1$ (pairing $a \leftrightarrow c,\; b \leftrightarrow d$) or in $\mathcal{C}_2 := \mathcal{C} \setminus \mathcal{C}_1$ (pairing $a \leftrightarrow b,\; c \leftrightarrow d$).
- On $\mathcal{B} := \mathcal{M}_{\{a,d\}} \times \mathcal{M}_{\{b,c\}}$: $a, d$ are covered by $M_6$ and $b, c$ by $M_5$. Parity forbids $(a \leftrightarrow c,\; b \leftrightarrow d)$ (since $a$ is in $M_6$ while $c$ is in $M_5$) and non-crossing forbids $(a \leftrightarrow d,\; b \leftrightarrow c)$. Thus every pair in $\mathcal{B}$ has pairing $(a \leftrightarrow b,\; c \leftrightarrow d)$. Swapping along the path $\pi_{cd}$ containing $c$ and $d$ removes $c$ from $M_5$ (adding it to $M_6$) and removes $d$ from $M_6$ (adding it to $M_5$), yielding a weight-preserving bijection $\Phi_2 : \mathcal{B} \xrightarrow{\;\sim\;} \mathcal{C}_2$ (whose inverse swaps along $\pi_{cd}$ in $\mathcal{C}_2$).

Since $\mathcal{C} = \mathcal{C}_1 \sqcup \mathcal{C}_2$, summing $w(M) w(M')$ over the weight-preserving bijection $\mathcal{A} \sqcup \mathcal{B} \xrightarrow{\sim} \mathcal{C}$ yields (1).

**Case 3: Cyclic order $(a, c, b, d)$.** Non-crossing forbids pairing $(a \leftrightarrow b,\; c \leftrightarrow d)$.
- On $\mathcal{A} = \mathcal{M}_\emptyset \times \mathcal{M}_{\{a,b,c,d\}}$: parity allows only $(a \leftrightarrow c,\; b \leftrightarrow d)$ and $(a \leftrightarrow d,\; b \leftrightarrow c)$, partitioning $\mathcal{A} = \mathcal{A}_1 \sqcup \mathcal{A}_2$.
- On $\mathcal{C} = \mathcal{M}_{\{a,c\}} \times \mathcal{M}_{\{b,d\}}$: non-crossing forbids $(a \leftrightarrow b,\; c \leftrightarrow d)$, and parity forbids $(a \leftrightarrow d,\; b \leftrightarrow c)$ (since $a \in M_4$ and $d \in M_3$), so every pair has pairing $(a \leftrightarrow c,\; b \leftrightarrow d)$. Swapping along $\pi_{ac}$ gives a weight-preserving bijection $\mathcal{C} \xrightarrow{\sim} \mathcal{A}_1$.
- On $\mathcal{B} = \mathcal{M}_{\{a,d\}} \times \mathcal{M}_{\{b,c\}}$: non-crossing forbids $(a \leftrightarrow b,\; c \leftrightarrow d)$, and parity forbids $(a \leftrightarrow c,\; b \leftrightarrow d)$ (since $a \in M_6$ and $c \in M_5$), so every pair has pairing $(a \leftrightarrow d,\; b \leftrightarrow c)$. Swapping along $\pi_{ad}$ gives a weight-preserving bijection $\mathcal{B} \xrightarrow{\sim} \mathcal{A}_2$.

Summing weights over $\mathcal{A} = \mathcal{A}_1 \sqcup \mathcal{A}_2 \xleftarrow{\sim} \mathcal{C} \sqcup \mathcal{B}$ yields (3). $\square$

*(Remark: The cyclic orders of four points on $\partial D$ up to orientation reversal form exactly $\frac{3!}{2} = 3$ classes: $(a, b, d, c)$, $(a, b, c, d)$, and $(a, c, b, d)$. Thus Theorem 2 is completely exhaustive.)*

---

## 3. Proof of Theorem 1

**Proof of Part 1 (`djiEquation` holds unconditionally).**
Let $p > 2$ be any prime, and suppose $\hat{\mathfrak{G}}$ is circular planar with $(i'_1, i'_2, o_1, o_2)$ on a common face. Applying Theorem 2 over $R = \mathbb{Z}/p\mathbb{Z}$ with $a = i'_1, b = i'_2, c = o_1, d = o_2$ shows that at least one of the three congruences
$$r_1 r_2 + r_5 r_6 \equiv r_3 r_4, \qquad r_1 r_2 + r_3 r_4 \equiv r_5 r_6, \qquad r_1 r_2 \equiv r_3 r_4 + r_5 r_6 \pmod p$$
holds. Set $x := r_1 r_2 \bmod p$, $y := r_3 r_4 \bmod p$, and $z := r_5 r_6 \bmod p$. Since $p$ is prime, $\mu(r_1)\mu(r_2) = 0 \iff x = 0$, $\mu(r_3)\mu(r_4) = 0 \iff y = 0$, and $\mu(r_5)\mu(r_6) = 0 \iff z = 0$. Each of the three congruences expresses one of $x, y, z$ as the sum of the other two in $\mathbb{Z}/p\mathbb{Z}$. Hence it is impossible for **exact**ly two of $x, y, z$ to be $0$ (if two vanish, their sum or difference also vanishes, forcing the third to be $0$). Therefore the number of zero elements in $(x, y, z)$ lies in $\{0, 1, 3\}$:
- If $0$ of $(x, y, z)$ are zero: all three are nonzero, hence **all six** $r_1, \dots, r_6$ are nonzero modulo $p$ (the explicit exception of Conjecture `tMain`).
- If $1$ of $(x, y, z)$ is zero: exactly two are nonzero, so $(\mu(x), \mu(y), \mu(z))$ is a permutation of $(1, 1, 0)$, giving $\mu(x) \equiv \mu(y) - \mu(z) \pmod 2$ (check: $1 \equiv 1 - 0$, $1 \equiv 0 - 1$, $0 \equiv 1 - 1 \pmod 2$!).
- If $3$ of $(x, y, z)$ are zero: $(\mu(x), \mu(y), \mu(z)) = (0, 0, 0)$, giving $0 \equiv 0 - 0 \pmod 2$.
Thus, whenever at least one $r_i = 0$ (i.e., $0 \pmod p$), `djiEquation` holds unconditionally. $\square$

**Proof of Part 2 (Disproof of the *"only connectable"* clause for all primes $p > 2$).**
Let $\mathfrak{G}_3$ be the $3$-vertex unweighted directed graph (with self-loops) having adjacency matrix
$$A_3 = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 1 & 1 \\ 0 & 1 & 1 \end{pmatrix}$$
and terminals $(i_1, i_2) = (0, 2)$, $(o_1, o_2) = (0, 2)$ (0-indexed).
1. **Exact integer signature:**
   - $\mathrm{perm}(A_3) = 1$ (unique permutation $(1, 0, 2)$),
   - $\mathrm{perm}((A_3)^{0,2}_{0,2}) = \mathrm{perm}([1]) = 1$,
   - $\mathrm{perm}((A_3)^0_0) = \mathrm{perm}\!\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} = 2$,
   - $\mathrm{perm}((A_3)^2_2) = \mathrm{perm}\!\begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix} = 1$,
   - $\mathrm{perm}((A_3)^0_2) = \mathrm{perm}\!\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} = 1$,
   - $\mathrm{perm}((A_3)^2_0) = \mathrm{perm}\!\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix} = 1$.
   Thus for every prime $p > 2$, $S_{\mathfrak{G}_3} = (1, 1, 2, 1, 1, 1)_p$, with **all six entries strictly positive** (nonzero mod $p$). (Note: $1 \cdot 1 + 1 \cdot 1 = 2 = 2 \cdot 1$, matching Theorem 2(1).)
2. **Explicit extendable planar embedding of $\hat{\mathfrak{G}}_3$:**
   The bipartite double cover $\hat{\mathfrak{G}}_3$ has $6$ vertices $\{0', 1', 2', 0, 1, 2\}$ and $6$ edges $\{0', 1\}, \{1', 0\}, \{1', 1\}, \{1', 2\}, \{2', 1\}, \{2', 2\}$. Place the vertices in $\mathbb{R}^2$ at
   $$0' = (0, 4), \quad 2' = (0, 0), \quad 2 = (4, 0), \quad 0 = (4, 4), \quad 1 = (1, 2), \quad 1' = (3, 2).$$
   Draw all $6$ edges as straight-line segments:
   - $\{2', 2\}$ lies along the bottom boundary $y = 0$, $x \in [0, 4]$.
   - $\{0', 1\}$ and $\{2', 1\}$ lie strictly inside the open region $\{0 < x < 1,\; 0 < y < 4\}$ except at their endpoints.
   - $\{1, 1'\}$ lies along $y = 2$, $x \in [1, 3]$.
   - $\{1', 0\}$ and $\{1', 2\}$ lie strictly inside $\{3 < x < 4,\; 0 < y < 4\}$ except at their endpoints.
   No two segments cross (and no vertex lies in the interior of another edge). All six vertices lie inside the square $[0, 4]^2$, and the four terminals $(i'_1, i'_2, o_2, o_1) = (0', 2', 2, 0)$ lie at its four corners in counterclockwise cyclic order on the outer face (reflecting via $(x, y) \mapsto (x, 4 - y)$ places $(0', 2', 2, 0)$ in the exact clockwise cyclic order of `schridde.tex` L236 and L1296). Therefore $\hat{\mathfrak{G}}_3$ is **`extendable`**, directly refuting Part II for every prime $p > 2$. $\square$

**Proof of Part 3 (Schridde's specific example $(1, 2, 2, 2, 2, 2)_3$).**
For $(r_1, r_2, r_3, r_4, r_5, r_6) = (1, 2, 2, 2, 2, 2)$ and $p = 3$:
- $r_1 r_2 + r_5 r_6 = 1 \cdot 2 + 2 \cdot 2 = 6 \equiv 0 \not\equiv 1 \equiv 2 \cdot 2 = r_3 r_4 \pmod 3$, violating Theorem 2(1);
- $r_1 r_2 + r_3 r_4 = 6 \equiv 0 \not\equiv 1 \equiv r_5 r_6 \pmod 3$, violating Theorem 2(2);
- $r_1 r_2 = 2 \equiv 4 + 4 = r_3 r_4 + r_5 r_6 \pmod 3$, satisfying Theorem 2(3) (`connectable`).
Thus no extendable (or reversed-extendable) gadget can have signature $(1, 2, 2, 2, 2, 2)_3$ (nor Schridde's partner signature $(1, 2, 2, 2, 1, 1)_3$, since $1\cdot 2 + 1\cdot 1 = 3 \equiv 0 \not\equiv 1 \equiv 2\cdot 2 \pmod 3$), while the unweighted $4$-vertex digraph $A = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} \oplus \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$ (with $(i_1, i_2) = (o_1, o_2) = (0, 1)$) realizes $(4, 2, 2, 2, 2, 2) \equiv (1, 2, 2, 2, 2, 2) \pmod 3$ as a connectable circular-planar BDC (a $4$-cycle $(0', 0, 1', 1)$ plus a disjoint $4$-cycle). *(Note: Schridde's §5 argument generalized from these two `connectable`-only examples to all signatures with all $r_i > 0$, overlooking signatures like $(1,1,2,1,1,1)_p$ that satisfy Theorem 2(1).)* $\square$

---

## 4. Exact Verification

The pure-stdlib zero-float script [`verify.py`](verify.py) (zero `float`, `complex`, `random`, `networkx`, `ast.Div`, or `pow`) verifies:
1. All three weighted Kuo condensation identities of Theorem 2 on signed integer-weighted tridiagonal ladders $n = 2, 3, 4, 5$ (even $n$ is `connectable` $(0', 0, (n-1)', n-1)$ and odd $n$ is `extendable` $(0', (n-1)', n-1, 0)$, with straight-line non-crossing embeddings verified geometrically!), weighted $C_4$ connectable matrices, a connected $4$-vertex matrix $M_4$ (two $4$-cycles joined by bridge edge $\{0', 2\}$), a disconnected $4$-vertex matrix $A_4 = J_2 \oplus J_2$ in step 4, and weighted $3\times 3$ `MW` (both `extendable` and `extendable-reversed`, plus `mod p` for $p = 3, 5, 7, 11$).
2. Exhaustive truth-table verification over all $(r_1, \dots, r_6) \in (\mathbb{Z}/p\mathbb{Z})^6$ for $p = 3, 5$ confirming that every tuple satisfying any of the three Kuo congruences with at least one $r_i = 0$ satisfies `djiEquation`.
3. Exact signature $(1, 1, 2, 1, 1, 1)$ of $A_3$, exact integer cross-product non-crossing verification of all $\binom{6}{2} = 15$ edge pairs of the straight-line embedding of $\hat{\mathfrak{G}}_3$ on $[0, 4]^2$, and exact CCW orientation check of the four corners $(0', 2', 2, 0)$ proving `extendable`.
4. Exact verification of Part 3 for $(1, 2, 2, 2, 2, 2)_3$ and the unweighted $4$-vertex connectable witness $\begin{pmatrix}1&1\\1&1\end{pmatrix} \oplus \begin{pmatrix}1&1\\1&1\end{pmatrix}$.
