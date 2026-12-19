# $\mathsf{NP}$-Completeness of the $\{I_4, \mathrm{diamond}\}$-Free Graph Sandwich Problem

## Definitions and Notation

All graphs considered are finite, simple, and undirected. For a graph $G = (V, E)$, let $N_G(v) = \{u \in V : uv \in E\}$ and $N_G[v] = N_G(v) \cup \{v\}$, and let $\overline{G} = (V, \binom{V}{2} \setminus E)$ denote the complement of $G$. We write:
- $K_r$ for the complete graph on $r$ vertices and $I_r = \overline{K_r}$ for the edgeless graph on $r$ vertices;
- $\mathrm{diamond}$ for the unique $4$-vertex simple graph with $5$ edges ($K_4$ minus one edge);
- $\overline{\mathrm{diamond}} = K_2 + 2K_1$ for the unique $4$-vertex simple graph with $1$ edge (one edge and two isolated vertices).

Notice that a $4$-vertex simple graph $F$ is uniquely determined by its edge count when $|E(F)| \in \{0, 1, 5, 6\}$:
- $|E(F)| = 0 \iff F \cong I_4$;
- $|E(F)| = 1 \iff F \cong K_2 + 2K_1 = \overline{\mathrm{diamond}}$;
- $|E(F)| = 5 \iff F \cong \mathrm{diamond}$;
- $|E(F)| = 6 \iff F \cong K_4$.

For a set $\mathcal{F}$ of graphs, a graph $G$ is **$\mathcal{F}$-free** if no induced subgraph of $G$ is isomorphic to any member of $\mathcal{F}$. Clearly $G$ is $\{I_4, \mathrm{diamond}\}$-free if and only if $\overline{G}$ is $\{K_4, K_2 + 2K_1\}$-free.

The **$\mathcal{F}$-free Graph Sandwich Problem** (decision version), denoted $\mathrm{SP}(\mathcal{F}\text{-free})$, takes as input a pair $(G_1, G_2)$ of simple graphs on a common vertex set $V$ with $E(G_1) \subseteq E(G_2)$, and asks whether there exists an $\mathcal{F}$-free graph $G = (V, E)$ with $E(G_1) \subseteq E \subseteq E(G_2)$. Let $\mathcal{SW}_{\mathcal{F}}(G_1, G_2)$ denote the set of all such graphs $G$.

By taking complements,
$$G \in \mathcal{SW}_{\{I_4, \mathrm{diamond}\}}(G_1, G_2) \iff \overline{G} \in \mathcal{SW}_{\{K_4, K_2 + 2K_1\}}(\overline{G_2}, \overline{G_1}),$$
so the polynomial-time (logspace) involution $(G_1, G_2) \mapsto (\overline{G_2}, \overline{G_1})$ reduces $\mathrm{SP}(\{I_4, \mathrm{diamond}\}\text{-free})$ and $\mathrm{SP}(\{K_4, K_2 + 2K_1\}\text{-free})$ to each other.

---

## Theorem 1 (Chromatic Bound)

**Theorem 1.** *Every finite $\{K_4, K_2 + 2K_1\}$-free graph $G = (V, E)$ is $5$-colorable, i.e., $\chi(G) \le 5$.*

*(Remark on sharpness: the $5$-wheel $W_5$ on $6$ vertices is $\{K_4, K_2 + 2K_1\}$-free and has $\chi(W_5) = 4$, so the maximum chromatic number of $\{K_4, K_2 + 2K_1\}$-free graphs is either $4$ or $5$.)*

### Proof of Theorem 1

Let $G = (V, E)$ be a finite $\{K_4, K_2 + 2K_1\}$-free graph.

#### Case 1: $G$ is $K_3$-free.

If $E = \emptyset$, then $\chi(G) \le 1 \le 5$ (or $0$ if $V = \emptyset$). Otherwise, pick any edge $ab \in E$. Define:
$$I_1 := N_G(a) \cup \{b\}, \qquad I_2 := N_G(b) \cup \{a\}, \qquad R := V \setminus (N_G[a] \cup N_G[b]).$$
- $I_1$ and $I_2$ are disjoint: $a \notin I_1$ (no self-loops), $b \notin I_2$, and $N_G(a) \cap N_G(b) = \emptyset$ because $G$ is $K_3$-free.
- $I_1$ is an independent set: any edge $xy$ with $x, y \in N_G(a)$ forms a triangle $\{a, x, y\}$, and any edge $bx$ with $x \in N_G(a)$ forms a triangle $\{a, b, x\}$, contradicting $K_3$-freeness. By symmetry, $I_2$ is an independent set.
- Clearly $V = I_1 \sqcup I_2 \sqcup R$.
- $R$ is a clique: if $r_1, r_2 \in R$ are distinct and $r_1 r_2 \notin E$, then the $4$-vertex set $\{a, b, r_1, r_2\}$ has $ab$ as its unique edge (since $r_1, r_2 \notin N_G[a] \cup N_G[b]$), inducing $K_2 + 2K_1$, a contradiction.
- Since $G$ is $K_3$-free and $R$ is a clique, $|R| \le 2$.

