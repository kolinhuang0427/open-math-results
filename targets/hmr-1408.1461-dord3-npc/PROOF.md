# Proof: $\mathrm{DORD}(\mathcal{F})$ Is $\mathsf{NP}$-Complete for a Fixed $13$-Pattern Set $\mathcal{F} \subseteq \mathcal{D}_3$

**Problem resolved:** Pavol Hell, Bojan Mohar, and Arash Rafiey, *"Ordering without forbidden patterns"*, `arXiv:1408.1461v1` (*ESA 2014*, LNCS 8737:554–565), §Conclusion (`main.tex` L1473–1490):

> *"The decision problem asking whether an input digraph admits an ordering without forbidden patterns in $\mathcal{F}$ is denoted by $\mathrm{DORD}(\mathcal{F})$. Let $\mathcal{D}_k$ denote the collection of sets $\mathcal{F}$ of digraph patterns with $k$ vertices. ... In fact we wonder whether the problem $\mathrm{DORD}(\mathcal{F})$ is polynomial for every set $\mathcal{D} \in \mathcal{D}_3$."*

*(A digraph $H = (V(H), A(H))$ is a finite loopless directed graph, possibly containing digons, i.e., pairs of opposite arcs $(u, v), (v, u) \in A(H)$. Notice that $\mathcal{F}$ forbids **induced** ordered subgraphs, matching the definition of $\mathrm{ORD}(\mathcal{F})$ in `1408.1461v1` Abstract and §1.)*

---

## 1. Definition of the Fixed Pattern Set $\mathcal{F} \subseteq \mathcal{D}_3$

Write an ordered $3$-vertex loopless digraph $P$ on vertex set $\{1, 2, 3\}$ (with implicit linear order $1 < 2 < 3$) as its arc set $A(P) \subseteq \{(i, j) : i, j \in \{1, 2, 3\},\, i \neq j\}$. For an unordered pair $\{i, j\}$, say that $\{i, j\}$ is:
- a **digon** if both $(i, j) \in A(P)$ and $(j, i) \in A(P)$;
- a **single arc** $i \to j$ if $(i, j) \in A(P)$ and $(j, i) \notin A(P)$;
- a **non-arc** if neither $(i, j)$ nor $(j, i)$ belongs to $A(P)$.

Define $\mathcal{F} := \mathcal{F}_1 \cup \mathcal{F}_2 \subseteq \mathcal{D}_3$ as follows:
1. **$\mathcal{F}_1$ ($9$ patterns — digon contiguity):** all loopless ordered digraphs $P$ on $\{1, 2, 3\}$ such that:
   - $\{1, 3\}$ is a digon (i.e., $(1, 3), (3, 1) \in A(P)$),
   - $\{1, 2\}$ is **not** a digon (3 choices: non-arc, $1 \to 2$, or $2 \to 1$), and
   - $\{2, 3\}$ is **not** a digon (3 choices: non-arc, $2 \to 3$, or $3 \to 2$).
   Thus $|\mathcal{F}_1| = 3 \times 3 = 9$.
2. **$\mathcal{F}_2$ ($4$ patterns — oriented $2$-path betweenness):** the four ordered digraphs on $\{1, 2, 3\}$ whose arc sets are:
   $$P_1 = \{(2, 1), (1, 3)\}, \quad P_2 = \{(3, 1), (1, 2)\}, \quad P_3 = \{(1, 3), (3, 2)\}, \quad P_4 = \{(2, 3), (3, 1)\}.$$
   Equivalently, $\mathcal{F}_2$ consists of all ordered digraphs on $\{1, 2, 3\}$ forming a pure directed $2$-path $x \to y \to z$ (with no digons and no arc in either direction between $x$ and $z$) such that $y \neq 2$.

Clearly $\mathcal{F}_1 \cap \mathcal{F}_2 = \emptyset$ (every pattern in $\mathcal{F}_1$ contains a digon, whereas no pattern in $\mathcal{F}_2$ contains a digon), so $|\mathcal{F}| = 13$.

*(Note: A digraph $H$ with linear ordering $\prec$ contains a pattern in $\mathcal{F}_2$ iff there exist distinct $x, y, z \in V(H)$ such that $x \to y$ and $y \to z$ are single arcs, $\{x, z\}$ is a non-arc, and $y$ does **not** lie strictly between $x$ and $z$ in $\prec$. The only two permitted orderings of a pure directed $2$-path $x \to y \to z$ are $x \prec y \prec z$ and $z \prec y \prec x$.)*

---

## 2. Main Theorem

**Theorem.** *For the fixed $13$-pattern set $\mathcal{F} = \mathcal{F}_1 \cup \mathcal{F}_2 \subseteq \mathcal{D}_3$ defined above, the decision problem $\mathrm{DORD}(\mathcal{F})$ is $\mathsf{NP}$-complete (even when the input digraph has no loops). Consequently, the uniform problem $\mathrm{DORD}_3$ is also $\mathsf{NP}$-complete.*

