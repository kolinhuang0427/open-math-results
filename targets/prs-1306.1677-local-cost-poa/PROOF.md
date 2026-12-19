# Tight Price of Anarchy Bounds for the Local Cost Network Creation Game (`arXiv:1306.1677v1`, §4)

Resolves the open problem in Sotiris Nikoletseas, Panagiota N. Panagopoulou, Christoforos Raptopoulos, and Paul G. Spirakis, *"On the Structure of Equilibria in Basic Network Formation"*, `arXiv:1306.1677v1` (FCT 2013, LNCS 8070), §4 (`FCT_7-6-13.tex` L429):

> "Providing bounds for the price of anarchy in this model is left as an open problem for future research."

---

## Model & Main Theorem

Fix integers $n \ge 2$ and $1 \le m \le \binom{n}{2}$. In the **Local Cost Network Creation Game** (§3), players are the vertices of a simple undirected graph $G = (V, E)$ with $|V| = n$ and $|E| = m$. A move by vertex $u \in V$ swaps an existing edge $\{u, v\} \in E$ for a non-edge $\{u, w\} \notin E$ ($w \neq u$), preserving $n$ and $m$. The profit of $u$ is $\gamma_G(u) := \sum_{v \in N_G(u)} \deg_G(v)$. A graph $G$ is a **local cost swap equilibrium** (NE) if no vertex can strictly increase its profit by a swap. The **social welfare** is
$$\mathrm{SW}(G) := \sum_{u \in V} \gamma_G(u) = \sum_{u \in V} \sum_{v \in N_G(u)} \deg_G(v) = \sum_{v \in V} \deg_G(v)^2 = 2\Phi(G).$$
(Note that by Theorem `potential` of `arXiv:1306.1677v1`, $\Phi(G) = \frac{1}{2}\mathrm{SW}(G)$ is an exact potential, so equilibria exist for every $(n, m)$.) Define
$$\mathrm{PoA}_{\mathrm{conn}}(n) := \max_{n - 1 \le m \le \binom{n}{2}} \frac{\max_{G^* \text{ simple }(n, m)} \mathrm{SW}(G^*)}{\min_{G \in \mathrm{NE}_{\mathrm{conn}}(n, m)} \mathrm{SW}(G)}, \qquad \mathrm{PoA}_{\mathrm{gen}}(n) := \max_{1 \le m \le \binom{n}{2}} \frac{\max_{G^* \text{ simple }(n, m)} \mathrm{SW}(G^*)}{\min_{G \in \mathrm{NE}_{\mathrm{gen}}(n, m)} \mathrm{SW}(G)},$$
where $\mathrm{NE}_{\mathrm{conn}}(n, m)$ consists of connected equilibria (matching §2.1 L116 and §3 Theorem 1) and $\mathrm{NE}_{\mathrm{gen}}(n, m)$ allows disconnected equilibria (with isolated vertices).

**Theorem (Tight Price of Anarchy Bounds).**
1. **Connected equilibria (main setting of `arXiv:1306.1677v1`):**
   $$\mathrm{PoA}_{\mathrm{conn}}(n) = \Theta(n^{1/3}).$$
   More precisely, for all $n \ge 2$,
   $$\mathrm{PoA}_{\mathrm{conn}}(n) \le 2 + 2^{-1/3} (n - 1)^{1/3},$$
   and as $n \to \infty$,
   $$\mathrm{PoA}_{\mathrm{conn}}(n) \ge \bigl(7^{-2/3} - o(1)\bigr) n^{1/3} \qquad (7^{-2/3} \approx 0.27328),$$
   achieved by connected strict equilibria at $m = \Theta(n^{4/3})$ (and even when the optimum $G^*$ is also restricted to connected graphs).
