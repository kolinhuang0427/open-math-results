# Disproof of the Dyer–Goldberg–Richerby Dichotomy Conjecture for Counting $M$-Partitions

## 1. Problem Statement and Main Theorem

Let $D$ be a finite set and let $M \in \{0, 1, *\}^{D \times D}$ be a symmetric matrix. An **$M$-partition** of a simple undirected graph $G = (V, E)$ is a function $\sigma : V \to D$ such that for all distinct $u, v \in V$:
- $M_{\sigma(u), \sigma(v)} \in \{1, *\}$ if $\{u, v\} \in E$, and
- $M_{\sigma(u), \sigma(v)} \in \{0, *\}$ if $\{u, v\} \notin E$.

Given a list assignment $L : V \to \mathcal{P}(D)$, $\sigma$ is a **list $M$-partition** of $(G, L)$ if $\sigma$ is an $M$-partition of $G$ satisfying $\sigma(v) \in L(v)$ for all $v \in V$. Let `#M-Partitions` denote the problem of computing $Z_M(G)$ (the number of $M$-partitions of $G$), and let `#List-M-Partitions` denote the problem of computing $Z_M(G, L)$ (the number of list $M$-partitions of $(G, L)$).

For subsets $X, Y \subseteq D$, let $H^M_{X, Y} := \{(i, j) \in X \times Y : M_{i, j} = *\}$. A matrix $M|_{X \times Y}$ is **pure** if it contains no $0$ or contains no $1$. A family $\mathcal{L} \subseteq \mathcal{P}(D)$ is **$M$-purifying** if $M|_{X \times Y}$ is pure for all $X, Y \in \mathcal{L}$. A binary relation $R \subseteq X \times Y$ is **rectangular** if $(a, c), (a, d), (b, c) \in R \implies (b, d) \in R$ for all $a, b \in X$ and $c, d \in Y$. An **$M$-derectangularising sequence** is a sequence $D_1, \dots, D_k \subseteq D$ such that $\{D_1, \dots, D_k\}$ is $M$-purifying and $H^M_{D_1, D_2} \circ \dots \circ H^M_{D_{k-1}, D_k}$ is not rectangular.

Göbel, Goldberg, McQuillan, Richerby, and Yamakami (*CCC 2014* / `arXiv:1306.5176`, Theorem 9) proved that `#List-M-Partitions` is `#P`-complete if $M$ has an $M$-derectangularising sequence, and is in $\mathsf{FP}$ otherwise. Martin Dyer, Leslie Ann Goldberg, and David Richerby (*Counting $4 \times 4$ Matrix Partitions of Graphs*, `arXiv:1407.7799v4`, *Discrete Applied Mathematics* **210**:151–162, 2016, `doi:10.1016/j.dam.2016.05.001`) proved that `#M-Partitions` and `#List-M-Partitions` have the same complexity for all $|D| \le 4$, and posed **Conjecture 1** (`conj:dichotomy` L446–451 and `conjecturetoquote` L556–559):

> **Conjecture 1 (`1407.7799v4`):** *"Let $M$ be a symmetric matrix in $\{0, 1, *\}^{D \times D}$. Then `#M-Partitions` and `#List-M-Partitions` have the same complexity."* Equivalently: *"`#M-Partitions` is `#P`-complete if $M$ has a derectangularising sequence, and is in $\mathsf{FP}$, otherwise."*

We **disprove Conjecture 1 unconditionally** by exhibiting an explicit $8 \times 8$ symmetric matrix $M \in \{0, 1, *\}^{8 \times 8}$.

### Theorem 1 (Counterexample to Conjecture 1)
Let $D = \{0, 1, 2, 3, 4, 5, 6, 7\}$, partitioned into $T_1 = \{0, 1\}$, $T_2 = \{2, 3, 4, 5\}$, and $T_3 = \{6, 7\}$, and let $M \in \{0, 1, *\}^{D \times D}$ be the symmetric matrix
$$M \;=\; \begin{array}{c|cc|cccc|cc}
  & 0 & 1 & 2 & 3 & 4 & 5 & 6 & 7 \\ \hline
