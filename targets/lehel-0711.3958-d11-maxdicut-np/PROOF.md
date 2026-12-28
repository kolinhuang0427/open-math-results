# Proof: Max-DiCut on $D(1, 1)$ is `NP`-hard and `APX`-hard (Even Acyclic and Girth $\ge 5$)

**Target (`arXiv:0711.3958v1`, lines 1112–1119):**
> What is the complexity status of computing the size of a maximum directed cut in a digraph of $D(1,1)$? If it is NP-hard, what is the best value of $\varepsilon$ for which there is a polynomial time approximation algorithm with ratio $1-\varepsilon$ for this problem?
> The same problem can be posed for digraphs of $D(1,1)$ with no directed triangle, or with no triangle at all.

**Theorem.** The decision problem of determining whether a digraph $D \in D(1, 1)$ has a directed cut of size at least $K$ is **`NP`-complete** (hence computing the maximum directed cut size is **`NP`-hard**), and the optimization problem is **`APX`-hard** (admits no PTAS unless $\mathrm{P} = \mathrm{NP}$). Both statements remain true when restricted to **simple, connected, acyclic digraphs of undirected girth $\ge 5$** (hence containing neither directed triangles nor undirected triangles) in $D(1, 1)$.

*(Scope note: determining the exact optimal approximation constant $\varepsilon$ requested in the second sentence of lines 1114–1116 is not claimed and remains open.)*

## 1. Membership in `NP`

Given $(D, K)$, a bipartition $(X, Y)$ of $V(D)$ serves as a certificate whose directed cut size $|\{(u, v) \in A(D) : u \in X, v \in Y\}|$ can be counted in linear time.

## 2. The 4-arc NAND gadget

For two vertices $u, v$, define $H(u, v)$ by introducing three fresh vertices $a, b, c$ and four arcs:
$$u \to a, \qquad a \to b, \qquad v \to b, \qquad b \to c.$$

For any assignment $x : V \to \{0, 1\}$ (encoding $X = x^{-1}(0)$, $Y = x^{-1}(1)$), write $e(p, q) = [x(p) = 0 \text{ and } x(q) = 1] \in \{0, 1\}$, and let
$$W_H(x) = e(u, a) + e(a, b) + e(v, b) + e(b, c).$$

**Lemma.** For every fixed $(x(u), x(v)) \in \{0, 1\}^2$,
$$\max_{x(a), x(b), x(c) \in \{0, 1\}} W_H(x) = 2 - x(u)\,x(v) = \begin{cases} 2 & \text{if } (x(u), x(v)) \ne (1, 1), \\ 1 & \text{if } (x(u), x(v)) = (1, 1). \end{cases}$$

*Proof.* Notice that no vertex can simultaneously be $0$ and $1$, so $e(u, a) + e(a, b) \le 1$. Split on $x(b) \in \{0, 1\}$:
- If $x(b) = 1$, then $e(b, c) = 0$ and $e(v, b) = 1 - x(v)$, so
  $$W_H(x) = \bigl(e(u, a) + e(a, b)\bigr) + (1 - x(v)) \le 1 + (1 - x(v)).$$
  Moreover, if $x(u) = 1$, then $e(u, a) = 0$ and $e(a, b) \le 1$; if $(x(u), x(v)) = (1, 1)$, then $e(u, a) = e(v, b) = e(b, c) = 0$, so $W_H(x) = e(a, b) \le 1$.
- If $x(b) = 0$, then $e(a, b) = e(v, b) = 0$, $e(u, a) \le 1 - x(u)$, and $e(b, c) \le 1$, so
  $$W_H(x) = e(u, a) + e(b, c) \le (1 - x(u)) + 1.$$
  In particular, if $(x(u), x(v)) = (1, 1)$, then $W_H(x) \le 1$.

In all cases $W_H(x) \le 2 - x(u)\,x(v)$. Equality is attained by:
- $(x(u), x(v)) = (0, 0)$ or $(0, 1)$: set $(x(a), x(b), x(c)) = (1, 0, 1)$, cutting $u \to a$ and $b \to c$ ($W_H = 2$);
- $(x(u), x(v)) = (1, 0)$: set $(x(a), x(b), x(c)) = (0, 1, 0)$, cutting $a \to b$ and $v \to b$ ($W_H = 2$);
- $(x(u), x(v)) = (1, 1)$: set $(x(a), x(b), x(c)) = (0, 0, 1)$, cutting $b \to c$ ($W_H = 1$). $\square$

## 3. Reduction from `INDEPENDENT SET`

Let $G = (V, E)$ be any simple undirected graph with no isolated vertices and $E \ne \emptyset$ (with $n = |V|$, $m = |E|$). Fix an arbitrary orientation $(u_e, v_e)$ of each edge $e = \{u_e, v_e\} \in E$. Construct a digraph $D(G)$ as follows:
- **Vertices ($1 + n + 3m$):** a global source $s$, one vertex $v$ for each $v \in V$, and three fresh vertices $a_e, b_e, c_e$ for each $e \in E$.
- **Arcs ($n + 4m$):** one arc $s \to v$ for each $v \in V$, and the four arcs $u_e \to a_e$, $a_e \to b_e$, $v_e \to b_e$, $b_e \to c_e$ for each $e \in E$.

Clearly $D(G)$ is constructed in polynomial time (indeed, logarithmic space).

### Structural properties of $D(G)$

