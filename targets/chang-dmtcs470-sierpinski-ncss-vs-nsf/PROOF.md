# Proof: Connected Spanning Subgraphs Outgrow Spanning Forests on All Generalized Sierpiński Gaskets

- **Target conjecture:** Shu-Chiuan Chang and Lung-Chi Chen, *"Number of connected spanning subgraphs on the Sierpinski gasket"*, *Discrete Mathematics & Theoretical Computer Science (DMTCS)* Vol. **11:1** (2009), pp. 55–78 (`doi:10.46298/dmtcs.470`, `hal-00988182` v1), Section 6 (*Discussion*), p. 74 (Table 9).
- **Result:** Complete proof confirming both the exact finite-stage inequality $N_{CSS_G}(SG_{d,b}(n)) > N_{SF}(SG_{d,b}(n))$ (for all $n \ge k_0(d, b)$, with sharp threshold $k_0$) and unconditional existence plus strict separation of the asymptotic growth constants $z_{SG_{d,b}} > \tilde{z}_{SG_{d,b}}$ for all integers $d \ge 2$ and $b \ge 2$.

> **Disclaimer:** Not externally peer reviewed and not formalized in Lean 4. Exact finite counts beyond brute-force range are verified by the pure-integer dynamic-programming script [`verify.py`](verify.py).

---

## 1. Conjecture Statement and Formal Definitions

For a finite simple graph $G = (V, E)$, let $N_{CSS_G}(G) = T(G, 1, 2)$ denote the number of connected spanning subgraphs of $G$ (edge subsets $E' \subseteq E$ such that $(V, E')$ is connected), and let $N_{SF}(G) = T(G, 2, 1)$ denote the number of spanning forests of $G$ (acyclic edge subsets $E' \subseteq E$, allowing isolated vertices). For a family of finite graphs $G_n$ with $v(G_n) := |V(G_n)| \to \infty$, the asymptotic growth constants (Chang–Chen 2009, eq. (2), p. 56, and eq. (61), p. 74) are
$$z_G = \lim_{v(G)\to\infty} \frac{\ln N_{CSS_G}(G)}{v(G)}, \qquad \tilde{z}_G = \lim_{v(G)\to\infty} \frac{\ln N_{SF}(G)}{v(G)}.$$

**Conjecture (Chang–Chen 2009, Section 6, p. 74):** *"Compared with the asymptotic growth constant for the number of spanning forests $N_{SF}$ on the Sierpinski gasket, defined as $\tilde{z}_G = \lim_{v(G)\to\infty} \frac{\ln N_{SF}(G)}{v(G)}$, in Ref. [Chang and Chen(2008)], we find that $N_{CSS_G}$ is larger than $N_{SF}$ for all the considered cases. We conjecture that this inequality holds for all the generalized Sierpinski gasket."* *(Typographic note: p. 74 prints $N_{CSSG}$ without the underscore before $G$ and labels the displayed $\tilde{z}_G$ definition as eq. (61).)*

### Formal Construction of $SG_{d,b}(n)$

Following Chang–Chen (2009), pp. 56–57 (Figs. 1–2), let $d \ge 2$ (Euclidean dimension) and $b \ge 2$ (side length, *"an integer larger or equal to two"*) be integers. *(Degenerate cases outside $d \ge 2, b \ge 2$: if one formally sets $b = 1$, then $M = \binom{d}{d} = 1$ and $SG_{d,1}(n) = K_{d+1}$ for every $n$, so $v(SG_{d,1}(n)) = d + 1$ does not tend to infinity and the asymptotic growth constants are undefined; if $d = 1$, then $SG_{1,b}(n)$ is the path graph $P_{b^n + 1}$, where $N_{CSS_G} = 1 < 2^{b^n} = N_{SF}$ and $z = 0 < \ln 2 = \tilde{z}$.)*

Let $e_0, \dots, e_d$ be the standard basis of $\mathbb{Z}^{d+1}$ and set $M := \binom{b+d-1}{d}$. Note that for $d, b \ge 2$, $M \ge \binom{d+1}{d} = d + 1 \ge 3$. The stage-$1$ graph $SG_{d,b}(1)$ has vertex set
$$V(SG_{d,b}(1)) = \left\{ x = (x_0, \dots, x_d) \in \mathbb{Z}_{\ge 0}^{d+1} : \sum_{j=0}^d x_j = b \right\}, \qquad |V(SG_{d,b}(1))| = \binom{b+d}{d},$$
and is the union of the $M$ cliques $K(a) \cong K_{d+1}$ on vertex sets $\{a + e_j : 0 \le j \le d\}$, indexed by
$$A_{d,b} := \left\{ a = (a_0, \dots, a_d) \in \mathbb{Z}_{\ge 0}^{d+1} : \sum_{j=0}^d a_j = b - 1 \right\}, \qquad |A_{d,b}| = M.$$

- **Pairwise edge-disjointness:** If $\{a + e_j, a + e_k\} = \{a' + e_{j'}, a' + e_{k'}\}$ with $j \ne k$ and $j' \ne k'$, subtracting the matched endpoints gives $e_j - e_k = \pm(e_{j'} - e_{k'})$, forcing $\{j, k\} = \{j', k'\}$ and hence $a = a'$. Thus the cliques $K(a)$ are pairwise edge-disjoint, and $SG_{d,b}(1)$ is a simple graph with $M \binom{d+1}{2}$ edges.
- **Vertex coverage:** Every $x \in V(SG_{d,b}(1))$ has some coordinate $x_j \ge 1$ (as $b \ge 2$), so $x \in V(K(x - e_j))$ with $x - e_j \in A_{d,b}$.
- **Connectedness:** Each $K(a)$ is connected. For distinct $a, a' \in A_{d,b}$, since $\sum_i a_i = \sum_i a'_i = b - 1$, there exist indices $j, k$ with $a_j > a'_j$ and $a_k < a'_k$. Setting $a'' := a - e_j + e_k \in A_{d,b}$, the cliques $K(a)$ and $K(a'')$ share the vertex $a + e_k = a'' + e_j$, and $\sum_i |a''_i - a'_i| = \sum_i |a_i - a'_i| - 2$. Induction on $\sum_i |a_i - a'_i|$ shows that $SG_{d,b}(1)$ is connected.