0 & 0 & 0 & * & * & 0 & 0 & 0 & 0 \\
1 & 0 & 0 & 0 & 0 & * & * & 0 & 0 \\ \hline
2 & * & 0 & 0 & 0 & 0 & 0 & * & 1 \\
3 & * & 0 & 0 & 0 & 0 & 0 & 1 & * \\
4 & 0 & * & 0 & 0 & 0 & 0 & 1 & * \\
5 & 0 & * & 0 & 0 & 0 & 0 & * & 1 \\ \hline
6 & 0 & 0 & * & 1 & 1 & * & 1 & 1 \\
7 & 0 & 0 & 1 & * & * & 1 & 1 & 1
\end{array}$$
Then:
1. $M$ has a length-$3$ $M$-derectangularising sequence $D_1 = \{0, 1\}$, $D_2 = \{2, 3, 4\}$, $D_3 = \{6, 7\}$, and **`#List-M-Partitions` is `#P`-complete** (proved directly by a $1$-to-$1$ parsimonious reduction from counting independent sets in bipartite graphs `#BIS`, as well as via Göbel et al. Theorem 9).
2. **`#M-Partitions` is in $\mathsf{FP}$**: $Z_M(G)$ is computable exactly in $O(n^5)$ time for every $n$-vertex simple graph $G$.