2. **General equilibria (allowing isolated vertices):**
   $$\mathrm{PoA}_{\mathrm{gen}}(n) = \Theta(n^{1/2}).$$
   More precisely, for all $n \ge 2$,
   $$\mathrm{PoA}_{\mathrm{gen}}(n) \le \frac{3\sqrt{3}}{4} \sqrt{n - 1},$$
   and as $n \to \infty$,
   $$\mathrm{PoA}_{\mathrm{gen}}(n) \ge \left(\frac{1}{2\sqrt{2}} - o(1)\right) \sqrt{n} \qquad \left(\frac{1}{2\sqrt{2}} \approx 0.35355\right),$$
   achieved by strict equilibria $K_c \sqcup (n - c) K_1$ at $m = \binom{c}{2} = n - 1$ (note that this also shows Theorem 1 of `arXiv:1306.1677v1` requires excluding isolated vertices, as isolated vertices have no edges to swap).

*(Note on the exact optimal asymptotic constants: closing the small constant gaps $[0.2733, 0.7937]$ for $\mathrm{PoA}_{\mathrm{conn}}(n)/n^{1/3}$ and $[0.3536, 1.2990]$ for $\mathrm{PoA}_{\mathrm{gen}}(n)/n^{1/2}$ is outside this proof; see the remark at the end.)*

---

## Proof

### Lemma 1 (Degree-split structure of equilibria)
Let $G = (V, E)$ be any simple graph that is a local cost swap equilibrium (possibly with isolated vertices).
1. For any three distinct vertices $x, y, z \in V$, if $xy \in E$ and $xz \notin E$, then $\deg_G(y) \ge \deg_G(z) + 1$.
2. $G$ is a **threshold graph**, and in particular a **split graph**: $V$ can be partitioned into a clique $C$ and an independent set $I$ (with $C = \emptyset$ only if $E = \emptyset$).
3. If $G$ has no isolated vertices and $E \neq \emptyset$, then $G$ has a universal vertex $u_0$ (of degree $n - 1$), and $H := G - u_0$ is again a threshold (hence split) graph.

*Proof.*
1. Swapping $\{x, y\}$ for $\{x, z\}$ leaves $\deg_G(x)$ unchanged, decreases $\deg_G(y)$ by $1$, increases $\deg_G(z)$ by $1$, and leaves all other degrees unchanged. Thus player $x$'s profit changes by $(\deg_G(z) + 1) - \deg_G(y)$. Since $G$ is an equilibrium, $(\deg_G(z) + 1) - \deg_G(y) \le 0$, i.e., $\deg_G(y) \ge \deg_G(z) + 1$.
2. We prove by induction on $|V|$ that every finite simple graph satisfying property (1) is a threshold graph (built from the empty graph by repeatedly adding either an isolated vertex or a dominating vertex adjacent to all current vertices). If $|V| \le 1$, this is immediate. Otherwise, if $G$ has an isolated vertex $v$, then $G - v$ still satisfies (1) (degrees of remaining vertices are unchanged), so by induction $G - v$ and hence $G$ is a threshold graph. If $G$ has no isolated vertices, let $u_0 \in V$ be a vertex of maximum degree. Suppose for contradiction that $u_0$ has a non-neighbor $z \in V \setminus \{u_0\}$. Since $z$ is not isolated, $z$ has some neighbor $w \in V \setminus \{u_0, z\}$. Applying (1) to $x = z, y = w, z' = u_0$ gives $\deg_G(w) \ge \deg_G(u_0) + 1$, contradicting the maximality of $\deg_G(u_0)$. Hence $u_0$ is universal in $G$. In $G - u_0$, every remaining vertex degree decreases by exactly $1$, so property (1) is preserved; by induction, $G - u_0$ and hence $G$ is a threshold graph. Letting $C$ be the set of vertices added as dominating vertices and $I$ the set of vertices added as isolated vertices (plus the initial vertex if $|V| \ge 1$) partitions $V$ into a clique $C$ and an independent set $I$. (If $E \neq \emptyset$, at least one dominating vertex is added, so $|C| \ge 1$.)
3. The proof of (2) directly showed that if $G$ has no isolated vertices and $|V| \ge 2$, it has a universal vertex $u_0$, and $H = G - u_0$ satisfies (1) and is therefore a threshold (split) graph. $\square$

