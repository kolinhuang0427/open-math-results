# $\mathsf{W}[1]$-Hardness and $\mathsf{ETH}$-Tight Lower Bound for `Edge (2, 2)-Partization`

## 1. Problem Definition and Main Results

Following Kolay and Panolan (*Parameterized Algorithms for Deletion to $(r, \ell)$-graphs*, `arXiv:1504.08120v1` / *FSTTCS 2015*, LIPIcs **45**:420–433, `doi:10.4230/LIPIcs.FSTTCS.2015.420`, `abGraphs.tex` L220–236 and `intro.tex` L102):

- For fixed integers $r, \ell \ge 0$, a simple undirected graph $H = (V, E)$ is an **$(r, \ell)$-graph** if $V$ can be partitioned into $r$ independent sets $I_1, \dots, I_r$ and $\ell$ cliques $C_1, \dots, C_\ell$ of $H$ (empty parts are allowed).
- A simple undirected graph $H = (V, E)$ is an **$(r, \ell)$-split graph** (Gyárfás 1998) if $V$ can be partitioned into $A_0 \sqcup B_0$ such that the clique number $\omega(H[A_0]) \le r$ and the independence number $\alpha(H[B_0]) \le \ell$.
- **`Edge (r, \ell)-Partization`:** Given a simple undirected graph $G = (V, E)$ and an integer parameter $k \ge 0$, decide whether there exists an edge subset $F \subseteq E$ with $|F| \le k$ such that $G - F := (V, E \setminus F)$ is an $(r, \ell)$-graph.

Observe that for any $F \subseteq E$, a vertex subset $C \subseteq V$ is a clique in $G - F$ if and only if $C$ is a clique in $G$ and $F \cap E(G[C]) = \emptyset$. Therefore, $(G, k)$ is a YES-instance of `Edge (2, 2)-Partization` if and only if there exist a partition $V = I'_1 \sqcup I'_2 \sqcup C'_1 \sqcup C'_2$ and an edge set $F \subseteq E$ with $|F| \le k$ such that:
1. $C'_1$ and $C'_2$ are cliques in $G$ (equivalently, $\overline{G}[C'_1 \cup C'_2]$ is bipartite with bipartition $(C'_1, C'_2)$);
2. $E(G[I'_1]) \cup E(G[I'_2]) \subseteq F$ (so $|E(G[I'_1])| + |E(G[I'_2])| \le |F| \le k$).

Kolay and Panolan proved that `Edge (1, 2)-Partization` and `Edge (2, 1)-Partization` are $\mathsf{FPT}$, leaving the parameterized complexity of `Edge (2, 2)-Partization` open (*"However, the parameterized complexity of `Edge (2, 2)-Partization` remains open"*, `abGraphs.tex` L235 & `intro.tex` L102).

**Theorem 1 ($\mathsf{W}[1]$-Hardness and $\mathsf{ETH}$-Tight Lower Bound).** *`Edge (2, 2)-Partization` parameterized by $k$ is **$\mathsf{W}[1]$-hard**, even when restricted to $(2, 2)$-split graphs (in fact, graphs with a bipartition $V = A_0 \sqcup B_0$ where $G[A_0]$ is bipartite and $\overline{G}[B_0]$ is triangle-free). Furthermore, assuming the Exponential Time Hypothesis ($\mathsf{ETH}$), `Edge (2, 2)-Partization` admits no $f(k) \cdot |V(G)|^{o(\sqrt{k})}$-time algorithm for any computable function $f$.*

**Proposition 1 (Matching $n^{O(\sqrt{k})}$ `XP` Upper Bound).** *`Edge (2, 2)-Partization` can be solved in $c^k \cdot n^{4\sqrt{k} + O(1)}$ time for an absolute constant $c$ (in particular, it lies in $\mathsf{XP}$ and the $\sqrt{k}$ exponent in Theorem 1 is tight up to constant factors under $\mathsf{ETH}$).*

