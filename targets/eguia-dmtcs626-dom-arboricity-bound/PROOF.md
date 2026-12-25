# Proof: $o \in O(\alpha(G)m)$ and $o \in O(m^{3/2})$ for Twin-Free Triangle-Free $C_4$-Dominated Graphs

## 1. Definitions and Statement

Following Eguía and Soulignac (*DMTCS* **15**(1), 2013, Sections 2 and 6, pp. 56–57, 68–72):

- $G = (V, E)$ is a finite simple undirected graph with $n = |V|$ and $m = |E|$.
- $N(v) = \{u \in V : uv \in E\}$ is the open neighborhood of $v$, and $d(v) = |N(v)|$.
- A vertex $u$ **dominates** a vertex $v$ if $N(v) \subseteq N(u)$. Two vertices are **dom-comparable** if one dominates the other.
- $G$ is **twin-free** if $N(u) \ne N(v)$ for all distinct $u, v \in V$. (Thus $N(v) \subseteq N(u)$ for $u \ne v$ always implies strict inclusion $N(v) \subsetneq N(u)$.)
- $\mathrm{Dom}(v) = \{u \in V \setminus \{v\} : N(v) \subseteq N(u)\}$ is the set of vertices dominating $v$.
- $G$ is **triangle-free** if it contains no $C_3$, and **$C_4$-dominated** if every 4-cycle $a, b, c, d, a$ in $G$ contains a vertex dominated by its non-adjacent vertex in the cycle (i.e., either $a, c$ are dom-comparable or $b, d$ are dom-comparable).
- Note that in a simple triangle-free graph, if $u \in \mathrm{Dom}(v)$ and $d(v) \ge 1$, then $uv \notin E$ (otherwise picking $y \in N(v) \subseteq N(u)$ produces a triangle $\{u, v, y\}$); if $d(v) = 0$, then $N(v) = \emptyset$. In both cases, $N(v)$ and $\mathrm{Dom}(v) \cup \{v\}$ are disjoint.
- For each $v \in V$, $B(v) = \{N(v), \mathrm{Dom}(v) \cup \{v\}\}$, so $|B(v)| = d(v) + |\mathrm{Dom}(v)| + 1$ (counting elements across the two parts, matching Algorithm 6 Step 4, p. 71). The output-size parameter is $o = \sum_{v \in V} |B(v)|$.
- The **arboricity** $\alpha = \alpha(G)$ is the minimum number of edge-disjoint spanning forests into which $E$ can be decomposed (with $\alpha(G) = 0$ if $m = 0$, and $\alpha(G) \ge 1$ if $m \ge 1$).

*(Convention note: Section 6 treats $\mathrm{Dom}(v)$ as excluding $v$ itself, since it writes $B(v) = \{N(v), \mathrm{Dom}(v) \cup \{v\}\}$ and proves $\mathrm{Dom}(w) = N(z) \setminus \{w\}$ in Lemma 6.4. Including $v$ in $\mathrm{Dom}(v)$ would only add $n \le 2m + 1$ to $\sum_v |\mathrm{Dom}(v)|$, leaving all $O(\alpha m)$ and $O(m^{3/2})$ conclusions unchanged.)*

**Theorem 1.** *Let $G = (V, E)$ be a simple twin-free, triangle-free, $C_4$-dominated graph with $n = |V|$, $m = |E|$, and arboricity $\alpha = \alpha(G)$. Then:*
1. $\sum_{v \in V} |\mathrm{Dom}(v)| \le 4\alpha m$.
2. $o = \sum_{v \in V} |B(v)| \le (4\alpha + 4)m + 1$; in particular, $o \le 9\alpha m$ whenever $m \ge 1$, so $o \in O(\alpha(G)m)$.
3. $\sum_{v \in V} |\mathrm{Dom}(v)| \le (\sqrt{2m} + 4)m$ and $o \le \sqrt{2}\,m^{3/2} + 8m + 1$; in particular, $o \in O(m^{3/2})$.

*(If $G$ has no isolated vertices, the bounds tighten to $\sum_{v \in V} |\mathrm{Dom}(v)| \le (4\alpha - 2)m$ and $o \le (4\alpha + 2)m$ for all $m \ge 1$.)*

---

## 2. Proof of Theorem 1

