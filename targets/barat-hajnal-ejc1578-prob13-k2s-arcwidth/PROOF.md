# Proof of Barát–Hajnal (2001), Problem 13

## Theorem

Let $s \ge 1$ be an integer, and let $K_{2s}$ be the complete graph on $2s$ vertices.
1. $aw(K_{2s}) = s + 1$, and for every subset $F \subseteq E(K_{2s})$ with $|F| \le s - 1$,
   $$aw(K_{2s} - F) = s + 1.$$
2. For every perfect matching $M \subseteq E(K_{2s})$ (so $|M| = s$),
   $$aw(K_{2s} - M) = s.$$

Hence the maximum number of edges that can be arbitrarily deleted from $K_{2s}$ without decreasing its arc-width is exactly $s - 1$ (and the minimum number of edge deletions that decreases the arc-width of $K_{2s}$ is exactly $s$).

*(Remark on conventions.)* Barát and Hajnal (p. 2) restrict arc-representations to closed proper arcs of $S^1$ (and every vertex of a graph with no isolated vertices is necessarily mapped to a nonempty arc). For completeness, Proposition 1 below holds even if improper arcs equal to all of $S^1$ are permitted (and non-edges are always permitted to have intersecting arcs).

---

## Proposition 1 (General edge-deletion lower bound)

Let $n \ge 1$ and $k \ge 1$ be integers, let $F \subseteq E(K_n)$, and let $G = K_n - F$ on vertex set $V$ ($|V| = n$). Suppose $\rho$ maps each $v \in V$ to a nonempty closed arc $\rho(v) \subseteq S^1$ (proper or equal to $S^1$) such that $\rho(u) \cap \rho(v) \neq \emptyset$ for all $uv \in E(G)$ and $w_\rho(p) := |\{v \in V : p \in \rho(v)\}| \le k$ for every $p \in S^1$. Then
$$2|F| \ge n(n - 2k + 1).$$

### Proof

First assume that every arc $\rho(v)$ is a **proper** nonempty closed arc of $S^1$. Fix the clockwise orientation on $S^1$. Each proper nonempty closed arc $\rho(v)$ has a unique starting (counterclockwise) endpoint $l(v) \in \rho(v)$ and a unique ending (clockwise) endpoint $r(v) \in \rho(v)$, with $l(v) = r(v)$ if and only if $\rho(v)$ is a single point.

For each vertex $v \in V$, define three subsets of $V \setminus \{v\}$:
$$\begin{aligned}
L_v &:= \{w \in V \setminus \{v\} : l(v) \in \rho(w)\}, \\
R_v &:= \{w \in V \setminus \{v\} : r(v) \in \rho(w)\}, \\
C_v &:= \{w \in V \setminus \{v\} : \rho(w) \subseteq \rho(v) \setminus \{l(v), r(v)\}\}.
\end{aligned}$$

**Step 1 (Covering $N_G(v)$).** We claim that $N_G(v) \subseteq L_v \cup R_v \cup C_v$. Take any $w \in N_G(v)$, so $w \neq v$ and $\rho(w) \cap \rho(v) \neq \emptyset$. Suppose $w \notin L_v \cup R_v$, so $\rho(w) \subseteq S^1 \setminus \{l(v), r(v)\}$.
- If $l(v) = r(v)$, then $\rho(v) = \{l(v)\}$, contradicting $\rho(w) \cap \rho(v) \neq \emptyset$.
- If $l(v) \neq r(v)$, then $S^1 \setminus \{l(v), r(v)\}$ is the disjoint union of two open arcs, namely $U_v := \rho(v) \setminus \{l(v), r(v)\}$ and $S^1 \setminus \rho(v)$. Because $\rho(w)$ is connected, contained in $U_v \sqcup (S^1 \setminus \rho(v))$, and intersects $\rho(v)$ (hence intersects $U_v$), we must have $\rho(w) \subseteq U_v$, i.e., $w \in C_v$.