**Corollary 1 (Complete Parameterized Complexity Dichotomy for `Edge (r, \ell)-Partization`).** *For fixed integers $r, \ell \ge 0$, `Edge (r, \ell)-Partization` parameterized by $k$ is:*
1. *in $\mathsf{P}$ if $r + \ell \le 1$ or $(r, \ell) = (0, 2)$ (checking $\le k$ edges, checking if $G$ is a clique, or checking if $\overline{G}$ is bipartite);*
2. *$\mathsf{FPT}$ if $(r, \ell) \in \{(2, 0), (1, 1), (1, 2), (2, 1)\}$ (`EOCT`, `Split Edge Deletion`, and Kolay–Panolan 2015);*
3. *$\mathsf{W}[1]$-hard (and in $\mathsf{XP}$) if $(r, \ell) = (2, 2)$ (Theorem 1);*
4. *$\mathsf{para\text{-}NP}$-hard (already $\mathsf{NP}$-complete for $k = 0$) if $r \ge 3$ or $\ell \ge 3$ (Brandstädt–Le–Szymczak 1998).*

**Corollary 2 (No Kernel).** *Unless $\mathsf{FPT} = \mathsf{W}[1]$, `Edge (2, 2)-Partization` admits no kernelization algorithm outputting an equivalent instance of size $g(k)$ for any computable function $g$.*

*Scope remark.* Theorem 1 settles the exact open question of Kolay and Panolan (`abGraphs.tex` L235, `intro.tex` L102) and shows that the $n^{O(\sqrt{k})}$ dependence of `Edge (2, 2)-Partization`'s `XP` algorithm is asymptotically optimal under $\mathsf{ETH}$. Exact $\mathsf{W}$-hierarchy membership of `Edge (2, 2)-Partization` (e.g., whether it is $\mathsf{W}[1]$-complete) and the polynomial-kernel questions (`intro.tex` L101) for `Vertex (r, \ell)-Partization`, `Edge (1, 2)-Partization`, and `Edge (2, 1)-Partization` are not addressed here and remain open.

---

## 2. Parameterized Reduction from `r-Multicolored Clique`

We reduce from **`r-Multicolored Clique`** (Fellows, Hermelin, Rosamond, and Vialette, *TCS* **410**(1):53–61, 2009):
- **Input:** An integer $r \ge 2$ and a simple undirected graph $G_0 = (V_0, E_0)$ whose vertex set is partitioned into $r$ independent sets (color classes) $V_0 = V_1 \sqcup V_2 \sqcup \dots \sqcup V_r$, each of size $|V_i| = n \ge 2$, writing $V_i = \{(i, 0), (i, 1), \dots, (i, n - 1)\}$. (Instances with $r = 1$ or $n = 1$ are trivial in polynomial time.)
- **Parameter:** $r$.
- **Question:** Does $G_0$ contain an $r$-clique (equivalently, vertices $u_1, \dots, u_r \in \{0, \dots, n - 1\}$ such that $\{(i, u_i), (j, u_j)\} \in E_0$ for all $1 \le i < j \le r$)?

`r-Multicolored Clique` is $\mathsf{W}[1]$-complete parameterized by $r$, and by Chen, Huang, Kanj, and Xia (*JCSS* **72**(8):1346–1367, 2006) admits no $f(r) \cdot n^{o(r)}$-time algorithm under $\mathsf{ETH}$ (since the standard color-coding / $r$-copy reduction from `r-Clique` preserves the parameter $r$ and scales $|V|$ by $r$).

### 2.1 Construction of $(G, k)$

Given $(G_0, r)$ with $r \ge 2$ and $n \ge 2$, define the integer parameters
$$k \;:=\; r(r - 1) \;=\; 2 \binom{r}{2}, \qquad M \;:=\; 2r + 2.$$
Construct a simple undirected graph $G = (V, E)$ with vertex bipartition $V = B_0 \sqcup A_0$ as follows.