For $n \ge 0$, set $SG_{d,b}(0) := K_{d+1}$ (with $d + 1$ outermost corners). Form $SG_{d,b}(n + 1)$ by taking $M$ vertex-disjoint copies of $SG_{d,b}(n)$ indexed by $a \in A_{d,b}$ and identifying the $d + 1$ outermost corners of copy $a$ with the vertices $\{a + e_j : 0 \le j \le d\}$ of $SG_{d,b}(1)$, keeping all interior vertices distinct; the outermost corners of $SG_{d,b}(n + 1)$ are the $d + 1$ vertices corresponding to $b e_0, \dots, b e_d$. By induction on $n$:
1. $SG_{d,b}(n)$ is finite, simple, and connected.
2. $e(SG_{d,b}(n)) = \binom{d+1}{2} M^n$.
3. For every $0 \le k \le n$, $SG_{d,b}(n)$ decomposes into $M^{n-k}$ pairwise edge-disjoint copies of $SG_{d,b}(k)$ whose edge sets partition $E(SG_{d,b}(n))$ and whose vertex sets cover $V(SG_{d,b}(n))$.

Let $V_n := v(SG_{d,b}(n))$. Since $V_0 = d + 1$ and each recursion step replaces the $d + 1$ corners of each of the $M$ copies by the $\binom{b+d}{d}$ vertices of $SG_{d,b}(1)$ while leaving all interior vertices distinct,
$$V_{n+1} = M\bigl(V_n - (d + 1)\bigr) + \binom{b+d}{d} = M V_n - c,$$
where, using $\binom{b+d}{d} = \frac{b+d}{b}\binom{b+d-1}{d} = \frac{b+d}{b} M$,
$$c := M(d + 1) - \binom{b+d}{d} = \frac{d(b - 1)}{b} M > 0.$$
The fixed point is $\frac{c}{M - 1}$, so solving gives
$$V_n = \alpha M^n + \frac{c}{M - 1}, \qquad \alpha := (d + 1) - \frac{c}{M - 1} = \frac{\binom{b+d}{d} - (d + 1)}{M - 1} > 0,$$
since $\binom{b+d}{d} \ge \binom{d+2}{d} = \frac{(d+2)(d+1)}{2} \ge 2(d + 1) > d + 1$ for $d, b \ge 2$. In particular $V_n \to \infty$ and $V_n / M^n \to \alpha > 0$. This matches Chang–Chen (2009) eqs. (4), (45), and (55) (checked for $(d, b) \in \{(2,2), (2,3), (2,4), (3,2), (4,2)\}$ at $n = 0, 1, 2, 3$ in [`verify.py`](verify.py)).

---

## 2. Main Theorem

**Theorem.** For all integers $d \ge 2$ and $b \ge 2$, define
$$k_0(d, b) := \begin{cases} 0 & \text{if } d \ge 4, \\ 1 & \text{if } d = 3, \\ 1 & \text{if } d = 2,\; b \ge 4, \\ 2 & \text{if } d = 2,\; b = 3, \\ 3 & \text{if } d = 2,\; b = 2. \end{cases}$$
Then:
1. *(Exact finite-stage inequality and sharp threshold)* For all $n \ge k_0(d, b)$, $N_{CSS_G}(SG_{d,b}(n)) > N_{SF}(SG_{d,b}(n))$, while for all $0 \le n < k_0(d, b)$, $N_{CSS_G}(SG_{d,b}(n)) \le N_{SF}(SG_{d,b}(n))$ (with equality solely at $(d, b, n) = (3, b, 0)$).
2. *(Unconditional existence and strict separation of growth constants)* Both limits $z_{SG_{d,b}}$ and $\tilde{z}_{SG_{d,b}}$ exist and are finite, and
$$z_{SG_{d,b}} - \tilde{z}_{SG_{d,b}} \ge \frac{1}{\alpha M^{k_0}} \ln \frac{N_{CSS_G}(SG_{d,b}(k_0))}{N_{SF}(SG_{d,b}(k_0))} > 0.$$