If $m = 0$, then since $G$ is twin-free we have $n \le 1$, $\alpha = 0$, $\sum_v |\mathrm{Dom}(v)| = 0 = 4\alpha m$, and $o \le 1 = (4\alpha + 4)m + 1$ (and $o \le 1 = \sqrt{2}\cdot 0 + 8\cdot 0 + 1$). Assume henceforth that $m \ge 1$, so $\alpha \ge 1$.

Partition $V$ into three disjoint sets:
- $V_0 = \{v \in V : d(v) = 0\}$ (isolated vertices).
- $V_1 = \{v \in V : d(v) \ge 1 \text{ and } N(v) \text{ is pairwise dom-comparable}\}$. (This includes all vertices with $d(v) = 1$, for which the condition is vacuous.)
- $V_2 = \{v \in V : d(v) \ge 2 \text{ and } N(v) \text{ contains two vertices that are not dom-comparable}\}$.

Clearly $V = V_0 \sqcup V_1 \sqcup V_2$. We bound the contribution of each part to $\sum_{v \in V} |\mathrm{Dom}(v)|$.

### Lemma 1 (Isolated vertices, $V_0$)
$|V_0| \le 1$, $n \le 2m + 1$, and $\sum_{v \in V_0} |\mathrm{Dom}(v)| \le 2m$.

*Proof.* All isolated vertices share the open neighborhood $\emptyset$. Since $G$ is twin-free, $|V_0| \le 1$. Every vertex in $V \setminus V_0$ has degree at least $1$, so
$$n - 1 \le |V \setminus V_0| \le \sum_{v \in V \setminus V_0} d(v) = 2m,$$
giving $n \le 2m + 1$. If $V_0 = \{v_0\}$, then $|\mathrm{Dom}(v_0)| = |V \setminus \{v_0\}| = n - 1 \le 2m$. If $V_0 = \emptyset$, the sum is $0 \le 2m$ (and in fact $n \le 2m$). $\square$

### Lemma 2 (Dom-chain neighborhoods, $V_1$)
$\sum_{v \in V_1} |\mathrm{Dom}(v)| \le 2m$.

*Proof.* Let $v \in V_1$. Because $N(v)$ is finite, nonempty, and pairwise dom-comparable, and because $G$ is twin-free, neighborhood inclusion $\subseteq$ is a strict total order on $N(v)$. Therefore $N(v)$ has a unique minimum element $y(v) \in N(v)$ satisfying
$$N(y(v)) \subseteq N(y) \qquad \text{for every } y \in N(v).$$

We claim two exact identities:
1. $N(v) = \mathrm{Dom}(y(v)) \cup \{y(v)\}$.
   - ($\subseteq$) Every $y \in N(v) \setminus \{y(v)\}$ satisfies $N(y(v)) \subseteq N(y)$, so $y \in \mathrm{Dom}(y(v))$.
   - ($\supseteq$) Let $y \in \mathrm{Dom}(y(v)) \cup \{y(v)\}$. Then $N(y(v)) \subseteq N(y)$. Since $y(v) \in N(v)$, we have $v \in N(y(v)) \subseteq N(y)$, and hence $y \in N(v)$.
2. $\mathrm{Dom}(v) = N(y(v)) \setminus \{v\}$.
   - ($\subseteq$) If $w \in \mathrm{Dom}(v)$, then $w \ne v$ and $y(v) \in N(v) \subseteq N(w)$, so $w \in N(y(v)) \setminus \{v\}$.
   - ($\supseteq$) If $w \in N(y(v)) \setminus \{v\}$, then for every $y \in N(v) = \mathrm{Dom}(y(v)) \cup \{y(v)\}$ we have $w \in N(y(v)) \subseteq N(y)$, hence $y \in N(w)$. Thus $N(v) \subseteq N(w)$ and $w \ne v$, so $w \in \mathrm{Dom}(v)$.

By identity (1), the map $v \mapsto y(v)$ from $V_1$ to $V$ is injective: if $y(v) = y(v') = y$, then $N(v) = \mathrm{Dom}(y) \cup \{y\} = N(v')$, forcing $v = v'$ by twin-freeness. Note also that $v \in N(y(v))$, so $|\mathrm{Dom}(v)| = |N(y(v)) \setminus \{v\}| = d(y(v)) - 1$. Summing over $V_1$ yields
$$\sum_{v \in V_1} |\mathrm{Dom}(v)| = \sum_{v \in V_1} \bigl(d(y(v)) - 1\bigr) \le \sum_{y \in V,\, d(y) \ge 1} \bigl(d(y) - 1\bigr) \le \sum_{y \in V} d(y) = 2m. \qquad \square$$