**Part 1: The dense side $B_0$.**
Let $B_0$ be the disjoint union of:
- Two **anchor sets** $K_1, K_2$, each of size $M = 2r + 2$;
- For each color $i \in \{1, \dots, r\}$, an **$X$-cycle vertex set** $H_i^{(X)} := X_i \sqcup D_i^{(X)}$ of size $2n + 1$, where $X_i := \{x_{i, 0}, \dots, x_{i, n - 1}\}$ ($n$ real vertices) and $D_i^{(X)} := \{d_{i, 0}^{(X)}, \dots, d_{i, n}^{(X)}\}$ ($n + 1$ dummy vertices);
- For each color $j \in \{1, \dots, r\}$, a **$Y$-cycle vertex set** $H_j^{(Y)} := Y_j \sqcup D_j^{(Y)}$ of size $2n + 1$, where $Y_j := \{y_{j, 0}, \dots, y_{j, n - 1}\}$ ($n$ real vertices) and $D_j^{(Y)} := \{d_{j, 0}^{(Y)}, \dots, d_{j, n}^{(Y)}\}$ ($n + 1$ dummy vertices).

Write $X := \bigcup_{i=1}^r X_i$, $Y := \bigcup_{j=1}^r Y_j$, and $D := \bigcup_{i=1}^r (D_i^{(X)} \cup D_i^{(Y)})$.

Define the edges of $G[B_0]$ by specifying its **complement** $\overline{G}[B_0]$:
- Between $K_1$ and $K_2$, put all $M^2$ edges in $\overline{G}[B_0]$ (so $K_1$ and $K_2$ are cliques in $G$ with **no** edges between $K_1$ and $K_2$ in $G$).
- On each $H_i^{(X)}$, put the single $(2n + 1)$-cycle in $\overline{G}[B_0]$:
  $$x_{i, 0} - d_{i, 0}^{(X)} - x_{i, 1} - d_{i, 1}^{(X)} - \dots - x_{i, n - 1} - d_{i, n - 1}^{(X)} - d_{i, n}^{(X)} - x_{i, 0}.$$
- On each $H_j^{(Y)}$, put the single $(2n + 1)$-cycle in $\overline{G}[B_0]$:
  $$y_{j, 0} - d_{j, 0}^{(Y)} - y_{j, 1} - d_{j, 1}^{(Y)} - \dots - y_{j, n - 1} - d_{j, n - 1}^{(Y)} - d_{j, n}^{(Y)} - y_{j, 0}.$$
- Put **no other edges** in $\overline{G}[B_0]$.

Equivalently, $\overline{G}[B_0]$ is the vertex-disjoint union of the complete bipartite graph $K_{M, M}$ on $(K_1, K_2)$ and the $2r$ odd cycles $H_1^{(X)}, \dots, H_r^{(X)}, H_1^{(Y)}, \dots, H_r^{(Y)}$ of length $2n + 1 \ge 5$. In particular, inside $G[B_0]$:
- Every two distinct sets among $\{K_1 \cup K_2, H_1^{(X)}, \dots, H_r^{(X)}, H_1^{(Y)}, \dots, H_r^{(Y)}\}$ are completely joined in $G$;
- Because no two vertices of $X$ are adjacent in $\overline{G}[B_0]$ (consecutive real vertices on each $H_i^{(X)}$ are separated by $1$ or $2$ dummy vertices), **$G[X]$ is a complete graph**; symmetrically, **$G[Y]$ is a complete graph**;
- Since $2n + 1 \ge 5$, $\overline{G}[B_0]$ is triangle-free, so $\alpha(G[B_0]) = \omega(\overline{G}[B_0]) = 2$.

**Part 2: The sparse side $A_0$ and cross-edges between $A_0$ and $B_0$.**
Let $A_0 := P \sqcup Q \sqcup Z_{\mathrm{eq}} \sqcup Z_{\mathrm{ne}}$ be the disjoint union of:
- Two independent sets $P, Q$ of size $|P| = |Q| = k + 1$ each;
- **Consistency vertices $Z_{\mathrm{eq}}$:** for each $i \in \{1, \dots, r\}$ and each ordered pair $(u, v) \in \{0, \dots, n - 1\}^2$ with $u \neq v$, one vertex $z_{\mathrm{eq}}(i, u, v)$;
- **Non-edge vertices $Z_{\mathrm{ne}}$:** for each $1 \le i < j \le r$ and each pair $(u, v) \in \{0, \dots, n - 1\}^2$ such that $\{(i, u), (j, v)\} \notin E_0$, one vertex $z_{\mathrm{ne}}(i, j, u, v)$.

