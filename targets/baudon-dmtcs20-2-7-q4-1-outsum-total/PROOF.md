# Complexity Classification of $\chi^t_{\sigma^+}(D)$ (Question 4.1 of Baudon et al., 2018)

Problem specification and metadata: [TARGET.md](TARGET.md).
Zero-float executable checker: [verify.py](verify.py).

**Theorem.** *For every finite simple digraph $D = (V, A)$, we have $\chi^t_{\sigma^+}(D) \in \{1, 2, 3\}$, and:*
1. *Deciding $\chi^t_{\sigma^+}(D) = 1$ is solvable in $O(|V| + |A|)$ time (hence in $\mathsf{P}$).*
2. *Deciding $\chi^t_{\sigma^+}(D) \le 2$ is $\mathsf{NP}$-complete, even when $D$ is restricted to simple oriented graphs (digon-free) with $\Delta^+(D) = 5$. Likewise, deciding $\chi^t_{\sigma^+}(D) = 2$ is $\mathsf{NP}$-complete and deciding $\chi^t_{\sigma^+}(D) = 3$ is $\mathsf{coNP}$-complete on the same class.*
3. *Consequently, computing $\chi^t_{\sigma^+}(D)$ is $\mathsf{NP}$-hard (and lies in $\mathsf{FP}^{\mathsf{NP}}$ with a single $\mathsf{NP}$ oracle query).*

---

## 1. Upper Bound and Exact List-Coloring Characterization

First, by Theorem 2.1 of Baudon–Bensmail–Przybyło–Woźniak (*DMTCS* **20:2**, 2018, `#7`, citing Baudon–Bensmail–Sopena 2015), every finite simple digraph $D$ satisfies $\chi^e_{\sigma^+}(D) \le 3$. Assigning weight $1$ to every vertex on top of an outsum-colouring $3$-arc-weighting shifts every outsum by $+1$, so $\chi^t_{\sigma^+}(D) \le 3$. Since $\chi^t_{\sigma^+}(D) \ge 1$ by definition, $\chi^t_{\sigma^+}(D) \in \{1, 2, 3\}$.

*(Proof of Part 1.)* The unique $1$-total-weighting of $D$ is $w \equiv 1$, under which $\sigma^t_+(v) = 1 + d^+_D(v)$ for every $v \in V$. Hence $\chi^t_{\sigma^+}(D) = 1$ if and only if $d^+_D(u) \neq d^+_D(v)$ for every arc $\overrightarrow{uv} \in A$. Computing all outdegrees and scanning all arcs decides this condition in $O(|V| + |A|)$ time.

*(Note on `NP` membership.)* For $\chi^t_{\sigma^+}(D) \le 2$, a certificate is a $2$-total-weighting $w : V \cup A \to \{1, 2\}$; computing $\sigma^t_+(v)$ for every $v \in V$ and checking $\sigma^t_+(u) \neq \sigma^t_+(v)$ for every arc $\overrightarrow{uv} \in A$ takes $O(|V| + |A|)$ time. Thus $\chi^t_{\sigma^+}(D) \le 2$ is in $\mathsf{NP}$. Since $\chi^t_{\sigma^+}(D) = 2 \iff (\chi^t_{\sigma^+}(D) \le 2) \land (\chi^t_{\sigma^+}(D) \neq 1)$ and Part 1 is in $\mathsf{P}$, deciding $\chi^t_{\sigma^+}(D) = 2$ is in $\mathsf{NP}$. Since $\chi^t_{\sigma^+}(D) = 3 \iff \neg(\chi^t_{\sigma^+}(D) \le 2)$, deciding $\chi^t_{\sigma^+}(D) = 3$ is in $\mathsf{coNP}$.

**Lemma 1 (Exact Characterization for $k = 2$).** *Let $D = (V, A)$ be a finite simple digraph, and let $G(D)$ be its underlying simple undirected graph (with an edge $uv$ whenever $\overrightarrow{uv} \in A$ or $\overrightarrow{vu} \in A$). Then $\chi^t_{\sigma^+}(D) \le 2$ if and only if $G(D)$ admits a proper vertex coloring $c : V \to \mathbb{Z}$ satisfying*
$$c(v) \in \{d^+_D(v) + 1,\ d^+_D(v) + 2,\ \dots,\ 2d^+_D(v) + 2\} \qquad \text{for every } v \in V.$$