---

## 3. Core Lemmas

### Lemma 1 (Block Decomposition)

Let $G = (V, E)$ be a finite simple connected graph whose edge set is partitioned into pairwise edge-disjoint subgraphs $B_1, \dots, B_t$ ($E = \bigsqcup_{i=1}^t E(B_i)$) covering $V = \bigcup_{i=1}^t V(B_i)$. Then:
$$N_{CSS_G}(G) \ge \prod_{i=1}^t N_{CSS_G}(B_i), \qquad N_{SF}(G) \le \prod_{i=1}^t N_{SF}(B_i).$$

*Proof.*
- **Lower bound on $N_{CSS_G}(G)$:** Given a connected spanning subgraph $S_i = (V(B_i), E_i)$ of each $B_i$ ($i = 1, \dots, t$), form $S := (V, \bigcup_{i=1}^t E_i)$. For any two vertices $u, v \in V$, connectedness of $G$ gives a path $u = x_0, x_1, \dots, x_\ell = v$ in $G$. Each edge $\{x_r, x_{r+1}\} \in E$ belongs to some $E(B_{i_r})$, so $x_r, x_{r+1} \in V(B_{i_r})$. Since $S_{i_r}$ is connected and spans $V(B_{i_r})$, there is a path from $x_r$ to $x_{r+1}$ in $S_{i_r} \subseteq S$. Concatenating these paths gives a walk (hence a path) from $u$ to $v$ in $S$. Thus $S$ is a connected spanning subgraph of $G$ (regardless of how vertices, including cut or boundary vertices, are shared across blocks). Because the edge sets $E(B_i)$ are pairwise disjoint, each $E_i = E(S) \cap E(B_i)$ is uniquely recovered from $S$, so $(S_1, \dots, S_t) \mapsto S$ is injective.
- **Upper bound on $N_{SF}(G)$:** Given any spanning forest $F = (V, E')$ of $G$, each restriction $F_i := (V(B_i), E' \cap E(B_i))$ is a subgraph of the acyclic graph $F$, hence acyclic, and therefore a spanning forest of $B_i$. Since $E = \bigsqcup_{i=1}^t E(B_i)$, we have $E' = \bigcup_{i=1}^t (E' \cap E(B_i))$, so the map $F \mapsto (F_1, \dots, F_t)$ is injective. $\square$

*(Notice that if some $B_i$ were disconnected, $N_{CSS_G}(B_i) = 0$ and the lower bound would hold trivially; in all applications below, every $B_i$ is connected with $N_{CSS_G}(B_i) \ge 1$.)*

### Lemma 2 (Unconditional Existence and Self-Similar Gap Propagation)

Fix integers $d, b \ge 2$. Both limits $z_{SG_{d,b}}$ and $\tilde{z}_{SG_{d,b}}$ exist and are finite. Moreover, if there exists $k \ge 0$ with $N_{CSS_G}(SG_{d,b}(k)) > N_{SF}(SG_{d,b}(k))$, then $N_{CSS_G}(SG_{d,b}(n)) > N_{SF}(SG_{d,b}(n))$ for all $n \ge k$, and
$$z_{SG_{d,b}} - \tilde{z}_{SG_{d,b}} \ge \frac{1}{\alpha M^k} \ln \frac{N_{CSS_G}(SG_{d,b}(k))}{N_{SF}(SG_{d,b}(k))} > 0.$$