Write $Z := Z_{\mathrm{eq}} \sqcup Z_{\mathrm{ne}}$. Define the remaining edges of $G$ as follows:
1. Inside $A_0$: add all $(k + 1)^2$ edges between $P$ and $Q$ (so $G[P \cup Q] = K_{k+1, k+1}$), and add **no** edges incident to $Z$ inside $A_0$. Thus $G[A_0]$ is bipartite (in particular, $\omega(G[A_0]) = 2$), so $G$ is a **$(2, 2)$-split graph** with $(2, 2)$-split partition $(A_0, B_0)$.
2. Between $A_0$ and $B_0$:
   - Add **no** edges between $A_0$ and $K_1 \cup K_2$;
   - Join every vertex of $P$ to every vertex of $X \cup D$;
   - Join every vertex of $Q$ to every vertex of $Y \cup D$;
   - For each $z_{\mathrm{eq}}(i, u, v) \in Z_{\mathrm{eq}}$, join $z_{\mathrm{eq}}(i, u, v)$ to **exactly** the two vertices $x_{i, u}$ and $y_{i, v}$;
   - For each $z_{\mathrm{ne}}(i, j, u, v) \in Z_{\mathrm{ne}}$, join $z_{\mathrm{ne}}(i, j, u, v)$ to **exactly** the two vertices $x_{i, u}$ and $y_{j, v}$.

### 2.2 Size and Polynomial-Time Constructibility

The total number of vertices of $G$ is
$$|V(G)| \;=\; 2M + 2r(2n + 1) + 2(k + 1) + r n(n - 1) + \Bigl(\binom{r}{2} n^2 - |E_0|\Bigr) \;=\; O(r^2 n^2),$$
and $k = r(r - 1) = \Theta(r^2)$ depends solely on $r$. Clearly $(G, k)$ is constructed in polynomial time $O(r^4 n^4)$.

---

## 3. Proof of Equivalence and Theorem 1

**Lemma 1 (Completeness).** *If $G_0$ has a multicolored $r$-clique, then $(G, k)$ is a YES-instance of `Edge (2, 2)-Partization`.*

*Proof.* Let $\{(1, u_1), \dots, (r, u_r)\}$ be a multicolored $r$-clique in $G_0$, so $\{(i, u_i), (j, u_j)\} \in E_0$ for all $1 \le i < j \le r$. Define
$$W_X := \{x_{1, u_1}, \dots, x_{r, u_r}\} \subseteq X, \qquad W_Y := \{y_{1, u_1}, \dots, y_{r, u_r}\} \subseteq Y,$$
and set $F := E(G[W_X]) \cup E(G[W_Y])$. Since $|W_X| = |W_Y| = r$ and $W_X \cap W_Y = \emptyset$, we have $|F| = \binom{r}{2} + \binom{r}{2} = r(r - 1) = k$.

We exhibit a valid $(2, 2)$-partition $V(G) = I'_1 \sqcup I'_2 \sqcup C'_1 \sqcup C'_2$ of $G - F$:
1. **Clique parts $C'_1, C'_2 \subseteq B_0$:**
   For each $i \in \{1, \dots, r\}$, deleting the single vertex $x_{i, u_i}$ from the odd cycle $\overline{G}[H_i^{(X)}]$ leaves a path on $2n$ vertices, which is bipartite; let $(C_{i, 1}^{(X)}, C_{i, 2}^{(X)})$ be a bipartition of $\overline{G}[H_i^{(X)} \setminus \{x_{i, u_i}\}]$. Similarly, let $(C_{i, 1}^{(Y)}, C_{i, 2}^{(Y)})$ be a bipartition of the path $\overline{G}[H_i^{(Y)} \setminus \{y_{i, u_i}\}]$. Set
   $$C'_1 := K_1 \cup \bigcup_{i=1}^r \bigl(C_{i, 1}^{(X)} \cup C_{i, 1}^{(Y)}\bigr), \qquad C'_2 := K_2 \cup \bigcup_{i=1}^r \bigl(C_{i, 2}^{(X)} \cup C_{i, 2}^{(Y)}\bigr).$$
   Because $\overline{G}[B_0]$ is the disjoint union of $K_{M, M}$ on $(K_1, K_2)$ and the $2r$ cycles $H_i^{(X)}, H_i^{(Y)}$, both $C'_1$ and $C'_2$ are independent sets in $\overline{G}[B_0]$, hence cliques in $G$. Moreover, $F \subseteq E(G[W_X \cup W_Y])$ is disjoint from $E(G[C'_1]) \cup E(G[C'_2])$, so $C'_1$ and $C'_2$ are cliques in $G - F$.
