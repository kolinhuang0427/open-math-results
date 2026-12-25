# Proof: `DBEA` and `STRONG-DBEA` Are NP-Complete for Every Constant Diameter $D \ge 3$

See [TARGET.md](TARGET.md) for bibliographic metadata, verbatim problem statements from Cabello and Lukšič (*The Electronic Journal of Combinatorics* **18**, 2011, #P49, pp. 1–10), and scope notes, and [verify.py](verify.py) for an independent pure-integer computational verification of the construction, distance identities, Shield Lemma, and test instances.

## Main Theorem

**Theorem.** *For every fixed constant integer $D \ge 3$, both `DBEA` and `STRONG-DBEA` are NP-complete when restricted to finite, simple, unweighted, connected graphs of exact diameter $D$.*

In particular, `DBEA` and `STRONG-DBEA` are NP-complete for graphs of diameter $4$, settling both the diameter-$4$ question and the general constant-diameter conjecture in Section 4, Bullet 1 (p. 9) of Cabello and Lukšič (2011).

---

## Preliminaries: Membership in NP and `Dom3` Normalization

### Membership in NP

Given a finite connected graph $\Gamma = (V, E)$ of diameter $D$ and an integer $b$:
- If $b < 0$, the answer is unconditionally NO.
- If $b \ge \binom{|V|}{2} - |E|$, adding all missing edges yields the complete graph $K_{|V|}$, which is strongly distance-balanced, so the answer is unconditionally YES.
- For $0 \le b < \binom{|V|}{2} - |E|$, a certificate is a set $F \subseteq \binom{V}{2} \setminus E$ with $|F| \le b < \binom{|V|}{2}$. Because $\Gamma$ is connected, $\Gamma + F$ is connected. Running breadth-first search (BFS) from each $v \in V$ computes all pairwise distances $d_{\Gamma + F}(v, u)$ in $O(|V|(|V| + |E| + |F|)) = O(|V|^3)$ time. In $O(|V|^2)$ additional time we verify either that $d_{\Gamma + F}(v) = \sum_{u \in V} d_{\Gamma + F}(v, u)$ is constant across all $v \in V$ (the self-median characterization of distance-balancedness on connected graphs, p. 2) or that the distance-degree tuple $(|\{u \in V : d_{\Gamma + F}(v, u) = r\}|)_{r=0}^{|V|-1}$ is constant across all $v \in V$ (the DDR characterization of strong distance-balancedness on connected graphs, p. 2).

Hence both `DBEA` and `STRONG-DBEA` lie in NP for every diameter class.

### Source Problem `Dom3` and Trivial Cases

We give a polynomial-time many-one reduction from `Dom3`:
- **Input:** A finite simple cubic (3-regular) graph $G = (V(G), E(G))$ and an integer $k$.
- **Question:** Does $G$ admit a dominating set $U \subseteq V(G)$ of size $|U| \le k$ (meaning every vertex of $V(G) \setminus U$ has at least one neighbor in $U$)?

`Dom3` is NP-complete (Garey and Johnson, 1979, Problem GT2; even for planar cubic graphs by Kratochvíl and Křivánek, 1988, cited as `[5]` and `[10]` in Cabello and Lukšič, p. 4). Let $n := |V(G)|$. By the handshaking lemma $3n = 2|E(G)|$, $n$ is even and $n \ge 4$ (if $n = 0$, $G$ is empty; we consider nonempty graphs $n \ge 4$).

**Lemma 0 (Ore's bound on cubic graphs).** *Every finite cubic graph $G$ on $n$ vertices has a dominating set of size at most $n/2$.*

*Proof.* Every vertex of $G$ has degree $3 \ge 1$, so $G$ has no isolated vertices. Let $T$ be a spanning forest of $G$; every connected component of $T$ is a tree on at least $2$ vertices. Properly $2$-color $T$ into color classes $V(G) = P_1 \uplus P_2$. Every vertex in $P_1$ has at least one neighbor in $T$, which necessarily lies in $P_2$, and symmetrically every vertex in $P_2$ has a neighbor in $P_1$. Thus both $P_1$ and $P_2$ are dominating sets of $G$, and $\min(|P_1|, |P_2|) \le n/2$. $\square$

For any fixed integer $D \ge 3$, we handle boundary inputs $(G, k)$ of `Dom3` in $O(1)$ time by mapping them to fixed constant-size graphs of exact diameter $D$:
- **Fixed YES-instance of diameter $D$:** $(C_{2D}, 0)$, where $C_{2D}$ is the $2D$-cycle. Since $C_{2D}$ is vertex-transitive of diameter $D$, it is already strongly distance-balanced (hence distance-balanced) with $0$ added edges.
- **Fixed NO-instance of diameter $D$:** $(P_{D+1}, 0)$, where $P_{D+1}$ is the path on vertices $v_0, v_1, \dots, v_D$. It has diameter $D$, and since $d_{P_{D+1}}(v_0) - d_{P_{D+1}}(v_1) = D - 1 \ge 2 > 0$, it is not distance-balanced (hence not strongly distance-balanced) with $0$ added edges.

Given any instance $(G, k)$ of `Dom3`:
- If $n = 4$, then $G \cong K_4$, which has domination number $1$: output $(C_{2D}, 0)$ if $k \ge 1$ and $(P_{D+1}, 0)$ if $k \le 0$.
- If $n \ge 6$ and $k \le 1$, no single vertex dominates $G$ because every closed neighborhood has size $4 < 6 \le n$: output $(P_{D+1}, 0)$.
- If $n \ge 6$ and $k > n/2$, then by Lemma 0 the answer is YES: output $(C_{2D}, 0)$.

It remains to construct the reduction for every cubic graph $G$ (connected or disconnected) on an **even** number $n \ge 6$ of vertices and every integer $k$ satisfying
$$2 \le k \le \frac{n}{2}. \tag{1}$$

---

## Section 1: The Shield Lemma

Our reverse direction relies on a general three-line distance-preservation criterion.

**Lemma 1 (Shield Lemma).** *Let $\Gamma = (V, E)$ be a connected graph, let $w \in V$, and let $F \subseteq \binom{V}{2} \setminus E$ be a set of added edges such that*
$$\bigl|d_\Gamma(w, p_1) - d_\Gamma(w, p_2)\bigr| \le 1 \qquad \text{for every } \{p_1, p_2\} \in F.$$
*Then $d_{\Gamma + F}(w, v) = d_\Gamma(w, v)$ for every $v \in V$, and consequently $d_{\Gamma + F}(w) = d_\Gamma(w)$.*

*Proof.* Since $\Gamma$ is a spanning subgraph of $\Gamma + F$, we have $d_{\Gamma + F}(w, v) \le d_\Gamma(w, v)$ for all $v \in V$. Conversely, define $\phi : V \to \mathbb{Z}_{\ge 0}$ by $\phi(v) := d_\Gamma(w, v)$. For every original edge $\{p_1, p_2\} \in E$, $|\phi(p_1) - \phi(p_2)| \le 1$ by the triangle inequality in $\Gamma$; for every added edge $\{p_1, p_2\} \in F$, $|\phi(p_1) - \phi(p_2)| \le 1$ by hypothesis. Along any path $w = v_0, v_1, \dots, v_\ell = v$ in $\Gamma + F$,
$$d_\Gamma(w, v) = \phi(v_\ell) - \phi(v_0) \le \sum_{i=1}^\ell |\phi(v_i) - \phi(v_{i-1})| \le \ell.$$
Taking the minimum over all $w$–$v$ paths in $\Gamma + F$ gives $d_\Gamma(w, v) \le d_{\Gamma + F}(w, v)$. Summing over $v \in V$ gives $d_{\Gamma + F}(w) = d_\Gamma(w)$. $\square$

---

## Section 2: The Even-Order Diameter-$3$ Core $H^{\mathrm{even}}(G, k)$

Cabello and Lukšič's diameter-$3$ gadget $H(G, k)$ (Section 3, pp. 4–6) has odd order $8n - 2k + 3$. For our sign-split Hamming blow-up, we require an **even** vertex count $N$ so that every layer splits into two equal halves $L^- \uplus L^+$ of size $N/2$. We construct a modified core $H^{\mathrm{even}}(G, k)$ of even order
$$N := 8n - 2k + 6, \qquad \frac{N}{2} = 4n - k + 3.$$

### Construction of $H^{\mathrm{even}}(G, k)$

Given a cubic graph $G$ on even $n \ge 6$ vertices and $k$ satisfying (1), let $G'$ be a vertex-disjoint isomorphic copy of $G$ (denoting by $x' \in V(G')$ the copy of $x \in V(G)$), and set $X_0 := V(G) \cup V(G')$ ($|X_0| = 2n$). Take mutually disjoint vertex sets:
- $X_0 = V(G) \cup V(G')$ of size $2n$;
- $A = \{a_0, a_1, \dots, a_{n_A - 1}\}$ of size $n_A := 2n + 1$ (odd, $n_A \ge 13$);
- $B = \{b_0, b_1, \dots, b_{n_B - 1}\}$ of size $n_B := 2n + 5 - 2k$ (odd; by (1), $n_B \ge n + 5 \ge 11$);
- $C = \{c_0, c_1, \dots, c_{n_C - 1}\}$ of size $n_C := 2n - 1$ (odd, $n_C \ge 11$);
- $\{z\}$ of size $1$.

Set $W_0 := A \cup B \cup C$. Then $|V(H^{\mathrm{even}})| = 2n + (2n + 1) + (2n + 5 - 2k) + (2n - 1) + 1 = 8n - 2k + 6 = N$. Define the edge set of $H^{\mathrm{even}}(G, k)$ as follows:

1. **Copies of $G$:** Include all edges of $G$ on $V(G)$ and of $G'$ on $V(G')$ (each $3$-regular).
2. **Inside $A$:** Place the cycle $C_{n_A}$ with edges $\{a_i, a_{(i + 1) \bmod n_A}\}$ for $0 \le i < n_A$ ($2$-regular; simple since $n_A \ge 13$).
3. **Inside $B$ (initial):** Place the $4$-regular circulant with edges $\{b_i, b_{(i + 1) \bmod n_B}\}$ and $\{b_i, b_{(i + 2) \bmod n_B}\}$ for $0 \le i < n_B$ (simple since $n_B \ge 11 \ge 5$).
4. **Inside $C$ (initial):** Place the $(2k - 2)$-regular circulant with edges $\{c_i, c_{(i + s) \bmod n_C}\}$ for $0 \le i < n_C$ and $1 \le s \le k - 1$. By (1), $1 \le k - 1 \le \frac{n}{2} - 1 < \frac{2n - 1}{2} = \frac{n_C}{2}$, so the $2k - 2$ steps $\{\pm 1, \dots, \pm(k - 1)\} \pmod{n_C}$ are distinct and nonzero, yielding a simple $(2k - 2)$-regular graph containing all step-$1$ edges $\{c_i, c_{(i + 1) \bmod n_C}\}$.
5. **Complete joins:** Add all edges between $\{z\}$ and $B$, all edges between $B$ and $C$, and all edges between $A$ and $X_0$.
6. **Between $A$ and $C$ (with $2$ edge deletions inside $C$):**
   - For each $0 \le i < n_C$, add the two edges $\{a_i, c_i\}$ and $\{a_i, c_{(i + 1) \bmod n_C}\}$ (distinct since $n_C \ge 11$).
   - Delete the two vertex-disjoint step-$1$ edges $\{c_0, c_1\}$ and $\{c_2, c_3\}$ from $C$ (both exist since $k - 1 \ge 1$ and $n_C \ge 11 \ge 4$), and add the four edges $\{a_{n_C}, c_0\}, \{a_{n_C}, c_1\}, \{a_{n_C + 1}, c_2\}, \{a_{n_C + 1}, c_3\}$ (note $n_A = n_C + 2$, so $a_{n_C}, a_{n_C + 1}$ are the remaining two vertices of $A$).
7. **Between $A$ and $B$ (with $k - 2$ edge deletions inside $B$):**
   - Note $n_A - n_B = (2n + 1) - (2n + 5 - 2k) = 2(k - 2) \ge 0$ is even.
   - Add the matching $\{a_i, b_i\}$ for $0 \le i < n_B$.
   - For each $0 \le j < k - 2$ (vacuous if $k = 2$), delete the step-$1$ edge $\{b_{2j}, b_{2j + 1}\}$ from $B$ and add the two edges $\{a_{n_B + 2j}, b_{2j}\}$ and $\{a_{n_B + 2j + 1}, b_{2j + 1}\}$. By (1), $2(k - 2) = 2k - 4 \le n - 4 < n + 5 \le n_B$, so the vertices $b_0, b_1, \dots, b_{2k - 5}$ are all distinct, all $k - 2$ deleted edges are vertex-disjoint step-$1$ edges of $B$, and the added edges meet the previously unmatched vertices $a_{n_B}, \dots, a_{n_A - 1}$ with no parallel edges.

### Canonical Balanced Sign Partition of $H^{\mathrm{even}}(G, k)$

Order $V(H^{\mathrm{even}})$ as $X_0$, then $A$, then $B$, then $C$, then $z$. Define
$$L^- := \{\text{first } N/2 \text{ vertices in this order}\}, \qquad L^+ := \{\text{last } N/2 \text{ vertices in this order}\}.$$
Since $|X_0| = 2n < 4n - k + 3 = N/2$ (by (1), $4n - k + 3 \ge \frac{7}{2}n + 3 > 2n$) and $z$ is the last vertex, we have $|L^-| = |L^+| = N/2$, $X_0 \subseteq L^-$, and $z \in L^+$.

### Exact Properties of $H^{\mathrm{even}}(G, k)$

**Lemma 2.** *For every cubic graph $G$ on even $n \ge 6$ vertices and $k$ satisfying (1), the graph $H^{\mathrm{even}} = H^{\mathrm{even}}(G, k)$ is simple, connected, and satisfies:*
1. **Exact degrees:**
   $$\deg_{H^{\mathrm{even}}}(v) = \begin{cases} 2n + 5 & \text{if } v \in W_0 = A \cup B \cup C, \\ 2n + 4 & \text{if } v \in X_0, \\ 2n + 5 - 2k & \text{if } v = z. \end{cases}$$
2. **Exact distances:** $d_{H^{\mathrm{even}}}(z, x) = 3$ for every $x \in X_0$, and $d_{H^{\mathrm{even}}}(u, v) \le 2$ for every other pair $\{u, v\} \subseteq V(H^{\mathrm{even}})$. In particular, $\mathrm{diam}(H^{\mathrm{even}}) = 3$, and every pair $\{u, v\}$ with $\mathrm{sign}(u) = \mathrm{sign}(v)$ satisfies $d_{H^{\mathrm{even}}}(u, v) \le 2$.
3. **Exact distance-sums:**
   $$d_{H^{\mathrm{even}}}(v) = \begin{cases} 14n - 4k + 5 & \text{if } v \in W_0, \\ 14n - 4k + 7 & \text{if } v \in X_0, \\ 16n - 2k + 5 & \text{if } v = z. \end{cases}$$

*Proof.*
1. **Degrees:**
   - For $x \in X_0$: $3$ neighbors in $G \cup G'$ plus $n_A = 2n + 1$ neighbors in $A$, total $2n + 4$.
   - For $a \in A$: $2$ neighbors in $A$, $2n$ in $X_0$, exactly $2$ in $C$ (Step 6), and exactly $1$ in $B$ (Step 7), total $2n + 5$.
   - For $b \in B$: $1$ neighbor $z$, $n_C = 2n - 1$ neighbors in $C$, and in Step 7 either $4$ in $B$ and $1$ in $A$ (for $b_r$ with $r \ge 2k - 4$) or $3$ in $B$ and $2$ in $A$ (for $b_r$ with $r < 2k - 4$), giving $\deg_A(b) \ge 1$ and $\deg_A(b) + \deg_B(b) = 5$, total $1 + (2n - 1) + 5 = 2n + 5$.
   - For $c \in C$: $n_B = 2n + 5 - 2k$ neighbors in $B$, and in Step 6 either $2k - 2$ in $C$ and $2$ in $A$ (for $c_r$ with $r \ge 4$) or $2k - 3$ in $C$ and $3$ in $A$ (for $c_r$ with $r \in \{0, 1, 2, 3\}$), giving $\deg_A(c) \ge 2$ and $\deg_A(c) + \deg_C(c) = 2k$, total $(2n + 5 - 2k) + 2k = 2n + 5$.
   - For $z$: adjacent only to $B$, degree $n_B = 2n + 5 - 2k$.

2. **Pairwise distances across all $15$ pairs of parts $\{z, B, C, A, X_0\}$:**
   - $(z, z)$: distance $0$.
   - $(z, B)$, $(B, C)$, $(A, X_0)$: complete joins, distance $1$.
   - $(z, C)$: every $c \in C$ shares every $b \in B$ ($|B| \ge 11$) with $z$, distance $2$.
   - $(z, A)$: every $a \in A$ has a neighbor $b \in B$ adjacent to $z$, distance $2$.
   - $(z, X_0)$: $N(z) = B$ while $N(x) \subseteq X_0 \cup A$ for every $x \in X_0$. Since $B \cap (X_0 \cup A) = \emptyset$, $d(z, x) \ge 3$. Picking any $a \in A$ and its neighbor $b \in B$ yields the path $z - b - a - x$ of length $3$, so $d(z, x) = 3$.
   - $(B, B)$: distinct $b, b' \in B$ share common neighbor $z$, distance $\le 2$.
   - $(B, A)$: every $a \in A$ has a neighbor $c \in C$, which is adjacent to every $b \in B$, distance $\le 2$.
   - $(B, X_0)$: every $b \in B$ has a neighbor $a \in A$ ($\deg_A(b) \ge 1$), which is adjacent to every $x \in X_0$, distance $2$.
   - $(C, C)$: distinct $c, c' \in C$ share every $b \in B$ as common neighbor, distance $\le 2$.
   - $(C, A)$: every $a \in A$ has a neighbor $b \in B$, which is adjacent to every $c \in C$, distance $\le 2$.
   - $(C, X_0)$: every $c \in C$ has a neighbor $a \in A$ ($\deg_A(c) \ge 2$), which is adjacent to every $x \in X_0$, distance $2$.
   - $(A, A)$: distinct $a, a' \in A$ share every $x \in X_0$ as common neighbor, distance $\le 2$.
   - $(X_0, X_0)$: distinct $x, x' \in X_0$ share every $a \in A$ as common neighbor, distance $\le 2$.

   Because $X_0 \subseteq L^-$ and $z \in L^+$, every pair $\{z, x\}$ ($x \in X_0$) has opposite signs; hence every same-sign pair has distance at most $2$.

3. **Distance-sums:** For any vertex $v$ in a graph of order $N$ with $t(v)$ vertices at distance $3$ and all remaining non-neighbors at distance $2$,
   $$d(v) = \deg(v) + 2\bigl(N - 1 - \deg(v) - t(v)\bigr) + 3t(v) = 2(N - 1) - \deg(v) + t(v).$$
   Substituting $2(N - 1) = 2(8n - 2k + 5) = 16n - 4k + 10$:
   - For $w \in W_0$: $t(w) = 0$, $\deg(w) = 2n + 5 \implies d(w) = 14n - 4k + 5$.
   - For $x \in X_0$: $t(x) = 1$, $\deg(x) = 2n + 4 \implies d(x) = 14n - 4k + 7$.
   - For $z$: $t(z) = |X_0| = 2n$, $\deg(z) = 2n + 5 - 2k \implies d(z) = 16n - 2k + 5$. $\square$

---

## Section 3: The Explicit $(2n + 5)$-Regular Diameter-$2$ Circulant $R(n, k)$

For even $n \ge 6$ and $k$ satisfying (1), recall $N = 8n - 2k + 6$ and $N/2 = 4n - k + 3$. Define the generator subset of $\mathbb{Z}_N \setminus \{0\}$:
$$S := \{1, 2, \dots, n + 1\} \cup \{2n + 3\}, \qquad S_{\mathrm{full}} := S \cup (-S) \cup \{N/2\} \pmod{N},$$
and let $R(n, k)$ be the Cayley (circulant) graph on vertex set $\mathbb{Z}_N$ with edge set $\{\{u, (u + s) \bmod N\} : u \in \mathbb{Z}_N,\ s \in S_{\mathrm{full}}\}$. Partition $\mathbb{Z}_N$ by parity into
$$L^+_R := \{2j : 0 \le j < N/2\}, \qquad L^-_R := \{2j + 1 : 0 \le j < N/2\}.$$

**Lemma 3.** *For every even $n \ge 6$ and integer $k$ satisfying (1), $R(n, k)$ is a simple, $(2n + 5)$-regular graph of diameter $2$ on $N$ vertices with distance-sum $d_{R(n, k)}(u) = 14n - 4k + 5$ for every $u \in \mathbb{Z}_N$. Moreover, $|L^+_R| = |L^-_R| = N/2$, and every vertex in $L^+_R$ has a neighbor in $L^-_R$ and vice versa.*

*Proof.*
- **Regularity and simplicity:** Since $k \le n/2 < 2n$, we have
  $$0 < 1 < 2 < \dots < n + 1 < 2n + 3 < 4n - k + 3 = \frac{N}{2}.$$
  Therefore the $n + 2$ elements of $S$, their $n + 2$ negatives modulo $N$ (all lying strictly between $N/2$ and $N$), and the self-inverse element $N/2$ are $2(n + 2) + 1 = 2n + 5$ distinct nonzero residues modulo $N$, with $S_{\mathrm{full}} = -S_{\mathrm{full}} \pmod{N}$. Thus $R(n, k)$ is simple and $(2n + 5)$-regular.
- **Diameter $2$:** By vertex-transitivity and symmetry $r \leftrightarrow N - r$, it suffices to show that every residue $r \in \{1, 2, \dots, N/2\}$ belongs to $S_{\mathrm{full}} \cup (S_{\mathrm{full}} + S_{\mathrm{full}}) \pmod{N}$:
  1. $1 \le r \le n + 1$: $r \in S \subseteq S_{\mathrm{full}}$.
  2. $n + 2 \le r \le 2n + 2$: $r = (n + 1) + (r - (n + 1))$ with both summands in $\{1, \dots, n + 1\} \subseteq S_{\mathrm{full}}$.
  3. $r = 2n + 3$: $r \in S \subseteq S_{\mathrm{full}}$.
  4. $2n + 4 \le r \le 3n + 4$: $r = (2n + 3) + (r - (2n + 3))$ with $1 \le r - (2n + 3) \le n + 1$, both in $S_{\mathrm{full}}$.
  5. $N/2 - (n + 1) \le r \le N/2 - 1$: $r = N/2 + (-(N/2 - r))$ with $1 \le N/2 - r \le n + 1$, so $N/2 \in S_{\mathrm{full}}$ and $-(N/2 - r) \in -S \subseteq S_{\mathrm{full}}$. Since $N/2 - (n + 1) = (4n - k + 3) - (n + 1) = 3n - k + 2$ and $k \ge 2$, we have $3n - k + 2 \le 3n < 3n + 4$, so intervals (4) and (5) overlap and cover all of $[2n + 4, N/2 - 1]$.
  6. $r = N/2$: $r \in S_{\mathrm{full}}$.

  Since $2n + 5 < N - 1$ (as $N - 1 - (2n + 5) = 6n - 2k > 0$), $R(n, k)$ is non-complete and has exact diameter $2$. Hence every vertex $u \in \mathbb{Z}_N$ has distance-sum $2(N - 1) - (2n + 5) = 14n - 4k + 5$.
- **Cross-parity neighbors:** Since $N$ is even, $|L^+_R| = |L^-_R| = N/2$. Since $1 \in S_{\mathrm{full}}$, every $u \in \mathbb{Z}_N$ is adjacent to $(u + 1) \bmod N$, which has the opposite parity modulo $2$ (as $N$ is even). $\square$

---

## Section 4: The Sign-Split Hamming Blow-Up $\widetilde{\Gamma}_D(G, k)$

Fix any constant integer $D \ge 3$, a cubic graph $G$ on even $n \ge 6$ vertices, and $k$ satisfying (1). Define
$$M := 2(n + k) + 2,$$
and let $Q := K_M^{\square(D - 1)}$ be the $(D - 1)$-dimensional Hamming graph on vertex set $V(Q) = \{0, 1, \dots, M - 1\}^{D - 1}$, where two tuples $q, q' \in V(Q)$ are adjacent in $Q$ iff they differ in exactly one coordinate (so $d_Q(q, q')$ is the Hamming distance between $q$ and $q'$, with $\mathrm{diam}(Q) = D - 1$). Let $q_0 := (0, 0, \dots, 0) \in V(Q)$.

### Construction of $\widetilde{\Gamma}_D(G, k)$

- **Vertices:** For each $q \in V(Q)$, create a layer $L_q = L_q^- \uplus L_q^+$ of $N$ vertices partitioned into two halves of size $N/2$:
  - On $L_{q_0}$, place a copy of $H^{\mathrm{even}}(G, k)$ with its canonical partition $L_{q_0}^- \uplus L_{q_0}^+$ from Section 2 (so $\{q_0\} \times X_0 \subseteq L_{q_0}^-$ and $(q_0, z) \in L_{q_0}^+$).
  - On every $L_q$ with $q \in V(Q) \setminus \{q_0\}$, place a copy of $R(n, k)$ with its parity partition $L_q^- \uplus L_q^+$ from Section 3.
  Write $\mathrm{sign}(q, u) \in \{-, +\}$ for the half containing $(q, u)$.
- **Edges:**
  - *Intra-layer edges:* all edges of $H^{\mathrm{even}}(G, k)$ inside $L_{q_0}$ and of $R(n, k)$ inside each $L_q$ ($q \neq q_0$).
  - *Inter-layer edges:* for every edge $\{q, q'\} \in E(Q)$, place a complete bipartite join between $L_q^+$ and $L_{q'}^+$, and a complete bipartite join between $L_q^-$ and $L_{q'}^-$. Add **no** inter-layer edges between $+$ and $-$.

### Size and Construction Time

The graph $\widetilde{\Gamma}_D(G, k)$ has
$$|V(\widetilde{\Gamma}_D)| = M^{D - 1} N = \bigl(2(n + k) + 2\bigr)^{D - 1}(8n - 2k + 6) \le (3n + 2)^{D - 1}(8n + 2) = O(n^D)$$
vertices. Every vertex in $L_q$ ($q \neq q_0$) has degree $(2n + 5) + (D - 1)(M - 1)(N/2) = O(n^2)$ (and every vertex in $L_{q_0}$ has at most this degree), so $|E(\widetilde{\Gamma}_D)| = O(n^{D + 2})$. For every **fixed constant** $D \ge 3$, $\widetilde{\Gamma}_D(G, k)$ is constructed in polynomial time $O(n^{D + 2})$.

### Exact Distances and Invariance Under Intra-$L_{q_0}$ Edge Additions

The next lemma characterizes all pairwise distances in $\widetilde{\Gamma}_D + F$ simultaneously for $F = \emptyset$ and for **every** set $F$ of edges added inside $L_{q_0}$.

**Lemma 4 (Exact Distance & Intra-$L_{q_0}$ Invariance Lemma).** *Let $\Gamma := \widetilde{\Gamma}_D(G, k)$, and let $F \subseteq \binom{L_{q_0}}{2} \setminus E(\Gamma)$ be any (possibly empty) set of edges with both endpoints in $L_{q_0}$. Let $F_0$ denote the corresponding edge set on $V(H^{\mathrm{even}})$. Then for all $(q, u), (q', v) \in V(\Gamma)$:*
1. *If $q \neq q'$, then*
   $$d_{\Gamma + F}\bigl((q, u), (q', v)\bigr) = d_Q(q, q') + \mathbf{1}\bigl[\mathrm{sign}(q, u) \neq \mathrm{sign}(q', v)\bigr].$$
2. *If $q = q' \neq q_0$, then*
   $$d_{\Gamma + F}\bigl((q, u), (q, v)\bigr) = d_{R(n, k)}(u, v) \in \{0, 1, 2\}.$$
3. *If $q = q' = q_0$, then*
   $$d_{\Gamma + F}\bigl((q_0, u), (q_0, v)\bigr) = d_{H^{\mathrm{even}} + F_0}(u, v) \in \{0, 1, 2, 3\}.$$

*Proof.* Partition $E(\Gamma + F)$ into two disjoint sets: *inter-layer edges* (all of which change the $Q$-coordinate along an edge of $Q$ and **preserve** the sign) and *intra-layer edges* (including all edges of $F$, all of which preserve the $Q$-coordinate).

1. **Case $q \neq q'$:** Every path $P$ in $\Gamma + F$ from $(q, u)$ to $(q', v)$ projects onto a walk in $Q$ from $q$ to $q'$ whose steps are precisely the inter-layer edges of $P$; hence $P$ contains at least $d_Q(q, q')$ inter-layer edges.
   - If $\mathrm{sign}(q, u) = \mathrm{sign}(q', v) =: s$: this gives $d_{\Gamma + F}((q, u), (q', v)) \ge d_Q(q, q')$. Conversely, taking any shortest path $q = r_0, r_1, \dots, r_\ell = q'$ in $Q$ ($\ell = d_Q(q, q')$) and stepping inside the $s$-halves from $(r_0, u)$ through arbitrary vertices in $L_{r_i}^s$ ($1 \le i \le \ell - 1$) to $(r_\ell, v)$ uses $\ell$ inter-layer edges of $\Gamma$. Hence equality holds.
   - If $\mathrm{sign}(q, u) \neq \mathrm{sign}(q', v)$: since inter-layer edges preserve sign, $P$ must also contain at least $1$ intra-layer edge to flip sign. Because inter-layer and intra-layer edges are disjoint, $|P| \ge d_Q(q, q') + 1$. Conversely, since $q \neq q'$, at least one of $q, q'$ is not $q_0$; by symmetry assume $q' \neq q_0$. By Lemma 3, $(q', v) \in L_{q'}$ has an intra-layer neighbor $(q', v_0) \in L_{q'}$ with $\mathrm{sign}(q', v_0) = \mathrm{sign}(q, u)$. Walking in $\Gamma$ from $(q, u)$ to $(q', v_0)$ in $d_Q(q, q')$ inter-layer steps (as above) and taking the intra-layer edge $\{(q', v_0), (q', v)\}$ gives a path of length $d_Q(q, q') + 1$. Hence equality holds.

2. **Case $q = q' \neq q_0$:** If $u = v$ or $\{u, v\} \in E(R(n, k))$, the distance is $0$ or $1$ respectively. Otherwise $d_{R(n, k)}(u, v) = 2$ (by Lemma 3). Any path in $\Gamma + F$ from $(q, u)$ to $(q, v)$ either stays inside $L_q$ (using no edges of $F$ since $q \neq q_0$, so length $\ge d_{R(n, k)}(u, v) = 2$) or exits and re-enters $L_q$ (using at least $2$ inter-layer edges, so length $\ge 2$). Thus $d_{\Gamma + F}((q, u), (q, v)) = d_{R(n, k)}(u, v)$.

3. **Case $q = q' = q_0$:** Since $H^{\mathrm{even}} + F_0$ is the subgraph induced on $L_{q_0}$ in $\Gamma + F$, we have $d_{\Gamma + F}((q_0, u), (q_0, v)) \le d_{H^{\mathrm{even}} + F_0}(u, v)$. Conversely, let $P$ be any shortest path in $\Gamma + F$ between $(q_0, u)$ and $(q_0, v)$. If $P$ stays inside $L_{q_0}$, then $|P| \ge d_{H^{\mathrm{even}} + F_0}(u, v)$. Suppose instead that $P$ leaves $L_{q_0}$; then $P$ uses at least $2$ inter-layer edges (to exit and return to $L_{q_0}$).
   - If $\mathrm{sign}(q_0, u) = \mathrm{sign}(q_0, v)$, then by Lemma 2(2), $d_{H^{\mathrm{even}} + F_0}(u, v) \le d_{H^{\mathrm{even}}}(u, v) \le 2 \le |P|$.
   - If $\mathrm{sign}(q_0, u) \neq \mathrm{sign}(q_0, v)$, then $P$ must also use at least $1$ intra-layer edge to flip sign; since inter-layer and intra-layer edges are disjoint, $|P| \ge 2 + 1 = 3 \ge d_{H^{\mathrm{even}}}(u, v) \ge d_{H^{\mathrm{even}} + F_0}(u, v)$.
   In all cases $|P| \ge d_{H^{\mathrm{even}} + F_0}(u, v)$, establishing equality. $\square$

### Exact Diameter, External Distance-Sum, and Distance-Sum Profile of $\widetilde{\Gamma}_D(G, k)$

**Corollary 5.** *Let $\Gamma := \widetilde{\Gamma}_D(G, k)$ ($D \ge 3$). Set*
$$S_{\mathrm{ext}} := N(D - 1)(M - 1)M^{D - 2} + \frac{N}{2}\bigl(M^{D - 1} - 1\bigr), \qquad d^* := S_{\mathrm{ext}} + (14n - 4k + 5).$$
*Then:*
1. *$\Gamma$ is connected and has exact diameter $\mathrm{diam}(\Gamma) = D$.*
2. *For any $F \subseteq \binom{L_{q_0}}{2} \setminus E(\Gamma)$ (with projection $F_0$ on $H^{\mathrm{even}}$), every vertex $(q, u)$ satisfies*
   $$d_{\Gamma + F}(q, u) = \begin{cases} d^* & \text{if } q \neq q_0, \\ S_{\mathrm{ext}} + d_{H^{\mathrm{even}} + F_0}(u) & \text{if } q = q_0. \end{cases}$$
3. *In particular, for $F = \emptyset$:*
   $$d_{\Gamma}(q, u) = \begin{cases} d^* & \text{if } q \neq q_0 \text{ or } (q = q_0 \text{ and } u \in W_0), \\ d^* + 2 & \text{if } q = q_0 \text{ and } u \in X_0, \\ d^* + 2n + 2k & \text{if } q = q_0 \text{ and } u = z. \end{cases}$$

*Proof.*
1. By Lemma 4 (with $F = \emptyset$), every pairwise distance is finite and at most $\max(\mathrm{diam}(Q) + 1, 3) = \max(D, 3) = D$. Picking $q' = (1, 1, \dots, 1) \in V(Q)$ (so $d_Q(q_0, q') = D - 1$), any $(q_0, u) \in L_{q_0}^+$ and $(q', v) \in L_{q'}^-$ satisfy $d_\Gamma((q_0, u), (q', v)) = (D - 1) + 1 = D$. Hence $\mathrm{diam}(\Gamma) = D$.
2. Fix any $(q, u) \in V(\Gamma)$. By Lemma 4(1), for every $q' \in V(Q) \setminus \{q\}$, the $N/2$ vertices of $L_{q'}$ with sign equal to $\mathrm{sign}(q, u)$ lie at distance $d_Q(q, q')$, and the $N/2$ vertices of $L_{q'}$ with opposite sign lie at distance $d_Q(q, q') + 1$. Thus the sum of distances from $(q, u)$ to all vertices outside $L_q$ is
   $$\sum_{q' \in V(Q) \setminus \{q\}} \left(\frac{N}{2} d_Q(q, q') + \frac{N}{2}\bigl(d_Q(q, q') + 1\bigr)\right) = N \sum_{q' \in V(Q)} d_Q(q, q') + \frac{N}{2}\bigl(M^{D - 1} - 1\bigr) = S_{\mathrm{ext}},$$
   using $\sum_{q' \in V(Q)} d_Q(q, q') = (D - 1)(M - 1)M^{D - 2}$ (each of the $D - 1$ coordinates differs from $q_j$ in $(M - 1)M^{D - 2}$ vertices of $Q$). Adding the intra-layer distance-sum from Lemma 4(2)–(3) and Lemma 3 ($d_{R(n, k)}(u) = 14n - 4k + 5$) yields (2).
3. Substituting Lemma 2(3) into (2) with $F = \emptyset$ yields (3). $\square$

---

## Section 5: Correctness of the Reduction

**Theorem 6.** *Fix an integer $D \ge 3$, a cubic graph $G$ on even $n \ge 6$ vertices, and an integer $k$ satisfying (1). Let $\Gamma := \widetilde{\Gamma}_D(G, k)$. The following three statements are equivalent:*
1. *$G$ has a dominating set of size at most $k$.*
2. *$\Gamma$ can be made **strongly distance-balanced** (DDR) by adding at most $n + k$ edges.*
3. *$\Gamma$ can be made **distance-balanced** by adding at most $n + k$ edges.*

*Proof.* The implication $(2) \implies (3)$ holds unconditionally because every strongly distance-balanced graph is distance-balanced.

### Proof of $(1) \implies (2)$ (Forward Direction)

Assume $G$ has a dominating set of size at most $k$. Since $k \le n/2 < n = |V(G)|$, adding arbitrary vertices of $V(G)$ if necessary produces a dominating set $U_G \subseteq V(G)$ of exact size $|U_G| = k$. Define the set of $2k + (n - k) = n + k$ edges inside $L_{q_0}$:
$$F^* := \bigl\{\{(q_0, z), (q_0, u)\},\ \{(q_0, z), (q_0, u')\} : u \in U_G\bigr\} \cup \bigl\{\{(q_0, v), (q_0, v')\} : v \in V(G) \setminus U_G\bigr\},$$
and let $F^*_0$ be its projection onto $H^{\mathrm{even}}(G, k)$. Because $z$ has no edges to $X_0$ and $G, G'$ have no edges between $V(G)$ and $V(G')$ in $H^{\mathrm{even}}$, all $n + k$ edges of $F^*_0$ are distinct non-edges of $H^{\mathrm{even}}$.

In $H^{\mathrm{even}} + F^*_0$:
- **Regularity:** $\deg(z)$ increases from $2n + 5 - 2k$ by $2k$ to $2n + 5$; every $x \in X_0$ has its degree increased from $2n + 4$ by $1$ to $2n + 5$; every $w \in W_0$ keeps degree $2n + 5$. Hence $H^{\mathrm{even}} + F^*_0$ is $(2n + 5)$-regular.
- **Diameter $2$:** By Lemma 2(2), every pair other than $\{z, x\}$ ($x \in X_0$) already had distance at most $2$ in $H^{\mathrm{even}}$. For $u \in U_G$, $d_{H^{\mathrm{even}} + F^*_0}(z, u) = d_{H^{\mathrm{even}} + F^*_0}(z, u') = 1$. For $v \in V(G) \setminus U_G$, since $U_G$ dominates $G$, there exists $u \in U_G$ adjacent to $v$ in $G$ (and $u'$ adjacent to $v'$ in $G'$), yielding length-$2$ paths $z - u - v$ and $z - u' - v'$. Since $2n + 5 < N - 1$, $\mathrm{diam}(H^{\mathrm{even}} + F^*_0) = 2$.

Now compute the distance-degree profile of EVERY vertex $(q, u) \in V(\Gamma)$ in $\Gamma + F^*$. For $0 \le r \le D - 1$, let $c_r := \binom{D - 1}{r}(M - 1)^r$ be the number of vertices of $Q$ at Hamming distance $r$ from $q$ (with $c_D := 0$). By Lemma 4:
- Within $L_q$: both $R(n, k)$ (for $q \neq q_0$, Lemma 3) and $H^{\mathrm{even}} + F^*_0$ (for $q = q_0$, above) are $(2n + 5)$-regular of diameter $2$ on $N$ vertices, so every vertex $(q, u)$ has $1$ vertex at distance $0$, $2n + 5$ vertices at distance $1$, and $N - 2n - 6$ vertices at distance $2$ inside $L_q$.
- Outside $L_q$: for every $1 \le r \le D - 1$, there are $c_r \cdot (N/2)$ same-sign vertices at distance $r$ and $c_r \cdot (N/2)$ opposite-sign vertices at distance $r + 1$.

Combining both contributions, every vertex $(q, u) \in V(\Gamma)$ has the **identical** distance-degree vector $(d_0, d_1, \dots, d_D)$ in $\Gamma + F^*$:
$$d_0 = 1, \qquad d_1 = (2n + 5) + c_1 \frac{N}{2}, \qquad d_2 = (N - 2n - 6) + (c_2 + c_1)\frac{N}{2},$$
$$d_r = (c_r + c_{r - 1})\frac{N}{2} \quad (3 \le r \le D - 1), \qquad d_D = c_{D - 1}\frac{N}{2} > 0,$$
and $d_r = 0$ for all $r > D$. Thus $\Gamma + F^*$ is distance-degree regular (strongly distance-balanced) of diameter $D$.

### Proof of $(3) \implies (1)$ (Reverse Direction)

Assume $F \subseteq \binom{V(\Gamma)}{2} \setminus E(\Gamma)$ has $|F| \le n + k$ and $\Gamma + F$ is distance-balanced (self-median).

**Step 1 (Constructing a shielded vertex $w^*$).** Let $P_F := \{q \in V(Q) : L_q \text{ contains an endpoint of } F\}$. Since each edge of $F$ has $2$ endpoints, $|P_F| \le 2|F| \le 2(n + k)$. For each coordinate $j \in \{1, \dots, D - 1\}$, the forbidden coordinate set $\{0\} \cup \{q_j : q \in P_F\} \subseteq \{0, 1, \dots, M - 1\}$ has size at most
$$1 + 2(n + k) = M - 1 < M,$$
so we may pick $q_j^* \in \{0, 1, \dots, M - 1\} \setminus (\{0\} \cup \{q_j : q \in P_F\})$. Set $q^* := (q_1^*, \dots, q_{D - 1}^*) \in V(Q)$ and choose any vertex $w^* \in L_{q^*}^+$.

By construction, $q^* \neq q_0$ (as $q_j^* \neq 0$ for all $j$), and every endpoint $p = (q_p, u_p)$ of $F$ satisfies $q_p \in P_F$, so $q_p$ differs from $q^*$ in all $D - 1$ coordinates: $d_Q(q^*, q_p) = D - 1 \ge 2 > 0$. By Lemma 4(1) (with $F = \emptyset$),
$$d_\Gamma(w^*, p) = d_Q(q^*, q_p) + \mathbf{1}\bigl[\mathrm{sign}(w^*) \neq \mathrm{sign}(p)\bigr] \in \{D - 1, D\}$$
for every endpoint $p$ of $F$. Consequently, for every edge $\{p_1, p_2\} \in F$,
$$\bigl|d_\Gamma(w^*, p_1) - d_\Gamma(w^*, p_2)\bigr| \le 1.$$

**Step 2 (Locking the common distance-sum at $d^*$).** By Lemma 1 (Shield Lemma) and Corollary 5(3) (since $q^* \neq q_0$),
$$d_{\Gamma + F}(w^*) = d_\Gamma(w^*) = d^*.$$
Because $\Gamma + F$ is distance-balanced, every vertex $v \in V(\Gamma)$ must satisfy
$$d_{\Gamma + F}(v) = d^*. \tag{2}$$

**Step 3 (Confining $F$ to $\{q_0\} \times (\{z\} \cup X_0)$).** Let $v \in V(\Gamma)$ be any vertex outside $\{q_0\} \times (\{z\} \cup X_0)$. By Corollary 5(3), $d_\Gamma(v) = d^*$. Suppose for contradiction that some edge $\{v, u\} \in F$ is incident to $v$. Because $F \cap E(\Gamma) = \emptyset$, we have $d_\Gamma(v, u) \ge 2$ while $d_{\Gamma + F}(v, u) = 1 \le d_\Gamma(v, u) - 1$; meanwhile, adding edges never increases any pairwise distance, so $d_{\Gamma + F}(v, y) \le d_\Gamma(v, y)$ for every $y \in V(\Gamma)$. Summing over all $y \in V(\Gamma)$ gives
$$d_{\Gamma + F}(v) \le d_\Gamma(v) - 1 = d^* - 1 < d^*,$$
contradicting (2). Therefore no edge of $F$ is incident to any vertex outside $\{q_0\} \times (\{z\} \cup X_0)$:
$$F \subseteq \binom{\{q_0\} \times (\{z\} \cup X_0)}{2} \subseteq \binom{L_{q_0}}{2}.$$

**Step 4 (Exact distance-sum counting inside $H^{\mathrm{even}}$).** Let $F_0 \subseteq \binom{\{z\} \cup X_0}{2} \setminus E(H^{\mathrm{even}})$ be the projection of $F$ onto $H^{\mathrm{even}} = H^{\mathrm{even}}(G, k)$. By Corollary 5(2) and (2), every vertex $u \in V(H^{\mathrm{even}})$ satisfies $S_{\mathrm{ext}} + d_{H^{\mathrm{even}} + F_0}(u) = d^* = S_{\mathrm{ext}} + (14n - 4k + 5)$, hence $d_{H^{\mathrm{even}} + F_0}(u) = 14n - 4k + 5$. Comparing with Lemma 2(3) gives:
$$d_{H^{\mathrm{even}}}(z) - d_{H^{\mathrm{even}} + F_0}(z) = 2n + 2k, \qquad d_{H^{\mathrm{even}}}(x) - d_{H^{\mathrm{even}} + F_0}(x) = 2 \quad (\forall x \in X_0). \tag{3}$$

Define $U := \{x \in X_0 : \{z, x\} \in F_0\}$ and $Y := X_0 \setminus U$ (so $|U| + |Y| = 2n$). Let $\deg_{F_0}(v)$ denote the number of edges of $F_0$ incident to $v$.

- *Every $x \in X_0$ satisfies $\deg_{F_0}(x) \ge 1$:* If $\deg_{F_0}(x) = 0$, then $N_{H^{\mathrm{even}} + F_0}(x) = N_{H^{\mathrm{even}}}(x)$, so no vertex at distance $2$ from $x$ in $H^{\mathrm{even}}$ can drop to distance $1$, and $z$ (the sole vertex at distance $3$ from $x$ in $H^{\mathrm{even}}$) remains non-adjacent to $x$, so $d_{H^{\mathrm{even}} + F_0}(x, z) \ge 2$. Hence $d_{H^{\mathrm{even}}}(x) - d_{H^{\mathrm{even}} + F_0}(x) \le 1 < 2$, contradicting (3).
- *Lower bound $|U| \ge 2k$:* From $z$, every $b \in B$ is already at distance $1$ in $H^{\mathrm{even}}$ (drop $0$); every $w \in A \cup C$ is at distance $2$ and has no incident edge in $F_0$ (so remains non-adjacent to $z$, drop $0$); every $u \in U$ drops from distance $3$ to distance $1$ (drop $2$); and every $y \in Y$ remains non-adjacent to $z$ in $H^{\mathrm{even}} + F_0$ (so $d_{H^{\mathrm{even}} + F_0}(z, y) \ge 2$, drop at most $1$). Therefore, by (3),
  $$2n + 2k = d_{H^{\mathrm{even}}}(z) - d_{H^{\mathrm{even}} + F_0}(z) \le 2|U| + |Y| = 2|U| + (2n - |U|) = 2n + |U|,$$
  yielding $|U| \ge 2k$.
- *Upper bound $|U| \le 2k$ and structural rigidity:* Exactly $|U|$ edges of $F_0$ connect $z$ to $U$, leaving $|F_0| - |U|$ edges of $F_0$ with both endpoints in $X_0$. Since no vertex of $Y$ is adjacent to $z$ in $F_0$, every edge of $F_0$ incident to a vertex of $Y$ lies among these $|F_0| - |U|$ edges inside $X_0$, each of which contributes at most $2$ to $\sum_{y \in Y} \deg_{F_0}(y)$. Since $\deg_{F_0}(y) \ge 1$ for every $y \in Y$ and $|F_0| = |F| \le n + k$,
  $$2n - |U| = |Y| \le \sum_{y \in Y} \deg_{F_0}(y) \le 2(|F_0| - |U|) \le 2(n + k - |U|) = 2n + 2k - 2|U|,$$
  which rearranges to $|U| \le 2k$.

Combining $|U| \ge 2k$ and $|U| \le 2k$ forces equality throughout:
- $|U| = 2k$, $|Y| = 2n - 2k$, and $|F_0| = n + k$;
- $\sum_{y \in Y} \deg_{F_0}(y) = |Y| = 2(|F_0| - |U|)$, so $\deg_{F_0}(y) = 1$ for every $y \in Y$, and all $n - k$ edges of $F_0$ inside $X_0$ have both endpoints in $Y$ (they form a perfect matching on $Y$, with **no** edges of $F_0$ between $U$ and $Y$).

**Step 5 (Extracting a dominating set of $G$).** Fix any $y \in Y$. Since $\deg_{F_0}(y) = 1$, its unique incident edge $\{y, \tilde{y}\} \in F_0$ connects $y$ to another vertex $\tilde{y} \in Y$ (at distance $2$ from $y$ in $H^{\mathrm{even}}$ because $F_0 \cap E(H^{\mathrm{even}}) = \emptyset$, contributing a distance drop of $1$). Every vertex $v \notin \{y, \tilde{y}, z\}$ is at distance at most $2$ from $y$ in $H^{\mathrm{even}}$ and is not adjacent to $y$ in $F_0$, so its distance from $y$ does not change (drop $0$). By (3), the total drop at $y$ is $2$, which forces $d_{H^{\mathrm{even}} + F_0}(z, y) = 2$.

Let $z - u - y$ be a path of length $2$ in $H^{\mathrm{even}} + F_0$. Because $N_{H^{\mathrm{even}} + F_0}(z) = B \cup U$ and $y \in X_0$ has no neighbor in $B$ in $H^{\mathrm{even}} + F_0$ (no $B$–$X_0$ edges exist in $H^{\mathrm{even}}$, and $F_0$ is disjoint from $B$), we must have $u \in U$. Since $F_0$ has no edges between $U$ and $Y$, the edge $\{u, y\}$ must belong to $E(H^{\mathrm{even}})$, i.e., $\{u, y\} \in E(G \cup G')$.

Thus every $y \in Y$ has a neighbor in $U$ in $G \cup G'$, so $U$ is a dominating set of $G \cup G'$ of size $2k$. Because $G$ and $G'$ are vertex-disjoint copies of $G$, the sets $U_1 := U \cap V(G)$ and $U_2 := U \cap V(G')$ dominate $G$ and $G'$, respectively, with $|U_1| + |U_2| = 2k$. Hence $\min(|U_1|, |U_2|) \le k$, so $G$ admits a dominating set of size at most $k$. $\square$

### Proof of the Main Theorem

For any fixed constant integer $D \ge 3$:
- Both `DBEA` and `STRONG-DBEA` restricted to graphs of diameter $D$ belong to NP (Preliminaries).
- Given any instance $(G, k)$ of `Dom3`, handle the boundary cases ($n = 4$, $k \le 1$, or $k > n/2$) in $O(1)$ time using the fixed diameter-$D$ instances $(C_{2D}, 0)$ (YES) and $(P_{D+1}, 0)$ (NO), and for even $n \ge 6$ and $2 \le k \le n/2$ output $(\widetilde{\Gamma}_D(G, k), n + k)$.
- By Corollary 5(1), $\widetilde{\Gamma}_D(G, k)$ is a connected graph of exact diameter $D$; by Section 4, it is constructed in $O(n^{D + 2})$ time (polynomial in $n$ for fixed constant $D$); and by Theorem 6, $(G, k)$ is a YES-instance of `Dom3` if and only if $(\widetilde{\Gamma}_D(G, k), n + k)$ is a YES-instance of `DBEA` if and only if it is a YES-instance of `STRONG-DBEA`.

Therefore both `DBEA` and `STRONG-DBEA` are NP-complete on connected graphs of fixed constant diameter $D$, for every integer $D \ge 3$. $\square$

---

## Computational Verification Summary

The pure-integer script [verify.py](verify.py) independently checks:
1. **Core $H^{\mathrm{even}}(G, k)$ (Suite 1):** Exact order $N$, simplicity, degrees, all-pairs BFS distances ($d(z, x) = 3$ for $x \in X_0$, all other distances $\le 2$), same-sign distance $\le 2$, and exact distance-sums on five cubic graphs — $K_{3,3}$ ($n = 6$, $k \in \{2, 3\}$), triangular prism $K_3 \square K_2$ ($n = 6$, $k \in \{2, 3\}$), cube $Q_3$ ($n = 8$, $k \in \{2, 3, 4\}$), disconnected $K_4 \uplus K_4$ ($n = 8$, $k \in \{2, 3, 4\}$), and the Petersen graph ($n = 10$, $k \in \{2, 3, 4, 5\}$) — plus forward addition $H^{\mathrm{even}} + F^*$ confirming $(2n + 5)$-regularity and diameter $2$ on YES-instances.
2. **Circulant $R(n, k)$ (Suite 2):** Exact $(2n + 5)$-regularity, diameter $2$ via BFS from $0$, exact distance-sum $14n - 4k + 5$, and cross-parity neighbors for every even $n \in \{6, 8, 10, 12, 14, 16\}$ and every $2 \le k \le n/2$.
3. **Full Sign-Split Hamming Blow-Up $\widetilde{\Gamma}_D(G, k)$ (Suite 3):** Exact all-pairs BFS on explicit graphs for $D = 3$ ($M = 3$, $K_{3,3}$, $450$ vertices), $D = 4$ ($M = 2$, $K_{3,3}$ on $400$ vertices, $Q_3$ on $528$ vertices, $K_4 \uplus K_4$ on $528$ vertices), and $D = 5$ ($M = 2$, $K_{3,3}$ on $800$ vertices), verifying exact diameter $D$, every pairwise distance in Lemma 4, exact $d^*$ and distance-sum profile in Corollary 5, and exact DDR profile $(d_0, \dots, d_D)$ of $\widetilde{\Gamma}_D + F^*$.
4. **Shield Lemma & Petersen NO-Instance (Suite 4):** Explicit BFS verification of Lemma 1 on $\widetilde{\Gamma}_4(K_{3,3}, 2)$ ($M = 3$, $1{,}350$ vertices) with an adversarial diameter-$4$ cross-layer chord showing $d_{\Gamma + F}(w^*, v) = d_\Gamma(w^*, v)$ for all $1{,}350$ vertices $v$; exhaustive check on the Petersen graph $P$ ($n = 10, k = 2$) confirming no $2$-set dominates $P$ and none of the $\binom{20}{4} = 4{,}845$ subsets $U \subseteq V(P \cup P')$ of size $4$ dominates $P \cup P'$; plus diameter-$D$ checks for the boundary gadgets $C_{2D}$ and $P_{D+1}$ for $D \in \{3, 4, 5, 6\}$.
5. **Pure-Integer AST Self-Audit (Suite 5):** Verifies zero floating-point, division, exponentiation, or dynamic-execution constructs anywhere in [verify.py](verify.py).

## Scope and Non-Claims

- Proves NP-completeness of `DBEA` and `STRONG-DBEA` for every fixed constant integer diameter $D \ge 3$, resolving Section 4, Bullet 1 (p. 9) of Cabello and Lukšič (*E-JC* **18**, 2011, #P49).
- Diameter $0$ ($K_1$) and diameter $1$ ($K_n$, $n \ge 2$) are trivially already strongly distance-balanced; diameter $2$ is in $\mathrm{P}$ by Theorem 2.2 of Cabello and Lukšič.
- Does not claim polynomial reduction size when $D$ is part of the input (size is $\Theta(n^D)$ for fixed constant $D$), and does not address Section 4 Bullets 2–4 (trees, FPT in $k$, or edge-deletion / edge-editing variants).
- Not formalized in a proof assistant and not external peer review.