*Proof.* ($\Rightarrow$) Let $w : V \cup A \to \{1, 2\}$ be an outsum-colouring $2$-total-weighting of $D$, and set $c(v) = \sigma^t_+(v)$. For each $v \in V$, $\sigma^t_+(v)$ is the sum of $d^+_D(v) + 1$ terms (namely $w(v)$ and $w(\overrightarrow{vu})$ for each $u \in N^+(v)$), each lying in $\{1, 2\}$. Therefore $d^+_D(v) + 1 \le c(v) \le 2(d^+_D(v) + 1) = 2d^+_D(v) + 2$. Because $w$ is outsum-colouring, $c(u) \neq c(v)$ for every edge $uv$ of $G(D)$.

($\Leftarrow$) Conversely, let $c$ be such a proper vertex coloring of $G(D)$. For each $v \in V$, let $e(v) = c(v) - (d^+_D(v) + 1)$, so $0 \le e(v) \le d^+_D(v) + 1$. Note that the sets $S_v := \{v\} \cup \{\overrightarrow{vu} : u \in N^+(v)\}$ (for $v \in V$) are pairwise disjoint and partition $V \cup A$, with $|S_v| = d^+_D(v) + 1$. On each $S_v$, assign weight $2$ to exactly $e(v)$ elements and weight $1$ to the remaining $d^+_D(v) + 1 - e(v)$ elements. This defines a valid $2$-total-weighting $w : V \cup A \to \{1, 2\}$ with
$$\sigma^t_+(v) = (d^+_D(v) + 1) + e(v) = c(v) \qquad \text{for every } v \in V.$$
Since $c$ is a proper coloring of $G(D)$, $w$ is outsum-colouring, so $\chi^t_{\sigma^+}(D) \le 2$. $\square$

---

## 2. Polynomial-Time Reduction from $3$-Colorability with $\Delta \le 4$

We reduce from the problem of deciding whether a finite simple undirected graph $G = (V_G, E_G)$ with maximum degree $\Delta(G) \le 4$ admits a proper $3$-coloring, which is $\mathsf{NP}$-complete by Garey, Johnson, and Stockmeyer (*Theoret. Comput. Sci.* **1**(3):237–267, 1976; see also Garey and Johnson 1979, problem `[GT4]`).

Let $G$ be such an instance with $N = |V_G|$ vertices, labeled $V_G = \{v_1, \dots, v_N\}$. If $N = 0$, $G$ is trivially $3$-colorable, and we output the reduction of $G = K_1$ (a fixed $20$-vertex, $25$-arc simple oriented graph with $\Delta^+ = 5$ and $\chi^t_{\sigma^+} = 2$, constructed below).

Assume $N \ge 1$. Construct a simple undirected graph $H = (V_H, E_H)$ in two steps:

1. **Palette backbone.** Add $N$ pairwise disjoint $4$-cliques $B_1, \dots, B_N$ (each isomorphic to $K_4$) and $N - 1$ pairwise disjoint $3$-cliques $T_1, \dots, T_{N-1}$ (each isomorphic to $K_3$), all disjoint from $V_G$. Thus
   $$V_H = V_G \cup \bigcup_{i=1}^{N} B_i \cup \bigcup_{j=1}^{N-1} T_j, \qquad |V_H| = N + 4N + 3(N - 1) = 8N - 3.$$
2. **Edges.** Retain all edges of $E_G$, all clique edges inside each $B_i$ and each $T_j$, and additionally add:
   - for each $i \in \{1, \dots, N\}$, every edge between $v_i$ and $B_i$ ($4$ edges);
   - for each $j \in \{1, \dots, N - 1\}$, every edge between $T_j$ and $B_j$ ($12$ edges), and every edge between $T_j$ and $B_{j+1}$ ($12$ edges).

Verify that $H$ is simple and $\Delta(H) \le 10$:
- Every $v_i \in V_G$ has $\deg_H(v_i) = \deg_G(v_i) + |B_i| \le 4 + 4 = 8 \le 10$.
- Every $b \in B_i$ has $3$ neighbors in $B_i$, $1$ neighbor $v_i$, at most $3$ neighbors in $T_{i-1}$ (when $i \ge 2$), and at most $3$ neighbors in $T_i$ (when $i \le N - 1$), so $\deg_H(b) \le 3 + 1 + 3 + 3 = 10$.
- Every $t \in T_j$ ($1 \le j \le N - 1$) has $2$ neighbors in $T_j$, $4$ neighbors in $B_j$, and $4$ neighbors in $B_{j+1}$, so $\deg_H(t) = 2 + 4 + 4 = 10$.