2. **Independent-set parts $I'_1, I'_2$:**
   Partition $Z = Z_1 \sqcup Z_2$ as follows: for each $z \in Z$ with $N_G(z) = \{x_{i, u}, y_{j, v}\}$ (where $j = i$ and $u \neq v$ if $z \in Z_{\mathrm{eq}}$, or $i < j$ and $\{(i, u), (j, v)\} \notin E_0$ if $z \in Z_{\mathrm{ne}}$), we **cannot** simultaneously have $x_{i, u} \in W_X$ and $y_{j, v} \in W_Y$ (if $j = i$, $x_{i, u} \in W_X \land y_{i, v} \in W_Y$ would imply $u = u_i = v$, contradicting $u \neq v$; if $i < j$, it would imply $u = u_i$ and $v = u_j$, contradicting $\{(i, u_i), (j, u_j)\} \in E_0$). Place $z \in Z_1$ if $x_{i, u} \notin W_X$, and $z \in Z_2$ otherwise (in which case $y_{j, v} \notin W_Y$). Now set
   $$I'_1 := W_X \sqcup Q \sqcup Z_1, \qquad I'_2 := W_Y \sqcup P \sqcup Z_2.$$
   Check every pair of vertices inside $I'_1$ in $G - F$:
   - Inside $W_X$: all edges of $G[W_X]$ were placed in $F$;
   - Inside $Q$: $Q$ is an independent set in $G$;
   - Between $W_X$ and $Q$: $Q$ is only adjacent to $P \cup Y \cup D$, disjoint from $W_X$;
   - Incident to $Z_1$: $Z_1$ is an independent set in $G$, has no edges to $Q$, and every $z \in Z_1$ has its unique $X$-neighbor outside $W_X$.
   Thus $I'_1$ is an independent set in $G - F$. Symmetrically, inside $I'_2$: all edges of $G[W_Y]$ are in $F$, $P$ is independent with no edges to $W_Y$ or $Z_2$, and every $z \in Z_2$ has its unique $Y$-neighbor outside $W_Y$. Thus $I'_2$ is an independent set in $G - F$.

Hence $G - F$ is a $(2, 2)$-graph with $|F| = k$. $\square$

---

**Lemma 2 (Soundness).** *If $(G, k)$ is a YES-instance of `Edge (2, 2)-Partization`, then $G_0$ has a multicolored $r$-clique.*

*Proof.* Let $F \subseteq E(G)$ with $|F| \le k = r(r - 1)$, and let $V(G) = I'_1 \sqcup I'_2 \sqcup C'_1 \sqcup C'_2$ be a $(2, 2)$-partition of $G - F$. Then $C'_1, C'_2$ are cliques in $G$ (equivalently, $\overline{G}[C'_1 \cup C'_2]$ is bipartite), and $E(G[I'_1]) \cup E(G[I'_2]) \subseteq F$. We establish five structural claims in sequence.

