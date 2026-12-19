# Disproof of Fotakis–Spirakis (`ECCC TR98-031`, 1998) Conjecture 12 and the $2(\kappa - 1)$ Inter-Clique Bound

## 1. Exact Primary-Source Statements

From Dimitris A. Fotakis and Paul G. Spirakis, *"Graph Properties that Facilitate Travelling"*, Electronic Colloquium on Computational Complexity, Report No. 31 (`ECCC TR98-031`, May 4, 1998), §4 (*Optimal Tours through Constant Number of Cliques*), p. 11 (verified verbatim from `tools/.eccc_cache/TR98-031.pdf`, rendered pages 7–12):

> **Inter-clique bound conjecture (p. 11, preceding Conjecture 12).** *"Therefore, we conjecture that the bound of $2(\kappa - 1)$ holds for any graph and any partition into $\kappa$ cliques."*
> (That is, every Hamiltonian graph $G(V, E)$ partitioned into $\kappa$ cliques contains a Hamiltonian cycle with at most $2(\kappa - 1)$ inter-clique edges.)
>
> **Conjecture 12 (p. 11).** *"For any Hamiltonian graph $G(V, E)$ of $2\kappa - 1$ vertices and any partition of $V$ into $\kappa$ cliques, there exists at least one Hamiltonian Cycle not entirely consisting of inter-clique edges."*

As noted on p. 11 of `TR98-031` (*"applicable to the graphs consisting of a RED Hamiltonian Cycle and $\kappa$ cliques of arbitrary cardinalities"*), cliques in a partition $V = C_0 \sqcup \dots \sqcup C_{\kappa - 1}$ are non-empty and may have arbitrary cardinalities $\ge 1$ (indeed, any partition of $2\kappa - 1$ vertices into $\kappa$ non-empty cliques necessarily contains at least one singleton clique $|C_r| = 1$), and opposite-direction inter-clique edges between the same pair of cliques are allowed (cf. Lemma 10, pp. 9–10).

---

## 2. Main Results

We **disprove** both Conjecture 12 and the $2(\kappa - 1)$ inter-clique bound conjecture, and determine the exact threshold $\kappa = 6$:

- **Theorem 1 (Exact minimal counterexample to Conjecture 12 at $\kappa = 6$, $|V| = 11$).**
  - Conjecture 12 holds for all $2 \le \kappa \le 5$ (verified exhaustively over all proper $\kappa$-colorings of $C_{2\kappa - 1}$: $0, 5, 70, 1407$ canonical colorings for $\kappa = 2, 3, 4, 5$).
  - At $\kappa = 6$ and $|V| = 2\kappa - 1 = 11$, there is an explicit $11$-vertex, $17$-edge simple graph $G_{11}$ partitioned into $6$ cliques whose **unique** Hamiltonian cycle $H_{11}$ consists entirely of $11$ inter-clique edges (zero intra-clique edges). Up to dihedral symmetry of $H_{11}$ and clique relabeling, $G_{11}$ is the unique minimal counterexample at $\kappa = 6$ (out of all $36{,}498$ proper $6$-colorings of $C_{11}$).

- **Theorem 2 (Counterexamples to Conjecture 12 for every $\kappa \ge 6$).**
  For every integer $\kappa \ge 6$, repeated dead-vertex subdivision of $G_{11}$ produces an explicit simple graph $G_{2\kappa - 1}$ on $2\kappa - 1$ vertices partitioned into $\kappa$ cliques whose **unique** Hamiltonian cycle consists entirely of $2\kappa - 1$ inter-clique edges.

- **Theorem 3 (Linear-gap refutation of the $2(\kappa - 1)$ bound and refutation of the $|V| = 2\kappa$ variant).**
  For every integer $m \ge 1$, chaining $m$ copies of a $9$-vertex, $4$-clique gadget $F_9$ (extracted from $G_{11}$) via $2$-edge cuts produces an explicit simple graph $G^{(m)}$ with
  $$\kappa = 4m + 2 \text{ cliques}, \qquad |V(G^{(m)})| = 9m + 2 = \frac{9}{4}\kappa - \frac{5}{2} = 2(\kappa - 1) + \frac{\kappa - 2}{4} \text{ vertices},$$
  whose **unique** Hamiltonian cycle $H^{(m)}$ consists entirely of $\frac{9}{4}\kappa - \frac{5}{2}$ inter-clique edges. In particular:
  - $m = 1$ recovers $G^{(1)} \cong G_{11}$ ($\kappa = 6, |V| = 11 = 2\kappa - 1$);
  - $m = 2$ gives $\kappa = 10, |V| = 20 = 2\kappa$ (and dead-vertex subdivision gives $|V| = 2\kappa$ counterexamples for every $\kappa \ge 10$);
  - for all $m \ge 1$, the minimum number of inter-clique edges in any Hamiltonian cycle of $G^{(m)}$ exceeds the conjectured $2(\kappa - 1)$ bound by $m = (\kappa - 2)/4$.