Next, construct a simple oriented graph $D = (V_D, A_D)$ from $H$:

3. **Bounded-outdegree orientation.** Let $O = \{w \in V_H : \deg_H(w) \text{ is odd}\}$. By the handshaking lemma, $|O|$ is even. Form an auxiliary simple graph $H'$ from $H$ by adding (if $O \neq \emptyset$) a single new vertex $z^*$ adjacent to every vertex in $O$. Every vertex of $H'$ has even degree, so each connected component of $H'$ admits an Eulerian circuit (computable in linear time via Hierholzer's algorithm). Orient every edge of $H'$ along the Eulerian circuit of its component, and then delete $z^*$ (if added) to obtain an orientation $D_0$ of $H$. For every $w \in V_H$:
   - if $\deg_H(w)$ is even, then $d^+_{D_0}(w) = \deg_H(w)/2 \le 5$;
   - if $\deg_H(w)$ is odd, then $\deg_H(w) \le 9$ (as $\Delta(H) \le 10$), so $\deg_{H'}(w) = \deg_H(w) + 1 \le 10$, and hence $d^+_{D_0}(w) \le d^+_{H'}(w) = (\deg_H(w) + 1)/2 \le 5$.
4. **Sink padding.** For each $w \in V_H$, add $5 - d^+_{D_0}(w) \in \{0, \dots, 5\}$ fresh isolated sink vertices $s_{w,1}, \dots, s_{w, 5 - d^+_{D_0}(w)}$ and add the arcs $\overrightarrow{w s_{w,\ell}}$. Call the resulting digraph $D = (V_D, A_D)$ and let $S = V_D \setminus V_H$ be the set of added sinks.

**Properties of $D$:**
- $D$ is a finite simple oriented graph (no loops, no parallel arcs, and no digons, since $H$ is simple and every sink in $S$ has total degree $1$).
- $|V_D| \le |V_H| + 5|V_H| = 6(8N - 3) = 48N - 18$ and $|A_D| = 5|V_H| = 40N - 15$ (note every $w \in V_H$ has $d^+_D(w) = 5$ and every $s \in S$ has $d^+_D(s) = 0$, so $\Delta^+(D) = 5$ since $N \ge 1$). Thus $D$ is constructed in $O(N)$ (polynomial) time.
- Since $B_1 \cong K_4$ contains an arc $\overrightarrow{b b'}$ with $d^+_D(b) = d^+_D(b') = 5$, Part 1 implies $\chi^t_{\sigma^+}(D) \ge 2$ always, so $\chi^t_{\sigma^+}(D) \in \{2, 3\}$.

---

## 3. Correctness of the Reduction

We claim that $G$ is $3$-colorable if and only if $\chi^t_{\sigma^+}(D) \le 2$ (equivalently, $\chi^t_{\sigma^+}(D) = 2$).

By Lemma 1, $\chi^t_{\sigma^+}(D) \le 2$ if and only if $G(D)$ admits a proper coloring $c : V_D \to \mathbb{Z}$ such that:
- $c(w) \in \mathcal{L} := \{6, 7, 8, 9, 10, 11, 12\}$ (a set of $7$ colors) for every $w \in V_H$, and
- $c(s) \in \{1, 2\}$ for every sink $s \in S$.

Because $\{1, 2\} \cap \mathcal{L} = \emptyset$ and every edge incident to a sink $s \in S$ connects $s$ to a vertex in $V_H$, setting $c(s) = 1$ for all $s \in S$ automatically satisfies all constraints involving $S$. Hence $\chi^t_{\sigma^+}(D) \le 2$ if and only if $H$ is $7$-colorable (with palette $\mathcal{L}$).

- **($\Rightarrow$) $G$ is $3$-colorable $\implies$ $H$ is $7$-colorable.** Let $\gamma : V_G \to \{6, 7, 8\}$ be a proper $3$-coloring of $G$. Extend $\gamma$ to $c : V_H \to \mathcal{L}$ by setting $c(v_i) = \gamma(v_i)$ for all $i \in \{1, \dots, N\}$, assigning $\{9, 10, 11, 12\}$ bijectively to the $4$ vertices of each $B_i$ ($1 \le i \le N$), and assigning $\{6, 7, 8\}$ bijectively to the $3$ vertices of each $T_j$ ($1 \le j \le N - 1$). Every edge of $E_G$ is properly colored by $\gamma$; every clique edge inside $B_i$ or $T_j$ is properly colored by bijectivity; and every edge between $V_G$ and $B_i$ or between $T_j$ and $B_j \cup B_{j+1}$ connects a vertex colored in $\{6, 7, 8\}$ to a vertex colored in $\{9, 10, 11, 12\}$. Thus $c$ is a proper $7$-coloring of $H$ with palette $\mathcal{L}$, so $\chi^t_{\sigma^+}(D) \le 2$ by Lemma 1.