**Claim 2.1 (Anchor Locking: $A_0 \subseteq I'_1 \cup I'_2$).**
Suppose for contradiction that $K_1 \cap (C'_1 \cup C'_2) = \emptyset$, so $K_1 \subseteq I'_1 \cup I'_2$. Let $a := |K_1 \cap I'_1|$ and $b := |K_1 \cap I'_2|$, so $a + b = M = 2r + 2$. Because $G[K_1]$ is a clique, every edge of $G[K_1 \cap I'_1]$ and $G[K_1 \cap I'_2]$ lies in $F$, giving
$$|F| \;\ge\; \binom{a}{2} + \binom{b}{2} \;=\; \frac{(a + b)^2 + (a - b)^2 - 2(a + b)}{4} \;\ge\; \frac{(2r + 2)(2r)}{4} \;=\; r(r + 1) \;=\; k + 2r \;>\; k,$$
a contradiction. Thus $K_1 \cap (C'_1 \cup C'_2) \neq \emptyset$, and symmetrically $K_2 \cap (C'_1 \cup C'_2) \neq \emptyset$. Since there are no edges between $K_1$ and $K_2$ in $G$, the two intersections cannot lie in the same clique part; without loss of generality, $K_1 \cap C'_1 \neq \emptyset$ and $K_2 \cap C'_2 \neq \emptyset$. Because no vertex of $A_0$ has any edge in $G$ to $K_1 \cup K_2$, no vertex of $A_0$ can belong to $C'_1$ or $C'_2$. Hence $A_0 \subseteq I'_1 \cup I'_2$.

**Claim 2.2 (Side Orientation: w.l.o.g. $P \subseteq I'_2$ and $Q \subseteq I'_1$).**
By Claim 2.1, $P \cup Q \subseteq I'_1 \cup I'_2$. Let $a := |P \cap I'_1|$ and $b := |Q \cap I'_1|$ ($0 \le a, b \le k + 1$). Since $G[P \cup Q] = K_{k+1, k+1}$, the number of edges of $G[P \cup Q]$ with both endpoints in $I'_1$ or both in $I'_2$ is
$$m(a, b) \;:=\; a b + (k + 1 - a)(k + 1 - b) \;\le\; |F| \;\le\; k.$$
- If $1 \le a \le k$, then $\min(a, k + 1 - a) \ge 1$, whence $m(a, b) \ge b + (k + 1 - b) = k + 1 > k$, impossible.
- Symmetrically, if $1 \le b \le k$, then $m(a, b) \ge a + (k + 1 - a) = k + 1 > k$, impossible.
- If $a = b = 0$ or $a = b = k + 1$, then $m(a, b) = (k + 1)^2 > k$, impossible.

Thus $(a, b) \in \{(0, k + 1),\; (k + 1, 0)\}$. Swapping the labels of $I'_1$ and $I'_2$ if necessary, we obtain $P \subseteq I'_2$ and $Q \subseteq I'_1$.

**Claim 2.3 (Dummy Locking and Side Separation).**
Set $W_X := X \cap (I'_1 \cup I'_2)$ and $W_Y := Y \cap (I'_1 \cup I'_2)$.
- Every dummy vertex $d \in D$ is adjacent in $G$ to all $k + 1$ vertices of $P \subseteq I'_2$ and all $k + 1$ vertices of $Q \subseteq I'_1$. If $d \in I'_1$ (resp. $d \in I'_2$), then all $k + 1$ edges between $d$ and $Q$ (resp. $P$) lie in $F$, contradicting $|F| \le k$. Hence $D \subseteq C'_1 \cup C'_2$.
- Every vertex $x \in X$ is adjacent in $G$ to all $k + 1$ vertices of $P \subseteq I'_2$, so $x \in I'_2$ would force $|F| \ge k + 1$, impossible. Hence $W_X \subseteq I'_1$.
- Every vertex $y \in Y$ is adjacent in $G$ to all $k + 1$ vertices of $Q \subseteq I'_1$, so $y \in I'_1$ would force $|F| \ge k + 1$, impossible. Hence $W_Y \subseteq I'_2$.