Assigning color $0$ to $I_1$, color $1$ to $I_2$, and distinct colors from $\{2, 3\}$ to the vertices of $R$ yields a proper $4$-coloring (hence a proper $5$-coloring) of $G$.

#### Case 2: $G$ contains a triangle $T = \{a, b, c\}$.

For every vertex $v \in V \setminus T$, we have $|N_G(v) \cap T| \le 2$, because $|N_G(v) \cap T| = 3$ would make $T \cup \{v\}$ induce $K_4$. Thus $V \setminus T$ partitions into:
- $R := \{v \in V \setminus T : N_G(v) \cap T = \emptyset\}$;
- $S_x := \{v \in V \setminus T : N_G(v) \cap T = \{x\}\}$ for each $x \in T$;
- $D := \{v \in V \setminus T : |N_G(v) \cap T| = 2\} = D_{ab} \sqcup D_{bc} \sqcup D_{ac}$, where $D_{xy} := \{v \in V \setminus T : N_G(v) \cap T = \{x, y\}\}$.

Let $W := R \sqcup S_a \sqcup S_b \sqcup S_c$, so $V = T \sqcup W \sqcup D$, and let $B := G[T \cup W]$ be the induced subgraph on $T \cup W$.

**Claim 1 (Structural bounds on $W$).**
1. *$R$ is a clique of size $|R| \le 3$.*
2. *For each $x \in T$, $S_x$ is a clique of size $|S_x| \le 2$.*
3. *Every vertex in $R$ is adjacent to every vertex in $S_a \cup S_b \cup S_c$.*
4. *If $|R| = 3$, then $S_a = S_b = S_c = \emptyset$.*
5. *If $|R| = 2$, then $|S_x| \le 1$ for every $x \in T$, and at most two of $S_a, S_b, S_c$ are nonempty.*
6. *If $|R| = 1$ and two of $S_a, S_b, S_c$ have size $2$, then the third is empty.*

*Proof of Claim 1.*
1. If $r_1, r_2 \in R$ are distinct and non-adjacent, then $\{a, b, r_1, r_2\}$ has only the edge $ab$, inducing $K_2 + 2K_1$, a contradiction. Thus $R$ is a clique, and $K_4$-freeness gives $|R| \le 3$.
2. Fix $x \in T$, and let $\{y, z\} = T \setminus \{x\}$. If $u, v \in S_x$ are distinct and non-adjacent, then $\{y, z, u, v\}$ has only the edge $yz$, inducing $K_2 + 2K_1$, a contradiction. Thus $S_x$ is a clique. Moreover, $S_x \cup \{x\}$ is a clique, so $K_4$-freeness gives $|S_x| \le 2$.
3. Let $r \in R$ and $u \in S_x$, and let $\{y, z\} = T \setminus \{x\}$. Neither $r$ nor $u$ is adjacent to $y$ or $z$, while $yz \in E$. If $ru \notin E$, then $\{y, z, r, u\}$ induces $K_2 + 2K_1$, a contradiction.
4. By (1)–(3), $R \cup S_x$ is a clique for each $x \in T$. If $|R| = 3$ and $u \in S_x$, then $R \cup \{u\}$ induces $K_4$, a contradiction.
5. Similarly, if $|R| = 2$ and $|S_x| = 2$, then $R \cup S_x$ induces $K_4$. Suppose $|R| = 2$ and $s_a \in S_a$, $s_b \in S_b$, $s_c \in S_c$. For any distinct $x, y \in T$, if $s_x s_y \in E$, then $R \cup \{s_x, s_y\}$ induces $K_4$ (by (1) and (3)), a contradiction. Thus $\{s_a, s_b, s_c\}$ is an independent set, and $\{a, s_a, s_b, s_c\}$ has only the edge $a s_a$, inducing $K_2 + 2K_1$, a contradiction.
6. Suppose $R = \{r\}$, $S_a = \{a_1, a_2\}$, $S_b = \{b_1, b_2\}$, and $c_1 \in S_c$. By (3), $r$ is complete to $S_a \cup S_b \cup S_c$, so $K_4$-freeness implies that $G[S_a \cup S_b \cup S_c]$ is $K_3$-free.
   - If $c_1$ had no neighbor in $S_a$, then $\{a_1, a_2, c_1, b\}$ would have only the edge $a_1 a_2$ (since $b$ is non-adjacent to $S_a$ and $S_c$), inducing $K_2 + 2K_1$. Since $G[S_a \cup \{c_1\}]$ is $K_3$-free and $a_1 a_2 \in E$, $c_1$ is adjacent to **exactly one** vertex of $S_a$; relabeling, assume $c_1 a_1 \in E$ and $c_1 a_2 \notin E$.
   - Symmetrically, $c_1$ is adjacent to exactly one vertex of $S_b$; relabeling, assume $c_1 b_1 \in E$ and $c_1 b_2 \notin E$.
   - Then $a_1 b_1 \notin E$ (else $\{c_1, a_1, b_1\}$ is a triangle in $G[S_a \cup S_b \cup S_c]$).
   - For $b_1$, if $b_1 a_2 \notin E$, then $\{a_1, a_2, b_1, c\}$ would have only the edge $a_1 a_2$, inducing $K_2 + 2K_1$; hence $b_1 a_2 \in E$.
   - Symmetrically, $a_1 b_2 \in E$ (else $\{b_1, b_2, a_1, c\} \cong K_2 + 2K_1$).
   - Look at $\{a_2, b_2, c_1, c\}$: $c_1 c \in E$, while $c a_2, c b_2, c_1 a_2, c_1 b_2 \notin E$. Thus $a_2 b_2 \in E$ (otherwise $\{a_2, b_2, c_1, c\}$ induces $K_2 + 2K_1$).
   - Then $\{a_1, a_2, b_2\}$ is a triangle in $G[S_a \cup S_b \cup S_c]$ (since $a_1 a_2, a_1 b_2, a_2 b_2 \in E$), so $R \cup \{a_1, a_2, b_2\}$ induces $K_4$, a contradiction! $\square$