- **($\Leftarrow$) $H$ is $7$-colorable $\implies$ $G$ is $3$-colorable.** Let $c : V_H \to \mathcal{L}$ be a proper $7$-coloring of $H$. Since $B_1 \cong K_4$, the image $c(B_1)$ has cardinality $4$; let $P := \mathcal{L} \setminus c(B_1)$, so $|P| = 7 - 4 = 3$. We show by induction on $i \in \{1, \dots, N\}$ that $c(B_i) = \mathcal{L} \setminus P$:
  - For $i = 1$, this holds by definition of $P$.
  - Assume $c(B_i) = \mathcal{L} \setminus P$ for some $i \in \{1, \dots, N - 1\}$. Because $T_i \cong K_3$ is complete to $B_i$, the $3$ distinct colors of $c(T_i)$ must all lie in $\mathcal{L} \setminus c(B_i) = P$, so $c(T_i) = P$. Because $B_{i+1} \cong K_4$ is complete to $T_i$, the $4$ distinct colors of $c(B_{i+1})$ must all lie in $\mathcal{L} \setminus c(T_i) = \mathcal{L} \setminus P$, so $c(B_{i+1}) = \mathcal{L} \setminus P$.

  Now, for every $i \in \{1, \dots, N\}$, the vertex $v_i \in V_G$ is adjacent to all $4$ vertices of $B_i$, so $c(v_i) \in \mathcal{L} \setminus c(B_i) = P$. Since $G$ is an induced subgraph of $H$, restricting $c$ to $V_G$ yields a proper coloring of $G$ using at most $|P| = 3$ colors. Thus $G$ is $3$-colorable.

Combining both directions with $\chi^t_{\sigma^+}(D) \in \{2, 3\}$:
- $G$ is $3$-colorable $\iff \chi^t_{\sigma^+}(D) \le 2 \iff \chi^t_{\sigma^+}(D) = 2$;
- $G$ is not $3$-colorable $\iff \chi^t_{\sigma^+}(D) = 3$.

Together with membership in $\mathsf{NP}$ (respectively, $\mathsf{coNP}$), this proves Parts 2 and 3. In particular, any polynomial-time algorithm computing $\chi^t_{\sigma^+}(D)$ decides $\chi^t_{\sigma^+}(D) \le 2$ in polynomial time, so computing $\chi^t_{\sigma^+}(D)$ is $\mathsf{NP}$-hard; conversely, checking Part 1 in $O(|V|+|A|)$ time and making one call to an $\mathsf{NP}$ oracle for $\chi^t_{\sigma^+}(D) \le 2$ computes $\chi^t_{\sigma^+}(D)$ in $\mathsf{FP}^{\mathsf{NP}[1]}$. $\square$

---

## Scope and Non-Claims

- Settles Question 4.1 of Baudon–Bensmail–Przybyło–Woźniak (2018) completely: $\chi^t_{\sigma^+}(D) = 1$ is in $\mathsf{P}$, $\chi^t_{\sigma^+}(D) \le 2$ and $\chi^t_{\sigma^+}(D) = 2$ are $\mathsf{NP}$-complete, $\chi^t_{\sigma^+}(D) = 3$ is $\mathsf{coNP}$-complete (even for simple oriented graphs with $\Delta^+(D) = 5$), and computing $\chi^t_{\sigma^+}(D)$ is $\mathsf{NP}$-hard (in $\mathsf{FP}^{\mathsf{NP}[1]}$).
- Uses only Theorem 2.1 of Baudon–Bensmail–Przybyło–Woźniak (2018) (for $\chi^t_{\sigma^+}(D) \le 3$) and Garey–Johnson–Stockmeyer (1976) (for $\mathsf{NP}$-completeness of $3$-colorability on graphs of maximum degree at most $4$).
- Does not address bounded maximum outdegree $\Delta^+(D) \le 4$, planar digraphs, Question 2.2's $(k, 2)$-total-weighting complexity for $k \ge 3$, or Conjectures 3.7 and 3.10.
- [verify.py](verify.py) checks finite instances, the reduction construction, explicit $2$-total-weightings, and mutation checks using pure integer arithmetic; it is not a mechanized proof in a proof assistant.