**Claim 2.4 (Exact Vertex Selection and Zero Slack).**
Because $\overline{G}[C'_1 \cup C'_2]$ is bipartite, no odd cycle of $\overline{G}[B_0]$ can be completely contained in $C'_1 \cup C'_2$. For each $i \in \{1, \dots, r\}$, $\overline{G}[H_i^{(X)}]$ is a $(2n + 1)$-cycle and $D_i^{(X)} \subseteq C'_1 \cup C'_2$ by Claim 2.3; hence $|W_X \cap X_i| \ge 1$. Symmetrically, $|W_Y \cap Y_i| \ge 1$ for every $i \in \{1, \dots, r\}$. Therefore $|W_X| \ge r$ and $|W_Y| \ge r$.

By construction, $G[X]$ and $G[Y]$ are complete graphs, so $G[W_X]$ and $G[W_Y]$ are vertex-disjoint cliques inside $I'_1$ and $I'_2$, respectively. Every edge of $G[W_X]$ and $G[W_Y]$ must belong to $F$:
$$k \;\ge\; |F| \;\ge\; \bigl|E(G[W_X])\bigr| + \bigl|E(G[W_Y])\bigr| \;=\; \binom{|W_X|}{2} + \binom{|W_Y|}{2} \;\ge\; \binom{r}{2} + \binom{r}{2} \;=\; r(r - 1) \;=\; k.$$
Consequently, equality holds throughout:
1. $|W_X| = |W_Y| = r$, so for each $i \in \{1, \dots, r\}$ there exist unique indices $u_i, v_i \in \{0, \dots, n - 1\}$ such that $W_X \cap X_i = \{x_{i, u_i}\}$ and $W_Y \cap Y_i = \{y_{i, v_i}\}$;
2. $F = E(G[W_X]) \cup E(G[W_Y])$, so **no** edge incident to $Z$ lies in $F$.

**Claim 2.5 (Consistency and Clique Verification).**
- For any $i \in \{1, \dots, r\}$, suppose $u_i \neq v_i$. By Claim 2.1, $z := z_{\mathrm{eq}}(i, u_i, v_i) \in Z_{\mathrm{eq}} \subseteq I'_1 \cup I'_2$. Since $z$ is adjacent in $G$ to both $x_{i, u_i} \in I'_1$ and $y_{i, v_i} \in I'_2$, whichever of $I'_1, I'_2$ contains $z$ induces a monochromatic edge incident to $z$, forcing an edge incident to $Z$ into $F$, contradicting Claim 2.4. Therefore $u_i = v_i$ for every $i \in \{1, \dots, r\}$.
- For any $1 \le i < j \le r$, suppose $\{(i, u_i), (j, u_j)\} \notin E_0$. Then $z := z_{\mathrm{ne}}(i, j, u_i, u_j) \in Z_{\mathrm{ne}} \subseteq I'_1 \cup I'_2$ is adjacent in $G$ to both $x_{i, u_i} \in I'_1$ and $y_{j, u_j} = y_{j, v_j} \in I'_2$, again forcing an edge incident to $Z$ into $F$, contradicting Claim 2.4. Therefore $\{(i, u_i), (j, u_j)\} \in E_0$ for all $1 \le i < j \le r$.

Thus $\{(1, u_1), \dots, (r, u_r)\}$ is a multicolored $r$-clique in $G_0$. $\square$

---

*Proof of Theorem 1 and Corollaries 1–2.*
By Section 2.2 and Lemmas 1–2, $(G_0, r) \mapsto (G, k)$ is a polynomial-time parameterized reduction from `r-Multicolored Clique` to `Edge (2, 2)-Partization` restricted to $(2, 2)$-split graphs, with $k = r(r - 1) = \Theta(r^2)$ and $|V(G)| = O(r^2 n^2)$. Hence `Edge (2, 2)-Partization` is $\mathsf{W}[1]$-hard even on $(2, 2)$-split graphs.

If `Edge (2, 2)-Partization` admitted an algorithm running in time $f(k) \cdot |V(G)|^{o(\sqrt{k})}$ for some computable function $f$, applying it to $(G, k)$ would solve `r-Multicolored Clique` in time
$$f(r^2 - r) \cdot (O(r^2 n^2))^{o(r)} \;=\; f'(r) \cdot n^{o(r)},$$
refuting $\mathsf{ETH}$ (Chen–Huang–Kanj–Xia 2006).