*Proof.* Set $w_n := M^{-n} \ln N_{CSS_G}(SG_{d,b}(n))$ and $u_n := M^{-n} \ln N_{SF}(SG_{d,b}(n))$. Since $SG_{d,b}(n)$ is connected and the empty edge set is acyclic, $N_{CSS_G}(SG_{d,b}(n)) \ge 1$ and $N_{SF}(SG_{d,b}(n)) \ge 1$, so $w_n, u_n \ge 0$. Applying Lemma 1 to the decomposition of $SG_{d,b}(n + 1)$ into $M$ pairwise edge-disjoint copies of $SG_{d,b}(n)$ covering $V(SG_{d,b}(n + 1))$ yields
$$N_{CSS_G}(SG_{d,b}(n + 1)) \ge N_{CSS_G}(SG_{d,b}(n))^M, \qquad N_{SF}(SG_{d,b}(n + 1)) \le N_{SF}(SG_{d,b}(n))^M.$$
Taking logarithms and dividing by $M^{n+1}$ gives $w_{n+1} \ge w_n$ and $u_{n+1} \le u_n$ for all $n \ge 0$. Moreover, $N_{CSS_G}(SG_{d,b}(n)) \le 2^{e(SG_{d,b}(n))} = 2^{\binom{d+1}{2} M^n}$, so $w_n \le \binom{d+1}{2} \ln 2$. Thus $(w_n)$ is non-decreasing and bounded above, while $(u_n)$ is non-increasing and bounded below by $0$; by monotone convergence, finite limits $W := \lim_{n\to\infty} w_n$ and $U := \lim_{n\to\infty} u_n$ exist. Since $V_n / M^n = \alpha + \frac{c}{(M-1)M^n} \to \alpha > 0$, we obtain
$$z_{SG_{d,b}} = \lim_{n\to\infty} \frac{w_n}{V_n / M^n} = \frac{W}{\alpha}, \qquad \tilde{z}_{SG_{d,b}} = \lim_{n\to\infty} \frac{u_n}{V_n / M^n} = \frac{U}{\alpha}.$$
Finally, if $N_{CSS_G}(SG_{d,b}(k)) > N_{SF}(SG_{d,b}(k))$, then $w_k > u_k$. By monotonicity, $w_n \ge w_k > u_k \ge u_n$ for every $n \ge k$, giving $N_{CSS_G}(SG_{d,b}(n)) > N_{SF}(SG_{d,b}(n))$ for all $n \ge k$, and $W - U \ge w_k - u_k = M^{-k} \ln \frac{N_{CSS_G}(SG_{d,b}(k))}{N_{SF}(SG_{d,b}(k))} > 0$. Dividing by $\alpha$ completes the proof. $\square$

---

## 4. Case-by-Case Proof of the Theorem

By Lemma 2, it suffices to verify $N_{CSS_G}(SG_{d,b}(k_0)) > N_{SF}(SG_{d,b}(k_0))$ in each of five exhaustive cases covering all $(d, b) \in \mathbb{Z}_{\ge 2} \times \mathbb{Z}_{\ge 2}$, and to record the values at $0 \le n < k_0$ for sharpness.

### Case 1: $d \ge 4$, all $b \ge 2$ ($k_0 = 0$)

Here $SG_{d,b}(0) = K_m$ with $m := d + 1 \ge 5$ (so $0 \le n < k_0$ is empty).

- **$m \in \{5, 6, 7, 8, 9\}$:** Exact pure-integer frontier DP in [`verify.py`](verify.py) (with $K_5$ also checked by exhaustive enumeration over all $2^{10} = 1{,}024$ spanning subgraphs) gives:
  - $K_5$: $728 > 291$
  - $K_6$: $26{,}704 > 2{,}932$
  - $K_7$: $1{,}866{,}256 > 36{,}961$
  - $K_8$: $251{,}548{,}592 > 561{,}948$
  - $K_9$: $66{,}296{,}291{,}072 > 10{,}026{,}505$
- **All $m \ge 9$:**
  - *Lower bound:* Label $V(K_m) = \{0, 1, \dots, m - 1\}$. Taking all $m - 1$ edges of the star centered at vertex $0$ together with any subset of the $\binom{m-1}{2}$ edges on $\{1, \dots, m - 1\}$ yields $2^{\binom{m-1}{2}}$ distinct connected spanning subgraphs of $K_m$, so $N_{CSS_G}(K_m) \ge 2^{\binom{m-1}{2}}$.
  - *Upper bound:* Given any spanning forest $F$ of $K_m$ with $s \ge 1$ connected components $C_1, \dots, C_s$, adjoin a new vertex $m$ and add the $s$ edges $\{m, \min(C_r)\}$ ($r = 1, \dots, s$). The resulting graph $T_F$ on $\{0, \dots, m\}$ is connected (every vertex connects via its component to $m$) and has $\sum_{r=1}^s (|C_r| - 1) + s = m$ edges, hence is a spanning tree of $K_{m+1}$. Deleting vertex $m$ recovers $E(F)$ uniquely, so $F \mapsto T_F$ is injective. By Cayley's formula, $N_{SF}(K_m) \le N_{ST}(K_{m+1}) = (m + 1)^{m-1}$.
  - *Comparison:* Since $m - 1 > 0$, raising both sides to $2 / (m - 1)$ shows that $2^{\binom{m-1}{2}} > (m + 1)^{m-1}$ is equivalent to $2^{m-2} > (m + 1)^2$. At $m = 9$, $2^7 = 128 > 100 = 10^2$. For the inductive step ($m \ge 9$), assuming $2^{m-2} > (m + 1)^2$,
    $$2^{m-1} = 2 \cdot 2^{m-2} > 2(m + 1)^2 = (m + 2)^2 + (m^2 - 2) > (m + 2)^2.$$

Thus $N_{CSS_G}(K_m) > N_{SF}(K_m)$ for all $m \ge 5$, i.e., all $d \ge 4$.

### Case 2: $d = 3$, all $b \ge 2$ ($k_0 = 1$)