Moreover, $C_v$ is disjoint from $L_v \cup R_v$ directly from the definitions (no $w \in C_v$ contains $l(v)$ or $r(v)$).

**Step 2 (Vertex inequality).** Since $l(v) \in \rho(v)$ and $w_\rho(l(v)) \le k$, there are at most $k - 1$ vertices $w \in V \setminus \{v\}$ with $l(v) \in \rho(w)$; thus $|L_v| \le k - 1$. Identically, since $r(v) \in \rho(v)$ and $w_\rho(r(v)) \le k$, we have $|R_v| \le k - 1$. Using Step 1 and inclusion-exclusion,
$$\deg_G(v) \le |L_v \cup R_v| + |C_v| = |L_v| + |R_v| - |L_v \cap R_v| + |C_v| \le 2(k - 1) - |L_v \cap R_v| + |C_v|.$$
Because $\deg_G(v) = (n - 1) - \deg_F(v)$, rearranging gives
$$|L_v \cap R_v| - |C_v| + (n - 2k + 1) \le \deg_F(v). \tag{1}$$

**Step 3 (Cancellation via pair reversal).** Define the two sets of ordered pairs of distinct vertices:
$$\mathcal{C} := \{(v, w) \in V \times V : w \in C_v\}, \qquad \mathcal{B} := \{(w, v) \in V \times V : v \in L_w \cap R_w\}.$$
If $(v, w) \in \mathcal{C}$, then $w \neq v$ and $\rho(w) \subseteq \rho(v) \setminus \{l(v), r(v)\} \subseteq \rho(v)$. In particular, both endpoints $l(w)$ and $r(w)$ lie in $\rho(w) \subseteq \rho(v)$ (this holds equally when $l(w) = r(w)$, i.e., $\rho(w)$ is a singleton). Hence $v \in L_w \cap R_w$, so $(w, v) \in \mathcal{B}$. Because the swap map $(v, w) \mapsto (w, v)$ is injective,
$$\sum_{v \in V} |C_v| = |\mathcal{C}| \le |\mathcal{B}| = \sum_{v \in V} |L_v \cap R_v|. \tag{2}$$

*(Note: No general-position or perturbation assumption is needed in Steps 1–3; coinciding endpoints, identical arcs, singleton arcs, and pairs of arcs whose union is $S^1$ are all handled directly by set inclusion.)*

**Step 4 (Summation).** Summing $(1)$ over all $v \in V$ and applying $(2)$ gives
$$n(n - 2k + 1) \le \sum_{v \in V} \bigl(|L_v \cap R_v| - |C_v|\bigr) + n(n - 2k + 1) \le \sum_{v \in V} \deg_F(v) = 2|F|.$$

**Step 5 (Handling improper arcs $\rho(v) = S^1$).** Now suppose $t \ge 1$ vertices have $\rho(v) = S^1$. If $n - 2k + 1 \le 0$, the target inequality $2|F| \ge n(n - 2k + 1)$ is trivial because $|F| \ge 0$. Assume $n - 2k + 1 \ge 1$, so $n \ge 2k$. Since every point of $S^1$ is covered by all $t$ full-circle arcs, $t \le k$. In fact, if $t = k$, then the remaining $n - k \ge k \ge 1$ vertices cannot have nonempty arcs without raising the width at some point to at least $k + 1$, a contradiction. Thus $1 \le t \le k - 1$. Deleting these $t$ vertices leaves an induced subgraph $G' = K_{n'} - F'$ on $n' = n - t \ge 1$ vertices with $|F'| \le |F|$, represented by proper nonempty closed arcs of maximum width at most $k' := k - t \ge 1$. Applying the proper-arc case proved above yields
$$2|F| \ge 2|F'| \ge n'(n' - 2k' + 1) = (n - t)(n - 2k + t + 1).$$
Compare with $n(n - 2k + 1)$:
$$(n - t)(n - 2k + t + 1) - n(n - 2k + 1) = t(2k - 1 - t).$$
Since $1 \le t \le k - 1$, we have $2k - 1 - t \ge k \ge 1$, so $t(2k - 1 - t) > 0$, hence $2|F| \ge n(n - 2k + 1)$. $\square$