### Lemma 3 (Incomparable-neighbor vertices, $V_2$)
For every $v \in V_2$, let $k = |\mathrm{Dom}(v)|$. Then:
$$\frac{(k+1)(k+4)}{2} \le m \qquad \text{and} \qquad k \le 4\alpha - 4.$$
Consequently, $\sum_{v \in V_2} |\mathrm{Dom}(v)| \le (4\alpha - 4)m$ and $\sum_{v \in V_2} |\mathrm{Dom}(v)| \le m\sqrt{2m}$.

*Proof.* Fix $v \in V_2$ and let $k = |\mathrm{Dom}(v)|$. Since $v \in V_2$, we have $d(v) \ge 2$, and there exist distinct vertices $y_1, y_2 \in N(v)$ that are **not** dom-comparable.

First suppose $k = 0$. Since $d(v) \ge 2$, we have $m \ge 2$ and $\alpha \ge 1$, so $(0+1)(0+4)/2 = 2 \le m$, $0 \le 4\alpha - 4$, and $0 \le \sqrt{2m}$.

Now suppose $k \ge 1$. We first show that $\mathrm{Dom}(v)$ is pairwise dom-comparable. Take any two distinct vertices $u, w \in \mathrm{Dom}(v)$. Since $y_1, y_2 \in N(v) \subseteq N(u) \cap N(w)$, we have $uy_1, y_1w, wy_2, y_2u \in E$. Let us verify that $u, y_1, w, y_2$ are four distinct vertices forming a 4-cycle:
- $u \ne w$ and $y_1 \ne y_2$ by choice.
- Neither $u$ nor $w$ lies in $\{y_1, y_2\}$: if, say, $u = y_1$, then $v, y_1, y_2$ satisfy $vy_1, vy_2 \in E$ and $y_1 y_2 = uy_2 \in E$ (as $y_2 \in N(v) \subseteq N(u)$), forming a triangle, contradicting triangle-freeness; the other three cases are symmetric.

(Moreover, $uw \notin E$ since $u, w$ share neighbor $y_1$, and $y_1 y_2 \notin E$ since $y_1, y_2$ share neighbor $v$, so $u, y_1, w, y_2, u$ is in fact an induced $C_4$.) Because $G$ is $C_4$-dominated, either $y_1, y_2$ are dom-comparable or $u, w$ are dom-comparable. By choice of $y_1, y_2$, the former fails, so $u$ and $w$ must be dom-comparable.

Since $G$ is twin-free, neighborhood inclusion strictly linearly orders $\mathrm{Dom}(v) = \{w_1, \dots, w_k\}$: setting $w_0 = v$,
$$N(w_0) \subsetneq N(w_1) \subsetneq \dots \subsetneq N(w_k).$$
For each $i \in \{1, \dots, k\}$, choose a vertex $z_i \in N(w_i) \setminus N(w_{i-1})$. Define
$$W = \{w_0, w_1, \dots, w_k\} \qquad \text{and} \qquad Z = \{y_1, y_2, z_1, \dots, z_k\}.$$
We verify sizes and disjointness:
- The vertices $w_0, \dots, w_k$ are pairwise distinct (their neighborhoods have strictly increasing sizes), so $|W| = k + 1$.
- The vertices $y_1, y_2, z_1, \dots, z_k$ are pairwise distinct: $y_1 \ne y_2$; for each $i \ge 1$, $y_1, y_2 \in N(w_0) \subseteq N(w_{i-1})$ while $z_i \notin N(w_{i-1})$, so $z_i \notin \{y_1, y_2\}$; and for $1 \le j < i \le k$, $z_j \in N(w_j) \subseteq N(w_{i-1})$ while $z_i \notin N(w_{i-1})$, so $z_j \ne z_i$. Thus $|Z| = k + 2$.
- $W \cap Z = \emptyset$: every $w_i \in W$ satisfies $y_1 \in N(w_0) \subseteq N(w_i)$, so $W \subseteq N(y_1)$. Hence $y_1 \notin W$ (as $G$ is simple). Every $x \in Z \setminus \{y_1\}$ satisfies $x \in N(w_k)$ (since $y_2 \in N(w_0) \subseteq N(w_k)$ and $z_i \in N(w_i) \subseteq N(w_k)$). If some $x \in W \cap (Z \setminus \{y_1\})$, then $x$ is adjacent to both $y_1$ and $w_k$, while $w_k y_1 \in E$ (and $x, y_1, w_k$ are distinct by simplicity), forming a triangle, contradicting triangle-freeness.