---

## 3. Proof

### Membership in $\mathsf{NP}$
Given a loopless digraph $H$ on $N$ vertices, a linear ordering $\prec$ of $V(H)$ serves as a polynomial-size certificate. We check in $O(N^3)$ time that for every triple $x \prec y \prec z$ of vertices in $V(H)$, the induced ordered digraph on $(x, y, z)$ does not belong to the fixed $13$-element set $\mathcal{F}$. Hence $\mathrm{DORD}(\mathcal{F}) \in \mathsf{NP}$.

### $\mathsf{NP}$-Hardness (Reduction from $\mathrm{Betweenness}$)
Recall the classical $\mathsf{NP}$-complete problem $\mathrm{Betweenness}$ (Opatrny, *SIAM J. Comput.* 8(1):111–114, 1979): given a finite set $V$ and a collection $\mathcal{T} \subseteq V^3$ of ordered triples $(a, b, c)$, decide whether there exists a strict linear ordering $\pi$ of $V$ such that for every $(a, b, c) \in \mathcal{T}$, either $a <_\pi b <_\pi c$ or $c <_\pi b <_\pi a$.

Let $(V, \mathcal{T})$ be an instance of $\mathrm{Betweenness}$, with $n = |V|$ and $m = |\mathcal{T}|$.
- If some triple $(a, b, c) \in \mathcal{T}$ does not consist of three pairwise distinct elements, then $(V, \mathcal{T})$ is trivially a no-instance; output the fixed $9$-vertex no-instance $H_0$ produced by applying the construction below to $V_0 = \{0, 1, 2\}$ and $\mathcal{T}_0 = \{(0, 1, 2), (1, 0, 2)\}$ (which clearly admits no ordering placing both $1$ between $0, 2$ and $0$ between $1, 2$).
- Otherwise, every triple $t_j = (a_j, b_j, c_j) \in \mathcal{T}$ ($j = 1, \dots, m$) has $a_j, b_j, c_j$ pairwise distinct. Construct a loopless digraph $H = (V(H), A(H))$ as follows:
  1. **Ground vertices:** Include all vertices of $V$ (with no arcs between any two vertices of $V$).
  2. **Clone vertices and gadgets:** For each $j \in \{1, \dots, m\}$, introduce three fresh distinct clone vertices $a'_j, b'_j, c'_j$ (all $3m$ clones pairwise distinct and disjoint from $V$), and add:
     - **Three digons (binding clones to ground vertices):**
       $$(a_j, a'_j), (a'_j, a_j), \quad (b_j, b'_j), (b'_j, b_j), \quad (c_j, c'_j), (c'_j, c_j);$$
     - **Two single arcs (encoding the triple):**
       $$(a'_j, b'_j), \quad (b'_j, c'_j).$$

No other arcs are added. For each $v \in V$, let $C(v)$ be the set of all clones attached to $v$ by a digon, and define its **block**
$$B(v) := \{v\} \cup C(v).$$
Clearly $\{B(v) : v \in V\}$ partitions $V(H)$, $|V(H)| = n + 3m$, $|A(H)| = 8m$, and $H$ is loopless and constructed in polynomial time.

---

### Structural Observation on $H$

1. **Digons in $H$:** Two distinct vertices $x, y \in V(H)$ form a digon in $H$ if and only if $\{x, y\} = \{v, c\}$ for some $v \in V$ and some $c \in C(v)$. In particular, no two vertices in distinct blocks form a digon, and no two clones form a digon.
2. **Single arcs and pure directed $2$-paths in $H$:** The single arcs of $H$ are precisely $\{(a'_j, b'_j), (b'_j, c'_j) : 1 \le j \le m\}$. These $2m$ arcs form $m$ pairwise **vertex-disjoint** pure directed $2$-paths $a'_j \to b'_j \to c'_j$ (with no arc between $a'_j$ and $c'_j$). Therefore, a $3$-vertex subset $\{x, y, z\} \subseteq V(H)$ induces (under some ordering) a pattern in $\mathcal{F}_2$ if and only if $\{x, y, z\} = \{a'_j, b'_j, c'_j\}$ for some $j \in \{1, \dots, m\}$.

---

### Correctness

We prove that $(V, \mathcal{T})$ is a yes-instance of $\mathrm{Betweenness}$ if and only if $H$ admits an $\mathcal{F}$-free linear ordering.

**($\Rightarrow$) Completeness.** Suppose $\pi$ is a linear ordering of $V$ such that for every $j \in [m]$, either $a_j <_\pi b_j <_\pi c_j$ or $c_j <_\pi b_j <_\pi a_j$. Construct a linear ordering $\prec$ of $V(H)$ by replacing each $v \in V$ in $\pi$ with the contiguous block $B(v)$, ordered with $v$ **first** followed by the elements of $C(v)$ in arbitrary order.

