# Disproof of the Chakraborty–Fischer–Matsliah–Yuster Bounded Rainbow Diameter Conjecture

**Verdict:** **FALSE** (disproved for every $\varepsilon \in (0, 1/4)$ by a self-contained elementary family, and for every $\varepsilon \in (0, 1/2)$ by a Kneser-graph family via Lovász's theorem).

## Target Statement

From S. Chakraborty, E. Fischer, A. Matsliah, and R. Yuster, *Hardness and Algorithms for Rainbow Connection*, `arXiv:0809.2493v1` (15 Sep 2008), §4, L991–1005 (identical up to "rainbow connectivity" / "rainbow diameter number" in `arXiv:0902.1255v2`, L846–860; restated as Conjecture `\ref{thm152}` in X. Li and Y. Sun, `arXiv:1101.5747v2`, L1471–1474, using the equivalent name *strong rainbow connection number* $\mathrm{src}(G)$):

> Define the *rainbow diameter* (also called *strong rainbow connection number*) $\mathrm{rd}(G) = \mathrm{src}(G)$ of a finite simple connected undirected graph $G$ as the minimum number of colors in an edge-coloring $c : E(G) \to \{1, \dots, t\}$ such that for every pair of distinct vertices $u, v \in V(G)$, there exists a shortest $u$–$v$ path whose edges all receive distinct colors.
>
> **Conjecture (CFMY 2008):** A version of Theorem `\ref{thm:main}` holds for rainbow diameter: for every $\varepsilon > 0$ there is a constant $C = C(\varepsilon)$ such that every connected $n$-vertex graph $G$ with minimum degree $\delta(G) \ge \varepsilon n$ satisfies $\mathrm{rd}(G) \le C$.

*(Theorem `\ref{thm:main}`, `arXiv:0809.2493v1` L143–149, reads verbatim: "For every $\epsilon > 0$ there is a constant $C = C(\epsilon)$ such that if $G$ is a connected graph with $n$ vertices and minimum degree at least $\epsilon n$, then $rc(G) \le C$.")*

---

## Theorem 1 (Elementary Disproof for Every $\varepsilon \in (0, 1/4)$)

For every $\varepsilon \in (0, 1/4)$ and every integer $C \ge 1$, there exists a finite simple undirected split graph $G_{m,b}$ on $n$ vertices such that:
1. $G_{m,b}$ is connected with $\mathrm{diam}(G_{m,b}) = 2$;
2. $\delta(G_{m,b}) = \kappa(G_{m,b}) > \varepsilon n$ (hence also $\lambda(G_{m,b}) = \delta(G_{m,b}) > \varepsilon n$);
3. $\mathrm{rd}(G_{m,b}) = \mathrm{src}(G_{m,b}) \ge \lceil \log_2(2m) \rceil \ge C + 1 > C$.

In particular, for $b = 1$ and every integer $m \ge 2$, the graph $G_{m,1}$ satisfies $\delta(G_{m,1}) = \kappa(G_{m,1}) > n/8$ and $\mathrm{rd}(G_{m,1}) \ge \lceil \log_2(2m) \rceil$.

### Construction

Fix integers $m \ge 2$ and $b \ge 1$. Write $[2m] := \{1, 2, \dots, 2m\}$ and $\mathcal{S} := \binom{[2m]}{m}$. Define the simple undirected graph $G_{m,b} = (V, E)$ with disjoint vertex partition $V = \{w\} \sqcup U \sqcup B$, where:
- $U := \{(i, j) \in [2m]^2 : i < j\}$, so $|U| = \binom{2m}{2} = m(2m - 1)$;
- $B := \mathcal{S} \times \{1, \dots, b\}$, so $|B| = b \binom{2m}{m}$;
- $n := |V| = 1 + m(2m - 1) + b \binom{2m}{m}$.

The edge set $E$ consists of:
1. $\{w, x\}$ for every $x \in U \cup B$ (so $w$ is universal);
2. $\{y_1, y_2\}$ for every two distinct $y_1, y_2 \in B$ (so $B$ is a clique, and $\{w\} \cup B$ is a clique);
3. $\{(i, j), (S, r)\}$ for $(i, j) \in U$ and $(S, r) \in B$ whenever $i \in S$ and $j \notin S$.

There are no edges between any two vertices of $U$ (so $U$ is an independent set, making $G_{m,b}$ a split graph).

### Proof

**Step 1: Connectedness and diameter.**
Because $w$ is adjacent to every vertex of $U \cup B$, $G_{m,b}$ is connected and $\mathrm{diam}(G_{m,b}) \le 2$. Since $m \ge 2$, the vertices $(1, 2), (2, 3) \in U$ are distinct and non-adjacent, so $\mathrm{diam}(G_{m,b}) = 2$.

**Step 2: Exact minimum degree.**
- $\deg(w) = n - 1$.
- For any $(S, r) \in B$, $(S, r)$ is adjacent to $w$ and all $|B| - 1$ other vertices of $B$ (and possibly some vertices of $U$), so $\deg((S, r)) \ge |B| = b \binom{2m}{m}$.
- For any $(i, j) \in U$, its neighbors are $w$ together with all $(S, r) \in B$ such that $i \in S$ and $j \notin S$. Choosing such an $S \in \binom{[2m]}{m}$ is in bijection with choosing the $(m - 1)$-element subset $S \setminus \{i\}$ from $[2m] \setminus \{i, j\}$ (a set of size $2m - 2$). There are exactly $\binom{2m - 2}{m - 1}$ such subsets $S$, each contributing $b$ vertices $(S, 1), \dots, (S, b) \in B$. Thus
  $$\deg((i, j)) = 1 + b \binom{2m - 2}{m - 1}.$$

Observe the exact binomial identity:
$$\binom{2m - 2}{m - 1} = \frac{(2m-2)!}{(m-1)!(m-1)!} = \frac{m^2}{2m(2m-1)} \cdot \frac{(2m)!}{m!m!} = \frac{m}{2(2m-1)} \binom{2m}{m}.$$
For every $m \ge 2$, we have $\frac{1}{4} < \frac{m}{2(2m-1)} \le \frac{1}{3}$ (since $4m > 4m - 2$ and $3m \le 4m - 2 \iff m \ge 2$) and $|B| = b \binom{2m}{m} \ge \binom{4}{2} = 6$. Therefore
$$1 + b \binom{2m - 2}{m - 1} \le 1 + \frac{|B|}{3} < |B| \le \deg((S, r)) \le n - 1 = \deg(w),$$
so $\delta(G_{m,b}) = 1 + b \binom{2m - 2}{m - 1}$.

**Step 3: Minimum degree bound $\delta(G_{m,b}) > \varepsilon n$.**
- *For any $\varepsilon \in (0, 1/4)$ and any $m \ge 2$:* Choose
  $$b := \left\lceil \frac{4\varepsilon(1 + |U|)}{(1 - 4\varepsilon)\binom{2m}{m}} \right\rceil \ge 1.$$
  Then $(1 - 4\varepsilon)|B| = (1 - 4\varepsilon) b \binom{2m}{m} \ge 4\varepsilon(1 + |U|)$. Adding $4\varepsilon|B|$ to both sides yields
  $$4\varepsilon n = 4\varepsilon(1 + |U|) + 4\varepsilon|B| \le |B| < 4 + |B| < 4 + 4 b \binom{2m - 2}{m - 1} = 4 \delta(G_{m,b}),$$
  where the last strict inequality uses $4\binom{2m-2}{m-1} = \frac{2m}{2m-1}\binom{2m}{m} > \binom{2m}{m}$. Dividing by $4$ gives $\delta(G_{m,b}) > \varepsilon n$.
- *Special case $b = 1$ ($\varepsilon = 1/8$):* We verify $\binom{2m}{m} \ge m(2m - 1)$ for all $m \ge 2$ by induction. At $m = 2$, $\binom{4}{2} = 6 = 2 \cdot 3$. For the inductive step ($m \ge 2$),
  $$\frac{\binom{2m+2}{m+1}}{\binom{2m}{m}} = \frac{2(2m+1)}{m+1} \ge \frac{(m+1)(2m+1)}{m(2m-1)}$$
  because $2m(2m - 1) - (m + 1)^2 = 3m^2 - 4m - 1 = m(3m - 4) - 1 \ge 2 \cdot 2 - 1 = 3 > 0$. Thus for every $m \ge 2$,
  $$n = 1 + m(2m - 1) + \binom{2m}{m} \le 1 + 2\binom{2m}{m} < 8 + \frac{4m}{2m-1}\binom{2m}{m} = 8\Bigl(1 + \binom{2m-2}{m-1}\Bigr) = 8\delta(G_{m,1}),$$
  so $\delta(G_{m,1}) > n/8$.

**Step 4: Vertex connectivity $\kappa(G_{m,b}) = \delta(G_{m,b})$.**
For any graph, $\kappa(G) \le \lambda(G) \le \delta(G)$. Conversely, let $X \subseteq V$ satisfy $|X| < \delta(G_{m,b}) = 1 + b\binom{2m-2}{m-1}$.
- If $w \notin X$, then $w$ is adjacent to every other vertex in $V \setminus X$, so $G_{m,b} - X$ is connected.
- If $w \in X$, then $|X \setminus \{w\}| < b\binom{2m-2}{m-1} < |B|$. Thus $B \setminus X$ is a nonempty clique, and every vertex $(i, j) \in U \setminus X$ has $b\binom{2m-2}{m-1} > |X \setminus \{w\}|$ neighbors in $B$, hence at least one neighbor in $B \setminus X$. Therefore $G_{m,b} - X$ is connected.

Hence $\kappa(G_{m,b}) = \lambda(G_{m,b}) = \delta(G_{m,b}) > \varepsilon n$.

**Step 5: Unique shortest path for every shift-graph edge.**
Let $1 \le i < j < k \le 2m$, and set $u := (i, j) \in U$ and $v := (j, k) \in U$.
- Clearly $u \neq v$. Since $U$ is an independent set, $\{u, v\} \notin E$, so $d(u, v) \ge 2$.
- Since $\{w, u\}, \{w, v\} \in E$, the path $u - w - v$ has length $2$, so $d(u, v) = 2$.
- Suppose $u - z - v$ is any path of length $2$ in $G_{m,b}$ with $z \neq w$. Because $U$ is an independent set, $z$ must lie in $B$, say $z = (S, r)$ with $S \in \mathcal{S}$ and $r \in \{1, \dots, b\}$. By rule 3 of the edge definition, $\{u, z\} \in E$ implies $j \notin S$, whereas $\{z, v\} \in E$ implies $j \in S$, a contradiction.

Thus $N(u) \cap N(v) = \{w\}$, so $u - w - v$ is the **unique** shortest path between $u$ and $v$ in $G_{m,b}$.

**Step 6: Lower bound $\mathrm{rd}(G_{m,b}) \ge \lceil \log_2(2m) \rceil$.**
Let $c : E \to \{1, \dots, t\}$ be any edge-coloring such that every pair of distinct vertices is connected by a rainbow shortest path. Define $f : U \to \{1, \dots, t\}$ by $f(i, j) := c(\{w, (i, j)\})$.

By Step 5, for every triple $1 \le i < j < k \le 2m$, the unique shortest path $(i, j) - w - (j, k)$ must be rainbow, so
$$f(i, j) \neq f(j, k).$$
*(In other words, $f$ is a proper $t$-coloring of the shift graph $\mathrm{Sh}(2m)$.)*

For each $j \in [2m]$, define the color subset
$$C_j := \{f(i, j) : 1 \le i < j\} \subseteq \{1, \dots, t\}.$$
(In particular, $C_1 = \emptyset$.) We claim that $C_1, C_2, \dots, C_{2m}$ are pairwise distinct. Indeed, for any $1 \le j < k \le 2m$:
- Since $j < k$, we have $f(j, k) \in C_k$.
- For every $i$ with $1 \le i < j$, we have $1 \le i < j < k \le 2m$, so $f(i, j) \neq f(j, k)$. Hence $f(j, k) \notin C_j$.

Therefore $C_k \not\subseteq C_j$, and in particular $C_j \neq C_k$. Since $\{1, \dots, t\}$ has exactly $2^t$ subsets, we obtain $2m \le 2^t$, i.e., $t \ge \lceil \log_2(2m) \rceil$.

Finally, given any $\varepsilon \in (0, 1/4)$ and any integer $C \ge 1$, set $m := 2^C \ge 2$ and choose $b$ as in Step 3. Then $2m = 2^{C+1}$, so $\mathrm{rd}(G_{m,b}) \ge \lceil \log_2(2^{C+1}) \rceil = C + 1 > C$, while $\delta(G_{m,b}) = \kappa(G_{m,b}) > \varepsilon n$. This disproves the conjecture. $\square$

---

## Theorem 2 (Sharp Threshold Strengthening to Every $\varepsilon \in (0, 1/2)$)

Using Lovász's theorem on the chromatic number of Kneser graphs (L. Lovász, *Kneser's conjecture, chromatic number, and homotopy*, *J. Combin. Theory Ser. A* **25**(3):319–324, 1978), the same universal-vertex + clique split-graph mechanism refutes the conjecture for **every $\varepsilon \in (0, 1/2)$**:

For any $\varepsilon \in (0, 1/2)$ and any integer $C \ge 1$, set $k := C$, $s := \lfloor \frac{\varepsilon k}{1 - 2\varepsilon} \rfloor + 1 \ge 1$, and $r := 2s + k > 2s$. Notice $s(1 - 2\varepsilon) > \varepsilon k$, so $s - \varepsilon r > 0$. Set
$$b := \left\lceil \frac{\varepsilon\bigl(1 + \binom{r}{s}\bigr)}{s - \varepsilon r} \right\rceil \ge 1.$$
Define the simple undirected split graph $H_{r,s,b} = (V, E)$ with $V = \{w\} \sqcup U \sqcup B$, where $U := \binom{[r]}{s}$ (independent set), $B := [r] \times \{1, \dots, b\}$ (clique), $w$ is universal, and $\{A, (i, j)\} \in E \iff i \in A$ for $A \in U, (i, j) \in B$. Then $n = 1 + \binom{r}{s} + rb$ and:
1. $H_{r,s,b}$ is connected with $\mathrm{diam}(H_{r,s,b}) = 2$ (as $\{1,\dots,s\}$ and $\{s+1,\dots,2s\}$ are disjoint non-adjacent elements of $U$).
2. $\deg(w) = n - 1$, $\deg((i, j)) \ge rb$, and $\deg(A) = 1 + sb \le rb$ (since $(r - s)b = (s + k)b \ge 2 > 1$), so $\delta(H_{r,s,b}) = 1 + sb$. By choice of $b$, $(s - \varepsilon r)b \ge \varepsilon(1 + \binom{r}{s})$, so $sb \ge \varepsilon n$ and $\delta(H_{r,s,b}) = 1 + sb > \varepsilon n$.
3. $\kappa(H_{r,s,b}) = \delta(H_{r,s,b})$: if $|X| < 1 + sb$ and $w \in X$, then $|X \setminus \{w\}| < sb < rb = |B|$, so $B \setminus X$ is a nonempty clique and every $A \in U \setminus X$ retains a neighbor in $B \setminus X$.
4. For any edge $\{A, A'\}$ of the Kneser graph $KG(r, s)$ (i.e., $A, A' \in \binom{[r]}{s}$ with $A \cap A' = \emptyset$), we have $A \neq A'$ (since $s \ge 1$), $\{A, A'\} \notin E$, and $N(A) \cap N(A') = (\{w\} \cup (A \times [b])) \cap (\{w\} \cup (A' \times [b])) = \{w\}$. Thus $A - w - A'$ is the unique shortest path between $A$ and $A'$.
5. Consequently, for any strong rainbow coloring $c : E \to \{1, \dots, t\}$, the map $A \mapsto c(\{w, A\})$ is a proper $t$-coloring of $KG(r, s)$. By Lovász's theorem, $\chi(KG(r, s)) = r - 2s + 2 = k + 2 = C + 2$, so $\mathrm{rd}(H_{r,s,b}) \ge C + 2 > C$. $\square$

*(Remark: Theorem 2 shows the Dirac threshold $\delta(G) \ge (n - 1)/2$ cannot be lowered to $(\frac{1}{2} - \eta)n$ for any $\eta > 0$. It does not address the case $\delta(G) \ge (n - 1)/2$ itself — cf. Question `q:strong-rainbow` in Barát–Boyadzhiyska–Freschi, `arXiv:2609.11437v1`, Sep 2026 — nor does it address regular graphs.)*

---

## Computational Verification

`verify.py` (pure stdlib, zero floats, zero `ast.Div`, zero `ast.Pow`) verifies:
- Full BFS distance, diameter $= 2$, simplicity, exact degrees, $\delta$, and exact unique-common-neighbor property (`common == {w}`) for all $\binom{2m}{3}$ triples in $G_{2,1}$ ($n=13, \delta=3$), $G_{2,2}$ ($n=19, \delta=5$), and $G_{3,1}$ ($n=36, \delta=7$), plus exhaustive vertex-cut verification of $\kappa = \delta$ on $G_{2,1}$ and $G_{2,2}$, and explicit matching $\lceil\log_2(2m)\rceil$-colorings of $\mathrm{Sh}(2m)$.
- Exhaustive odd-cycle non-2-colorability witness for $\mathrm{Sh}(5)$ (edge `(3,4)-(4,5)` from `(1,2)`).
- Exact integer parameter checks for $G_{m,1}$ ($m = 2, \dots, 50$, verifying $\binom{2m}{m} \ge m(2m-1)$, $4\binom{2m-2}{m-1} > \binom{2m}{m}$, $8\delta > n$, and $3m^2 - 4m - 1 \ge 0$), and for $G_{m,b}$ at $C = 10$ and $\varepsilon \in \{1/5, 2/9, 24/100, 249/1000\}$.
- Full BFS/degree/disjoint-pair unique-shortest-path checks for $H_{5,2,1}$ ($KG(5,2)$, $n=16, \delta=3$, 15 edges) and $H_{7,2,1}$ ($KG(7,2)$, $n=29, \delta=3$, 105 edges), plus exact integer parameter checks for $H_{r,s,b}$ at $C = 10$ and $\varepsilon \in \{1/3, 2/5, 49/100, 99/200\}$.