Consider the induced subgraph $H = G[W \cup Z]$. It has $|V(H)| = |W| + |Z| = 2k + 3$ vertices. For every $i \in \{0, 1, \dots, k\}$, the vertex $w_i$ is adjacent to all of $y_1, y_2$ and to every $z_j$ with $1 \le j \le i$ (since $z_j \in N(w_j) \subseteq N(w_i)$). Because $W$ and $Z$ are disjoint, these yield at least $i + 2$ distinct edges incident to $w_i$ between $W$ and $Z$, so
$$|E(H)| \ge \sum_{i=0}^{k} (i + 2) = \frac{(k+1)(k+4)}{2}.$$

Two immediate inequalities follow:
1. Since $|E(H)| \le m$, we have $\frac{(k+1)(k+4)}{2} \le m$, hence $k^2 < (k+1)(k+4) \le 2m$, so $k < \sqrt{2m}$.
2. Because $E$ decomposes into $\alpha$ edge-disjoint forests, restricting each forest to $V(H)$ decomposes $E(H)$ into $\alpha$ edge-disjoint forests on $2k + 3$ vertices. Every forest on $2k + 3$ vertices has at most $2k + 2 = 2(k+1)$ edges. Hence
   $$\frac{(k+1)(k+4)}{2} \le |E(H)| \le 2\alpha(k+1).$$
   Dividing by $(k+1)/2 > 0$ gives $k + 4 \le 4\alpha$, i.e., $k \le 4\alpha - 4$.

Finally, every $v \in V_2$ has $d(v) \ge 2$, so $2|V_2| \le \sum_{v \in V_2} d(v) \le \sum_{v \in V} d(v) = 2m$, i.e., $|V_2| \le m$. Summing over $V_2$ gives
$$\sum_{v \in V_2} |\mathrm{Dom}(v)| \le (4\alpha - 4)|V_2| \le (4\alpha - 4)m \qquad \text{and} \qquad \sum_{v \in V_2} |\mathrm{Dom}(v)| \le |V_2|\sqrt{2m} \le m\sqrt{2m}. \qquad \square$$

### Combining Lemmas 1–3

For any $m \ge 1$ ($\alpha \ge 1$):
1. Summing over $V = V_0 \sqcup V_1 \sqcup V_2$,
   $$\sum_{v \in V} |\mathrm{Dom}(v)| \le 2m + 2m + (4\alpha - 4)m = 4\alpha m.$$
   (If $V_0 = \emptyset$, the first term vanishes, leaving $\sum_v |\mathrm{Dom}(v)| \le 2m + (4\alpha - 4)m = (4\alpha - 2)m$.)
2. Since $|B(v)| = d(v) + |\mathrm{Dom}(v)| + 1$, $\sum_{v \in V} d(v) = 2m$, and $n \le 2m + 1$ (Lemma 1),
   $$o = \sum_{v \in V} |B(v)| = 2m + \sum_{v \in V} |\mathrm{Dom}(v)| + n \le 2m + 4\alpha m + (2m + 1) = (4\alpha + 4)m + 1.$$
   Since $m \ge 1$ and $\alpha \ge 1$, we have $4m + 1 \le 5m \le 5\alpha m$, so $o \le 9\alpha m$. (If $V_0 = \emptyset$, then $n \le 2m$ and $o \le 2m + (4\alpha - 2)m + 2m = (4\alpha + 2)m$.)
3. Using the direct bound $\sum_{v \in V_2} |\mathrm{Dom}(v)| \le m\sqrt{2m}$ from Lemma 3 (with no appeal to Nash-Williams or Chiba–Nishizeki),
   $$\sum_{v \in V} |\mathrm{Dom}(v)| \le 2m + 2m + m\sqrt{2m} = (\sqrt{2m} + 4)m,$$
   and hence
   $$o = 2m + \sum_{v \in V} |\mathrm{Dom}(v)| + n \le 2m + (\sqrt{2m} + 4)m + (2m + 1) = \sqrt{2}\,m^{3/2} + 8m + 1.$$
   (One may also deduce $o \in O(m^{3/2})$ immediately from (2) and $\alpha(G) \le m^{1/2}$, Chiba–Nishizeki 1985, cited in Section 2 of the paper, giving $o \le 4m^{3/2} + 4m + 1$.)

This completes the proof of Theorem 1. $\blacksquare$

---