At $n = 0$, $SG_{3,b}(0) = K_4$ satisfies $N_{CSS_G}(K_4) = 38 = N_{SF}(K_4)$ and $N_{ST}(K_4) = 16$ (verified by brute-force enumeration over all $2^6 = 64$ spanning subgraphs).

At $n = 1$, $SG_{3,b}(1)$ decomposes into $M = \binom{b+2}{3} \ge \binom{4}{3} = 4$ pairwise edge-disjoint copies $K(a)$ ($a \in A_{3,b}$) of $K_4$ covering $V(SG_{3,b}(1))$. Lemma 1 yields $N_{CSS_G}(SG_{3,b}(1)) \ge 38^M$.

To sharpen the forest upper bound, consider the $4$ distinct indices $a^{(i)} := (b - 2) e_0 + e_i \in A_{3,b}$ ($i \in \{0, 1, 2, 3\}$; valid since $b \ge 2$ gives $b - 2 \ge 0$). For each unordered pair $\{i, k\} \subset \{0, 1, 2, 3\}$, the vertex $m_{ik} := (b - 2) e_0 + e_i + e_k$ equals both $a^{(i)} + e_k \in V(K(a^{(i)}))$ and $a^{(k)} + e_i \in V(K(a^{(k)}))$, and these $6$ vertices are pairwise distinct (if $m_{ik} = m_{i'k'}$ then $e_i + e_k = e_{i'} + e_{k'}$, so $\{i, k\} = \{i', k'\}$).

Let $(T_0, T_1, T_2, T_3)$ be any $4$-tuple of spanning trees on $K(a^{(0)}), K(a^{(1)}), K(a^{(2)}), K(a^{(3)})$ ($16^4 = 65{,}536$ choices). Reading indices modulo $4$, each $T_i$ contains a unique simple path $P_i$ between the distinct vertices $m_{i-1,i}$ and $m_{i,i+1}$, so $|E(P_i)| \ge 1$. Because the four cliques $K(a^{(i)})$ are pairwise edge-disjoint, the edge sets $E(P_0), E(P_1), E(P_2), E(P_3)$ are pairwise disjoint. In their union $H := (\bigcup_{i=0}^3 V(P_i), \bigsqcup_{i=0}^3 E(P_i))$, we have $|E(H)| \ge 4 > 0$, and for every vertex $v$,
$$\deg_H(v) = \sum_{i=0}^3 \deg_{P_i}(v).$$
Each path $P_i$ contributes odd degree ($1$) only at its two endpoints $m_{i-1,i}$ and $m_{i,i+1}$, and even degree ($0$ or $2$) at every other vertex. Since each of the four distinct vertices $m_{01}, m_{12}, m_{23}, m_{30}$ is an endpoint of exactly two of the four paths, $\deg_H(v)$ is even for **every** vertex $v \in V(H)$. Because every finite forest with at least one edge contains a vertex of degree $1$ (an endpoint of a longest simple path), $H$ must contain a cycle.

Consequently, under the injective restriction map $F \mapsto (F|_{K(a)})_{a \in A_{3,b}}$ from spanning forests of $SG_{3,b}(1)$ into $\mathcal{SF}(K_4)^M$ (Lemma 1), none of the $16^4 \cdot 38^{M - 4} > 0$ tuples that select a spanning tree on each of $K(a^{(0)}), K(a^{(1)}), K(a^{(2)}), K(a^{(3)})$ and any spanning forest on the remaining $M - 4 \ge 0$ cliques can lie in the image. Therefore,
$$N_{SF}(SG_{3,b}(1)) \le 38^M - 16^4 \cdot 38^{M - 4} < 38^M \le N_{CSS_G}(SG_{3,b}(1)).$$

*(Exact check at $b = 2$: $SG_{3,2}(1)$ has $10$ vertices and $24$ edges, with $N_{CSS_G}(SG_{3,2}(1)) = 8{,}554{,}560 > 701{,}866 = N_{SF}(SG_{3,2}(1))$, matching Chang–Chen 2009 Table 7, p. 72; compare the bound $38^4 = 2{,}085{,}136 > 2{,}019{,}600 = 38^4 - 16^4$.)*

### Case 3: $d = 2$, all $b \ge 4$ ($k_0 = 1$)

At $n = 0$, $SG_{2,b}(0) = K_3$ satisfies $N_{CSS_G}(K_3) = 4 < 7 = N_{SF}(K_3)$.