Corollary 1 combines Theorem 1 and Proposition 1 with the previously known cases documented in Kolay and Panolan (`abGraphs.tex` L224–235; `abGraphsedge.tex` L9–10): $(0, 0), (0, 1), (1, 0), (0, 2) \in \mathsf{P}$; $(2, 0)$ (`EOCT`), $(1, 1)$ (`Split Edge Deletion`), $(1, 2)$, $(2, 1) \in \mathsf{FPT}$; $r \ge 3$ or $\ell \ge 3$ is $\mathsf{NP}$-complete for $k = 0$ (Brandstädt–Le–Szymczak 1998); and $(2, 2)$ is $\mathsf{W}[1]$-hard (Theorem 1) and in $\mathsf{XP}$ (Proposition 1). Corollary 2 follows immediately from $\mathsf{W}[1]$-hardness since every decidable parameterized problem admitting a kernel of size $g(k)$ belongs to $\mathsf{FPT}$.

*Proof of Proposition 1.* By Gyárfás (1998), the class of $(2, 2)$-split graphs is characterized by a finite family $\mathcal{F}_{2, 2}$ of forbidden induced subgraphs, each on at most $s := f(2, 2) = O(1)$ vertices, and every $(2, 2)$-graph is a $(2, 2)$-split graph. While the current graph $G'$ contains an induced subgraph $H \in \mathcal{F}_{2, 2}$ (found in $O(n^s)$ time), any edge deletion set $F$ turning $G'$ into a $(2, 2)$-graph must contain at least one edge of $E(H)$ (otherwise $(G' - F)[V(H)] = H \in \mathcal{F}_{2, 2}$, contradicting that $G' - F$ is a $(2, 2)$-split graph). Branching on all $|E(H)| \le \binom{s}{2}$ edges of $H$, deleting one edge, and decrementing $k \leftarrow k - 1$ yields at most $\binom{s}{2}^k$ leaves. At each leaf $(G', k')$, $G'$ is a $(2, 2)$-split graph; compute a $(2, 2)$-split partition $(A_0, B_0)$ in polynomial time (`1504.08120` Lemma 6), so $\omega(G'[A_0]) \le 2$ and $\alpha(G'[B_0]) \le 2$. For any valid $(2, 2)$-partition $(I'_1, I'_2, C'_1, C'_2)$ of $G' - F'$ with $|F'| \le k'$, each clique $C'_1, C'_2$ intersects $A_0$ in at most $2$ vertices (so $|A_0 \cap (C'_1 \cup C'_2)| \le 4$). Conversely, for $W_1 := B_0 \cap I'_1$, we have $\alpha(G'[W_1]) \le 2$ and $|E(G'[W_1])| \le k'$; by Turán's theorem (applied to the $K_3$-free complement $\overline{G'}[W_1]$, which has at most $\lfloor |W_1|^2 / 4 \rfloor$ edges),
$$k' \;\ge\; |E(G'[W_1])| \;\ge\; \binom{|W_1|}{2} - \frac{|W_1|^2}{4} \;=\; \frac{|W_1|(|W_1| - 2)}{4},$$
giving $|W_1| \le 1 + \sqrt{4k' + 1} \le 2\sqrt{k'} + 2$, and symmetrically $|B_0 \cap I'_2| \le 2\sqrt{k'} + 2$, so $|B_0 \cap (I'_1 \cup I'_2)| \le 4\sqrt{k'} + 4$. Guessing $U := A_0 \cap (C'_1 \cup C'_2)$ ($\le n^4$ choices) and $W := B_0 \cap (I'_1 \cup I'_2)$ ($\le n^{4\sqrt{k'} + 4}$ choices), we check in polynomial time whether $\overline{G'}[(B_0 \setminus W) \cup U]$ is bipartite and solve `EOCT` on $(G'[(A_0 \setminus U) \cup W], k')$ in $2^{k'} n^{O(1)}$ time (Guo et al. 2006). The total running time is $(2 \binom{s}{2})^k \cdot n^{4\sqrt{k} + O(1)}$. $\blacksquare$