1. **Simple digraph:** Every pair of distinct vertices has at most one arc, with no self-loops and no antiparallel arcs (since $G$ is simple and each $(a_e, b_e, c_e)$ is private to $e$).
2. **Connected:** Every $v \in V$ is adjacent to $s$, and every $a_e, b_e, c_e$ reaches $u_e$ (and $v_e$) within $D(G)$.
3. **Acyclic (hence no directed triangle):** Partition $V(D(G))$ into five layers $L_0 = \{s\}$, $L_1 = V$, $L_2 = \{a_e\}$, $L_3 = \{b_e\}$, $L_4 = \{c_e\}$. Every arc strictly increases the layer index ($0 \to 1$, $1 \to 2$, $2 \to 3$, $1 \to 3$, $3 \to 4$), so $D(G)$ is a DAG.
4. **Undirected girth $\ge 5$ (hence no triangle at all):** Each $c_e$ has degree $1$ and lies on no cycle. Deleting all $c_e$, $L_1$ is an independent set, $s$ connects only to $L_1$ (length-$2$ paths $u - s - v$), and each pair $(a_e, b_e)$ forms a private length-$3$ path $u_e - a_e - b_e - v_e$ between distinct vertices of $L_1$. Because $G$ is simple, no two distinct length-$2$ paths or two distinct length-$3$ paths share the same pair of endpoints in $L_1$. Any simple cycle visits $L_1$ at least twice, using either at least two length-$3$ paths (length $\ge 6$) or one length-$2$ path and one length-$3$ path (length $\ge 5$).
5. **Membership in $D(1, 1)$:** The in/out-degree pairs $(d^-, d^+)$ are:
   - $s$: $(0, n)$, so $d^-(s) = 0 \le 1$;
   - $v \in V$: $(1, \deg_G(v))$, so $d^-(v) = 1 \le 1$;
   - $a_e$: $(1, 1)$, so $d^-(a_e) = d^+(a_e) = 1 \le 1$;
   - $b_e$: $(2, 1)$, so $d^+(b_e) = 1 \le 1$;
   - $c_e$: $(1, 0)$, so $d^+(c_e) = 0 \le 1$.
   Thus every vertex has $d^- \le 1$ or $d^+ \le 1$, so $D(G) \in D(1, 1)$.

### Correctness: $\operatorname{maxdicut}(D(G)) = 2m + \alpha(G)$

For any assignment $x : V(D(G)) \to \{0, 1\}$, changing $x(s)$ from $1$ to $0$ leaves all gadgets unchanged and changes each arc $s \to v$ from contribution $0$ to contribution $x(v) \ge 0$, so the cut size never decreases. Thus we may assume $x(s) = 0$.

With $x(s) = 0$, write $I = \{v \in V : x(v) = 1\}$. The arcs $s \to v$ contribute exactly $|I|$. By the Lemma, maximizing independently over the disjoint triples $(a_e, b_e, c_e)$ gives total cut size
$$|I| + \sum_{e = \{u, v\} \in E} \bigl(2 - x(u)\,x(v)\bigr) = 2m + |I| - |E(G[I])|.$$

- If $I$ is an independent set of $G$, then $|E(G[I])| = 0$, giving cut size $2m + |I|$; hence $\operatorname{maxdicut}(D(G)) \ge 2m + \alpha(G)$.
- Conversely, given any subset $I \subseteq V$, while $G[I]$ contains an edge $e = \{u, v\}$, removing $u$ from $I$ decreases $|I|$ by $1$ and decreases $|E(G[I])|$ by at least $1$, so $|I| - |E(G[I])|$ does not decrease. Repeating until no edge remains yields an independent set $I' \subseteq I$ with $|I'| \ge |I| - |E(G[I])|$. Hence $\operatorname{maxdicut}(D(G)) \le 2m + \alpha(G)$.

Therefore $\operatorname{maxdicut}(D(G)) = 2m + \alpha(G)$, so $G$ has an independent set of size at least $k$ if and only if $D(G)$ has a directed cut of size at least $2m + k$. Since `INDEPENDENT SET` is `NP`-complete even on connected graphs with $E \ne \emptyset$ (indeed, on connected cubic graphs, Garey–Johnson–Stockmeyer 1976), `MAX-DICUT` on simple, connected, acyclic, girth-$\ge 5$ digraphs in $D(1, 1)$ is `NP`-complete.

## 4. `APX`-hardness

Restrict $G$ to connected cubic graphs ($m = 3n/2$). Greedily picking a maximal independent set takes at most $4$ vertices per chosen vertex ($v$ and its $3$ neighbors), so $\alpha(G) \ge n/4$, i.e., $n \le 4\,\alpha(G)$.

Suppose a polynomial-time algorithm outputs a bipartition $x$ of $D(G)$ cutting $C \ge (1 - \varepsilon)\,\operatorname{maxdicut}(D(G)) = (1 - \varepsilon)(3n + \alpha(G))$ arcs. Setting $x(s) = 0$ does not decrease the cut size; setting $I = \{v \in V : x(v) = 1\}$ and pruning one endpoint of each remaining edge in $G[I]$ produces (in polynomial time) an independent set $I'$ satisfying
$$|I'| \ge |I| - |E(G[I])| \ge C - 3n \ge \alpha(G) - \varepsilon\bigl(3n + \alpha(G)\bigr) \ge \alpha(G) - \varepsilon \cdot 13\,\alpha(G) = (1 - 13\varepsilon)\,\alpha(G).$$
Because `MAX-IS` on cubic graphs is `APX`-complete (Alimonti–Kann 2000), `MAX-DICUT` on simple, connected, acyclic, girth-$\ge 5$ digraphs in $D(1, 1)$ is `APX`-hard (and has no PTAS unless $\mathrm{P} = \mathrm{NP}$).