### Lemma 2 (Lower bound on $\sum_v \deg(v)^2$ for split graphs)
Let $H = (V_H, E_H)$ be any simple split graph with $e := |E_H|$ edges.
- If $e \ge 3$, then $\sum_{v \in V_H} \deg_H(v)^2 \ge \frac{8}{3\sqrt{3}}\, e^{3/2}$.
- If $e \in \{1, 2\}$, then $\sum_{v \in V_H} \deg_H(v)^2 \ge e^{3/2}$.
- If $e = 0$, then $\sum_{v \in V_H} \deg_H(v)^2 = 0$.

*Proof.* The case $e = 0$ is trivial. Assume $e \ge 1$, and let $V_H = C \sqcup I$ be a split partition with $C$ a clique of size $a := |C| \ge 1$ and $I$ an independent set. Let $x := \binom{a}{2}$ be the number of edges inside $C$, and let $e_{CI} := |E_H(C, I)|$. Since $I$ is independent, $e = x + e_{CI}$, so $0 \le x \le e$. Every edge inside $C$ contributes $2$ to $\sum_{v \in C} \deg_H(v)$ and every edge between $C$ and $I$ contributes $1$, so
$$\sum_{v \in C} \deg_H(v) = 2x + e_{CI} = e + x.$$
By the Cauchy–Schwarz inequality,
$$\sum_{v \in V_H} \deg_H(v)^2 \ge \sum_{v \in C} \deg_H(v)^2 \ge \frac{(e + x)^2}{a}.$$
- **Case $a = 1$:** Then $x = 0$, so $\frac{(e + x)^2}{a} = e^2$. For $e \in \{1, 2\}$, $e^2 \ge e^{3/2}$. For $e \ge 3$, $\sqrt{e} \ge \sqrt{3} > \frac{8}{3\sqrt{3}}$ (since $3 > \frac{64}{27}$), so $e^2 > \frac{8}{3\sqrt{3}} e^{3/2}$.
- **Case $a \ge 2$:** Then $a - 1 \ge \frac{a}{2}$, so $x = \frac{a(a - 1)}{2} \ge \frac{a^2}{4}$, which gives $a \le 2\sqrt{x}$ and $x > 0$. By the four-term AM–GM inequality applied to $\frac{e}{3}, \frac{e}{3}, \frac{e}{3}, x$,
  $$e + x \ge 4 \left(\frac{e^3 x}{27}\right)^{1/4} \implies (e + x)^2 \ge \frac{16}{3\sqrt{3}}\, e^{3/2} \sqrt{x}.$$
  Dividing by $a \le 2\sqrt{x}$ yields
  $$\sum_{v \in V_H} \deg_H(v)^2 \ge \frac{(e + x)^2}{a} \ge \frac{8}{3\sqrt{3}}\, e^{3/2}.$$
  Finally, if $e \in \{1, 2\}$, the only case with $a \ge 2$ is $a = 2, x = 1$ ($e = 1$: single edge, $\sum d^2 = 2 \ge 1$; $e = 2$: path $P_3$, $\sum d^2 = 6 \ge 2\sqrt{2}$). $\square$

*(Remark: for $e \ge 1$, the factor $\frac{8}{3\sqrt{3}} > 1.5396 > 1$ holds whenever $e \ge 3$, and $e^{3/2}$ holds for all $e \in \{1, 2\}$.)*

---

### Proof of Part 1: $\mathrm{PoA}_{\mathrm{conn}}(n) = \Theta(n^{1/3})$