---

## 3. Proof of Theorem 1 (Minimal Counterexample $G_{11}$)

### Definition of $G_{11}$

Let $V(G_{11}) = \{0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10\}$ ($|V| = 11 = 2 \cdot 6 - 1$), partitioned into $\kappa = 6$ non-empty disjoint cliques (corresponding to the proper $6$-coloring `(0, 1, 0, 2, 3, 1, 4, 2, 1, 5, 4)` of $C_{11}$):
$$C_0 = \{0, 2\},\quad C_1 = \{1, 5, 8\},\quad C_2 = \{3, 7\},\quad C_3 = \{4\},\quad C_4 = \{6, 10\},\quad C_5 = \{9\}.$$
Let $H_{11} = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 0)$ be the $11$-cycle with edge set
$$E(H_{11}) = \bigl\{\{i, (i+1) \bmod 11\} : 0 \le i \le 10\bigr\},$$
and let
$$E_{\mathrm{intra}} = \bigcup_{r=0}^5 \binom{C_r}{2} = \bigl\{\{0, 2\},\; \{1, 5\},\; \{1, 8\},\; \{5, 8\},\; \{3, 7\},\; \{6, 10\}\bigr\}.$$
Define $G_{11} = (V(G_{11}), E(H_{11}) \cup E_{\mathrm{intra}})$.

**Validity of the clique partition and inter-clique cycle:**
The sets $C_0, \dots, C_5$ are pairwise disjoint and non-empty with sizes $2+3+2+1+2+1 = 11$. The cyclic distances along $C_{11}$ of the $6$ pairs in $E_{\mathrm{intra}}$ are $2, 4, 4, 3, 4, 4$ (none is $1$ or $10$), so $E(H_{11}) \cap E_{\mathrm{intra}} = \emptyset$. Thus $G_{11}$ is a simple graph on $11$ vertices and $17$ edges, each $C_r$ induces a clique in $G_{11}$, and $H_{11}$ is a Hamiltonian cycle consisting entirely of $11$ inter-clique edges.

The neighborhood lists in $G_{11}$ are:
$$\begin{aligned}
N(0) &= \{10, 1, 2\}, & N(1) &= \{0, 2, 5, 8\}, & N(2) &= \{1, 3, 0\}, & N(3) &= \{2, 4, 7\}, \\
N(4) &= \{3, 5\}, & N(5) &= \{4, 6, 1, 8\}, & N(6) &= \{5, 7, 10\}, & N(7) &= \{6, 8, 3\}, \\
N(8) &= \{7, 9, 1, 5\}, & N(9) &= \{8, 10\}, & N(10) &= \{9, 0, 6\}.
\end{aligned}$$

### Lemma 1: $H_{11}$ is the unique Hamiltonian cycle of $G_{11}$

*Proof.* Let $H'$ be any Hamiltonian cycle of $G_{11}$.

**Step 1 (Forced paths from degree-$2$ vertices).**
Because $\deg_{G_{11}}(4) = 2$ and $\deg_{G_{11}}(9) = 2$, every Hamiltonian cycle $H'$ must contain both edges incident to $4$ and both edges incident to $9$, i.e., the two paths
$$P_4 = (3 - 4 - 5) \qquad\text{and}\qquad P_9 = (8 - 9 - 10).$$