---

## Proof of the Theorem

Identify the circle $S^1$ with $\mathbb{R}/(2s\mathbb{Z})$. For $a \in \mathbb{R}$ and $0 \le \ell < 2s$, write $[a, a + \ell]$ for the closed proper arc $\{a + x \bmod 2s : 0 \le x \le \ell\}$ (when $\ell = 0$, this is the singleton $\{a \bmod 2s\}$).

### Upper bound on $aw(K_{2s})$ (self-contained proof of Lemma 10 for $n = 2s$)

Label $V(K_{2s}) = \{0, 1, \dots, 2s - 1\}$ and define $\rho_0(j) := [j, j + s]$ for each $j \in \{0, \dots, 2s - 1\}$. Because $1 \le s < 2s$, each $\rho_0(j)$ is a nonempty closed proper arc.

- **Adjacencies:** Take any $0 \le j < k \le 2s - 1$.
  - If $k - j \le s$, then $0 \le k - j \le s$, so $k \in \rho_0(j) \cap \rho_0(k)$.
  - If $k - j \ge s + 1$, then $0 < j + 2s - k \le s - 1 < s$, so $j \equiv j + 2s \in \rho_0(k) \cap \rho_0(j)$.
- **Width:** Let $p \in \mathbb{R}/(2s\mathbb{Z})$, and let $t \in \{0, \dots, 2s - 1\}$ be the unique integer such that $p \in [t, t + 1)$ (identifying $p$ with a representative in $[t, t + 1)$).
  - If $p = t$, then $p \in \rho_0(j)$ iff $j \equiv t - x \pmod{2s}$ for some $x \in \{0, 1, \dots, s\}$, which gives exactly $s + 1$ vertices.
  - If $p \in (t, t + 1)$, then $p \in \rho_0(j)$ iff $j \equiv t - x \pmod{2s}$ for some $x \in \{0, 1, \dots, s - 1\}$ (since $j = t - s$ yields arc $[t - s, t]$, which does not contain $p$), which gives exactly $s$ vertices.

Therefore $W(\rho_0) = s + 1$, so $aw(K_{2s}) \le s + 1$. By edge-deletion monotonicity, $aw(K_{2s} - F) \le s + 1$ for every $F \subseteq E(K_{2s})$.

### Proof of Part 1

Let $F \subseteq E(K_{2s})$ satisfy $|F| \le s - 1$. In $G = K_{2s} - F$, every vertex has degree $\deg_G(v) \ge (2s - 1) - (s - 1) = s \ge 1$, so in any arc-representation of $G$, every arc intersects at least one other arc and is therefore nonempty. If $aw(G) \le s$, then Proposition 1 with $n = 2s$ and $k = s$ yields
$$2|F| \ge 2s(2s - 2s + 1) = 2s,$$
so $|F| \ge s$, contradicting $|F| \le s - 1$. Hence $aw(K_{2s} - F) \ge s + 1$. Combining with the upper bound gives $aw(K_{2s} - F) = s + 1$ for every $F \subseteq E(K_{2s})$ with $|F| \le s - 1$ (and in particular $aw(K_{2s}) = s + 1$ for $F = \emptyset$).

### Proof of Part 2

Let $M \subseteq E(K_{2s})$ be a perfect matching ($|M| = s$). Label $V(K_{2s}) = \{x_0, \dots, x_{s-1}, y_0, \dots, y_{s-1}\}$ so that $M = \{x_j y_j : 0 \le j \le s - 1\}$. Define on $S^1 = \mathbb{R}/(2s\mathbb{Z})$:
$$\rho(x_j) := [j, j + s - 1], \qquad \rho(y_j) := [j + s, j + 2s - 1] \qquad (0 \le j \le s - 1).$$
Since $0 \le s - 1 < 2s$, every arc is nonempty, closed, and proper.