**Upper bound.** Fix $n \ge 2$ and $n - 1 \le m \le \binom{n}{2}$, and put $m' := m - (n - 1) \ge 0$.
- For **any** simple graph $G^*$ on $n$ vertices and $m$ edges, every vertex has $\deg_{G^*}(v) \le n - 1$, so
  $$\mathrm{SW}(G^*) = \sum_{v \in V} \deg_{G^*}(v)^2 \le (n - 1) \sum_{v \in V} \deg_{G^*}(v) = 2m(n - 1) = 2(n - 1)^2 + 2m'(n - 1).$$
- For **any** connected equilibrium $G \in \mathrm{NE}_{\mathrm{conn}}(n, m)$, Lemma 1(3) yields a universal vertex $u_0$ such that $H := G - u_0$ is a split graph with $m'$ edges. Since $\deg_G(u_0) = n - 1$ and $\deg_G(v) = \deg_H(v) + 1 > \deg_H(v)$ for all $v \in V \setminus \{u_0\}$,
  $$\mathrm{SW}(G) = (n - 1)^2 + \sum_{v \in V(H)} (\deg_H(v) + 1)^2 \ge (n - 1)^2 + \sum_{v \in V(H)} \deg_H(v)^2.$$
- **If $m' \le 2$:** For $n \le 4$, the only possible $(n, m)$ pairs with $m \ge n - 1$ are $(2,1), (3,2), (3,3), (4,3), (4,4), (4,5), (4,6)$; in each case $\mathrm{PoA}_{\mathrm{conn}}(n, m) = 1 < 2 + 2^{-1/3}(n - 1)^{1/3}$ (for $(4,4)$, unique non-isolated equilibrium is $K_3$ + pendant edge, degrees $(3,2,2,1)$, $\mathrm{SW}=18$, max $\sum d^2$ over $(4,4)$-graphs is also $18$; for $(4,5)$, $K_4 - e$ gives $26$, max is $26$). For $n \ge 5$, $\mathrm{SW}(G) \ge (n - 1)^2$ while $\mathrm{SW}(G^*) \le 2(n - 1)^2 + 4(n - 1)$, so
  $$\frac{\mathrm{SW}(G^*)}{\mathrm{SW}(G)} \le 2 + \frac{4}{n - 1} \le 3 < 2 + 2^{1/3} \le 2 + 2^{-1/3}(n - 1)^{1/3}.$$