*(Remark: Even without invoking Claim 1(5)–(6), those tuples simply produce $0$ valid base graphs upon exhaustive enumeration in Appendix A and `verify.py`.)*

Relabeling $T = \{a, b, c\}$ so that $|S_a| \ge |S_b| \ge |S_c|$, Claim 1 implies that the size tuple $(|R|, |S_a|, |S_b|, |S_c|)$ belongs to the following $22$ tuples:
- $|R| = 0$: $(0,0,0,0), (0,1,0,0), (0,1,1,0), (0,1,1,1), (0,2,0,0), (0,2,1,0), (0,2,1,1), (0,2,2,0), (0,2,2,1), (0,2,2,2)$;
- $|R| = 1$: $(1,0,0,0), (1,1,0,0), (1,1,1,0), (1,1,1,1), (1,2,0,0), (1,2,1,0), (1,2,1,1), (1,2,2,0)$;
- $|R| = 2$: $(2,0,0,0), (2,1,0,0), (2,1,1,0)$;
- $|R| = 3$: $(3,0,0,0)$.

*(For completeness, `(2,1,1,1)`, `(1,2,2,1)`, and `(1,2,2,2)` are excluded by Claim 1(5)–(6) and also verified empty by exhaustive enumeration.)*

Fix the vertex labeling $V(B) = \{0, 1, \dots, n_b - 1\}$ where $T = \{0, 1, 2\}$, $R = \{3, \dots, 3 + |R| - 1\}$, and $S_a, S_b, S_c$ occupy consecutive intervals thereafter (so $W = \{3, \dots, n_b - 1\}$ and $n_b = 3 + |R| + |S_a| + |S_b| + |S_c| \le 9$). By Claim 1(1)–(3), all edges of $B$ are completely fixed except for the subset of cross-edges between distinct sets $S_x, S_y$ ($x \neq y$). The maximum number of cross-edges is $2\cdot 2 + 2\cdot 2 + 2\cdot 2 = 12$ (in tuple $(0, 2, 2, 2)$), giving $2^{12} = 4{,}096$ candidates; summed over all $22$ tuples (plus the $3$ empty tuples), there are exactly $8{,}847$ candidate base graphs.

**Claim 2 (Exhaustive Base Classification and Type-Coloring Criterion).**
For any induced base graph $B = G[T \cup W]$ with $V(B) = \{0, \dots, n_b - 1\}$, $T = \{0, 1, 2\}$, and $W = \{3, \dots, n_b - 1\}$, define the **signature** (or **type**) of a vertex $v \in D$ to be the pair $(\mathrm{tm}(v), \mathrm{wm}(v))$ where:
$$\mathrm{tm}(v) := \sum_{t \in N_G(v) \cap T} 2^t \in \{3, 5, 6\}, \qquad \mathrm{wm}(v) := \sum_{i=0}^{|W|-1} \mathbf{1}[(3+i) \in N_G(v)] \cdot 2^i \in \{0, \dots, 2^{|W|}-1\}.$$
Let $N_B(\tau) \subseteq V(B)$ denote the subset of base vertices encoded by $\tau = (\mathrm{tm}, \mathrm{wm})$.

Define the set of **feasible $D$-types** $\mathcal{D}(B)$ to consist of all pairs $\tau = (\mathrm{tm}, \mathrm{wm}) \in \{3, 5, 6\} \times \{0, \dots, 2^{|W|}-1\}$ such that adding a single vertex $u$ to $B$ with neighborhood $N_B(\tau)$ produces a $\{K_4, K_2 + 2K_1\}$-free graph (i.e., for every $3$-subset $\{x, y, z\} \subseteq V(B)$, the induced subgraph on $\{x, y, z, u\}$ has edge count not in $\{1, 6\}$).