At $n = 1$, reindex $V(SG_{2,b}(1))$ via the bijection $(b - s, s - c, c) \leftrightarrow (s, c)$ for $0 \le s \le b$ and $0 \le c \le s$. The $M = \binom{b+1}{2}$ pairwise edge-disjoint upright $K_3$s correspond to $a = (b - 1 - s, s - c, c) \in A_{2,b}$, indexed by
$$\mathcal{T}_b := \{(s, c) \in \mathbb{Z}^2 : 0 \le s < b,\; 0 \le c \le s\},$$
where index $(s, c)$ yields the triangle on vertices $\{(s, c), (s + 1, c), (s + 1, c + 1)\}$. For integers $m \ge 1$ and $h, w \ge 1$, define two finite connected subgraphs of the triangular lattice of upright $K_3$s:
- **Triangle tile $T_m$** ($\cong SG_{2,m}(1)$): union of upright $K_3$s over $\{(s, c) : 0 \le s < m,\; 0 \le c \le s\}$, with $\binom{m+2}{2}$ vertices and $3\binom{m+1}{2}$ edges (connected by Section 1).
- **Rectangle tile $R_{h\times w}$**: union of upright $K_3$s over $\{(s, c) : 0 \le s < h,\; 0 \le c < w\}$, with $w + h(w + 1) = hw + h + w$ vertices ($w$ in row $0$, and $w + 1$ in each of rows $1, \dots, h$) and $3hw$ edges (connected because each triangle $(s, c)$ shares $(s + 1, c)$ with $(s + 1, c)$ when $s + 1 < h$ and shares $(s + 1, c + 1)$ with $(s, c + 1)$ when $c + 1 < w$).

Any lattice translation $(s, c) \mapsto (s + s_0, c + c_0)$ maps $T_m$ or $R_{h\times w}$ isomorphically onto the corresponding union of upright $K_3$s in $SG_{2,b}(1)$.

Now write any integer $b \ge 4$ uniquely as $b = 4q + r$ with integers $q \ge 1$ and $r \in \{0, 1, 2, 3\}$. Partition $\mathcal{T}_b$ into pairwise disjoint index blocks as follows:
1. **Top triangle** ($0 \le s < 4 + r$, $0 \le c \le s$): one copy of $T_{4+r}$ (with $4 + r \in \{4, 5, 6, 7\}$).
2. **Horizontal bands** $i = 1, \dots, q - 1$ (empty when $q = 1$, i.e., $b \in \{4, 5, 6, 7\}$), covering rows $s \in [4i + r,\, 4i + r + 3]$. For each such band $i$, decompose columns $c \in [0, s]$ into:
   - for each $j = 0, \dots, i - 2$ (empty when $i = 1$): $c \in [4j,\, 4j + 3]$ — a translated copy of $R_{4\times 4}$ (their union over $j$ covers $[0, 4i - 5]$);
   - $c \in [4(i - 1),\, 4i + r - 1]$ (width $(4i + r - 1) - (4i - 4) + 1 = 4 + r \in \{4, 5, 6, 7\}$) — a translated copy of $R_{4\times (4+r)}$;
   - $c \in [4i + r,\, s]$ (writing $\Delta s = s - (4i + r) \in [0, 3]$ and $\Delta c = c - (4i + r) \in [0, \Delta s]$) — a translated copy of $T_4$.

*Exact partition check:* The row intervals $[0, 4 + r - 1]$ and $[4i + r, 4i + r + 3]$ ($1 \le i \le q - 1$) are pairwise disjoint and contiguous, with final endpoint $4(q - 1) + r + 3 = 4q + r - 1 = b - 1$, so they partition $[0, b - 1]$. Within each row $s$ of band $i$, the column intervals $[0, 4(i - 1) - 1]$ (empty when $i = 1$), $[4(i - 1), 4i + r - 1]$, and $[4i + r, s]$ are pairwise disjoint and contiguous, partitioning $[0, s]$. Thus every upright triangle $(s, c) \in \mathcal{T}_b$ belongs to a **unique** tile. Because distinct upright $K_3$s in $\mathcal{T}_b$ are pairwise edge-disjoint (Section 1) and their vertices cover $V(SG_{2,b}(1))$, **every edge of $SG_{2,b}(1)$ belongs to a unique tile**, every vertex lies in at least one tile, and every tile is a connected subgraph from the $8$-element family $\{T_4, T_5, T_6, T_7, R_{4\times 4}, R_{4\times 5}, R_{4\times 6}, R_{4\times 7}\}$. (Programmatically verified for all $b = 4, \dots, 27$ in [`verify.py`](verify.py).)

Exact pure-integer frontier DP (each tile verified under both forward and reversed vertex orderings in [`verify.py`](verify.py), with $T_4 = SG_{2,4}(1)$ matching Chang–Chen 2009 Table 5, p. 69) proves $N_{CSS_G}(H) > N_{SF}(H)$ for all $8$ tiles:

| Tile $H$ | $V$ | $E$ | $N_{CSS_G}(H)$ | $N_{SF}(H)$ | Ratio (approx.) |
|---|---:|---:|---:|---:|---:|
| $T_4$ | 15 | 30 | `164,119,040` | `75,908,209` | $2.16$ |
| $T_5$ | 21 | 45 | `3,889,289,435,136` | `512,834,863,927` | $7.58$ |
| $T_6$ | 28 | 63 | `738,419,974,844,317,696` | `19,060,545,673,879,527` | $38.7$ |
| $T_7$ | 36 | 84 | `1,115,265,351,676,366,049,902,592` | `3,893,993,111,047,020,825,569` | $286$ |
| $R_{4\times 4}$ | 24 | 48 | `6,770,271,453,184` | `4,503,651,099,969` | $1.50$ |
| $R_{4\times 5}$ | 29 | 60 | `17,586,399,261,753,344` | `5,438,248,045,817,825` | $3.23$ |
| $R_{4\times 6}$ | 34 | 72 | `45,615,236,667,383,218,176` | `6,565,553,157,610,476,673` | $6.95$ |
| $R_{4\times 7}$ | 39 | 84 | `118,285,914,475,521,485,307,904` | `7,926,295,950,141,720,767,777` | $14.9$ |

By Lemma 1 (every union of connected spanning subgraphs of these edge-disjoint tiles stays connected and spanning in $SG_{2,b}(1)$, and spanning forests restrict injectively),
$$N_{CSS_G}(SG_{2,b}(1)) \ge \prod_\ell N_{CSS_G}(B_\ell) > \prod_\ell N_{SF}(B_\ell) \ge N_{SF}(SG_{2,b}(1))$$
for all $b \ge 4$.

### Case 4: $d = 2, b = 3$ ($k_0 = 2$)

Exact $3$-corner Bell-partition composition (`combine_stage` in [`verify.py`](verify.py), cross-checked against brute force on $K_3$ and $T_2 = SG_{2,2}(1)$, against direct edge DP in both vertex orders at $SG_{2,3}(1)$, and across both block orders at $SG_{2,3}(2)$) yields:
- $n = 0$: $N_{CSS_G}(SG_{2,3}(0)) = 4 < 7 = N_{SF}(SG_{2,3}(0))$.
- $n = 1$: $N_{CSS_G}(SG_{2,3}(1)) = 56{,}192 < 61{,}905 = N_{SF}(SG_{2,3}(1))$, with corner-partition counts `f_{2,3}(1) = 56,192`, `g_{2,3}(1) = 24,624`, `h_{2,3}(1) = 33,792` (matching Chang–Chen 2009 Table 3, p. 67).
- $n = 2$: `f_{2,3}(2) = 1,292,237,078,102,059,106,775,347,494,912`, `g_{2,3}(2) = 1,015,755,670,321,368,497,188,308,516,864`, `h_{2,3}(2) = 2,465,934,182,960,517,405,173,530,755,072` (matching Table 3, p. 67, verbatim), and
$$N_{CSS_G}(SG_{2,3}(2)) = 1{,}292{,}237{,}078{,}102{,}059{,}106{,}775{,}347{,}494{,}912 > 53{,}145{,}523{,}900{,}850{,}102{,}434{,}114{,}604{,}001 = N_{SF}(SG_{2,3}(2))$$
(ratio $\approx 24.32$).

### Case 5: $d = 2, b = 2$ ($k_0 = 3$)

Cross-checked between `combine_stage` (both block orders) and Chang–Chen (2009) Lemma 3.1 (eqs. (5)–(7)) for $N_{CSS_G}$:
- $n = 0$: $4 < 7$.
- $n = 1$: $160 < 279$.
- $n = 2$: $13{,}312{,}000 < 20{,}592{,}775$.
- $n = 3$:
$$N_{CSS_G}(SG_{2,2}(3)) = 10{,}293{,}452{,}839{,}321{,}600{,}000{,}000 > 8{,}696{,}126{,}758{,}781{,}951{,}722{,}199 = N_{SF}(SG_{2,2}(3))$$
(ratio $\approx 1.184$).

Cases 1–5 partition all pairs $(d, b) \in \mathbb{Z}_{\ge 2} \times \mathbb{Z}_{\ge 2}$, proving the Theorem and settling the Section 6 conjecture. $\square$

---

## 5. Exact Computational Verification

Script: [`verify.py`](verify.py) (strict pure-integer arithmetic: `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not']`, `fconsts=0`, `open_calls=1`, `nodes=7393`).

Substring audit of [`verify.py`](verify.py) for `float|complex|open|pow|divmod|round` (case-insensitive):
- `L7`: docstring prose words (`floats`, `powers`).
- `L15`: the single `open(path, "r", encoding="utf-8")` call inside `ast_self_audit`.
- `L23, L41, L47, L48, L675`: `open_calls` counter variable and audit format string.
- `L40`: string literal `"open"` in `nd.func.id == "open"`.
- `L32`: `(float, complex)` `ast.Name` nodes inside `isinstance(nd.value, (float, complex))`.
- `L51, L723, L724, L731, L732`: pure-multiplication helper `ipow` (zero calls to built-in `pow`).
- Zero occurrences of `divmod`, `round`, `eval`, `exec`, or `__import__`.