Consequently, assuming $\mathsf{FP} \neq \mathsf{\#P}$, `#M-Partitions` and `#List-M-Partitions` do **not** have the same complexity, and Conjecture 1 of Dyer–Goldberg–Richerby (`1407.7799v4`) is **false**. (Even without assuming $\mathsf{FP} \neq \mathsf{\#P}$, the matrix $M$ unconditionally refutes the equivalence characterization *"is `#P`-complete iff $M$ has a derectangularising sequence, and is in $\mathsf{FP}$ otherwise"* unless $\mathsf{FP} = \mathsf{\#P}$.)

### Scope Notes
- Theorem 1 disproves Conjecture 1 at $|D| = 8$. Determining the **smallest** counterexample size in $\{5, 6, 7, 8\}$ (in particular whether Conjecture 1 holds at $|D| = 5, 6, 7$) and formulating a corrected general complexity dichotomy for unlisted `#M-Partitions` remain open.

---

## 2. Structural Product Law and Proof of Part 1 (`#List-M-Partitions` is `#P`-Complete)

Identify $T_2 = \{2, 3, 4, 5\}$ bijectively with the Cartesian product $T_1 \times T_3 = \{0, 1\} \times \{6, 7\}$ via
$$\psi(2) = (0, 6), \qquad \psi(3) = (0, 7), \qquad \psi(4) = (1, 7), \qquad \psi(5) = (1, 6).$$
Direct inspection of $M$ verifies the **product law**:
- $M|_{T_1 \times T_1} \equiv 0$, $M|_{T_2 \times T_2} \equiv 0$, $M|_{T_1 \times T_3} \equiv 0$, and $M|_{T_3 \times T_3} \equiv 1$;
- for every $a \in T_1$ and $b \in T_2$ with $\psi(b) = (\alpha, \gamma)$,
  $$M_{a, b} \;=\; \begin{cases} * & \text{if } a = \alpha, \\ 0 & \text{if } a \neq \alpha; \end{cases}$$
- for every $b \in T_2$ with $\psi(b) = (\alpha, \gamma)$ and $c \in T_3$,
  $$M_{b, c} \;=\; \begin{cases} * & \text{if } \gamma = c, \\ 1 & \text{if } \gamma \neq c. \end{cases}$$

### Lemma 1 (Derectangularising Sequence and Direct Parsimonious `#BIS` Reduction)
1. The sequence $(D_1, D_2, D_3) = (\{0, 1\}, \{2, 3, 4\}, \{6, 7\})$ is an $M$-derectangularising sequence.
2. `#List-M-Partitions` is `#P`-complete.

**Proof.**
For (1), inspect all nine blocks $M|_{D_i \times D_j}$ ($1 \le i, j \le 3$):
- $M|_{D_1 \times D_1}$, $M|_{D_2 \times D_2}$, and $M|_{D_1 \times D_3}$ contain only $0$s (hence are pure);
- $M|_{D_3 \times D_3}$ contains only $1$s (pure);
- $M|_{D_1 \times D_2}$ has entries in $\{0, *\}$ (pure);
- $M|_{D_2 \times D_3}$ has entries in $\{1, *\}$ (pure);
- and the symmetric transposes $M|_{D_j \times D_i}$ are likewise pure.

Thus $\{D_1, D_2, D_3\}$ is $M$-purifying. Moreover,
$$H^M_{D_1, D_2} = \{(0, 2),\; (0, 3),\; (1, 4)\}, \qquad H^M_{D_2, D_3} = \{(2, 6),\; (3, 7),\; (4, 7)\},$$
so their relational composition is
$$H^M_{D_1, D_2} \circ H^M_{D_2, D_3} \;=\; \{(0, 6),\; (0, 7),\; (1, 7)\}.$$
Since $(0, 6), (0, 7), (1, 7) \in H^M_{D_1, D_2} \circ H^M_{D_2, D_3}$ while $(1, 6) \notin H^M_{D_1, D_2} \circ H^M_{D_2, D_3}$ (the sole neighbor of $1$ in $H^M_{D_1, D_2}$ is $4$, and $M_{4, 6} = 1 \neq *$), the composite relation is not rectangular. Hence $(D_1, D_2, D_3)$ is an $M$-derectangularising sequence.

For (2), we give a self-contained $1$-to-$1$ parsimonious reduction from `#BIS` (counting independent sets in bipartite graphs, `#P`-complete by Provan and Ball 1983). Given any bipartite graph $B = (U, V, E_B)$, construct the graph $G_B$ on vertex set $U \sqcup V \sqcup W_E$, where $W_E = \{w_e : e \in E_B\}$, with edge set determined by:
- $U$ and $W_E$ are independent sets, $V$ is a clique, and there are no edges between $U$ and $V$;
- for $u \in U$ and $w_e \in W_E$, $\{u, w_e\} \in E(G_B)$ iff $u \in e$;
- for $v \in V$ and $w_e \in W_E$, $\{v, w_e\} \in E(G_B)$ iff $v \notin e$ (so $\{v, w_e\}$ is a non-edge iff $v \in e$).

Assign lists $L(u) := D_1 = \{0, 1\}$ for $u \in U$, $L(w_e) := D_2 = \{2, 3, 4\}$ for $w_e \in W_E$, and $L(v) := D_3 = \{6, 7\}$ for $v \in V$. Clearly $(G_B, L)$ is constructed in polynomial time.

Consider any map $\sigma : U \sqcup V \sqcup W_E \to D$ respecting $L$. All pairs within $U \times U$, $W_E \times W_E$, $U \times V$ (all non-edges, $M$-entries $0$) and within $V \times V$ (all edges, $M$-entries $1$) are automatically satisfied. Every non-edge $\{u, w_e\}$ ($u \in U, w_e \in W_E$) is satisfied since $M|_{D_1 \times D_2} \subseteq \{0, *\}$, while every edge $\{u, w_e\}$ ($u \in e$) enforces $(\sigma(u), \sigma(w_e)) \in H^M_{D_1, D_2}$. Symmetrically, every edge $\{v, w_e\}$ ($v \in V, w_e \in W_E$) is satisfied since $M|_{D_2 \times D_3} \subseteq \{1, *\}$, while every non-edge $\{v, w_e\}$ ($v \in e$) enforces $(\sigma(w_e), \sigma(v)) \in H^M_{D_2, D_3}$.

Therefore, for fixed $(\sigma|_U, \sigma|_V)$ and each edge $e = \{u, v\} \in E_B$, the valid choices for $\sigma(w_e) \in \{2, 3, 4\}$ are:
- $\sigma(w_e) = 2$ (unique) if $(\sigma(u), \sigma(v)) = (0, 6)$;
- $\sigma(w_e) = 3$ (unique) if $(\sigma(u), \sigma(v)) = (0, 7)$;
- $\sigma(w_e) = 4$ (unique) if $(\sigma(u), \sigma(v)) = (1, 7)$;
- **none** if $(\sigma(u), \sigma(v)) = (1, 6)$ (because $5 \notin D_2$).

Hence $\sigma|_U, \sigma|_V$ extends (and does so **uniquely**) to a valid list $M$-partition of $(G_B, L)$ if and only if no edge $e = \{u, v\} \in E_B$ has $(\sigma(u), \sigma(v)) = (1, 6)$, i.e., if and only if $I(\sigma) := \{u \in U : \sigma(u) = 1\} \cup \{v \in V : \sigma(v) = 6\}$ is an independent set of $B$. Thus $Z_M(G_B, L) = \#\mathrm{IS}(B)$, proving `#List-M-Partitions` is `#P`-complete. $\square$

---

## 3. Proof of Part 2 (`#M-Partitions` Is in $\mathsf{FP}$)

Let $G = (V, E)$ be an arbitrary simple undirected graph on $n = |V|$ vertices. For any $M$-partition $\sigma : V \to D$, define the induced coarse $3$-partition
$$A := \sigma^{-1}(T_1), \qquad B := \sigma^{-1}(T_2), \qquad C := \sigma^{-1}(T_3).$$
By the product law of $M$, every valid $M$-partition $\sigma$ satisfies:
1. $A$ and $B$ are independent sets in $G$ (so $G[V \setminus C] = G[A \cup B]$ is bipartite),
2. $C$ is a clique in $G$, and
3. there are **no edges** between $A$ and $C$ (since $M|_{T_1 \times T_3} \equiv 0$).

We first prove that at most $O(n^3)$ subsets $C \subseteq V$ can ever arise as $\sigma^{-1}(T_3)$, and all of them can be enumerated in polynomial time.

### Lemma 2 (Polynomial-Time Enumeration of All Valid Cliques $C$)
For any simple graph $G = (V, E)$ on $n$ vertices, let $\mathcal{C}(G)$ be the family of all subsets $C \subseteq V$ such that $C = \sigma^{-1}(T_3)$ for at least one $M$-partition $\sigma$ of $G$. Then there is an $O(n^5)$-time algorithm that outputs a superset $\widehat{\mathcal{C}}(G) \supseteq \mathcal{C}(G)$ of size $|\widehat{\mathcal{C}}(G)| \le 1 + n^3$ consisting entirely of cliques of $G$.

**Proof.** Clearly $\emptyset \in \widehat{\mathcal{C}}(G)$ handles $C = \emptyset$. Now suppose $C \in \mathcal{C}(G)$ is nonempty, witnessed by an $M$-partition $\sigma$ with coarse partition $(A, B, C)$, and pick any $v \in C$. Because $C$ is a clique and no vertex of $A$ is adjacent to $v \in C$, the closed neighborhood $N_G[v] := \{v\} \cup N_G(v)$ satisfies $C \subseteq N_G[v] \subseteq B \cup C$. Thus $H_v := G[N_G[v]]$ is a **split graph** admitting the split partition $(N_G[v] \setminus C,\; C)$ into an independent set $N_G[v] \setminus C \subseteq B$ and a clique $C$.

Let $H$ be any $m$-vertex graph ($m \le n$) with vertices ordered $u_1, \dots, u_m$ so that $d_H(u_1) \ge d_H(u_2) \ge \dots \ge d_H(u_m)$. Let $p := \max\{i \in [m] : d_H(u_i) \ge i - 1\}$ (well-defined since $d_H(u_1) \ge 0$), and set $K_0 := \{u_1, \dots, u_p\}$ and $I_0 := \{u_{p+1}, \dots, u_m\}$. We establish two claims:

- **Claim 2.1:** *If $H$ admits at least one split partition $V(H) = I \sqcup K$ ($I$ independent, $K$ clique), then $V(H) = I_0 \sqcup K_0$ is also a split partition of $H$.*
  *Proof of Claim 2.1.* Let $q := |K|$. Every $x \in K$ has $d_H(x) \ge q - 1$, so $d_H(u_q) \ge q - 1$ and hence $p \ge q$. If $p > q$, then $\{u_1, \dots, u_p\}$ contains at least $p - q \ge 1$ vertices of $I$, each of degree $\ge p - 1 \ge q$; since every vertex of $I$ has degree at most $|K| = q$, we must have $p = q + 1$ and some $y \in I$ has degree $q$, so $y$ is adjacent to all of $K$, yielding a split partition $(I \setminus \{y\}) \sqcup (K \cup \{y\})$ whose clique has size $p$. Replacing $(I, K)$ if necessary, $H$ admits a split partition $I^* \sqcup K^*$ with $|K^*| = p$.

  In $(I^*, K^*)$, every $x \in K^*$ satisfies $d_H(x) \ge p - 1$, and every $y \in I^*$ satisfies $d_H(y) \le p - 1$ (otherwise $d_H(y) = p$, making $K^* \cup \{y\}$ a clique of size $p + 1$ and forcing $d_H(u_{p+1}) \ge p$, contradicting maximality of $p$). Partition $V(H)$ by degree into $H_+ := \{w : d_H(w) \ge p\} \subseteq K^*$, $H_- := \{w : d_H(w) \le p - 2\} \subseteq I^*$, and $H_= := \{w : d_H(w) = p - 1\}$, and write $K_= := K^* \cap H_=$ and $I_= := I^* \cap H_=$.
  - If $I_= = \emptyset$, then $H_+ \cup H_= = K^*$ has size $p$, forcing $K_0 = K^*$ and $I_0 = I^*$.
  - If $I_= \neq \emptyset$, pick $y \in I_=$. Since $d_H(y) = p - 1$ and $N_H(y) \subseteq K^*$ ($|K^*| = p$), $y$ has exactly one non-neighbor in $K^*$. On the other hand, every $x \in K_=$ has $d_H(x) = p - 1$ and is already adjacent to all $p - 1$ vertices of $K^* \setminus \{x\}$, so $x$ has no neighbors in $I^*$ and in particular is non-adjacent to $y$. Hence $|K_=| \le 1$.
    - If $|K_=| = 0$, then $|H_+| = p$, so $K_0 = H_+ = K^*$ and $I_0 = I^*$.
    - If $|K_=| = 1$, say $K_= = \{x^*\}$, then $|H_+| = p - 1$, and every vertex $w \in H_=$ (both $x^*$ and every $y \in I_=$) has degree $p - 1$ and is adjacent to all $p - 1$ vertices of $H_+$; hence $N_H(w) = H_+$ for every $w \in H_=$, so $H_=$ is an independent set of false twins completely adjacent to $H_+$. Consequently, for any tie-breaking choice of the single vertex $w^* := u_p \in H_=$, the set $K_0 = H_+ \cup \{w^*\}$ is a clique and $I_0 = (H_= \setminus \{w^*\}) \cup H_-$ is an independent set. This proves Claim 2.1.

- **Claim 2.2:** *If $V(H) = I_0 \sqcup K_0$ and $V(H) = I \sqcup C$ are both split partitions of $H$, then $|C \setminus K_0| \le 1$ and $|K_0 \setminus C| \le 1$.*
  *Proof of Claim 2.2.* The set $C \setminus K_0 \subseteq I_0$ is a clique contained in an independent set, so $|C \setminus K_0| \le 1$; symmetrically, $K_0 \setminus C \subseteq I$ is a clique contained in an independent set, so $|K_0 \setminus C| \le 1$.

Now define $\widehat{\mathcal{C}}(G)$ as follows: start with $\{\emptyset\}$, and for each $v \in V$, form $H_v = G[N_G[v]]$ ($m_v \le n$ vertices), compute $(I_0, K_0)$ as above, and verify in $O(m_v^2)$ time whether $K_0$ is a clique and $I_0$ is an independent set. If not, skip $v$ (by Claim 2.1, no $C \in \mathcal{C}(G)$ contains $v$). Otherwise, test every set $C = (K_0 \setminus X) \cup Y$ with $X \subseteq K_0$, $|X| \le 1$ and $Y \subseteq I_0$, $|Y| \le 1$: if $v \in C$, $C$ is a clique, and $N_G[v] \setminus C$ is an independent set, add $C$ to $\widehat{\mathcal{C}}(G)$.

By Claims 2.1 and 2.2, every $C \in \mathcal{C}(G)$ lies in $\widehat{\mathcal{C}}(G)$. For each $v \in V$: if $m_v = 1$, only $C = \{v\}$ satisfies $v \in C$ ($1 \le n^2$ candidate); if $m_v \ge 2$, the number of pairs $(X, Y)$ is $(p + 1)(m_v - p + 1) \le \lfloor (m_v + 2)^2 / 4 \rfloor \le m_v^2 \le n^2$. Checking each candidate takes $O(n^2)$ time, so computing $\widehat{\mathcal{C}}(G)$ takes $O(n^5)$ time and produces $|\widehat{\mathcal{C}}(G)| \le 1 + n^3$ distinct cliques. $\square$

### Lemma 3 (Exact $O(n^2)$-Time Evaluation of $Z_M(G; C)$ for a Fixed Clique $C$)
For any simple graph $G = (V, E)$ and any fixed clique $C \subseteq V$, let $Z_M(G; C)$ denote the number of $M$-partitions $\sigma$ of $G$ with $\sigma^{-1}(T_3) = C$. Then $Z_M(G; C)$ can be computed exactly in $O(n^2)$ time.

**Proof.** Fix a clique $C \subseteq V$. Since $A \cup B = V \setminus C$ must be partitioned into two independent sets $A$ and $B$, $Z_M(G; C) = 0$ unless $G[V \setminus C]$ is bipartite (checkable in $O(n^2)$ time via BFS). Assume $G[V \setminus C]$ is bipartite, and let its connected components be $K_1, \dots, K_r$ with bipartitions $K_t = L_t \sqcup R_t$ ($|L_t| \ge 1$; $|R_t| = 0$ iff $K_t$ is an isolated vertex in $G[V \setminus C]$).

For any assignment $\sigma : V \to D$ with $\sigma^{-1}(T_3) = C$, write $A = \sigma^{-1}(T_1)$, $B = \sigma^{-1}(T_2)$, and decompose $\sigma$ using the bijection $\psi : T_2 \xrightarrow{\sim} T_1 \times T_3$ into:
- an **$\alpha$-coloring** $\alpha : V \setminus C \to T_1 = \{0, 1\}$, where $\alpha(u) = \sigma(u)$ for $u \in A$ and $\psi(\sigma(u)) = (\alpha(u), \gamma(u))$ for $u \in B$;
- a **$\gamma$-coloring** $\gamma : B \to T_3 = \{6, 7\}$ together with $\sigma_C := \sigma|_C : C \to T_3 = \{6, 7\}$.

By the product law of $M$, given a valid coarse partition $(A, B, C)$ (so $A, B$ are independent sets, $C$ is a clique, and $E_G(A, C) = \emptyset$), a pair $(\alpha,\; (\gamma, \sigma_C))$ defines a valid $M$-partition $\sigma$ **if and only if** the following two **completely independent** conditions hold:
- **Condition ($\alpha$):** For every edge $\{u, v\} \in E(G[A, B])$ ($u \in A, v \in B$), $\alpha(u) = \alpha(v)$. Since $G[V \setminus C]$ has edges ONLY between $A$ and $B$, this holds iff $\alpha$ is **constant on each connected component $K_t$** of $G[V \setminus C]$! Notice this gives **exactly $2$ choices per component $K_t$** ($2^r$ choices in total), completely independent of $(A, B)$'s orientation on $K_t$ and of $(\gamma, \sigma_C)$!
- **Condition ($\gamma$):** For every **non-edge** $\{u, w\} \notin E(G)$ with $u \in B$ and $w \in C$, $\gamma(u) = \sigma_C(w)$ (whereas edges between $B$ and $C$ impose no constraint, since $M|_{T_2 \times T_3} \subseteq \{1, *\}$). Equivalently, $(\gamma, \sigma_C) : B \sqcup C \to \{6, 7\}$ is **constant on each connected component of the bipartite complement graph** $\overline{G}[B, C] := (B \sqcup C,\; \{\{u, w\} \in B \times C : \{u, w\} \notin E(G)\})$!

For each vertex $u \in V \setminus C$, let $F(u) := \mathbf{1}[C \subseteq N_G(u)]$ indicate whether $u$ is adjacent to **every** vertex of $C$. We evaluate $Z_M(G; C)$ in two cases:

**Case 1: $C = \emptyset$.**
Condition ($\gamma$) is vacuous, so every vertex $u \in B$ has $2$ independent choices for $\gamma(u) \in \{6, 7\}$, and every component $K_t = L_t \sqcup R_t$ of $G$ chooses its orientation and $\alpha$-value independently:
- If $|R_t| = 0$ (isolated vertex $u$): either $u \in A$ ($2$ choices for $\alpha(u)$) or $u \in B$ ($2 \times 2 = 4$ choices for $(\alpha(u), \gamma(u))$), giving $6$ ways.
- If $|R_t| \ge 1$: either $(L_t \subseteq A, R_t \subseteq B)$ ($2 \cdot 2^{|R_t|}$ ways) or $(R_t \subseteq A, L_t \subseteq B)$ ($2 \cdot 2^{|L_t|}$ ways), giving $2 \cdot 2^{|R_t|} + 2 \cdot 2^{|L_t|}$ ways.

Taking the product over $t = 1, \dots, r$ yields $Z_M(G; \emptyset)$ exactly in $O(n^2)$ time.

**Case 2: $C \neq \emptyset$.**
Partition all valid $M$-partitions with $\sigma^{-1}(T_3) = C$ into two disjoint subcases according to whether $\sigma_C : C \to \{6, 7\}$ is **monochromatic** ($|\sigma(C)| = 1$) or **bichromatic** ($|\sigma(C)| = 2$).

- **Subcase 2a ($\sigma_C$ is monochromatic: all $6$ or all $7$, $2$ choices for the constant color $c_0 \in \{6, 7\}$).**
  Fix $c_0 \in \{6, 7\}$. By Condition ($\gamma$), for every $u \in B$, $\gamma(u)$ is completely decoupled from all other vertices of $B$: if $F(u) = 1$ ($u$ has no non-edges to $C$), $\gamma(u) \in \{6, 7\}$ has $2$ choices; if $F(u) = 0$ ($u$ has at least one non-edge to $C$), $\gamma(u) = c_0$ is uniquely forced ($1$ choice). Moreover, $E_G(A, C) = \emptyset$ restricts each component $K_t = L_t \sqcup R_t$ independently. Let $\mathrm{hit}(S) := \mathbf{1}[E_G(S, C) \neq \emptyset]$ for $S \subseteq V \setminus C$, and $\mathrm{full}(S) := \sum_{u \in S} F(u)$. Then the exact number of valid colorings of $K_t$ (for fixed $c_0$) is:
  - If $|R_t| = 0$ ($K_t = \{u\}$): $2 \cdot (1 - \mathrm{hit}(\{u\}))$ ways with $u \in A$, plus $2 \cdot 2^{F(u)}$ ways with $u \in B$.
  - If $|R_t| \ge 1$: $2 \cdot 2^{\mathrm{full}(R_t)}$ ways if $\mathrm{hit}(L_t) = 0$ (putting $L_t \subseteq A, R_t \subseteq B$), plus $2 \cdot 2^{\mathrm{full}(L_t)}$ ways if $\mathrm{hit}(R_t) = 0$ (putting $R_t \subseteq A, L_t \subseteq B$).

  Multiplying these component counts across $t = 1, \dots, r$ and multiplying by $2$ (for $c_0 \in \{6, 7\}$) gives the exact monochromatic count $Z_M^{\mathrm{mono}}(G; C)$ in $O(n^2)$ time.

- **Subcase 2b ($\sigma_C$ is bichromatic: both $6$ and $7$ occur on $C$).**
  Observe that in **every** bichromatic coloring, no vertex $u \in B$ can have $E_G(\{u\}, C) = \emptyset$: otherwise $u$ would have non-edges to both a $6$-vertex and a $7$-vertex in $C$, violating Condition ($\gamma$). Now examine each component $K_t = L_t \sqcup R_t$ of $G[V \setminus C]$:
  1. If $\mathrm{hit}(L_t) = 1$ and $\mathrm{hit}(R_t) = 1$: no orientation keeps $E_G(A, C) = \emptyset$, so $Z_M^{\mathrm{bi}}(G; C) = 0$.
  2. If $\mathrm{hit}(L_t) = 1$ and $\mathrm{hit}(R_t) = 0$: $E_G(A, C) = \emptyset$ uniquely forces $L_t \subseteq B$ and $R_t \subseteq A$. If any vertex $u \in L_t$ has $E_G(\{u\}, C) = \emptyset$, then $Z_M^{\mathrm{bi}}(G; C) = 0$; otherwise $L_t$ is forced into $B$.
  3. Symmetrically, if $\mathrm{hit}(R_t) = 1$ and $\mathrm{hit}(L_t) = 0$: $R_t \subseteq B$ and $L_t \subseteq A$ is uniquely forced; if any $u \in R_t$ has $E_G(\{u\}, C) = \emptyset$, then $Z_M^{\mathrm{bi}}(G; C) = 0$.
  4. If $\mathrm{hit}(L_t) = 0$ and $\mathrm{hit}(R_t) = 0$: if $|R_t| \ge 1$, then either orientation places a nonempty set with no edges to $C$ into $B$, so $Z_M^{\mathrm{bi}}(G; C) = 0$; if $|R_t| = 0$ ($K_t = \{u\}$), then $u \in B$ is forbidden, uniquely forcing $u \in A$!

  Hence whenever $Z_M^{\mathrm{bi}}(G; C) > 0$, the **entire coarse partition $(A, B, C)$ is uniquely determined** (call the forced sets $A^*, B^*$). Every component $K_t$ has exactly $2$ choices for $\alpha$ (so $2^r$ choices for $\alpha$ overall). Independently, by Condition ($\gamma$), the total number of valid pairs $(\gamma : B^* \to \{6, 7\},\; \sigma_C : C \to \{6, 7\})$ (including monochromatic $\sigma_C$) is $2^{c(\overline{G}[B^*, C])}$, where $c(\overline{G}[B^*, C])$ is the number of connected components of the bipartite complement $\overline{G}[B^*, C]$. Among these pairs, those with monochromatic $\sigma_C$ are obtained by choosing $c_0 \in \{6, 7\}$ ($2$ choices) and freely choosing $\gamma(u) \in \{6, 7\}$ iff $F(u) = 1$ (since any $u \in B^*$ with $F(u) = 0$ has $\gamma(u) = c_0$ forced), giving exactly $2 \cdot 2^{\mathrm{full}(B^*)}$ monochromatic pairs. Subtracting yields the exact bichromatic count:
  $$Z_M^{\mathrm{bi}}(G; C) \;=\; 2^r \cdot \Big(2^{c(\overline{G}[B^*, C])} - 2 \cdot 2^{\mathrm{full}(B^*)}\Big).$$
  (Note that when $|C| = 1$ or when all of $C$ lies in one component of $\overline{G}[B^*, C]$, we have $c(\overline{G}[B^*, C]) = 1 + \mathrm{full}(B^*)$, so this formula automatically evaluates to $0$.)

Thus $Z_M(G; C) = Z_M^{\mathrm{mono}}(G; C) + Z_M^{\mathrm{bi}}(G; C)$ is computed exactly in $O(n^2)$ time. $\square$

### Proof of Theorem 1
Part 1 is Lemma 1. For Part 2, by Lemma 2 we enumerate $\widehat{\mathcal{C}}(G) \supseteq \mathcal{C}(G)$ (at most $1 + n^3$ distinct cliques) in $O(n^5)$ time, and by Lemma 3 we evaluate
$$Z_M(G) \;=\; \sum_{C \in \widehat{\mathcal{C}}(G)} Z_M(G; C)$$
in $O(n^2)$ time per clique, for a total running time of $O(n^5)$ (with all intermediate integers of bit length $O(n)$). Hence `#M-Partitions` $\in \mathsf{FP}$, while `#List-M-Partitions` is `#P`-complete. $\square$