For two feasible $D$-types $\tau_1 = (\mathrm{tm}_1, \mathrm{wm}_1)$ and $\tau_2 = (\mathrm{tm}_2, \mathrm{wm}_2)$ in $\mathcal{D}(B)$, define the conflict relation $\tau_1 \sim_B \tau_2$ to hold if and only if:
1. $\mathrm{tm}_1 \neq \mathrm{tm}_2$, AND
2. for every $2$-subset $\{x, y\} \subseteq V(B)$, adding two adjacent vertices $u_1, u_2$ with $N_B(u_1) = N_B(\tau_1)$, $N_B(u_2) = N_B(\tau_2)$, and $u_1 u_2 \in E$ creates neither $K_4$ nor $K_2 + 2K_1$ on $\{x, y, u_1, u_2\}$ (i.e., the edge count $\mathbf{1}[xy \in E(B)] + \mathbf{1}[x \in N_B(\tau_1)] + \mathbf{1}[y \in N_B(\tau_1)] + \mathbf{1}[x \in N_B(\tau_2)] + \mathbf{1}[y \in N_B(\tau_2)] + 1$ does not lie in $\{1, 6\}$).

**Lemma (Type-Coloring Extension).** *Suppose there exists a coloring $c : V(B) \cup \mathcal{D}(B) \to \{0, 1, 2, 3, 4\}$ such that:*
- *(C1) $c|_{V(B)}$ is a proper $5$-coloring of $B$;*
- *(C2) for every $\tau \in \mathcal{D}(B)$ and every $x \in N_B(\tau)$, $c(\tau) \neq c(x)$;*
- *(C3) for every pair $\tau_1, \tau_2 \in \mathcal{D}(B)$ with $\tau_1 \sim_B \tau_2$, $c(\tau_1) \neq c(\tau_2)$.*

*Then every finite $\{K_4, K_2 + 2K_1\}$-free graph $G$ whose base subgraph $G[T \cup W]$ is isomorphic to $B$ (via an isomorphism sending $T \mapsto \{0,1,2\}$ and $W \mapsto \{3, \dots, n_b - 1\}$) is $5$-colorable.*

*Proof of Lemma.* Relabeling $V(G)$ so that $G[T \cup W] = B$ (with $T = \{0,1,2\}$ and $W = \{3, \dots, n_b - 1\}$), define $\tilde{c} : V(G) \to \{0, 1, 2, 3, 4\}$ by:
$$\tilde{c}(x) := \begin{cases} c(x) & \text{if } x \in V(B), \\ c(\tau(x)) & \text{if } x \in D, \end{cases}$$
where $\tau(x) = (\mathrm{tm}(x), \mathrm{wm}(x))$. First, $\tilde{c}$ is well-defined because for every $x \in D$, $G[V(B) \cup \{x\}]$ is an induced subgraph of $G$, hence $\{K_4, K_2 + 2K_1\}$-free, so $\tau(x) \in \mathcal{D}(B)$. Next, consider any edge $uv \in E(G)$:
- If $u, v \in V(B)$, then $\tilde{c}(u) = c(u) \neq c(v) = \tilde{c}(v)$ by (C1).
- If $u \in V(B)$ and $v \in D$, then $u \in N_B(\tau(v))$, so $\tilde{c}(v) = c(\tau(v)) \neq c(u) = \tilde{c}(u)$ by (C2).
- If $u, v \in D$, then we must have $\mathrm{tm}(u) \neq \mathrm{tm}(v)$: otherwise $N_G(u) \cap T = N_G(v) \cap T$ is a pair $\{x, y\} \subset T$ of adjacent vertices, so $\{x, y, u, v\}$ induces $K_4$ in $G$, a contradiction. Moreover, for every $2$-subset $\{x, y\} \subseteq V(B)$, the induced subgraph $G[\{x, y, u, v\}]$ is $\{K_4, K_2 + 2K_1\}$-free (with $uv \in E(G)$), so its edge count is not in $\{1, 6\}$. Hence $\tau(u) \sim_B \tau(v)$, and therefore $\tilde{c}(u) = c(\tau(u)) \neq c(\tau(v)) = \tilde{c}(v)$ by (C3).

*(Note: two distinct vertices $u, v \in D$ with the exact same type $\tau(u) = \tau(v)$ can never be adjacent, since they share $\mathrm{tm}(u) = \mathrm{tm}(v)$ and would form a $K_4$ with their two common neighbors in $T$.)* Hence $\tilde{c}$ is a proper $5$-coloring of $G$. $\square$

**Completing Case 2.** Exhaustive enumeration over all $22$ size tuples (plus the $3$ excluded empty tuples) covers all $8{,}847$ cross-edge assignments, yielding exactly $153$ valid $\{K_4, K_2 + 2K_1\}$-free labeled base graphs. Under the symmetry group $S_3$ (permuting $T$ while preserving group sizes $|S_0| \ge |S_1| \ge |S_2|$) times $S_{|R|} \times S_{|S_a|} \times S_{|S_b|} \times S_{|S_c|}$, these $153$ graphs fall into exactly **$43$ pairwise non-isomorphic canonical base graphs** $B_1, \dots, B_{43}$.

Appendix A exhibits an explicit coloring $c : V(B_i) \cup \mathcal{D}(B_i) \to \{0, 1, 2, 3, 4\}$ (with $c(0) = 0, c(1) = 1, c(2) = 2$) satisfying conditions (C1), (C2), and (C3) for every $i \in \{1, \dots, 43\}$. (Every base graph $B_i$, its exact feasible set $\mathcal{D}(B_i)$, its conflict graph $\sim_{B_i}$, and the validity of (C1)–(C3) are checked exactly and deterministically with zero floating-point arithmetic by `verify.py`.)