## 3. Corollaries for Section 7 and Algorithm 6

1. **Explicit domination digraph:** In the explicit digraph $D_{\mathrm{exp}}(G)$ obtained by inserting an arc $w \to v$ for every path from $w$ to $v$ in $U(G)$, Theorem 6.5 of Eguía–Soulignac (2013) implies that every arc $w \to v$ of $D_{\mathrm{exp}}(G)$ satisfies $v \in \mathrm{Dom}(w)$ (using the paper's arc orientation, $v$ dominates $w$ iff there is a path from $w$ to $v$ in $D(G)$). Hence the number of arcs of $D_{\mathrm{exp}}(G)$ is at most $\sum_{w \in V} |\mathrm{Dom}(w)| \le 4\alpha m = O(\alpha(G)m) \subseteq O(m^{3/2})$. (Section 7 compares $\sum_{v \in V} |\mathrm{Dom}(v)|$ with $o = \sum_{v \in V} |B(v)|$; both are bounded by $9\alpha m = O(\alpha(G)m) \subseteq O(m^{3/2})$ for all $m \ge 1$.)
2. **Complexity of Algorithm 6:** Algorithm 6 runs in $O(\alpha(G)m + o)$ time and $O(\alpha(G)m)$ space (Section 6.1, p. 71). By Theorem 1(2), $o \in O(\alpha(G)m)$, so Algorithm 6 runs in **$O(\alpha(G)m)$ time** and $O(\alpha(G)m)$ space (in particular $O(m^{3/2})$ time and space).

---

## 4. Tightness: $o = \Theta(\alpha(G)m)$ and $o = \Theta(m^{3/2})$

**Proposition 2.** *For every pair of integers $s \ge 3$ and $1 \le r \le s$, there exists a bipartite (hence triangle-free), twin-free, $C_4$-dominated simple graph $G_{s,r}$ with:*
- $m = s(s-1) + rs + \frac{r(r+1)}{2}$,
- $\frac{r+1}{4} < \alpha(G_{s,r}) \le r + 2$,
- $o(G_{s,r}) > \sum_{v \in V(G_{s,r})} |\mathrm{Dom}(v)| \ge \frac{r s(s-1)}{2}$.

*In particular, $o(G_{s,r}) = \Theta(\alpha(G_{s,r})m)$ uniformly for $1 \le r \le s$, and setting $r = s$ yields $o(G_{s,s}) = \Theta(m^{3/2})$.*

*Proof.* Define the bipartite graph $G_{s,r}$ with bipartition $L = X \sqcup C$ and $R = B \sqcup Z$:
- $B = \{y_1, \dots, y_s\}$ ($|B| = s$),
- $X = \{x_{i,j} : 1 \le i < j \le s\}$ ($|X| = \binom{s}{2}$),
- $C = \{c_1, \dots, c_r\}$ ($|C| = r$),
- $Z = \{z_1, \dots, z_r\}$ ($|Z| = r$),

with edges:
- $x_{i,j} y_i$ and $x_{i,j} y_j$ for every $1 \le i < j \le s$,
- $c_a y_i$ for every $1 \le a \le r$ and $1 \le i \le s$,
- $c_a z_b$ for every $1 \le b \le a \le r$.

We check every property:
1. **Simple and triangle-free:** Every edge joins $L$ to $R$, so $G_{s,r}$ is simple and bipartite, hence triangle-free.
2. **Edge count:** $m = 2\binom{s}{2} + rs + \sum_{a=1}^r a = s(s-1) + rs + \frac{r(r+1)}{2}$.
3. **Twin-free:**
   - $N(x_{i,j}) = \{y_i, y_j\}$ are distinct 2-element subsets of $B$.
   - $N(c_a) = B \cup \{z_1, \dots, z_a\}$ have distinct sizes $s + a \ge s + 1 \ge 4$, so they are distinct from each other and from all $N(x_{i,j})$.
   - $N(z_b) = \{c_b, \dots, c_r\} \subseteq C$ have distinct sizes $r - b + 1 \le r$.
   - $N(y_i) = \{x_{p,q} \in X : i \in \{p, q\}\} \cup C$ contains $C$ together with $s - 1 \ge 2$ vertices of $X$, so $N(y_i) \ne N(z_b)$ for all $i, b$. For $i \ne i'$, since $s \ge 3$ pick $l \in \{1, \dots, s\} \setminus \{i, i'\}$; the vertex $x_{\min(i,l),\max(i,l)}$ belongs to $N(y_i) \setminus N(y_{i'})$, so $N(y_i) \ne N(y_{i'})$.
   - Since $L$ and $R$ are nonempty and $G_{s,r}$ is bipartite with no isolated vertices, no vertex in $L$ shares a neighborhood with any vertex in $R$ (as $N(L) \subseteq R$, $N(R) \subseteq L$, and $L \cap R = \emptyset$).