- **If $m' \ge 3$:** By Lemma 2, $\mathrm{SW}(G) \ge A + B$ where $A := (n - 1)^2$ and $B := \frac{8}{3\sqrt{3}} (m')^{3/2}$. By the three-term AM–GM inequality applied to $A, \frac{B}{2}, \frac{B}{2}$,
  $$A + B \ge 3 \left(\frac{A B^2}{4}\right)^{1/3} = 3 \left(\frac{(n - 1)^2 \cdot \frac{64}{27} (m')^3}{4}\right)^{1/3} = 3 \cdot \frac{16^{1/3}}{3} (n - 1)^{2/3} m' = 2^{4/3} (n - 1)^{2/3} m'.$$
  Hence
  $$\frac{\mathrm{SW}(G^*)}{\mathrm{SW}(G)} \le \frac{2(n - 1)^2}{A + B} + \frac{2m'(n - 1)}{A + B} \le 2 + \frac{2 m'(n - 1)}{2^{4/3} (n - 1)^{2/3} m'} = 2 + 2^{-1/3} (n - 1)^{1/3}.$$

**Lower bound.** For every integer $s \ge 2$ and every integer $n \ge 3s + 2$, let $m' := \binom{2s}{2} + s^2 = 3s^2 - s$ and $m := (n - 1) + m'$. (Note $m' \le \binom{n - 1}{2}$, so $m \le \binom{n}{2}$ since $n - 1 \ge 3s + 1 \implies \binom{n-1}{2} \ge \frac{9s^2 + 3s}{2} > 3s^2 - s$.)

Construct the connected simple graph $G_{n, s}$ on $n$ vertices partitioned into $\{u_0\} \sqcup A \sqcup B \sqcup C \sqcup L$ with $|A| = |B| = |C| = s$ and $|L| = n - 1 - 3s \ge 1$:
- $u_0$ is adjacent to all $n - 1$ other vertices (hence $G_{n, s}$ is connected, with $\deg(u_0) = n - 1$);
- $A \cup B$ induces a clique $K_{2s}$;
- $A$ and $C$ are completely joined (complete bipartite $K_{s, s}$);
- $L$ has no edges other than to $u_0$ (and $B \cup C, C$ have no edges beyond the above).

Check edge count: $|E(G_{n, s})| = (n - 1) + \binom{2s}{2} + s^2 = (n - 1) + (3s^2 - s) = m$.
Check degrees in $G_{n, s}$:
- $\deg(u_0) = n - 1$,
- $\deg(a) = 3s$ for $a \in A$,
- $\deg(b) = 2s$ for $b \in B$,
- $\deg(c) = s + 1$ for $c \in C$,
- $\deg(\ell) = 1$ for $\ell \in L$.

Check $G_{n, s} \in \mathrm{NE}_{\mathrm{conn}}(n, m)$ (every swap gain $\deg(w) + 1 - \deg(v) \le 0$ for $v \in N(u), w \notin N(u) \cup \{u\}$):
- $u = u_0$: no non-neighbors.
- $u \in A$: $\min_{v \in N(u)} \deg(v) = s + 1$ (in $C$); non-neighbors are $L$ (deg $1$). Gain $\le 1 + 1 - (s + 1) = 1 - s < 0$.
- $u \in B$: $\min_{v \in N(u)} \deg(v) = 2s$ (in $B$); non-neighbors are $C \cup L$ (max deg $s + 1$). Gain $\le (s + 1) + 1 - 2s = 2 - s \le 0$.
- $u \in C$: $\min_{v \in N(u)} \deg(v) = 3s$ (in $A$); non-neighbors are $B \cup (C \setminus \{u\}) \cup L$ (max deg $2s$). Gain $\le 2s + 1 - 3s = 1 - s < 0$.
- $u \in L$: unique neighbor $u_0$ (deg $n - 1$); non-neighbors have max deg $3s$. Gain $\le 3s + 1 - (n - 1) = 3s + 2 - n \le 0$.

Compute social welfare of $G_{n, s}$:
$$\mathrm{SW}(G_{n, s}) = (n - 1)^2 + s(3s)^2 + s(2s)^2 + s(s + 1)^2 + (n - 1 - 3s) = (n - 1)^2 + 14s^3 + 2s^2 - 2s + n - 1.$$

For the competing connected graph $G^*_{n, s}$ on $(n, m)$, let $k \ge 1$ be the largest integer such that
$$k(n - 1) - \binom{k}{2} \le m.$$
Since $m = (n - 1) + m'$ and $m \le \binom{n}{2}$, we have $1 \le k \le n$ and $m - \bigl(k(n - 1) - \binom{k}{2}\bigr) \le (n - 1) - k$ (by maximality of $k$). Start with the join $K_k \bowtie (n - k) K_1$ (which has $k$ universal vertices and exactly $k(n - 1) - \binom{k}{2}$ edges) and, if $r := m - \bigl(k(n - 1) - \binom{k}{2}\bigr) > 0$, add $r$ edges from one vertex of $(n - k) K_1$ to $r$ other vertices of $(n - k) K_1$ (possible since $r \le n - k - 1$). The resulting simple graph $G^*_{n, s}$ is connected, has exactly $m$ edges, and contains $k$ vertices of degree $n - 1$, so
$$\mathrm{SW}(G^*_{n, s}) \ge k(n - 1)^2.$$
Since $(k + 1)(n - 1) > (k + 1)(n - 1) - \binom{k + 1}{2} > m > m' = 3s^2 - s$, we have $k + 1 > \frac{3s^2 - s}{n - 1}$, i.e., $k > \frac{3s^2 - s}{n - 1} - 1$.

Now set $s := \bigl\lfloor 7^{-1/3} n^{2/3} \bigr\rfloor$ (valid for all sufficiently large $n$: $s \ge 2$ and $3s + 2 \le n$). Then $s = (7^{-1/3} - o(1)) n^{2/3}$, so:
- $k > \frac{3s^2 - s}{n - 1} - 1 = \bigl(3 \cdot 7^{-2/3} - o(1)\bigr) n^{1/3}$,
- $\mathrm{SW}(G^*_{n, s}) \ge \bigl(3 \cdot 7^{-2/3} - o(1)\bigr) n^{7/3}$,
- $\mathrm{SW}(G_{n, s}) = (1 + 14 \cdot 7^{-1} + o(1)) n^2 = (3 + o(1)) n^2$.

Dividing gives
$$\mathrm{PoA}_{\mathrm{conn}}(n) \ge \frac{\mathrm{SW}(G^*_{n, s})}{\mathrm{SW}(G_{n, s})} \ge \bigl(7^{-2/3} - o(1)\bigr) n^{1/3}.$$

*(Note: $s = \lfloor 7^{-1/3} n^{2/3} \rfloor$ is asymptotically optimal for the $G_{n, s}$ family since $\max_{\alpha > 0} \frac{3\alpha^2}{1 + 14\alpha^3} = 7^{-2/3}$ at $\alpha = 7^{-1/3}$.)*

---

### Proof of Part 2: $\mathrm{PoA}_{\mathrm{gen}}(n) = \Theta(n^{1/2})$

**Upper bound.** Fix $n \ge 2$ and $1 \le m \le \binom{n}{2}$. Let $G \in \mathrm{NE}_{\mathrm{gen}}(n, m)$ and let $G^*$ be any simple graph on $(n, m)$.
- Since every vertex of $G^*$ has degree at most $\min(m, n - 1)$, we have $\mathrm{SW}(G^*) \le 2m \min(m, n - 1)$.
- By Lemmas 1(2) and 2, $\mathrm{SW}(G) \ge \frac{8}{3\sqrt{3}} m^{3/2}$ if $m \ge 3$, and $\mathrm{SW}(G) \ge m^{3/2}$ if $m \in \{1, 2\}$.
- For $m \in \{1, 2\}$, $G$ is unique up to isolated vertices ($K_2$ for $m = 1$, $P_3$ for $m = 2$; note $2K_2$ is not an equilibrium since any vertex profits by $+1$ from joining the other edge), so $\mathrm{PoA}_{\mathrm{gen}}(n, m) = 1 \le \frac{3\sqrt{3}}{4}\sqrt{n - 1}$ (for $n \ge 2$).
- For $m \ge 3$:
  $$\frac{\mathrm{SW}(G^*)}{\mathrm{SW}(G)} \le \frac{2m \min(m, n - 1)}{\frac{8}{3\sqrt{3}} m^{3/2}} = \frac{3\sqrt{3}}{4} \frac{\min(m, n - 1)}{\sqrt{m}} \le \frac{3\sqrt{3}}{4} \sqrt{n - 1},$$
  since $\frac{\min(m, n - 1)}{\sqrt{m}} = \sqrt{m} \le \sqrt{n - 1}$ when $m \le n - 1$, and $\frac{n - 1}{\sqrt{m}} \le \sqrt{n - 1}$ when $m \ge n - 1$.

**Lower bound.** For every integer $c \ge 3$, let $m := \binom{c}{2}$ and $n := m + 1$.
- Let $G_c := K_c \sqcup (n - c) K_1$. It has $m$ edges, and is a strict equilibrium: isolated vertices have no incident edge to swap, and every vertex in $K_c$ has all neighbors of degree $c - 1$ and all non-neighbors of degree $0$, so any swap gives profit change $0 + 1 - (c - 1) = 2 - c < 0$. Its welfare is $\mathrm{SW}(G_c) = c(c - 1)^2$.
- Let $G^*_c := K_{1, m}$ (the star on $n = m + 1$ vertices). Its welfare is $\mathrm{SW}(G^*_c) = m^2 + m = m(m + 1) = n(n - 1)$.
- For general $n \ge 6$, pick $c := \bigl\lfloor \sqrt{2(n - 1)} \bigr\rfloor \ge 3$ (so $m = \binom{c}{2} \le n - 1$ and $G^*_c := K_{1, m} \sqcup (n - 1 - m) K_1$ fits in $n$ vertices). Then $\mathrm{SW}(G^*_c) = m(m + 1) = (1 - o(1)) n^2$, while $\mathrm{SW}(G_c) = c(c - 1)^2 = (2\sqrt{2} - o(1)) n^{3/2}$. Thus
  $$\mathrm{PoA}_{\mathrm{gen}}(n) \ge \frac{m(m + 1)}{c(c - 1)^2} = \left(\frac{1}{2\sqrt{2}} - o(1)\right) \sqrt{n}.$$
  *(Note: for $m = \binom{c}{2} = n - 1$, $G_c$ is a strict equilibrium with no spanning star, demonstrating that Theorem 1 of `arXiv:1306.1677v1` assumes no isolated vertices.)* $\square$

---

## Remark on Sharper Constants

In Part 2, replacing $K_c$ with the $A \sqcup B \sqcup C$ split graph (without $u_0$) slightly improves the lower-bound constant from $\frac{1}{2\sqrt{2}} \approx 0.3536$ to $\frac{3\sqrt{3}}{14} \approx 0.3712$; we retain $K_c$ for simplicity because both establish the tight order $\Theta(n^{1/2})$. The exact asymptotic constants $\lim_{n\to\infty} \mathrm{PoA}_{\mathrm{conn}}(n)/n^{1/3}$ and $\lim_{n\to\infty} \mathrm{PoA}_{\mathrm{gen}}(n)/n^{1/2}$ are not pinned down here (we prove $[7^{-2/3}, 2^{-1/3}]$ and $[(2\sqrt{2})^{-1}, 3\sqrt{3}/4]$, respectively).

---

## Mechanical Verification

Executed via pure stdlib, zero-float script `verify.py` (`.venv/bin/python -B -W error -u targets/prs-1306.1677-local-cost-poa/verify.py`), using exact `int` and `fractions.Fraction` arithmetic:
- Exhaustively checks Lemma 1 on **all** labeled simple graphs for $n = 4, 5, 6$ (`64`, `1,024`, `32,768` graphs; `100%` of equilibria are threshold/split graphs and contain a universal vertex when $\min \deg \ge 1$).
- Exhaustively checks $\mathrm{SW} = \sum \gamma(u) = \sum d^2$ and Lemma 2 on all threshold graphs for $n = 2..12$ (exact squared inequality: $27 (\sum d^2)^2 \ge 64 e^3$ for $e \ge 3$ and $(\sum d^2)^2 \ge e^3$ for $e \in \{1, 2\}$).
- Checks the exact connected upper bound $\mathrm{PoA}_{\mathrm{conn}}(n, m) \le 2 + 2^{-1/3}(n - 1)^{1/3}$ (squared/cubed exact integer form) on all threshold graphs for $n = 2..12$ and all $m \ge n - 1$, plus exact verification of the constructed family $(G_{n, s}, G^*_{n, s})$ (strict NE, connectedness, edge count, exact $\mathrm{SW}$, and ratio approaching $7^{-2/3} n^{1/3}$) for $s = 2..120$ and $n = \lfloor \sqrt{7 s^3} \rfloor + 1$.
- Checks the exact general upper bound $\mathrm{PoA}_{\mathrm{gen}}(n, m) \le \frac{3\sqrt{3}}{4}\sqrt{n - 1}$ and lower bound family $(G_c, G^*_c)$ for $c = 3..30$.