By the Type-Coloring Extension Lemma, every finite $\{K_4, K_2 + 2K_1\}$-free graph containing a triangle is $5$-colorable. Combining Cases 1 and 2 completes the proof of Theorem 1. $\square$

---

## Theorem 2 ($\mathsf{NP}$-Completeness)

**Theorem 2.** *The $\{I_4, \mathrm{diamond}\}$-free Graph Sandwich Problem (decision version) — and equivalently the $\{K_4, K_2 + 2K_1\}$-free Graph Sandwich Problem — is $\mathsf{NP}$-complete.*

### Proof of Theorem 2

**Membership in $\mathsf{NP}$.** Given an instance $(G_1, G_2)$ on $n = |V|$ vertices, nondeterministically guess an edge set $E$ with $E(G_1) \subseteq E \subseteq E(G_2)$, and verify in $O(n^4)$ deterministic time that no $4$-element subset of $V$ induces $0$ edges ($I_4$) or $5$ edges ($\mathrm{diamond}$) in $G = (V, E)$.

**$\mathsf{NP}$-hardness.** We reduce from the approximate graph coloring promise problem $\mathrm{PCSP}(K_3, K_5)$: given a finite simple graph $H = (V, E_H)$ promised to be either $3$-colorable or not $5$-colorable, decide which case holds. By Barto, Bulín, Krokhin, and Opršal (*Algebraic approach to promise constraint satisfaction*, *J. ACM* 68(4), Article 28, July 2021, DOI `10.1145/3457606`; `arXiv:1811.00970v3`, Theorem `thm:hardness-k-vs-2k-1` with $k = 3$), $\mathrm{PCSP}(K_3, K_5)$ is unconditionally $\mathsf{NP}$-hard.

Consider the polynomial-time (indeed logspace) map sending a finite simple graph $H = (V, E_H)$ to the $\mathrm{SP}(\{K_4, K_2 + 2K_1\}\text{-free})$ instance
$$(G_1, G_2) := \bigl((V, E_H),\; (V, \textstyle\binom{V}{2})\bigr),$$
or equivalently (by complementation) to the $\mathrm{SP}(\{I_4, \mathrm{diamond}\}\text{-free})$ instance
$$(G_1', G_2') := \bigl((V, \emptyset),\; \overline{H}\bigr).$$

*(Completeness.)* Suppose $H$ is $3$-colorable, with proper $3$-coloring $\phi : V \to \{0, 1, 2\}$. Define $G = (V, E_G)$ to be the complete $3$-partite graph with parts $\phi^{-1}(0), \phi^{-1}(1), \phi^{-1}(2)$, i.e., $uv \in E_G \iff \phi(u) \neq \phi(v)$. Because $\phi$ is a proper coloring of $H$, we have $E_H \subseteq E_G \subseteq \binom{V}{2}$. For any $4$-vertex subset $Q \subseteq V$, the partition of $Q$ across the three color classes has size profile $(4)$, $(3, 1)$, $(2, 2)$, or $(2, 1, 1)$ (up to reordering). Counting edges between distinct parts gives:
- profile $(4)$: $0$ edges ($I_4$);
- profile $(3, 1)$: $3 \cdot 1 = 3$ edges ($K_{1,3}$);
- profile $(2, 2)$: $2 \cdot 2 = 4$ edges ($C_4$);
- profile $(2, 1, 1)$: $2 \cdot 1 + 2 \cdot 1 + 1 \cdot 1 = 5$ edges ($\mathrm{diamond}$).

In no case is the edge count $1$ or $6$. Hence $G$ is $\{K_4, K_2 + 2K_1\}$-free (and $\overline{G}$, a disjoint union of at most $3$ cliques, is $\{I_4, \mathrm{diamond}\}$-free), so $(G_1, G_2)$ is a yes-instance of $\mathrm{SP}(\{K_4, K_2 + 2K_1\}\text{-free})$ and $(G_1', G_2')$ is a yes-instance of $\mathrm{SP}(\{I_4, \mathrm{diamond}\}\text{-free})$.

*(Soundness.)* Suppose $(G_1, G_2)$ is a yes-instance of $\mathrm{SP}(\{K_4, K_2 + 2K_1\}\text{-free})$ (equivalently, $(G_1', G_2')$ is a yes-instance of $\mathrm{SP}(\{I_4, \mathrm{diamond}\}\text{-free})$). Then there exists a $\{K_4, K_2 + 2K_1\}$-free graph $G = (V, E_G)$ with $E_H \subseteq E_G$. By Theorem 1, $G$ admits a proper $5$-coloring $\psi : V \to \{0, 1, 2, 3, 4\}$. Since $H$ is a spanning subgraph of $G$, $\psi$ is also a proper $5$-coloring of $H$. Contrapositively, if $H$ is not $5$-colorable, then $(G_1, G_2)$ and $(G_1', G_2')$ are no-instances.