- **$\mathcal{F}_1$-freeness:** Consider any three vertices $x \prec y \prec z$ of $H$ such that $\{x, z\}$ is a digon. By Observation 1, $\{x, z\} = \{v, c\}$ for some $v \in V$ and $c \in C(v)$. Because $B(v)$ is contiguous in $\prec$ and $v$ is the minimum element of $B(v)$ under $\prec$, we must have $x = v$, $z = c$, and $y \in B(v) \setminus \{v\} = C(v)$. Therefore $\{x, y\} = \{v, y\}$ is a digon in $H$, so the ordered triple $(x, y, z)$ does not belong to $\mathcal{F}_1$.
- **$\mathcal{F}_2$-freeness:** By Observation 2, the only triples of vertices whose induced subgraph could belong to $\mathcal{F}_2$ are $\{a'_j, b'_j, c'_j\}$ ($1 \le j \le m$). For each $j$, the blocks $B(a_j), B(b_j), B(c_j)$ appear contiguously in $\prec$ in the exact relative order of $a_j, b_j, c_j$ in $\pi$. Since $a'_j \in B(a_j)$, $b'_j \in B(b_j)$, $c'_j \in B(c_j)$, and $b_j$ lies strictly between $a_j$ and $c_j$ in $\pi$, we have either $a'_j \prec b'_j \prec c'_j$ (inducing $\{(1,2),(2,3)\} \notin \mathcal{F}_2$) or $c'_j \prec b'_j \prec a'_j$ (inducing $\{(3,2),(2,1)\} \notin \mathcal{F}_2$).

Hence $\prec$ is $\mathcal{F}$-free.

**($\Leftarrow$) Soundness.** Conversely, let $\prec$ be any $\mathcal{F}$-free linear ordering of $V(H)$.

*Claim (Disjoint contiguous blocks).* For every $v \in V$, the block $B(v)$ forms a contiguous interval in $\prec$ (i.e., there is no $y \in V(H) \setminus B(v)$ with $x \prec y \prec z$ for some $x, z \in B(v)$).

*Proof of Claim.* Suppose for contradiction that there exist $v \in V$, $x, z \in B(v)$, and $y \in V(H) \setminus B(v)$ with $x \prec y \prec z$. Note that by Observation 1, $y$ does **not** form a digon with any vertex of $B(v)$.
- If $v \in \{x, z\}$, then $\{x, z\}$ is a digon while neither $\{x, y\}$ nor $\{y, z\}$ is a digon, so $(x, y, z)$ induces a pattern in $\mathcal{F}_1$, a contradiction.
- If $v \notin \{x, z\}$, then $x, z \in C(v)$, so both $\{x, v\}$ and $\{v, z\}$ are digons. Since $y \notin B(v)$, we have $y \neq v$, so either $y \prec v$ or $v \prec y$:
  - If $y \prec v$, then $x \prec y \prec v$ with $\{x, v\}$ a digon and neither $\{x, y\}$ nor $\{y, v\}$ a digon, so $(x, y, v) \in \mathcal{F}_1$, a contradiction.
  - If $v \prec y$, then $v \prec y \prec z$ with $\{v, z\}$ a digon and neither $\{v, y\}$ nor $\{y, z\}$ a digon, so $(v, y, z) \in \mathcal{F}_1$, a contradiction.

Thus every block $B(v)$ is contiguous in $\prec$. Because the blocks $\{B(v) : v \in V\}$ are pairwise disjoint, for any distinct $u, v \in V$ either every vertex of $B(u)$ precedes every vertex of $B(v)$ in $\prec$, or vice versa. $\square$

Now define a strict linear ordering $\pi$ on $V$ by setting $u <_\pi v :\iff u \prec v$ (the restriction of $\prec$ to $V$). For every triple $t_j = (a_j, b_j, c_j) \in \mathcal{T}$, the vertices $\{a'_j, b'_j, c'_j\}$ induce the pure directed $2$-path $a'_j \to b'_j \to c'_j$ in $H$ (with no arc between $a'_j$ and $c'_j$). Since $\prec$ avoids $\mathcal{F}_2 = \{P_1, P_2, P_3, P_4\}$, the vertex $b'_j$ must lie strictly between $a'_j$ and $c'_j$ in $\prec$, i.e., either $a'_j \prec b'_j \prec c'_j$ or $c'_j \prec b'_j \prec a'_j$. Since $a'_j \in B(a_j)$, $b'_j \in B(b_j)$, $c'_j \in B(c_j)$ lie in pairwise disjoint contiguous blocks whose relative order equals that of $a_j, b_j, c_j$ under $\pi$, we conclude that either $a_j <_\pi b_j <_\pi c_j$ or $c_j <_\pi b_j <_\pi a_j$.

Thus $\pi$ solves $(V, \mathcal{T})$, completing the proof that $\mathrm{DORD}(\mathcal{F})$ is $\mathsf{NP}$-complete. $\blacksquare$