Execution command: `.venv/bin/python -B -W error -u verify.py` (run from the directory containing `verify.py`; exit `0`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=7393
CLEAN_CHG470_SG_NCSS_NSF_OK brute=5 cliques=5..9 cliq_m9=268435456>100000000 sg32_1=8554560>701866 sg22_3=10293452839321600000000>8696126758781951722199 sg23_2=1292237078102059106775347494912>53145523900850102434114604001 tiles=8 tiling_b=4..27
ALL_CHECKS_PASSED
```

Checks executed in [`verify.py`](verify.py):
1. Exhaustive $2^{|E|}$ brute-force cross-checks against the frontier DP (in both forward and reversed vertex orderings) on $K_3$ (`4, 7, 3`), $K_4$ (`38, 38, 16`), $K_5$ (`728, 291, 125`), $T_2 = SG_{2,2}(1)$ (`160, 279, 54`), and $R_{2\times 2}$ (`640, 1953, 162`), plus all $5$ canonical corner-partition counts on $K_3$ and $T_2$.
2. Exact frontier DP counts for $K_5, \dots, K_9$, plus the exact integer base check $2^{28} = 268{,}435{,}456 > 100{,}000{,}000 = 10^8$ at $m = 9$.
3. Barycentric construction check of $SG_{3,2}(1)$ ($10$ vertices, $24$ edges, $4$ pairwise edge-disjoint $K_4$s, $6$ midpoints each in $2$ $K_4$s, each $K_4$ containing $3$ midpoints), exact counts matching Chang–Chen (2009) Table 7 (`8,554,560 > 701,866`), and $38^4 - 16^4 = 2{,}019{,}600 < 2{,}085{,}136 = 38^4$.
4. Exact $SG_{2,2}(2)$ and $SG_{2,2}(3)$ cross-checked between `combine_stage` (both block orders) and Lemma 3.1.
5. Exact $SG_{2,3}(1)$ and $SG_{2,3}(2)$ cross-checked across direct edge DP (at $n = 1$), `combine_stage` (both block orders), and Chang–Chen (2009) Table 3 (`f, g, h` verbatim).
6. Exact $T_4$ cross-checked against Chang–Chen (2009) Table 5 (`f, g, h` verbatim), and all $8$ tiles $\{T_4, T_5, T_6, T_7, R_{4\times 4}, R_{4\times 5}, R_{4\times 6}, R_{4\times 7}\}$ verified in both forward and reversed vertex orderings.
7. Exact set-partition verification of the $b = 4q + r$ tiling of $\mathcal{T}_b$ for all $q = 1, \dots, 6$ and $r = 0, \dots, 3$ ($b = 4, \dots, 27$).
8. Exact verification of $V_{n+1} = M V_n - c$ ($c > 0$) against Chang–Chen (2009) eqs. (4), (45), and (55) for $(2,2), (2,3), (2,4), (3,2), (4,2)$ at $n = 0, 1, 2, 3$.

---

## 6. Scope and Non-Claims

- Covers all generalized Sierpiński gaskets $SG_{d,b}(n)$ for integers $d \ge 2$ and $b \ge 2$ (per Chang–Chen 2009, p. 56), proving both the exact finite-stage inequality for all $n \ge k_0(d, b)$ with sharp $k_0 = (0, 1, 1, 2, 3)$ and unconditional existence plus strict separation $z_{SG_{d,b}} > \tilde{z}_{SG_{d,b}}$.
- Does **not** apply to the degenerate cases $d = 1$ (path graph $P_{b^n+1}$, where $N_{CSS_G} = 1 < 2^{b^n} = N_{SF}$ and $z = 0 < \ln 2 = \tilde{z}$) or $b = 1$ ($SG_{d,1}(n) = K_{d+1}$ for all $n$, constant vertex count so the asymptotic limits are undefined), nor to graphs outside the $SG_{d,b}$ family.
- Does **not** claim exact closed-form expressions or improved numerical values for $z_{SG_{d,b}}$ or $\tilde{z}_{SG_{d,b}}$ beyond the explicit lower-bound witnesses $z_{SG_{d,b}} - \tilde{z}_{SG_{d,b}} \ge \frac{1}{\alpha M^{k_0}} \ln \frac{N_{CSS_G}(SG_{d,b}(k_0))}{N_{SF}(SG_{d,b}(k_0))}$.
- Note on published tables: `f_{2,3}(2), g_{2,3}(2), h_{2,3}(2)` match Chang–Chen (2009) Table 3 (p. 67) verbatim, whereas the paper does not tabulate `N_{SF}(SG_{2,3}(2))`; that value is established via the exact pure-integer frontier DP and Bell-partition composition in [`verify.py`](verify.py).
- Exact finite counts for $K_6$–$K_9$, the $8$ tiles, $SG_{2,3}(2)$, and $SG_{2,2}(3)$ rely on [`verify.py`](verify.py) (cross-checked against brute-force enumeration, reversed vertex/block orderings, Lemma 3.1, and published Tables 3, 5, and 7).
- Not externally peer reviewed and not formalized in Lean 4.
