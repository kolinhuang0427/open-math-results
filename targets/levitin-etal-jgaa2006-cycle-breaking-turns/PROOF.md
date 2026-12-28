# Complete Proof of Conjecture 1 and Conjecture 2 (`jgaa.00134`, pp. 395 & 407)

> **Status notice:** This proof is **not externally peer-reviewed** and **not formalized in Lean 4**. It is a self-contained elementary graph-theory proof under the exact definitions of the published paper (in particular, Def. 3's non-backtracking / spectacles-type cycles, equivalent to acyclicity of the directed line graph $D(G, W)$). The accompanying script `verify.py` is a **finite sanity check only**, not a proof of the universal theorems.

## 1. Problem Statements and Exact Model (Definitions 1–5, pp. 391–393)

Let $G = (V, E)$ be a finite simple undirected graph with $N = |V|$ vertices and $M = |E|$ edges (no self-loops, no parallel edges; the paper assumes $G$ is connected and treats disconnected graphs component by component). Write $d_G(v)$ for the degree of $v \in V$ and $N_G(v)$ for its neighborhood.

- **Turn (Def. 1, pp. 391–392):** An unordered pair of incident edges $\{ab, bc\}$ with $a \neq c$, denoted $(a, b, c) = (c, b, a)$. Let $\Gamma(G)$ be the set of all turns of $G$, so $T(G) := |\Gamma(G)| = \sum_{v \in V} \binom{d_G(v)}{2}$.
- **Path and cycle (Defs. 2–3, p. 392):** A *path* is a sequence $P = (v_0, v_1, \dots, v_L)$ of vertices with $v_i v_{i+1} \in E$ for $0 \le i < L$ and $v_i \neq v_{i+2}$ for $0 \le i \le L - 2$. A *cycle of length $k$* is a path $P = (v_0, v_1, \dots, v_{k-1}, v_k = v_0, v_{k+1} = v_1)$ in which every ordered pair $(v_i, v_{i+1})$ appears at most once except $(v_0, v_1)$, which appears exactly twice (at $i = 0$ and $i = k$). As p. 392 notes explicitly, these are *"cycles of ordered pairs of adjacent nodes"* (including non-simple spectacles-type and $8$-type cycles). Note $k \ge 3$ because $G$ is simple and $v_{i-1} \neq v_{i+1}$ mod $k$.
- **Covering, cycle-breaking, and connectivity preservation (Defs. 4–5, p. 393):** A turn $(a, b, c)$ *covers* $P = (v_0, \dots, v_L)$ if $(a, b, c) = (v_{i-1}, v_i, v_{i+1})$ for some $1 \le i \le L - 1$. A set $W \subseteq \Gamma(G)$ is *cycle-breaking* if every cycle of $G$ is covered by at least one turn in $W$. A path $P$ is *permitted* under $W$ if no turn covering $P$ lies in $W$. The set $W$ *preserves connectivity* if every pair of vertices $a, b \in V$ is joined by a permitted path. Let $Z(G) := \min |W|$ over all connectivity-preserving cycle-breaking sets $W \subseteq \Gamma(G)$.

We settle **both** conjectures stated in Levitin–Karpovsky–Mustafa–Zakrevski (spelled `Lev Zakrevsky` on PDF p. 1; *JGAA* **10**(2):387–420, 2006):

- **Conjecture 1 (§3, p. 395, after Theorem 2; for connected simple $G$ with $\delta = \min_{v \in V} d_G(v) > 2$):**
  $$Z(G) \ge M - N + \binom{\delta}{3} + 1.$$
  *(Our proof holds for all finite simple graphs with $N \ge 1$ and all $\delta \ge 0$, using $\binom{\delta}{3} = 0$ for $\delta \le 2$.)*
- **Conjecture 2 (§6, p. 407, after Table 2):**
  *"We conjecture that the CB algorithm generates a minimum cycle-breaking set for any complete bipartite graph $K_{n,m}$."*
  Equivalently, for all integers $1 \le n \le m$,
  $$Z(K_{n,m}) = \frac{n(n - 1)(3m - n - 1)}{6},$$
  and every execution of the formal CB algorithm (§4.1, p. 397) on $K_{n,m}$ outputs a connectivity-preserving cycle-breaking set of this exact cardinality.

---

## 2. Master Lower Bound via $k$-Degeneracy Edge Deletion

Define $Z_{\mathrm{nb}}(G) := \min \{ |W| : W \subseteq \Gamma(G) \text{ is cycle-breaking on } G \}$ for any finite simple graph $G$ (connected or disconnected, with no connectivity constraint). For any connected $G$, clearly $Z_{\mathrm{nb}}(G) \le Z(G)$. (If $G$ is disconnected and $Z(G)$ is defined as the sum over connected components, $Z_{\mathrm{nb}}(G) \le Z(G)$ also holds because cycles lie within single components.)

**Lemma 1 (Sink-arc deletion).** Let $G = (V, E)$ be a finite simple graph with $|E| \ge 1$. Then there exists an edge $ab \in E$ such that, setting $H := G - ab$ (same vertex set $V$, edge set $E \setminus \{ab\}$),
$$Z_{\mathrm{nb}}(G) \ge (d_G(b) - 1) + Z_{\mathrm{nb}}(H) = d_H(b) + Z_{\mathrm{nb}}(H).$$

*Proof.* Let $W \subseteq \Gamma(G)$ be a cycle-breaking set with $|W| = Z_{\mathrm{nb}}(G)$. Form the finite directed graph $D(G, W)$ with vertex set $A(G) := \{ (u, v) \in V \times V : uv \in E \}$ (so $|A(G)| = 2|E| \ge 2$) and a directed arc $(a, b) \to (b, c)$ whenever $a \neq c$ and the unordered turn $(a, b, c) \notin W$.

We claim $D(G, W)$ is acyclic. Suppose to the contrary that $D(G, W)$ contains a directed cycle, and choose one of minimum length:
$$(u_0, w_0) \to (u_1, w_1) \to \dots \to (u_{k-1}, w_{k-1}) \to (u_0, w_0),$$
so the vertices $(u_i, w_i) \in A(G)$ are pairwise distinct. By the arc definition, $w_i = u_{i+1}$ for all $i \in \mathbb{Z}_k$. Put $v_i := u_i$; then $v_i v_{i+1} \in E$ and $v_{i-1} \neq v_{i+1}$ for all $i \in \mathbb{Z}_k$. Since $G$ has no self-loops, $k \neq 1$; since $v_{i-1} \neq v_{i+1}$, $k \neq 2$ (otherwise $v_0 \neq v_0$). Thus $k \ge 3$. Consider $P = (v_0, v_1, \dots, v_{k-1}, v_0, v_1)$ of length $L = k + 1$. Every consecutive pair is an edge; for each $0 \le i \le k - 1$, $v_i \neq v_{i+2}$ (indices mod $k$); and the ordered pairs $(v_0, v_1), \dots, (v_{k-1}, v_0)$ are pairwise distinct, with only $(v_0, v_1)$ repeated at $i = k$. Hence $P$ is a cycle under Def. 3. Every turn $(v_{i-1}, v_i, v_{i+1})$ ($1 \le i \le k$) covering $P$ corresponds to an arc $(v_{i-1}, v_i) \to (v_i, v_{i+1})$ of $D(G, W)$, so it does not belong to $W$. This contradicts that $W$ is cycle-breaking.

Since $D(G, W)$ is a nonempty finite acyclic digraph, it has a sink $(a, b) \in A(G)$ (out-degree $0$). Hence for every $c \in N_G(b) \setminus \{a\}$, the turn $(a, b, c)$ lies in $W$. Set
$$W_{a,b} := \{ (a, b, c) : c \in N_G(b) \setminus \{a\} \} \subseteq W.$$
These turns are pairwise distinct as unordered triples, because each has middle vertex $b$ and edge set $\{ab, bc\}$, which uniquely determines $c$; thus $|W_{a,b}| = |N_G(b) \setminus \{a\}| = d_G(b) - 1 = d_H(b)$. Every turn in $W_{a,b}$ uses the edge $ab \notin E(H)$, so $W_{a,b} \cap \Gamma(H) = \emptyset$. Moreover, $W' := W \cap \Gamma(H)$ is cycle-breaking on $H$: every cycle in $H$ is a cycle in $G$, so it is covered by some turn $t \in W$, and since both edges of $t$ lie in the cycle $\subseteq E(H)$, we have $t \in W'$. Because $W_{a,b}$ and $W'$ are disjoint subsets of $W$,
$$Z_{\mathrm{nb}}(G) = |W| \ge |W_{a,b}| + |W'| \ge d_H(b) + Z_{\mathrm{nb}}(H). \quad \square$$

---

For an integer $k \ge 1$, a finite simple graph $J$ is *$k$-degenerate* if every nonempty subgraph of $J$ contains a vertex of degree at most $k$. Equivalently, $V(J)$ admits a linear ordering $(v_1, \dots, v_n)$ (a *$k$-degenerate ordering*) such that each $v_i$ has at most $k$ neighbors in $\{v_{i+1}, \dots, v_n\}$: given $k$-degeneracy, repeatedly choose a vertex of degree $\le k$ in the remaining induced subgraph and place it next; conversely, given such an ordering, the earliest vertex of any nonempty subgraph $J_0 \subseteq J$ has degree $\le k$ in $J_0$.

For any finite simple graph $H$ and integer $k \ge 1$, define the *$k$-degeneracy edge-deletion number*
$$f_k(H) := \min \{ |F| : F \subseteq E(H),\; H - F \text{ is } k\text{-degenerate} \}.$$
Note that $f_k(H) = 0$ for all $k \ge \Delta(H)$ (taking $F = \emptyset$), so $\sum_{k=1}^{\infty} f_k(H)$ is a finite sum.

**Lemma 2 (One-edge monotonicity).** Let $H = (V, E)$ be a finite simple graph, let $u, v \in V$ be distinct non-adjacent vertices, let $b \in \{u, v\}$, and let $k \ge 1$ be an integer. Then
$$f_k(H + uv) \le f_k(H) + \mathbf{1}[d_H(b) \ge k].$$

*Proof.* Choose $F \subseteq E(H)$ with $|F| = f_k(H)$ such that $H - F$ is $k$-degenerate.
- If $d_H(b) \ge k$, set $F' := F \cup \{uv\} \subseteq E(H + uv)$. Then $|F'| = |F| + 1 = f_k(H) + 1$ and $(H + uv) - F' = H - F$ is $k$-degenerate, so $f_k(H + uv) \le f_k(H) + 1$.
- If $d_H(b) \le k - 1$, set $F' := F \subseteq E(H + uv)$, so $(H + uv) - F' = (H - F) + uv$. For any nonempty subgraph $J_0$ of $(H - F) + uv$:
  - if $b \notin V(J_0)$, then $uv \notin E(J_0)$, so $J_0$ is a nonempty subgraph of the $k$-degenerate graph $H - F$ and thus contains a vertex of degree $\le k$;
  - if $b \in V(J_0)$, then $d_{J_0}(b) \le d_{(H - F) + uv}(b) \le d_{H + uv}(b) = d_H(b) + 1 \le k$.
  Hence $(H - F) + uv$ is $k$-degenerate, giving $f_k(H + uv) \le |F'| = f_k(H)$. $\square$

**Theorem 1 (Master Lower Bound).** For every finite simple graph $G$,
$$Z_{\mathrm{nb}}(G) \ge \sum_{k=1}^{\infty} f_k(G).$$
In particular, $Z(G) \ge \sum_{k=1}^{\infty} f_k(G)$ for every connected simple graph $G$.

*Proof.* We induct on $|E(G)|$. If $|E(G)| = 0$, then $G$ has no cycles and is $k$-degenerate for all $k \ge 1$, so $Z_{\mathrm{nb}}(G) = 0 = \sum_{k=1}^{\infty} f_k(G)$. For $|E(G)| \ge 1$, Lemma 1 yields an edge $ab \in E(G)$ and $H = G - ab$ such that $Z_{\mathrm{nb}}(G) \ge d_H(b) + Z_{\mathrm{nb}}(H)$. Notice $G = H + ab$ with $a, b$ distinct and non-adjacent in $H$, and $\sum_{k=1}^{\infty} \mathbf{1}[d_H(b) \ge k] = d_H(b)$ (since $d_H(b)$ is a non-negative integer). Summing Lemma 2 over all $k \ge 1$ and applying the induction hypothesis to $H$ gives
$$\sum_{k=1}^{\infty} f_k(G) \le \sum_{k=1}^{\infty} f_k(H) + \sum_{k=1}^{\infty} \mathbf{1}[d_H(b) \ge k] = \sum_{k=1}^{\infty} f_k(H) + d_H(b) \le Z_{\mathrm{nb}}(H) + d_H(b) \le Z_{\mathrm{nb}}(G). \quad \square$$

---

## 3. Proof of Conjecture 1

**Corollary 1 (Conjecture 1).** For every connected simple graph $G = (V, E)$ with $N = |V|$, $M = |E|$, and minimum degree $\delta = \min_{v \in V} d_G(v) \ge 3$,
$$Z(G) \ge M - N + \binom{\delta}{3} + 1.$$
*(With the convention $\binom{\delta}{3} = 0$ for $0 \le \delta \le 2$, the bound also holds for all connected simple graphs with $N \ge 1$ and all disconnected simple graphs with $N \ge 1$.)*

*Proof.* We lower-bound $f_k(G)$ for each $k \in \{1, \dots, \delta - 1\}$:
1. **$k = 1$:** Every $1$-degenerate graph is acyclic (any cycle is a nonempty subgraph of minimum degree $2 > 1$), hence is a forest on $N$ vertices with at most $N - 1$ edges. Therefore, for any $F_1 \subseteq E(G)$ with $G - F_1$ being $1$-degenerate, $M - |F_1| \le N - 1$, so
   $$f_1(G) \ge M - N + 1.$$
   *(For $\delta \in \{0, 1, 2\}$, this alone yields $Z_{\mathrm{nb}}(G) \ge f_1(G) \ge M - N + 1 = M - N + \binom{\delta}{3} + 1$.)*
2. **$2 \le k \le \delta - 1$:** Assume $\delta \ge 3$. Since $G$ is simple with minimum degree $\delta$, we have $N \ge \delta + 1 > \delta - k$. Let $F_k \subseteq E(G)$ satisfy $|F_k| = f_k(G)$ with $G - F_k$ being $k$-degenerate, and let $(v_1, \dots, v_N)$ be a $k$-degenerate ordering of $G - F_k$. For each $i \in \{1, \dots, \delta - k\}$:
   - $v_i$ has at most $i - 1$ neighbors in $\{v_1, \dots, v_{i-1}\}$ in $G$, hence at least $d_G(v_i) - (i - 1) \ge \delta - i + 1$ neighbors in $\{v_{i+1}, \dots, v_N\}$ in $G$;
   - in $G - F_k$, $v_i$ has at most $k$ neighbors in $\{v_{i+1}, \dots, v_N\}$;
   - therefore, at least $(\delta - i + 1) - k = \delta - k + 1 - i$ edges of $F_k$ connect $v_i$ to $\{v_{i+1}, \dots, v_N\}$.
   Because each edge $\{v_i, v_j\} \in F_k$ with $i < j$ is counted solely at its earlier endpoint $v_i$, these sets of edges are pairwise disjoint across $i = 1, \dots, \delta - k$. Hence
   $$f_k(G) = |F_k| \ge \sum_{i=1}^{\delta - k} (\delta - k + 1 - i) = \sum_{r=1}^{\delta - k} r = \binom{\delta - k + 1}{2}.$$

Applying Theorem 1 and substituting $j = \delta - k + 1$ (so $j$ runs from $2$ to $\delta - 1$),
$$Z(G) \ge Z_{\mathrm{nb}}(G) \ge f_1(G) + \sum_{k=2}^{\delta - 1} f_k(G) \ge (M - N + 1) + \sum_{j=2}^{\delta - 1} \binom{j}{2} = M - N + \binom{\delta}{3} + 1,$$
by the hockey-stick identity $\sum_{j=2}^{\delta - 1} \binom{j}{2} = \binom{\delta}{3}$ (base $\delta = 3$: $\binom{2}{2} = 1 = \binom{3}{3}$; step: $\binom{\delta}{3} + \binom{\delta}{2} = \binom{\delta + 1}{3}$). $\square$

*(Remark: Theorem 1 also immediately recovers the exact value $Z(K_n) = \binom{n}{3} = T(K_n)/3$ for every complete graph $K_n$ with $n \ge 3$, since $f_k(K_n) \ge \binom{n - k}{2}$ for $1 \le k \le n - 2$.)*

---

## 4. Proof of Conjecture 2

**Corollary 2 (Conjecture 2).** For all integers $1 \le n \le m$,
$$Z(K_{n,m}) = Z_{\mathrm{nb}}(K_{n,m}) = \frac{n(n - 1)(3m - n - 1)}{6},$$
and every execution of the formal CB algorithm (§4.1, p. 397) on $K_{n,m}$ (regardless of tie-breaking) produces a connectivity-preserving cycle-breaking set of this exact size.

*Proof.* Let $K_{n,m}$ have bipartition $(A, B)$ with $|A| = n$, $|B| = m$, $1 \le n \le m$.

### Step 1: Lower bound $Z_{\mathrm{nb}}(K_{n,m}) \ge \frac{n(n - 1)(3m - n - 1)}{6}$

If $n = 1$, both sides equal $0$ ($K_{1,m}$ is a star/tree). Assume now that $n \ge 2$ and fix any integer $k \in \{1, \dots, n - 1\}$. Choose $F_k \subseteq E(K_{n,m})$ with $|F_k| = f_k(K_{n,m})$ such that $H_k := K_{n,m} - F_k$ is $k$-degenerate, and let $(v_1, \dots, v_{n+m})$ be a $k$-degenerate ordering of $H_k$.

For $1 \le i \le n + m + 1$, let $R_i := \{v_i, \dots, v_{n+m}\}$ (with $R_{n+m+1} := \emptyset$), $a_i := |R_i \cap A|$, and $b_i := |R_i \cap B|$. We have $a_1 = n > k$, $b_1 = m \ge n > k$, $a_{n+m+1} = b_{n+m+1} = 0$, and at each transition $i \to i + 1$ exactly one of $a_i, b_i$ decreases by $1$ while the other stays unchanged. Therefore there exists a first index $s \in \{2, \dots, n + m\}$ such that $\min(a_s, b_s) = k$. Write $r := \max(a_s, b_s)$ (so $\{a_s, b_s\} = \{k, r\}$). Then $|R_s| = k + r$, whence $s - 1 = n + m - k - r$.

Partition $E(H_k)$ into two disjoint subsets:
1. Edges with at least one endpoint in $\{v_1, \dots, v_{s-1}\}$: charging each such edge to its earlier endpoint $v_i$ ($1 \le i \le s - 1$), each $v_i$ has at most $k$ neighbors in $R_{i+1}$ inside $H_k$, giving at most $k(s - 1) = k(n + m - k - r)$ edges.
2. Edges with both endpoints in $R_s$: since $H_k[R_s]$ is a subgraph of $K_{a_s, b_s} \cong K_{k, r}$, it has at most $a_s b_s = kr$ edges.

Therefore
$$|E(H_k)| \le k(n + m - k - r) + kr = k(n + m - k),$$
and hence
$$f_k(K_{n,m}) = |F_k| = nm - |E(H_k)| \ge nm - k(n + m - k) = (n - k)(m - k).$$
*(Remark: this bound is exact: deleting the $K_{n-k, m-k}$ edge block inside $K_{n,m}$ leaves every vertex in that block of degree $k$ and a remaining $K_{k,k}$ core, which is $k$-degenerate.)*

Summing over $k = 1, \dots, n - 1$ via Theorem 1 and substituting $j = n - k$ (so $j$ runs from $1$ to $n - 1$):
$$\begin{aligned}
Z(K_{n,m}) \ge Z_{\mathrm{nb}}(K_{n,m}) &\ge \sum_{k=1}^{n-1} (n - k)(m - k) = \sum_{j=1}^{n-1} j(m - n + j) \\
&= (m - n)\frac{n(n - 1)}{2} + \frac{(n - 1)n(2n - 1)}{6} \\
&= \frac{n(n - 1)(3(m - n) + 2n - 1)}{6} = \frac{n(n - 1)(3m - n - 1)}{6}.
\end{aligned}$$

### Step 2: Every execution of the formal CB algorithm attains $\frac{n(n - 1)(3m - n - 1)}{6}$

Trace the formal CB algorithm (§4.1, p. 397) starting on $K_{n,m}$ with `HALFLOOP = 0` and all vertices/edges `ordinary`. At each recursive call, the remaining graph is a complete bipartite graph $K_{p, q}$ with $1 \le \min(p, q) \le \max(p, q)$, `HALFLOOP = 0`, and all remaining vertices/edges `ordinary`:
- If $p = q = 1$: Step 2 picks one vertex (degree $1$, non-cut), prohibits $\binom{1}{2} = 0$ turns, leaves $K_1$ ($k = 1$ component, no special edge, no delayed/forcing nodes), and Step 1 labels the last vertex and returns.
- If $\min(p, q) = 1$ and $\max(p, q) \ge 2$: the graph is a star; the unique non-cut vertices of minimum degree $1$ are the leaves. Step 2 picks a leaf, prohibits $\binom{1}{2} = 0$ turns, and Step 8 recurses on $K_{1, \max(p, q) - 1}$ ($k = 1$ component, `HALFLOOP = 0`, all `ordinary`).
- If $p \ge 2$ and $q \ge 2$: deleting any vertex yields $K_{p-1, q}$ or $K_{p, q-1}$, which is connected, so there are no cut-nodes and $k = 1$ component in every call (Steps 4, 6, 7, 9 are never entered; no special edges, no forcing/delayed nodes, `HALFLOOP = 0`).
  - If $p < q$: the minimum degree is $p$, attained uniquely by vertices in the part of size $q$. Step 2 picks one such vertex, Step 5 prohibits all $\binom{p}{2}$ turns centered at it, and Step 8 recurses on $K_{p, q-1}$.
  - If $p = q$: all vertices have minimum degree $p$. Step 2 picks any vertex (from either part), Step 5 prohibits all $\binom{p}{2}$ turns centered at it, and Step 8 recurses on $K_{p, p-1}$.

Therefore, regardless of all tie-breaking choices, the part-size pairs $(\min, \max)$ along the recursion are deterministically:
- $(n, m) \to (n, m - 1) \to \dots \to (n, n)$: $m - n$ steps, each prohibiting $\binom{n}{2}$ turns;
- for each $j = n, n - 1, \dots, 2$: $(j, j) \to (j - 1, j)$ prohibiting $\binom{j}{2}$ turns, followed by $(j - 1, j) \to (j - 1, j - 1)$ prohibiting $\binom{j - 1}{2}$ turns;
- finally $(1, 1) \to K_1 \to \emptyset$, prohibiting $0$ turns.

The total number of prohibited turns is therefore
$$|W| = (m - n)\binom{n}{2} + \sum_{j=2}^{n} \left( \binom{j}{2} + \binom{j - 1}{2} \right) = (m - n)\frac{n(n - 1)}{2} + \sum_{r=1}^{n-1} r^2 = \frac{n(n - 1)(3m - n - 1)}{6},$$
using the identity $\binom{j}{2} + \binom{j - 1}{2} = (j - 1)^2$ for all $j \ge 2$ (and for $n = 1$, the empty sum gives $0$).

### Step 3: Direct verification that $W$ is cycle-breaking and connectivity-preserving

Let $\ell : V(K_{n,m}) \to \{1, \dots, n + m\}$ be the deletion-order labeling assigned by the CB run above. Because every step has $k = 1$, Step 5 prohibits precisely the valley turns:
$$W = \{ (u, v, w) \in \Gamma(K_{n,m}) : \ell(v) < \min(\ell(u), \ell(w)) \}.$$
- **Cycle-breaking:** Suppose $P = (v_0, v_1, \dots, v_{k-1}, v_0, v_1)$ is a cycle ($k \ge 3$). Let $i \in \mathbb{Z}_k$ minimize $\ell(v_i)$. Since $v_{i-1} \neq v_i \neq v_{i+1}$ and $\ell$ is injective, $\ell(v_i) < \min(\ell(v_{i-1}), \ell(v_{i+1}))$, so $(v_{i-1}, v_i, v_{i+1}) \in W$ covers $P$ (at index $i \in \{1, \dots, k - 1\}$, or at index $k$ when $i = 0$).
- **Connectivity-preserving:** Let $a^*$ and $b^*$ be the last two vertices labeled, with $\ell(a^*) = n + m - 1$ and $\ell(b^*) = n + m$. Since the remaining graph at size $2$ is $K_{1,1}$, $a^*$ and $b^*$ lie in opposite parts (so $a^* b^* \in E$); let $A^*$ be the part containing $a^*$ and $B^*$ the part containing $b^*$. For any distinct $x, y \in V(K_{n,m})$, we exhibit a permitted path from $x$ to $y$ (since turns are unordered, reversing a permitted path is permitted):
  - If $xy \in E$: the single-edge path $(x, y)$ has no turns, hence is permitted.
  - If $x, y \in A^*$ (distinct): $b^* \in B^*$ is adjacent to both, and $\ell(b^*) = n + m > \max(\ell(x), \ell(y))$, so $(x, b^*, y)$ is permitted.
  - If $x, y \in B^*$ (distinct): $a^* \in A^*$ is adjacent to both. Since $\ell(a^*) = n + m - 1$ is strictly exceeded only by $\ell(b^*)$, at least one of $x, y$ has label strictly less than $\ell(a^*)$, so $\ell(a^*) \not< \min(\ell(x), \ell(y))$, and $(x, a^*, y)$ is permitted.
  - *(The remaining case $x \in A^*, y \in B^*$ already satisfies $xy \in E$ because $K_{n,m}$ is complete bipartite.)*

Thus $W$ is a connectivity-preserving cycle-breaking set of cardinality $\frac{n(n - 1)(3m - n - 1)}{6}$, matching Step 1's lower bound for $Z_{\mathrm{nb}}(K_{n,m})$. Hence $Z(K_{n,m}) = Z_{\mathrm{nb}}(K_{n,m}) = |W|$, proving Conjecture 2 for all $1 \le n \le m$. $\square$

*(In particular, for $K_{n,n}$, $Z(K_{n,n}) = \frac{n(n - 1)(2n - 1)}{6}$, resolving the gaps in Table 2 of p. 407: $Z(K_{5,5}) = 30$, $Z(K_{6,6}) = 55$, $Z(K_{7,7}) = 91$, $Z(K_{8,8}) = 140$, and so on for all $n \ge 2$.)*

---

## 5. Scope Notes and Non-Claims

- **Conjecture 1** holds for all finite simple graphs $G$ with $N \ge 1$ and $\delta \ge 3$ (and with $\binom{\delta}{3} = 0$ for $0 \le \delta \le 2$). Multigraphs and graphs with self-loops are excluded (consistent with §2 Def. 1 and eq. (1)).
- **Conjecture 2** holds for all complete bipartite graphs $K_{n,m}$ with $1 \le n \le m$ (and by symmetry all $n, m \ge 1$). Note the printed typos in the source: §3 Theorem 1 eqs. (2)–(3) (p. 394) write $z(G)$ for $Z(G)$; §5 p. 404 writes $T(K_{n,m}) = \binom{n}{2} + \binom{m}{2}$ instead of $n\binom{m}{2} + m\binom{n}{2}$ (correct on p. 405); §6 Theorem 5 header (p. 405) writes *"$K_{n,n}$ with $n \le m$"* where $K_{n,m}$ is intended; §6 p. 407 refers to *"equation (10)"* where (13) is intended.
- **Non-claims:** Theorem 6 (p. 407) on complete $t$-partite graphs $K_n^t$ ($t \ge 3$), optimal turn prohibition on regular topologies (meshes, tori, hypercubes), multigraphs, and computational complexity of computing $Z(G)$ on general graphs are **not** claimed here.

---

## 6. Finite Sanity Check (`verify.py`)

`verify.py` (`646` L, `21,940` B, SHA-256 `b46f91932701c6a06735f195d1b6d7d84148421191c627fe2f8690fd12d43dea`) is a pure-integer, AST-self-audited **finite sanity check only** (it checks exact $Z_{\mathrm{nb}}(G)$, $Z(G)$, $\sum_k f_k(G)$, Conjecture 1, Lemma 2, $f_k(K_{n,m}) = (n-k)(m-k)$, hockey-stick and bipartite identities multiplied by $6$, Table 2 values, and $72$ formal CB runs with independent DAG and arc-BFS connectivity checks; it does **not** constitute a proof of the universal theorems). Static token counts in `verify.py`: `eval:1, exec:1, compile:1, float:3, complex:3, pow:1, divmod:1, round:1, abs:1, __import__:1, input:1, globals:1, locals:1, vars:1, __subclasses__:1, __globals__:1, __builtins__:1, __code__:1, open:2` (all inside the AST self-audit denylist/type-name checks except the single `open(path, "r", ...)` reading `sys.argv[0]`, and `float`/`complex` in the docstring).

Executed via `.venv/bin/python -B -W error -u verify.py` (exit `0`, `0.068s` wall / `0.06s` user / `0.01s` sys):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'BitXor', 'LShift', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=5438
JGAA134_PUSH_OK exact=[C3:1/1/1/1,C4:1/1/1/1,C5:1/1/1/1,K4-e:2/2/2/2,K4:4/4/4/4,K2,2:1/1/1/1,K2,3:2/2/2/2,K3,3:5/5/5/5] extra_c1=K5:10,K6:20,K222:11,Q3:6 lemma2_checks=396 fk_bip_checks=30 hockey_checks=48 bip_alg_checks=820 table2=7/7 cb_runs=72 ALL_CHECKS_PASSED
```