Since computing $\overline{H}$ takes $O(|V|^2)$ time, $\mathrm{PCSP}(K_3, K_5)$ reduces in polynomial time to both $\mathrm{SP}(\{K_4, K_2 + 2K_1\}\text{-free})$ and $\mathrm{SP}(\{I_4, \mathrm{diamond}\}\text{-free})$. Hence both problems are $\mathsf{NP}$-complete. $\square$

---

## Appendix A: Explicit $5$-Coloring Type Certificates for All $43$ Canonical Base Graphs

In every row below, $T = \{0, 1, 2\}$ receives colors $c(0) = 0, c(1) = 1, c(2) = 2$; $W = \{3, \dots, n_b - 1\}$ receives the listed color tuple $c(W) = [c(3), \dots, c(n_b - 1)]$; edges $uv \in E(B)$ are written compactly as `uv` (all vertex indices lie in $\{0, \dots, 8\}$); and each valid $D$-type is written `(tm,wm):c`, where `tm` $= \sum_{t \in N_B(\tau) \cap T} 2^t \in \{3, 5, 6\}$ and `wm` $= \sum_{i=0}^{|W|-1} \mathbf{1}[(3+i) \in N_B(\tau)] 2^i$. There are $43$ canonical base graphs and $418$ valid $D$-type entries in total.