**Step 2 (The chord $\{0, 2\}$ cannot lie in $E(H')$).**
Suppose for contradiction that $\{0, 2\} \in E(H')$. Since $\{0, 1, 2\}$ is a triangle and $|V(G_{11})| = 11 > 3$, $H'$ cannot contain both $\{0, 1\}$ and $\{1, 2\}$. We consider the three remaining cases:

- **Case 2a: $\{0, 1\} \in E(H')$ and $\{1, 2\} \notin E(H')$.**
  1. Vertex $0$ already has two edges $\{0, 2\}, \{0, 1\} \in E(H')$, so $\{0, 10\} \notin E(H')$.
  2. Vertex $10$ has $N(10) = \{9, 0, 6\}$ with $\{9, 10\} \in E(H')$ and $\{0, 10\} \notin E(H')$, forcing $\{6, 10\} \in E(H')$.
  3. Vertex $2$ has $N(2) = \{0, 1, 3\}$ with $\{0, 2\} \in E(H')$ and $\{1, 2\} \notin E(H')$, forcing $\{2, 3\} \in E(H')$.
  4. Combining $\{1, 0\}, \{0, 2\}, \{2, 3\}$ with $P_4 = (3 - 4 - 5)$ yields the $6$-vertex path $1 - 0 - 2 - 3 - 4 - 5$ in $H'$. Therefore $\{1, 5\} \notin E(H')$ (otherwise it closes a $6$-cycle).
  5. Vertex $1$ has $N(1) = \{0, 2, 5, 8\}$ with $\{0, 1\} \in E(H')$ and $\{1, 2\}, \{1, 5\} \notin E(H')$, forcing $\{1, 8\} \in E(H')$.
  6. Combining $6 - 10 - 9 - 8$ with $8 - 1 - 0 - 2 - 3 - 4 - 5$ produces a $10$-vertex path in $H'$ with endpoints $5$ and $6$, missing only vertex $7$. Since every internal vertex of this path already has degree $2$ in $H'$, both neighbors of $7$ in $H'$ must lie in $\{5, 6\}$. However, $N(7) \cap \{5, 6\} = \{6\}$ has size $1 < 2$, a contradiction.

- **Case 2b: $\{1, 2\} \in E(H')$ and $\{0, 1\} \notin E(H')$.**
  1. Vertex $2$ already has two edges $\{0, 2\}, \{1, 2\} \in E(H')$, so $\{2, 3\} \notin E(H')$.
  2. Vertex $3$ has $N(3) = \{2, 4, 7\}$ with $\{3, 4\} \in E(H')$ and $\{2, 3\} \notin E(H')$, forcing $\{3, 7\} \in E(H')$.
  3. Vertex $0$ has $N(0) = \{10, 1, 2\}$ with $\{0, 2\} \in E(H')$ and $\{0, 1\} \notin E(H')$, forcing $\{0, 10\} \in E(H')$.
  4. Combining $\{1, 2\}, \{2, 0\}, \{0, 10\}$ with $P_9 = (10 - 9 - 8)$ yields the $6$-vertex path $1 - 2 - 0 - 10 - 9 - 8$ in $H'$. Therefore $\{1, 8\} \notin E(H')$ (otherwise it closes a $6$-cycle).
  5. Vertex $1$ has $N(1) = \{0, 2, 5, 8\}$ with $\{1, 2\} \in E(H')$ and $\{0, 1\}, \{1, 8\} \notin E(H')$, forcing $\{1, 5\} \in E(H')$.
  6. Combining $7 - 3 - 4 - 5$ with $5 - 1 - 2 - 0 - 10 - 9 - 8$ produces a $10$-vertex path in $H'$ with endpoints $7$ and $8$, missing only vertex $6$. Both neighbors of $6$ in $H'$ must lie in $\{7, 8\}$, but $N(6) \cap \{7, 8\} = \{7\}$ has size $1 < 2$, a contradiction.

- **Case 2c: $\{0, 1\} \notin E(H')$ and $\{1, 2\} \notin E(H')$.**
  1. Vertex $0$ ($N(0) = \{10, 1, 2\}$) with $\{0, 2\} \in E(H')$ and $\{0, 1\} \notin E(H')$ forces $\{0, 10\} \in E(H')$.
  2. Vertex $2$ ($N(2) = \{0, 1, 3\}$) with $\{0, 2\} \in E(H')$ and $\{1, 2\} \notin E(H')$ forces $\{2, 3\} \in E(H')$.
  3. Vertex $1$ ($N(1) = \{0, 2, 5, 8\}$) with $\{0, 1\}, \{1, 2\} \notin E(H')$ forces both $\{1, 5\} \in E(H')$ and $\{1, 8\} \in E(H')$.
  4. Together with $P_4 = (3 - 4 - 5)$ and $P_9 = (8 - 9 - 10)$, these forced edges form the closed $9$-cycle
     $$10 - 0 - 2 - 3 - 4 - 5 - 1 - 8 - 9 - 10$$
     missing vertices $6$ and $7$, a contradiction.

All three cases fail, so $\{0, 2\} \notin E(H')$.

**Step 3 (Forced cascade to $H_{11}$).**
Since $\{0, 2\} \notin E(H')$, vertex $0$ ($N(0) = \{10, 1, 2\}$) forces $\{10, 0\}, \{0, 1\} \in E(H')$, and vertex $2$ ($N(2) = \{0, 1, 3\}$) forces $\{1, 2\}, \{2, 3\} \in E(H')$. Together with $P_4 = (3 - 4 - 5)$ and $P_9 = (8 - 9 - 10)$, $H'$ must contain the $9$-vertex path
$$Q = (8 - 9 - 10 - 0 - 1 - 2 - 3 - 4 - 5)$$
with endpoints $5$ and $8$. Every internal vertex of $Q$ (namely $9, 10, 0, 1, 2, 3, 4$) already has degree $2$ in $H'$, so no other edge incident to any internal vertex can lie in $E(H')$; in particular $\{6, 10\}, \{1, 5\}, \{1, 8\}, \{3, 7\} \notin E(H')$. Furthermore $\{5, 8\} \notin E(H')$ because it would close $Q$ into a $9$-cycle missing $\{6, 7\}$. The only remaining edges of $G_{11}$ available to complete $Q$ through $\{6, 7\}$ are $\{5, 6\}, \{6, 7\}, \{7, 8\}$. Hence $E(H') = E(Q) \cup \{\{5, 6\}, \{6, 7\}, \{7, 8\}\} = E(H_{11})$. $\square$

Since $H_{11}$ is the unique Hamiltonian cycle of $G_{11}$ and contains no edge of $E_{\mathrm{intra}}$, $G_{11}$ refutes Conjecture 12 at $\kappa = 6$, $|V| = 11$.

*(Exact minimality: For $\kappa = 2$, $|V| = 3$, any partition into $2$ non-empty cliques has a clique of size $2$, so $C_3$ has no proper $2$-coloring. For $\kappa \in \{3, 4, 5\}$, `verify.py` exhaustively checks all $5, 70, 1407$ canonical proper $\kappa$-colorings of $C_{2\kappa - 1}$ and confirms every one has a second Hamiltonian cycle using an intra-clique edge. Thus $\kappa = 6$ is the exact minimum.)*

---

## 4. Proof of Theorem 2 (All $\kappa \ge 6$ on $2\kappa - 1$ Vertices)

### Lemma 2 (Dead-Vertex Subdivision)
Suppose $G = (V, E(H) \cup \bigcup_{r=0}^{\kappa-1} E(K(C_r)))$ is a simple graph on $n$ vertices partitioned into $\kappa$ non-empty cliques $C_0, \dots, C_{\kappa - 1}$ whose unique Hamiltonian cycle is $H$ (consisting entirely of inter-clique edges). Assume $G$ contains a singleton clique $C_s = \{s\}$ with an edge $\{s, u\} \in E(H)$, and another clique $C_a$ with $s, u \notin C_a$. Construct $G'$ on $n + 2$ vertices $V' = V \cup \{d, s'\}$ partitioned into $\kappa + 1$ cliques by setting $C'_a = C_a \cup \{d\}$, $C'_\kappa = \{s'\}$, and $C'_r = C_r$ for $r \notin \{a, \kappa\}$, and replacing $\{s, u\}$ in $H$ by the $3$-edge path $s - d - s' - u$ to form $H'$, with $E(G') = E(H') \cup \bigcup_{r=0}^\kappa E(K(C'_r))$. Then $G'$ is a simple graph on $n + 2$ vertices partitioned into $\kappa + 1$ cliques whose **unique** Hamiltonian cycle is $H'$ (consisting entirely of inter-clique edges).

*Proof.* The three new cycle edges $\{s, d\}, \{d, s'\}, \{s', u\}$ connect vertices in distinct cliques ($C_s$ to $C'_a$, $C'_a$ to $C'_\kappa$, and $C'_\kappa$ to the clique of $u$), so $H'$ consists solely of inter-clique edges and $G'$ is simple. In $G'$, both $s$ and $s'$ are singleton cliques, so $\deg_{G'}(s) = \deg_{G'}(s') = 2$. Hence every Hamiltonian cycle $\widetilde{H}$ of $G'$ must contain both edges incident to $s$ (in particular $\{s, d\}$) and both edges incident to $s'$ (namely $\{d, s'\}$ and $\{s', u\}$). Consequently vertex $d$ already has degree $2$ via $\{s, d\}$ and $\{d, s'\}$, so no intra-clique edge joining $d$ to $C_a$ can lie in $E(\widetilde{H})$. Replacing the forced path $s - d - s' - u$ by the single edge $\{s, u\}$ therefore gives a bijection between Hamiltonian cycles of $G'$ and Hamiltonian cycles of $G$. Since $H$ is the unique Hamiltonian cycle of $G$, $H'$ is the unique Hamiltonian cycle of $G'$. $\square$

*Proof of Theorem 2.* Starting from $G_{11}$ ($\kappa = 6$, $n = 11 = 2\kappa - 1$) with singleton $s = 4 \in C_3$, edge $\{4, 5\} \in E(H_{11})$ ($5 \in C_1$), and $C_a = C_0 = \{0, 2\}$ ($4, 5 \notin C_0$), apply Lemma 2 iteratively $\kappa - 6$ times (at step $j \ge 1$, subdividing the edge from the newest singleton to $5$ and adding the new dead vertex to $C_0$). Each step adds $+2$ vertices and $+1$ clique, maintaining $|V'| = 2\kappa' - 1$ and uniqueness of the inter-clique Hamiltonian cycle. $\square$

---

## 5. Proof of Theorem 3 (Infinite Linear-Gap Family $G^{(m)}$ with $|V| = \frac{9}{4}\kappa - \frac{5}{2}$)

### The $9$-Vertex, $4$-Clique Gadget $F_9$

Define the $9$-vertex graph $F_9$ on $V(F_9) = \{0, 1, 2, 3, 4, 5, 6, 7, 8\}$ partitioned into $4$ cliques
$$D_0 = \{0, 2\},\qquad D_1 = \{1, 4, 7\},\qquad D_2 = \{3, 6\},\qquad D_3 = \{5, 8\},$$
with edge set consisting of the intra-clique edges $\bigcup_{r=0}^3 \binom{D_r}{2}$ together with the edges of two vertex-disjoint inter-clique paths:
$$P_{\mathrm{top}} = (4 - 5 - 6 - 7),\qquad P_{\mathrm{bot}} = (3 - 2 - 1 - 0 - 8).$$
Call $\{3, 4\}$ the *left portal pair* and $\{7, 8\}$ the *right portal pair* of $F_9$.

### Lemma 3 (Portal Rigidity of $F_9$)
In $F_9$, suppose $S \subseteq E(F_9)$ is a spanning union of two vertex-disjoint paths whose four endpoints are $\{3, 4, 7, 8\}$ such that one path joins a vertex of $\{3, 4\}$ to a vertex of $\{7, 8\}$ and the other path joins the remaining vertex of $\{3, 4\}$ to the remaining vertex of $\{7, 8\}$. Then necessarily $S = E(P_{\mathrm{top}}) \cup E(P_{\mathrm{bot}})$ (joining $4$ to $7$ and $3$ to $8$).

*Proof.* Add two new degree-$2$ vertices $u, w$ to $F_9$, joining $u$ to $\{3, 4\}$ and $w$ to $\{7, 8\}$. The map $\phi : V(F_9) \cup \{u, w\} \to V(G_{11})$ given by
$$\phi(0)=0,\ \phi(1)=1,\ \phi(2)=2,\ \phi(3)=3,\ \phi(u)=4,\ \phi(4)=5,\ \phi(5)=6,\ \phi(6)=7,\ \phi(7)=8,\ \phi(w)=9,\ \phi(8)=10$$
is an exact graph isomorphism onto $G_{11}$: it sends $P_{\mathrm{top}} \mapsto (5-6-7-8)$, $P_{\mathrm{bot}} \mapsto (3-2-1-0-10)$, $3-u-4 \mapsto 3-4-5$, $7-w-8 \mapsto 8-9-10$, and the cliques $D_0, D_1, D_2, D_3, \{u\}, \{w\}$ onto $C_0, C_1, C_2, C_4, C_3, C_5$. Under either cross-pairing of $\{3, 4\}$ with $\{7, 8\}$ (namely $(3 \leadsto 8, 4 \leadsto 7)$ or $(3 \leadsto 7, 4 \leadsto 8)$), adjoining the two paths $3 - u - 4$ and $7 - w - 8$ to $S$ yields a single spanning cycle of $F_9 \cup \{u, w\} \cong G_{11}$. By Lemma 1, the only Hamiltonian cycle of $G_{11}$ is $H_{11}$, whose preimage under $\phi$ restricts on $F_9$ precisely to $E(P_{\mathrm{top}}) \cup E(P_{\mathrm{bot}})$. $\square$

### Construction of the Chain $G^{(m)}$ ($m \ge 1$)

For any integer $m \ge 1$, take $m$ disjoint copies $F_9^{(0)}, F_9^{(1)}, \dots, F_9^{(m-1)}$ of $F_9$ (with vertex $x$ in copy $i$ denoted $x^{(i)}$) together with two singleton vertices $s_L, s_R$, and add the inter-copy edges:
- at the left end: $\{s_L, 3^{(0)}\}$ and $\{s_L, 4^{(0)}\}$;
- for each $0 \le i \le m - 2$, the $2$-edge cut $E_i = \bigl\{\{7^{(i)}, 4^{(i+1)}\},\; \{8^{(i)}, 3^{(i+1)}\}\bigr\}$;
- at the right end: $\{7^{(m-1)}, s_R\}$ and $\{8^{(m-1)}, s_R\}$.

Partition $V(G^{(m)})$ into $\kappa = 4m + 2$ cliques: the $4$ cliques of each copy $F_9^{(i)}$ plus the two singleton cliques $\{s_L\}$ and $\{s_R\}$. The total number of vertices is
$$|V(G^{(m)})| = 9m + 2 = \frac{9}{4}\kappa - \frac{5}{2} = 2(\kappa - 1) + m.$$
The graph $G^{(m)}$ is simple and contains the Hamiltonian cycle $H^{(m)}$ formed by
$$s_L \to P_{\mathrm{top}}^{(0)} \to P_{\mathrm{top}}^{(1)} \to \dots \to P_{\mathrm{top}}^{(m-1)} \to s_R \to (P_{\mathrm{bot}}^{(m-1)})^{\mathrm{rev}} \to \dots \to (P_{\mathrm{bot}}^{(0)})^{\mathrm{rev}} \to s_L,$$
every edge of which joins vertices in distinct cliques ($9m + 2$ inter-clique edges, $0$ intra-clique edges).

### Proof of Theorem 3 ($H^{(m)}$ is the unique Hamiltonian cycle of $G^{(m)}$)

*Proof.* Let $H'$ be any Hamiltonian cycle of $G^{(m)}$.
1. Since $\deg_{G^{(m)}}(s_L) = \deg_{G^{(m)}}(s_R) = 2$, $H'$ contains $\{s_L, 3^{(0)}\}, \{s_L, 4^{(0)}\}, \{7^{(m-1)}, s_R\}, \{8^{(m-1)}, s_R\}$.
2. For each $0 \le i \le m - 2$, the edge set $E_i = \{\{7^{(i)}, 4^{(i+1)}\}, \{8^{(i)}, 3^{(i+1)}\}\}$ is a $2$-edge cut separating $V_{\le i} = \{s_L\} \cup \bigcup_{j=0}^i V(F_9^{(j)})$ from $V_{> i} = \{s_R\} \cup \bigcup_{j=i+1}^{m-1} V(F_9^{(j)})$. Since both sides are non-empty, $H'$ must cross $E_i$ an even positive number of times, and therefore $E_i \subseteq E(H')$ for every $0 \le i \le m - 2$.
3. It follows that for every $0 \le i \le m - 1$, $S_i := E(H') \cap E(F_9^{(i)})$ is a spanning union of vertex-disjoint paths of $F_9^{(i)}$ whose four degree-$1$ endpoints are precisely $\{3^{(i)}, 4^{(i)}, 7^{(i)}, 8^{(i)}\}$ (all other five vertices of $F_9^{(i)}$ have no incident edges outside $F_9^{(i)}$, so they have degree $2$ in $S_i$).
4. We prove by induction on $i = 0, 1, \dots, m - 1$ that:
   - $(I_i)$ the subgraph of $H'$ on $V_{< i} := \{s_L\} \cup \bigcup_{j=0}^{i-1} V(F_9^{(j)})$ together with the two edges entering $\{3^{(i)}, 4^{(i)}\}$ is a single spanning path of $V_{< i} \cup \{3^{(i)}, 4^{(i)}\}$ with endpoints $3^{(i)}$ and $4^{(i)}$;
   - $(II_i)$ $S_i = E(P_{\mathrm{top}}^{(i)}) \cup E(P_{\mathrm{bot}}^{(i)})$.
   - **Base $i = 0$:** $(I_0)$ holds immediately via the $2$-edge path $3^{(0)} - s_L - 4^{(0)}$.
   - **Step $(I_i) \implies (II_i)$:** If $S_i$ paired $3^{(i)}$ with $4^{(i)}$ (and $7^{(i)}$ with $8^{(i)}$), then the path $3^{(i)} \leadsto 4^{(i)}$ in $S_i$ together with the path of $(I_i)$ would form a closed cycle in $H'$ avoiding $7^{(i)}, 8^{(i)}, s_R$, contradicting that $H'$ is a Hamiltonian cycle. Hence $S_i$ must cross-pair $\{3^{(i)}, 4^{(i)}\}$ with $\{7^{(i)}, 8^{(i)}\}$. By Lemma 3, $S_i = E(P_{\mathrm{top}}^{(i)}) \cup E(P_{\mathrm{bot}}^{(i)})$, proving $(II_i)$.
   - **Step $(I_i) \wedge (II_i) \implies (I_{i+1})$ (for $i \le m - 2$):** Appending $P_{\mathrm{top}}^{(i)}$ ($4^{(i)} \leadsto 7^{(i)}$), $P_{\mathrm{bot}}^{(i)}$ ($3^{(i)} \leadsto 8^{(i)}$), and $E_i = \{\{7^{(i)}, 4^{(i+1)}\}, \{8^{(i)}, 3^{(i+1)}\}\}$ to the spanning path of $(I_i)$ yields a single spanning path of $V_{\le i} \cup \{3^{(i+1)}, 4^{(i+1)}\}$ with endpoints $3^{(i+1)}$ and $4^{(i+1)}$, proving $(I_{i+1})$.
5. By $(II_0), \dots, (II_{m-1})$ together with the forced edges at $s_L, s_R$ and $E_0, \dots, E_{m-2}$, we obtain $E(H') = E(H^{(m)})$. $\square$

**Corollary (Refutation of the $|V| = 2\kappa$ variant for all $\kappa \ge 10$).**
At $m = 2$, $G^{(2)}$ has $\kappa = 10$ cliques and $|V| = 20 = 2\kappa$ vertices, with unique Hamiltonian cycle $H^{(2)}$ using $0$ intra-clique edges. Applying Lemma 2 (dead-vertex subdivision on $\{s_L, 4^{(0)}\}$ adding dead vertices to $D_0^{(0)}$) iteratively $\kappa - 10$ times produces a counterexample on $2\kappa$ vertices and $\kappa$ cliques for every $\kappa \ge 10$.

---

## 6. What Is Settled and What Is Not Established

- **Settled (disproved unconditionally):**
  1. **Conjecture 12 of `ECCC TR98-031` (p. 11):** False for every $\kappa \ge 6$ (with $\kappa = 6, |V| = 11$ proved to be the exact minimum, and uniquely minimal up to symmetry).
  2. **The $2(\kappa - 1)$ inter-clique bound conjecture of `ECCC TR98-031` (p. 11):** False by a linear excess — for all $\kappa = 4m + 2$ ($m \ge 1$), there exist uniquely Hamiltonian $\kappa$-clique-partitioned graphs whose only Hamiltonian cycle uses $\frac{9}{4}\kappa - \frac{5}{2} = 2(\kappa - 1) + \frac{\kappa - 2}{4}$ inter-clique edges.
  3. **The $|V| = 2\kappa$ variant:** Also false for every $\kappa \ge 10$.
- **Not established:**
  - Whether a weaker linear bound $B_\kappa = O(\kappa)$ (with constant $\ge 9/4$) holds in Lemma 9 of `TR98-031`, or whether the accompanying algorithmic conjecture (Abstract p. 1 & §4.1 Remark p. 12: computing optimal `Graph TSP` / `TSP(1,2)` tours in uniform $n^{O(\kappa)}$ time given a $\kappa$-clique partition) can be proved by a different technique. Our disproof refutes the proposed $2(\kappa - 1)$ / Conjecture 12 route to that algorithmic bound, but leaves the algorithmic $n^{O(\kappa)}$ complexity of `Graph TSP` / `TSP(1,2)` open.
  - This document has not undergone external peer review and is not yet formalized in Lean.