4. **$C_4$-dominated:** Every 4-cycle in a bipartite graph alternates between $L$ and $R$, so it has the form $u, t_1, w, t_2, u$ with distinct $u, w \in L$ and distinct $t_1, t_2 \in R \cap N(u) \cap N(w)$.
   - We cannot have $u, w \in X$, because distinct 2-element subsets of $B$ intersect in at most one element.
   - If $u = x_{i,j} \in X$ and $w = c_a \in C$, then $N(x_{i,j}) = \{y_i, y_j\} \subseteq B \subseteq N(c_a)$, so $c_a$ dominates $x_{i,j}$.
   - If $u = c_a, w = c_b \in C$ with $a < b$, then $N(c_a) = B \cup \{z_1, \dots, z_a\} \subseteq B \cup \{z_1, \dots, z_b\} = N(c_b)$, so $c_b$ dominates $c_a$.
   Hence every $C_4$ is dominated.
5. **Arboricity bounds:**
   - *Upper bound ($\alpha \le r + 2$):* Partition $E(G_{s,r})$ into $r + 2$ edge-disjoint star forests:
     - $F_1 = \{x_{i,j} y_i : 1 \le i < j \le s\}$ (vertex-disjoint stars centered at $y_1, \dots, y_s$, as each $x_{i,j}$ has degree $1$ in $F_1$),
     - $F_2 = \{x_{i,j} y_j : 1 \le i < j \le s\}$ (likewise vertex-disjoint stars centered at $y_1, \dots, y_s$),
     - for each $a \in \{1, \dots, r\}$, $S_a = \{c_a t : t \in N(c_a)\}$ (a single star centered at $c_a$).
     Every edge lies in a unique forest among $F_1, F_2, S_1, \dots, S_r$, so $\alpha(G_{s,r}) \le r + 2$.
   - *Lower bound ($\alpha > (r+1)/4$):* The induced subgraph $G_{s,r}[C \cup Z]$ has $2r$ vertices and $\sum_{a=1}^r a = \frac{r(r+1)}{2}$ edges. Decomposing its edges into $\alpha(G_{s,r})$ forests gives $\frac{r(r+1)}{2} \le \alpha(G_{s,r})(2r - 1) < 2r\,\alpha(G_{s,r})$, hence $\alpha(G_{s,r}) > \frac{r+1}{4}$.
6. **Domination and output size:** Every $c_a \in C$ satisfies $N(x_{i,j}) = \{y_i, y_j\} \subseteq B \subseteq N(c_a)$, so $C \subseteq \mathrm{Dom}(x_{i,j})$ for all $x_{i,j} \in X$. Hence
   $$o(G_{s,r}) > \sum_{v \in V(G_{s,r})} |\mathrm{Dom}(v)| \ge |X|\cdot |C| = \frac{r s(s-1)}{2}.$$
   Since $1 \le r \le s$ and $s \ge 3$, we have $m \le s^2 + s^2 + \frac{s(s+1)}{2} \le \frac{8}{3} s^2$ (indeed $6m = 6s^2 - 6s + 6rs + 3r^2 + 3r \le 15s^2 - 3s < 16s^2$) and $\alpha(G_{s,r}) \le r + 2 \le 3r$, while $\frac{r s(s-1)}{2} \ge \frac{r s^2}{3}$ (since $s - 1 \ge \frac{2}{3}s$ for $s \ge 3$). Therefore
   $$o(G_{s,r}) > \frac{r s^2}{3} \ge \frac{1}{9}\alpha(G_{s,r}) s^2 > \frac{1}{24}\alpha(G_{s,r}) m,$$
   and at $r = s$ we have $m = \frac{5s^2 - s}{2} < \frac{5}{2}s^2$ and $o(G_{s,s}) > \frac{s^2(s-1)}{2} \ge \frac{s^3}{3} = \Omega(m^{3/2})$. Combined with Theorem 1, $o(G_{s,r}) = \Theta(\alpha(G_{s,r})m)$ and $o(G_{s,s}) = \Theta(m^{3/2})$. $\blacksquare$