| # | $(|R|,|S_a|,|S_b|,|S_c|)$ | $n_b$ | Canonical Base Edges $E(B)$ | $c(W)$ | Valid $D$-Type Colors `(tm,wm):c` |
|---:|:---:|---:|---|---|---|
| 1 | `(0,0,0,0)` | 3 | `01 02 12` | `[]` | `(3,0):2, (5,0):1, (6,0):0` |
| 2 | `(0,1,0,0)` | 4 | `01 02 03 12` | `[1]` | `(3,0):2, (3,1):2, (5,0):1, (5,1):3, (6,0):0, (6,1):0` |
| 3 | `(0,1,1,0)` | 5 | `01 02 03 12 14` | `[1, 0]` | `(3,0):2, (3,3):2, (5,1):3, (5,2):1, (5,3):3, (6,1):0, (6,2):4, (6,3):4` |
| 4 | `(0,1,1,0)` | 5 | `01 02 03 12 14 34` | `[1, 0]` | `(3,1):2, (3,2):2, (3,3):2, (5,0):1, (5,1):3, (5,2):1, (5,3):3, (6,0):0, (6,1):0, (6,2):4, (6,3):4` |
| 5 | `(0,1,1,1)` | 6 | `01 02 03 12 14 25 34` | `[1, 0, 0]` | `(3,3):2, (3,5):2, (3,6):2, (3,7):2, (5,2):1, (5,5):3, (5,7):3, (6,1):0, (6,6):3, (6,7):3` |
| 6 | `(0,1,1,1)` | 6 | `01 02 03 12 14 25 34 35` | `[1, 0, 0]` | `(3,2):2, (3,3):2, (3,5):2, (3,6):2, (3,7):2, (5,3):3, (5,4):1, (5,5):3, (5,6):1, (5,7):3, (6,0):0, (6,1):0, (6,6):4, (6,7):3` |
| 7 | `(0,1,1,1)` | 6 | `01 02 03 12 14 25 34 35 45` | `[4, 3, 1]` | `(3,1):3, (3,2):2, (3,3):2, (3,5):3, (3,6):2, (5,1):3, (5,3):1, (5,4):4, (5,5):3, (5,6):4, (6,2):0, (6,3):0, (6,4):4, (6,5):0, (6,6):4` |
| 8 | `(0,2,0,0)` | 5 | `01 02 03 04 12 34` | `[1, 2]` | `(3,1):2, (3,2):3, (5,1):4, (5,2):1, (6,0):0, (6,1):0, (6,2):0, (6,3):0` |
| 9 | `(0,2,1,0)` | 6 | `01 02 03 04 12 15 34 35` | `[1, 2, 0]` | `(3,1):2, (3,6):3, (5,2):1, (5,5):4, (5,6):1, (6,2):0, (6,3):0, (6,4):3, (6,5):3, (6,6):3, (6,7):3` |
| 10 | `(0,2,1,0)` | 6 | `01 02 03 04 12 15 34 35 45` | `[1, 2, 0]` | `(3,5):2, (3,6):3, (5,1):4, (5,2):1, (5,5):4, (5,6):1, (6,0):0, (6,1):0, (6,2):0, (6,3):0, (6,4):3, (6,5):3, (6,6):3` |
| 11 | `(0,2,1,1)` | 7 | `01 02 03 04 12 15 26 34 35 46` | `[1, 2, 0, 0]` | `(3,9):2, (3,14):3, (5,6):1, (5,13):4, (6,3):0, (6,12):3, (6,13):3, (6,14):3, (6,15):3` |
| 12 | `(0,2,1,1)` | 7 | `01 02 03 04 12 15 26 34 35 36 45` | `[1, 2, 0, 0]` | `(3,6):3, (3,13):2, (3,14):3, (5,5):4, (5,10):1, (5,14):1, (6,2):0, (6,3):0, (6,12):3, (6,13):3, (6,14):3` |
| 13 | `(0,2,1,1)` | 7 | `01 02 03 04 12 15 26 34 35 36 45 46` | `[1, 2, 0, 0]` | `(3,5):2, (3,6):3, (3,13):2, (3,14):3, (5,9):4, (5,10):1, (5,13):4, (5,14):1, (6,0):0, (6,1):0, (6,2):0, (6,3):0, (6,12):3, (6,13):3, (6,14):3` |
| 14 | `(0,2,1,1)` | 7 | `01 02 03 04 12 15 26 34 35 36 56` | `[1, 2, 0, 3]` | `(3,6):4, (3,9):2, (3,14):4, (5,5):3, (5,10):1, (5,14):1, (6,6):4, (6,7):3, (6,10):0, (6,11):0, (6,12):4, (6,14):4` |
| 15 | `(0,2,1,1)` | 7 | `01 02 03 04 12 15 26 34 35 46 56` | `[1, 2, 0, 1]` | `(3,1):2, (3,9):2, (3,14):3, (5,2):1, (5,6):1, (5,13):3, (6,5):3, (6,7):3, (6,10):0, (6,11):0, (6,12):3, (6,13):3, (6,14):3, (6,15):3` |
| 16 | `(0,2,1,1)` | 7 | `01 02 03 04 12 15 26 34 35 36 45 56` | `[1, 2, 0, 3]` | `(3,6):4, (3,14):4, (5,1):3, (5,5):3, (5,10):1, (5,14):1, (6,6):4, (6,8):0, (6,9):0, (6,10):0, (6,11):0, (6,12):4, (6,14):4` |
| 17 | `(0,2,2,0)` | 7 | `01 02 03 04 12 15 16 34 35 46 56` | `[1, 2, 0, 3]` | `(3,6):3, (3,9):2, (5,5):4, (5,10):1, (5,13):4, (5,14):1, (6,5):3, (6,7):3, (6,10):0, (6,11):0` |
| 18 | `(0,2,2,0)` | 7 | `01 02 03 04 12 15 16 34 35 36 45 56` | `[1, 2, 0, 2]` | `(3,5):2, (5,2):1, (5,6):1, (5,9):3, (5,10):1, (5,14):1, (6,6):4, (6,8):0, (6,9):0, (6,10):0, (6,11):0` |
| 19 | `(0,2,2,1)` | 8 | `01 02 03 04 12 15 16 27 34 35 37 46 56 57` | `[1, 2, 0, 3, 4]` | `(3,22):3, (3,25):2, (5,13):4, (5,26):1, (5,30):1, (6,7):3, (6,26):0, (6,27):0` |
| 20 | `(0,2,2,1)` | 8 | `01 02 03 04 12 15 16 27 34 35 36 37 45 56 67` | `[1, 2, 0, 2, 0]` | `(3,21):2, (5,18):1, (5,22):1, (5,26):1, (5,30):1, (6,10):0, (6,11):0, (6,22):3` |
| 21 | `(0,2,2,1)` | 8 | `01 02 03 04 12 15 16 27 34 35 36 45 47 56 67` | `[1, 2, 0, 2, 0]` | `(3,5):2, (3,21):2, (5,6):1, (5,14):1, (5,25):3, (6,9):0, (6,11):0, (6,22):3` |
| 22 | `(0,2,2,1)` | 8 | `01 02 03 04 12 15 16 27 34 35 37 46 47 56 57` | `[1, 2, 0, 3, 3]` | `(3,9):2, (3,22):4, (3,25):2, (5,26):1, (5,30):1, (6,5):3, (6,7):3, (6,26):0` |
| 23 | `(0,2,2,1)` | 8 | `01 02 03 04 12 15 16 27 34 35 36 37 45 47 56 67` | `[1, 2, 0, 2, 0]` | `(3,5):2, (3,21):2, (5,18):1, (5,22):1, (5,26):1, (5,30):1, (6,8):0, (6,9):0, (6,10):0, (6,11):0, (6,22):3` |
| 24 | `(0,2,2,1)` | 8 | `01 02 03 04 12 15 16 27 34 35 37 46 47 56 57 67` | `[1, 2, 0, 3, 4]` | `(3,6):3, (3,9):2, (3,22):3, (3,25):2` |
| 25 | `(0,2,2,2)` | 9 | `01 02 03 04 12 15 16 27 28 34 35 37 46 48 56 57 68 78` | `[1, 2, 0, 3, 4, 0]` | `(3,54):3, (3,57):2, (5,30):1, (5,45):4, (6,27):0, (6,39):3` |
| 26 | `(0,2,2,2)` | 9 | `01 02 03 04 12 15 16 27 28 34 35 36 37 45 48 56 58 67 78` | `[1, 2, 0, 2, 0, 1]` | `(3,53):2, (5,26):1, (5,30):1, (6,42):0, (6,43):0` |
| 27 | `(0,2,2,2)` | 9 | `01 02 03 04 12 15 16 27 28 34 35 36 37 45 47 48 56 58 67 78` | `[1, 2, 0, 2, 0, 1]` | `(3,37):2, (3,53):2, (5,26):1, (5,30):1, (6,40):0, (6,41):0, (6,42):0, (6,43):0` |
| 28 | `(0,2,2,2)` | 9 | `01 02 03 04 12 15 16 27 28 34 35 36 37 45 47 48 56 58 67 68 78` | `[1, 2, 0, 2, 0, 1]` | `(3,5):2, (3,21):2, (3,37):2, (3,53):2, (5,18):1, (5,22):1, (5,26):1, (5,30):1, (6,40):0, (6,41):0, (6,42):0, (6,43):0` |
| 29 | `(1,0,0,0)` | 4 | `01 02 12` | `[0]` | `(3,0):2, (3,1):2, (5,0):1, (5,1):1, (6,0):0, (6,1):3` |
| 30 | `(1,1,0,0)` | 5 | `01 02 04 12 34` | `[0, 1]` | `(3,1):2, (3,2):2, (3,3):2, (5,1):1, (5,2):3, (5,3):3, (6,0):0, (6,1):4, (6,2):0, (6,3):4` |
| 31 | `(1,1,1,0)` | 6 | `01 02 04 12 15 34 35` | `[0, 1, 2]` | `(3,1):2, (3,6):3, (3,7):3, (5,2):3, (5,3):3, (5,5):1, (5,6):3, (5,7):3, (6,3):4, (6,4):0, (6,5):4, (6,6):0, (6,7):4` |
| 32 | `(1,1,1,0)` | 6 | `01 02 04 12 15 34 35 45` | `[4, 3, 2]` | `(3,3):2, (3,5):3, (3,6):4, (5,1):1, (5,2):4, (5,3):1, (5,5):3, (5,6):4, (6,1):0, (6,3):0, (6,4):0, (6,5):3, (6,6):0` |
| 33 | `(1,1,1,1)` | 7 | `01 02 04 12 15 26 34 35 36 45` | `[4, 3, 2, 0]` | `(3,6):4, (3,11):2, (3,13):3, (3,14):4, (5,5):3, (5,10):4, (5,11):1, (5,14):4, (6,3):0, (6,12):4, (6,13):3, (6,14):4` |
| 34 | `(1,1,1,1)` | 7 | `01 02 04 12 15 26 34 35 36 45 46` | `[4, 3, 2, 0]` | `(3,5):3, (3,6):4, (3,13):3, (3,14):4, (5,9):1, (5,10):4, (5,13):3, (5,14):4, (6,1):0, (6,3):0, (6,12):4, (6,13):3, (6,14):4` |
| 35 | `(1,2,0,0)` | 6 | `01 02 04 05 12 34 35 45` | `[4, 3, 2]` | `(3,3):2, (3,5):3, (5,3):1, (5,5):3, (6,0):4, (6,1):0, (6,2):4, (6,3):0, (6,4):4, (6,5):3, (6,6):4` |
| 36 | `(1,2,1,0)` | 7 | `01 02 04 05 12 16 34 35 36 45 46` | `[0, 1, 2, 2]` | `(3,3):2, (3,13):3, (5,5):1, (5,13):1, (6,5):3, (6,8):0, (6,9):3, (6,10):0, (6,12):0, (6,13):3, (6,14):0` |
| 37 | `(1,2,1,1)` | 8 | `01 02 04 05 12 16 27 34 35 36 37 45 46 57` | `[0, 1, 2, 2, 1]` | `(3,19):2, (5,13):1, (6,24):0, (6,25):3, (6,26):0, (6,28):0, (6,30):0` |
| 38 | `(1,2,1,1)` | 8 | `01 02 04 05 12 16 27 34 35 36 37 45 46 57 67` | `[0, 1, 2, 2, 1]` | `(3,3):2, (3,19):2, (5,5):1, (5,13):1, (6,24):0, (6,26):0, (6,28):0, (6,30):0` |
| 39 | `(1,2,2,0)` | 8 | `01 02 04 05 12 16 17 34 35 36 37 45 46 57 67` | `[0, 1, 2, 2, 3]` | `(3,13):3, (3,19):2` |
| 40 | `(2,0,0,0)` | 5 | `01 02 12 34` | `[0, 1]` | `(3,1):2, (3,2):2, (3,3):2, (5,1):1, (5,2):3, (5,3):3, (6,1):4, (6,2):0, (6,3):4` |
| 41 | `(2,1,0,0)` | 6 | `01 02 05 12 34 35 45` | `[4, 3, 2]` | `(3,3):2, (3,5):3, (3,6):4, (5,3):1, (5,5):3, (5,6):4, (6,1):0, (6,2):0, (6,3):0, (6,5):3, (6,6):4` |
| 42 | `(2,1,1,0)` | 7 | `01 02 05 12 16 34 35 36 45 46` | `[0, 1, 2, 2]` | `(3,3):2, (3,13):3, (3,14):3, (5,5):1, (5,6):3, (5,13):1, (5,14):3, (6,9):4, (6,10):0, (6,13):4, (6,14):0` |
| 43 | `(3,0,0,0)` | 6 | `01 02 12 34 35 45` | `[4, 3, 2]` | `(3,3):2, (3,5):3, (3,6):4, (5,3):1, (5,5):3, (5,6):4, (6,3):0, (6,5):3, (6,6):4` |