- **Width $\le s$:** For each $j \in \{0, \dots, s - 1\}$, the arcs $\rho(x_j)$ and $\rho(y_j)$ are disjoint (their points lie in $\{j + r \bmod 2s : 0 \le r \le s - 1\}$ and $\{j + r \bmod 2s : s \le r \le 2s - 1\}$, respectively, which are disjoint subsets of $\mathbb{R}/(2s\mathbb{Z})$). Therefore each pair $\{x_j, y_j\}$ contributes at most $1$ to $w_\rho(p)$ for every $p \in S^1$, so $w_\rho(p) \le s$ everywhere. (Moreover, $0 \in \rho(x_0)$ and for each $k \in \{1, \dots, s - 1\}$, $2s \in [k + s, k + 2s - 1]$ since $k + s \le 2s - 1 < 2s \le k + 2s - 1$, so $0 \in \rho(y_k)$; hence $w_\rho(0) = s$ and $W(\rho) = s$.)
- **Adjacencies:** Check every edge of $K_{2s} - M$:
  1. $x_j x_k$ with $0 \le j < k \le s - 1$: $0 < k - j \le s - 1$, so $k \in \rho(x_j) \cap \rho(x_k)$.
  2. $y_j y_k$ with $0 \le j < k \le s - 1$: $0 < k - j \le s - 1$, so $k + s \in \rho(y_j) \cap \rho(y_k)$.
  3. $x_j y_k$ with $0 \le j < k \le s - 1$: consider $k - 1 \equiv k + 2s - 1 \pmod{2s}$. Since $j \le k - 1 \le s - 2 \le j + s - 2 < j + s - 1$, we have $k - 1 \in \rho(x_j)$, and $k + 2s - 1$ is the right endpoint of $\rho(y_k)$, so $k - 1 \in \rho(x_j) \cap \rho(y_k)$.
  4. $x_j y_k$ with $0 \le k < j \le s - 1$: consider $j + s - 1 \pmod{2s}$. It is the right endpoint of $\rho(x_j)$, and since $k + s \le j + s - 1 \le k + 2s - 2 < k + 2s - 1$ (as $1 \le j - k \le s - 1$), we have $j + s - 1 \in \rho(x_j) \cap \rho(y_k)$.

Thus $aw(K_{2s} - M) \le s$.

Finally, $aw(K_{2s} - M) \ge s$:
- For $s = 1$, $K_2 - M = 2K_1$, and any representation by nonempty arcs has width at least $1 = s$.
- For $s \ge 2$, every vertex in $K_{2s} - M$ has degree $2s - 2 \ge 2$ (hence nonempty arc). If $aw(K_{2s} - M) \le s - 1$, then Proposition 1 with $n = 2s$ and $k = s - 1 \ge 1$ would give
  $$2|M| \ge 2s\bigl(2s - 2(s - 1) + 1\bigr) = 6s,$$
  i.e., $|M| \ge 3s$, contradicting $|M| = s$.

Hence $aw(K_{2s} - M) = s$. $\square$

---

## Sharpness Remark

For $s = 1$, $K_2$ has $aw(K_2) = 2$ and $K_2 - e = 2K_1$ has $aw(2K_1) = 1$, matching $s - 1 = 0$.
Note also that Proposition 1 yields the more general necessary condition $|F| \ge \frac{n(n - 2k + 1)}{2}$ whenever $aw(K_n - F) \le k$ ($n, k \ge 1$). In particular:
- for $n = 2s$ and $k = s$: $|F| \ge s$ (attained by $M = sK_2$);
- for $n = 2s$ and $k = s - 1$: $|F| \ge 3s$ (for $s = 3, k = 2$, attained by deleting $9$ edges to leave $C_6$, since $aw(C_6) = 2$);
- for $n = 2s - 1$ and $k = s - 1$: $|F| \ge 2s - 1$ (for $s = 2, k = 1$, attained by deleting all $3$ edges of $K_3$).
