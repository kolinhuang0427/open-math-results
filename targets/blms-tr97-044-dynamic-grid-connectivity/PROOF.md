# Proof: Closing the Dynamic Width-$m$ Grid Graph Connectivity Gap (`ECCC TR97-044` / `BRICS RS-97-25`, §9 Bullet 3)

## 1. Exact Target Statement and Main Theorem

### Primary Source Statement (Verbatim)

From David A. Mix Barrington, Chi-Jen Lu, Peter Bro Miltersen, and Sven Skyum, *"Searching Constant Width Mazes Captures the $\mathrm{AC}^0$ Hierarchy"*, `ECCC TR97-044` / `BRICS RS-97-25` (September 1997; *STACS 1998*), §1 (pp. 3–4), §7 (p. 15), and §9 (*Discussion and open problems*, pp. 18–19, third bullet):

> *"A similar gap occurs in our understanding of the dynamic grid graph connectivity problem, if the width of the graph is non-constant. If the width is a free parameter $m$, with the restriction $2 \le m \le n$, the following is known: Eppstein et al [6] construct a data structure with a time bound of $O(\log n)$ per operation and Eppstein [5] shows a lower bound of $\Omega(\log m / \log\log m)$. This lower bound is improved by Husfeldt and Rauhe [8] to $\Omega(m)$, provided $m \le \log n / \log\log n$. As we pointed out, our upper bound is $2^{2^{O(m)}} \log\log n$. This improves the general bound only for $m \ll \log\log\log n$. From Beame and Fich [3] follows a lower bound of $\Omega(\log\log n / \log\log\log n)$, provided $m \ge 2$. Combining everything, we get an upper bound of $O(\min(\log n, 2^{2^{O(m)}} \log\log n))$ and a lower bound of $\Omega(\min(m, \log n / \log\log n) + \log\log n / \log\log\log n)$ with a big gap to close."*

### Exact Problem Definition (`TR97-044` §1 & §7)

- **Grid graph:** For integers $2 \le m \le n$, an $n \times m$ grid graph is an undirected graph $G = (V_{n,m}, E)$ with fixed vertex set $V_{n,m} = \{1, \dots, n\} \times \{1, \dots, m\}$ and edge set $E \subseteq E_{n,m}$, where
  $$E_{n,m} = \big\{\{(a, b), (c, d)\} \subseteq V_{n,m} : |a - c| + |b - d| = 1\big\}.$$
  Here $n$ is the length (number of columns) and $m$ is the width (number of rows).
- **Dynamic grid graph connectivity:** On a unit-cost word RAM with word size $w = \Theta(\log n)$ (specifically $w \ge \lceil \log_2(nm) \rceil \ge \lceil \log_2 n \rceil$, using only standard instructions: addition, subtraction, bitwise AND/OR/XOR, bit-shifts, comparisons, and indirect array access), maintain $G$ under:
  1. `insert(e)`: insert $e \in E_{n,m}$ into $E$;
  2. `delete(e)`: delete $e \in E_{n,m}$ from $E$;
  3. `connected(s, t)`: decide whether $s, t \in V_{n,m}$ lie in the same connected component of $G$.

---

### Main Theorem

> **Theorem 1 (Deterministic Worst-Case Dynamic Width-$m$ Grid Graph Connectivity).**
> For all integers $2 \le m \le n$, dynamic connectivity on an $n \times m$ grid graph can be maintained on a unit-cost word RAM with word size $w = \Theta(\log n)$ using $O(nm)$ words of space and $O(nm)$ deterministic preprocessing time, supporting every edge insertion, edge deletion, and connectivity query in deterministic worst-case time
> $$T(n, m) \;=\; O\!\left(\min\!\left(\log n,\; \frac{\log n}{\log\!\left(2 + \frac{\log n}{m}\right)},\; m \log\log n\right)\right).$$

**Impact on the 1997 `TR97-044` §9 Gap:**
1. **Double-exponential collapse to linear in $m$:** The doubly-exponential bound $2^{2^{O(m)}} \log\log n$ of Barrington–Lu–Miltersen–Skyum (1997) is replaced by **$O(m \log\log n)$** deterministic worst-case time per operation for all $m \le \frac{1}{32}\log_2 n$ (and $O(m(\log\log n + m))$ unconditionally without lookup tables, Corollary 5.4).
2. **Sublogarithmic connectivity for all $m = o(\log n)$:** The term $O\!\left(\frac{\log n}{\log(2 + (\log n)/m)}\right)$ beats Eppstein et al.'s $O(\log n)$ bound for **every** $m = o(\log n)$, expanding the sublogarithmic width regime from $m \ll \log\log\log n$ all the way to $m = o(\log n)$.
3. **Uniform $O(\log\log n)$-factor tightness across the entire range $2 \le m \le n$:** Let $L(n, m) = \min(m, \log n / \log\log n) + \log\log n / \log\log\log n$ be the cell-probe lower bound cited in `TR97-044` §9.
   - If $2 \le m \le \frac{\log n}{\log\log n}$: $T(n, m) \le O(m \log\log n)$ while $L(n, m) \ge \max(m, \log\log n / \log\log\log n)$, so
     $$\frac{T(n, m)}{L(n, m)} \;\le\; O\!\left(\min\!\big(m \log\log\log n,\; \log\log n\big)\right) \;=\; O(\log\log n).$$
   - If $\frac{\log n}{\log\log n} < m \le n$: $T(n, m) \le O\!\left(\frac{\log n}{\log(2 + (\log n)/m)}\right) \le O(\log n)$ while $L(n, m) \ge \frac{\log n}{\log\log n}$, so
     $$\frac{T(n, m)}{L(n, m)} \;\le\; O\!\left(\frac{\log\log n}{\log(2 + (\log n)/m)}\right) \;=\; O(\log\log n)$$
     (and at the critical width $m = \Theta(\frac{\log n}{\log\log n})$, the ratio is $O(\frac{\log\log n}{\log\log\log n})$).
   Thus the multiplicative gap between upper and lower bounds is collapsed from $2^{2^{O(m)}}$ to at most **$O(\log\log n)$ uniformly over all $2 \le m \le n$**.

**Overview of the Three Complementary Data Structures:**
For $n < 2^{64}$ the problem size is $O(1)$ and Algorithm C already gives $O(\log n) = O(1)$; for $n \ge 2^{64}$ let $m_0(n) = \lfloor \frac{1}{32}\log_2 n \rfloor \ge 2$.
- **Algorithm A (§5, $2 \le m \le m_0(n)$):** Exploits the exact algebraic structure of the planar partition monoid $G_m = NC_{2m}$ — specifically that its $\mathcal{J}$-order is a **total order of length only $m + 1$** ($J_m > J_{m-1} > \cdots > J_0$) in which every $J_r$ is a **planar rectangular band with zero** — combined with a **Contiguous-Chunk Localization invariant ($L = 6$)** that completely eliminates the exponential $c^m$ update cascade of generic $\mathcal{J}$-class induction (`FMS97` / `AJP21`), together with non-branching range queries and deterministic $O(n)$-space van Emde Boas trees. Achieves deterministic worst-case **$O(m \log\log n)$** per update and query.
- **Algorithm B (§6, $2 \le m \le m_0(n)$):** A word-packed $B$-ary segment tree over $G_m$ with $B = 2^{\lfloor \log_2 \lfloor \frac{\log_2 n}{16 m} \rfloor \rfloor} \ge 2$ and $o(n)$-size lookup tables, achieving deterministic worst-case **$O\!\left(\frac{\log n}{\log(2 + (\log n)/m)}\right)$** per update and query in $O(n)$ words of space.
- **Algorithm C (§7, $m > m_0(n)$):** Primal-dual minimum spanning tree maintenance on the fixed planar grid $G_0$ and its dual $G_0^*$ using deterministic worst-case $O(\log n)$ top trees (Eppstein et al. 1992; Alstrup–Holm–de Lichtenberg–Thorup 2005), achieving deterministic worst-case **$O(\log n)$** per update and query with $O(nm)$ deterministic preprocessing.

Selecting whichever of Algorithm A, B, or C has the smaller worst-case time bound for the given $(n, m)$ immediately proves Theorem 1.

---

## 2. Slice Reduction and Exact Algebraic Structure of $G_m = NC_{2m}$

### 2.1 Boundary-Glued Slice Decomposition

Let $V_{2,m} = L \cup R$ where $L = \{(1, y) : 1 \le y \le m\}$ and $R = \{(2, y) : 1 \le y \le m\}$. Following `TR97-044` §6, let $M_m$ be the monoid of equivalence relations on $V_{2,m}$ with composition $x \circ y$ defined by identifying $R$ of $x$ with $L$ of $y$ on a middle column $M = \{(\frac{3}{2}, y) : 1 \le y \le m\}$, taking the transitive closure on $L \cup M \cup R$, and restricting to $L \cup R$. The identity element $1_m \in M_m$ has equivalence classes $\{(1, y), (2, y)\}$ for $1 \le y \le m$. The **width-$m$ blob monoid** $G_m \subseteq M_m$ is the submonoid generated by the connectivity equivalence relations of grid graphs on $V_{2,m}$.

For an $n \times m$ grid graph $G = (V_{n,m}, E)$, define $n$ slices $a_1, \dots, a_n \in G_m$:
- For $1 \le i \le n - 1$, $a_i$ is the connectivity equivalence relation on $V_{2,m}$ of the $2 \times m$ grid graph whose edges are:
  - the vertical edges $\{(1, y), (1, y + 1)\}$ corresponding to $\{(i, y), (i, y + 1)\} \in E$ ($1 \le y \le m - 1$), and
  - the horizontal edges $\{(1, y), (2, y)\}$ corresponding to $\{(i, y), (i + 1, y)\} \in E$ ($1 \le y \le m$).
  (No vertical edges are placed on $R$ in $a_i$.)
- For $i = n$, $a_n$ is the connectivity equivalence relation of the $2 \times m$ grid graph with vertical edges on $L$ matching column $n$ of $G$, and all $m$ horizontal edges $\{(1, y), (2, y)\}$ ($1 \le y \le m$) present.

For any $x \in M_m$, let $\lambda_{\mathrm{part}}(x)$ denote the restriction of $x$ to $L$ and $\rho_{\mathrm{part}}(x)$ denote the restriction of $x$ to $R$.

**Lemma 2.1 (Exact Slice Reduction).**
1. Each edge $e \in E_{n,m}$ appears in exactly one slice $a_i$ ($i = a$ for vertical edge $\{(a, y), (a, y + 1)\}$ or horizontal edge $\{(a, y), (a + 1, y)\}$). Moreover, each slice $a_i$ is uniquely determined by a $(2m - 1)$-bit edge mask (with bits $m-1, \dots, 2m-2$ fixed to $1$ for $i = n$).
2. For any two vertices $s = (x_1, y_1)$ and $t = (x_2, y_2)$ in $V_{n,m}$ with $1 \le x_1 \le x_2 \le n$, let
   $$A = a_1 \circ \cdots \circ a_{x_1 - 1}, \qquad B = a_{x_1} \circ \cdots \circ a_{x_2 - 1}, \qquad C = a_{x_2} \circ \cdots \circ a_n$$
   (with an empty product equal to $1_m$). Form the graph $H(A, B, C)$ on vertex set $L \cup R$ ($2m$ vertices) whose edge set is the union of cliques (or spanning forests) for $\rho_{\mathrm{part}}(A)$ on $L$, $B$ on $L \cup R$, and $\lambda_{\mathrm{part}}(C)$ on $R$. Then $s$ and $t$ are connected in $G$ if and only if $(1, y_1) \in L$ and $(2, y_2) \in R$ are connected in $H(A, B, C)$.

*Proof.*
(1) is immediate by construction: every vertical edge of column $i$ lies solely in $a_i$, and every horizontal edge between columns $i$ and $i + 1$ lies solely in $a_i$.
(2) Consider the augmented grid $G^+$ obtained by adding a dummy column $n + 1$ joined to column $n$ by the $m$ edges $\{(n, y), (n + 1, y)\}$; clearly connectivity in $G^+$ on $V_{n,m}$ coincides with connectivity in $G$. Partition the edge set of $G^+$ into three edge-disjoint subgraphs:
- $G_A$ on columns $\{1, \dots, x_1\}$ (all edges of $a_1, \dots, a_{x_1 - 1}$; empty if $x_1 = 1$),
- $G_B$ on columns $\{x_1, \dots, x_2\}$ (all edges of $a_{x_1}, \dots, a_{x_2 - 1}$; edgeless if $x_1 = x_2$),
- $G_C$ on columns $\{x_2, \dots, n + 1\}$ (all edges of $a_{x_2}, \dots, a_n$).

By associativity of transitive-closure restriction, the restriction of connectivity in $G_A$ to its right boundary (column $x_1$) is $\rho_{\mathrm{part}}(A)$ (even when $x_1 = 1$, where $A = 1_m$ has discrete $\rho_{\mathrm{part}}(1_m)$); the restriction of connectivity in $G_C$ to its left boundary (column $x_2$) is $\lambda_{\mathrm{part}}(C)$.
- If $x_1 < x_2$, the restriction of connectivity in $G_B$ to columns $x_1$ and $x_2$ is $B$. Since $G_A$ interacts with $G_B \cup G_C$ only at column $x_1$, and $G_C$ interacts with $G_A \cup G_B$ only at column $x_2$, replacing $G_A$, $G_B$, $G_C$ by their boundary connectivity relations $\rho_{\mathrm{part}}(A)$, $B$, $\lambda_{\mathrm{part}}(C)$ preserves connectivity between every pair of vertices in columns $x_1 \cup x_2$.
- If $x_1 = x_2$, then $B = 1_m$ places edges $\{(1, y), (2, y)\}$ identifying $(1, y) \in L$ with $(2, y) \in R$ for all $1 \le y \le m$, so $H(A, 1_m, C)$ collapses to $\rho_{\mathrm{part}}(A) \vee \lambda_{\mathrm{part}}(C)$ on column $x_1$, which is precisely the connectivity of $G_A \cup G_C = G^+$ restricted to column $x_1$. $\blacksquare$

---

### 2.2 Non-Crossing Partitions and the Canonical Dyck Bijection

Order the $2m$ boundary vertices of $V_{2,m}$ counter-clockwise around the rectangle $[1, 2] \times [1, m]$ as the cyclic sequence
$$\pi_{\mathrm{cyc}} = \big(v_0, v_1, \dots, v_{2m-1}\big) := \big((1,1), (1,2), \dots, (1,m),\; (2,m), (2,m-1), \dots, (2,1)\big).$$
A partition $\pi$ of $\{0, 1, \dots, N - 1\}$ is **non-crossing** ($\pi \in NC_N$) if there do not exist four indices $0 \le a < b < c < d \le N - 1$ with $a \sim_\pi c$, $b \sim_\pi d$, and $a \not\sim_\pi b$.

**Lemma 2.2 (Non-Crossing Characterization and Canonical $O(N)$-Time Dyck Bijection).**
1. Every element of $G_m$ belongs to $NC_{2m}$ (under the boundary indexing $\pi_{\mathrm{cyc}}$), and $NC_{2m}$ is closed under $\circ$ (in fact $G_m = NC_{2m}$, the planar partition monoid, by `TR97-044` Lemma 7; Theorem 1 requires only $G_m \subseteq NC_{2m}$).
2. Let $D_N \subseteq \{0, 1\}^{2N}$ be the set of balanced Dyck words of $N$ pairs ($0 =$ `(`, $1 =$ `)`). Define $W : NC_N \to \{0, 1\}^{2N}$ as follows: for $\pi \in NC_N$, let $\ell(i) = \min(B(i))$ be the smallest index in the block $B(i)$ of $\pi$ containing $i$, and for each block minimum $a$ ($\ell(a) = a$), let $u(a) = |B(a)|$. Reading $i = 0, 1, \dots, N - 1$ in order, emit $u(i)$ zeros whenever $\ell(i) = i$, followed by a single one.
   Then $W$ is a bijection from $NC_N$ onto $D_N$, computable together with its inverse $W^{-1}$ in $O(N)$ time. Consequently,
   $$|G_m| \le |NC_{2m}| = |D_{2m}| = C_{2m} = \frac{1}{2m+1}\binom{4m}{2m} < 2^{4m},$$
   and every element of $NC_{2m}$ (resp. $NC_m$) is canonically encoded as a $4m$-bit (resp. $2m$-bit) integer.

*Proof.*
(1) Every grid graph on $V_{2,m}$ is embedded planarly in the closed disk $[1, 2] \times [1, m]$ with all $2m$ vertices on the boundary in cyclic order $\pi_{\mathrm{cyc}}$. Conversely, any $\pi \in NC_{2m}$ can be realized as the boundary connectivity of a planar graph drawn inside $[1, 2] \times [1, m]$ (connect consecutive vertices of each block along a non-crossing spanning tree inside the disk). When two planar graphs in $[1, 2] \times [1, m]$ and $[2, 3] \times [1, m]$ are glued along $\{2\} \times [1, m]$, the union is a planar graph in $[1, 3] \times [1, m]$ with boundary $L \cup R$ in cyclic order $\pi_{\mathrm{cyc}}$. By the Jordan Curve Theorem, two disjoint connected subgraphs of a planar graph in a disk cannot alternate along its boundary, so $x \circ y \in NC_{2m}$. Hence $G_m \subseteq NC_{2m}$ and $(NC_{2m}, \circ)$ is a monoid. Furthermore, `TR97-044` Lemma 7 proves $|G_m| = C_{2m} = |NC_{2m}|$ (with $|NC_{2m}| = C_{2m}$ proved in (2) below), whence $G_m = NC_{2m}$; note that Theorem 1 itself relies only on the inclusion $G_m \subseteq NC_{2m}$ and closure of $NC_{2m}$ under $\circ$.

(2) Consider the linear-time **stack decoder** on a binary string $w \in \{0, 1\}^{2N}$: scan bits left-to-right, counting each maximal run of consecutive `0`s; upon reading the $i$-th `1` ($i = 0, \dots, N-1$), if $u > 0$ consecutive `0`s immediately preceded it, push $u$ copies of label $i$ onto a stack; then pop one label from the stack and assign it to $\hat{\ell}(i)$.

We first show that on $w = W(\pi)$ for $\pi \in NC_N$, the stack decoder never underflows, ends empty, and recovers $\hat{\ell}(i) = \ell(i)$ for all $i$. We maintain by induction on $i$ the invariant that immediately before processing the $i$-th `1` (and its preceding run of `0`s), the stack contains, for each block $B$ of $\pi$ with $\min(B) < i$ and $r_B = |B \cap \{i, \dots, N-1\}| > 0$, exactly $r_B$ copies of $\min(B)$, arranged in strictly increasing order of label from bottom to top.
- Base ($i = 0$): the stack is empty; invariant holds vacuously.
- Step $i$:
  - If $\ell(i) = i$, then $W(\pi)$ emits $u(i) \ge 1$ zeros before the $i$-th `1`. The decoder pushes $u(i)$ copies of $i$ (strictly larger than every label currently on the stack) and immediately pops one copy, setting $\hat{\ell}(i) = i = \ell(i)$ and leaving $u(i) - 1 = |B(i) \cap \{i+1, \dots, N-1\}|$ copies on top.
  - If $\ell(i) = a < i$, no `0`s precede the $i$-th `1`. We claim $a$ must be the top element of the stack. Indeed, suppose some label $a' > a$ sits above $a$ on the stack. Then $a < a' < i$, and by the inductive invariant $a'$ has a remaining occurrence $d \ge i$; since $i \in B(a) \ne B(a')$, we have $d > i$. Thus $a < a' < i < d$ with $a, i \in B(a)$ and $a', d \in B(a')$, contradicting $\pi \in NC_N$. Hence $a$ is on top of the stack; popping yields $\hat{\ell}(i) = a = \ell(i)$ and decrements the count of $a$ by $1$.

Thus $W(\pi)$ has $N$ zeros, $N$ ones, and non-negative prefix balance at every step, so $W(\pi) \in D_N$, and $W^{-1}(W(\pi)) = \pi$ (injectivity).

For surjectivity, take any $w \in D_N$ and run the stack decoder to obtain labels $\hat{\ell}(0), \dots, \hat{\ell}(N-1)$. Because $w$ is balanced, the stack never underflows and finishes empty, each pushed label $a$ is pushed $u(a)$ times right before step $a$ (so $\hat{\ell}(a) = a$ is the minimum of its block), and $W(\hat{\pi}) = w$. Suppose for contradiction $\hat{\pi}$ has a crossing $a < b < c < d$ with $\hat{\ell}(a) = \hat{\ell}(c) = \alpha$ and $\hat{\ell}(b) = \hat{\ell}(d) = \beta \ne \alpha$. Then $\alpha \le a < b$ and $\beta \le b$.
- If $\beta < \alpha$, then $\alpha$ was pushed strictly after $\beta$ (at step $\alpha \in (\beta, a]$) and still had a copy on the stack at step $b$ (since it is popped at $c > b$). Since $\alpha$ lies strictly above $\beta$ on the LIFO stack, $\beta$ cannot be popped at step $b$, a contradiction.
- If $\alpha < \beta$, then $\beta$ was pushed strictly after $\alpha$ (at step $\beta \in (\alpha, b]$) and still had a copy on the stack at step $c$ (since it is popped at $d > c$). Since $\beta$ lies strictly above $\alpha$, $\alpha$ cannot be popped at step $c$, a contradiction.

Thus $\hat{\pi} \in NC_N$. Finally, $|D_N| = C_N = \frac{1}{N+1}\binom{2N}{N} < 2^{2N}$ (since $\binom{2N}{N} < \sum_{j=0}^{2N}\binom{2N}{j} = 2^{2N}$ for $N \ge 1$). $\blacksquare$

---

### 2.3 Propagating Rank and the Planar Rectangular-Band Theorem

For $x \in NC_{2m}$, call an equivalence class (block) $B$ of $x$ **traversing** if $B \cap L \ne \emptyset$ and $B \cap R \ne \emptyset$, **left-only** if $B \subseteq L$, and **right-only** if $B \subseteq R$. Define the **propagating rank** of $x$ to be
$$\operatorname{rank}(x) := \big|\{B \in x : B \cap L \ne \emptyset \text{ and } B \cap R \ne \emptyset\}\big| \in \{0, 1, \dots, m\}.$$
For $0 \le r \le m$, define the rank stratum and rank ideal:
$$J_r := \{x \in NC_{2m} : \operatorname{rank}(x) = r\}, \qquad S_r := \{x \in NC_{2m} : \operatorname{rank}(x) \le r\} = \bigcup_{j=0}^r J_j.$$

For $x \in J_r$, define its **left-profile** $\lambda(x)$ as the pair $(\lambda_{\mathrm{part}}(x), \mathcal{L}(x))$ consisting of the partition of $L$ induced by $x$ together with the subset $\mathcal{L}(x)$ of blocks of $\lambda_{\mathrm{part}}(x)$ belonging to traversing blocks of $x$; symmetrically define its **right-profile** $\rho(x) = (\rho_{\mathrm{part}}(x), \mathcal{R}(x))$.

**Lemma 2.3 (Rank Monotonicity and Linear Ordering of Traversing Blocks).**
1. For all $x, y \in NC_{2m}$, $\operatorname{rank}(x \circ y) \le \min(\operatorname{rank}(x), \operatorname{rank}(y))$.
2. For any $x \in J_r$, the $r$ traversing blocks $B_1, \dots, B_r$ of $x$ can be uniquely ordered so that, identifying $(1, y) \in L$ and $(2, y) \in R$ with their row indices $y \in \{1, \dots, m\}$,
   $$\max(B_1 \cap L) < \min(B_2 \cap L) \le \max(B_2 \cap L) < \cdots < \min(B_r \cap L)$$
   and simultaneously
   $$\max(B_1 \cap R) < \min(B_2 \cap R) \le \max(B_2 \cap R) < \cdots < \min(B_r \cap R).$$
   In particular, $x \in J_r$ is uniquely determined by the pair $(\lambda(x), \rho(x))$, because the $i$-th traversing left-block $L_i(x) = B_i \cap L$ must be paired with the $i$-th traversing right-block $R_i(x) = B_i \cap R$ for every $1 \le i \le r$.

*Proof.*
(1) In the glued graph $H$ on $L \cup M \cup R$ defining $x \circ y$, any path from $L$ to $R$ must traverse at least one traversing block of $x$ (connecting $L$ to $M$) and at least one traversing block of $y$ (connecting $M$ to $R$). Since distinct traversing blocks of $x \circ y$ come from disjoint connected components of $H$, they contain pairwise disjoint traversing blocks of $x$ and pairwise disjoint traversing blocks of $y$, giving $\operatorname{rank}(x \circ y) \le \min(\operatorname{rank}(x), \operatorname{rank}(y))$.

(2) Let $B \ne B'$ be two traversing blocks of $x \in J_r$, with $\min(B \cap L) < \min(B' \cap L)$. Suppose $\max(B \cap L) > \min(B' \cap L)$. Choose $y_1 = \min(B \cap L)$, $y_2 = \min(B' \cap L)$, $y_3 = \max(B \cap L)$, and any $y_4 \in B' \cap R$. In the counter-clockwise cyclic order $\pi_{\mathrm{cyc}}$ (where $L$ runs $1 \to m$ and $R$ follows $m \to 1$), these four boundary vertices appear in the strictly alternating order $(1, y_1) < (1, y_2) < (1, y_3) < (2, y_4)$ with the first and third in $B$ and the second and fourth in $B'$, contradicting $x \in NC_{2m}$. Hence $\max(B \cap L) < \min(B' \cap L)$. By symmetry on $R$, either $\max(B \cap R) < \min(B' \cap R)$ or $\max(B' \cap R) < \min(B \cap R)$. In the latter case, pick $a \in B \cap L$, $b \in B' \cap L$ ($a < b$), $c \in B \cap R$, $d \in B' \cap R$ ($d < c$). Because $R$ is traversed from $m$ down to $1$ in $\pi_{\mathrm{cyc}}$, the cyclic order of these four points is $(1, a) < (1, b) < (2, c) < (2, d)$, again alternating $B, B', B, B'$ and contradicting $x \in NC_{2m}$. Hence $\max(B \cap R) < \min(B' \cap R)$. Ordering $B_1, \dots, B_r$ by increasing $\min(B_i \cap L)$ establishes both inequalities simultaneously. $\blacksquare$

**Definition (Planar Gluing $\operatorname{glue}(x, y)$).**
For any $x, y \in J_r$ (same rank $r \in \{0, \dots, m\}$), let $L_1(x), \dots, L_r(x)$ be the $r$ traversing left-blocks of $x$ in top-to-bottom order, and $R_1(y), \dots, R_r(y)$ be the $r$ traversing right-blocks of $y$ in top-to-bottom order. Define $\operatorname{glue}(x, y) \in J_r$ to be the partition on $L \cup R$ whose blocks are:
- all left-only blocks of $x$,
- all right-only blocks of $y$, and
- the $r$ merged traversing blocks $L_i(x) \cup R_i(y)$ for $1 \le i \le r$.

(Clearly $\operatorname{glue}(x, y) \in NC_{2m} \cap J_r$, with $\lambda(\operatorname{glue}(x, y)) = \lambda(x)$ and $\rho(\operatorname{glue}(x, y)) = \rho(y)$; when $r = 0$, $\operatorname{glue}(x, y)$ simply puts $\lambda_{\mathrm{part}}(x)$ on $L$ and $\rho_{\mathrm{part}}(y)$ on $R$.)

**Lemma 2.4 (Planar Rank-Preservation / Rectangular-Band Theorem).**
Fix any $0 \le r \le m$.
1. For any $x, y \in J_r$, the rank $\operatorname{rank}(x \circ y)$ depends exclusively on $\rho(x)$ and $\lambda(y)$: specifically, it equals the number of equivalence classes of the join $\rho_{\mathrm{part}}(x) \vee \lambda_{\mathrm{part}}(y)$ on $M$ that intersect both $\bigcup_{i=1}^r R_i(x)$ and $\bigcup_{j=1}^r L_j(y)$.
2. For any $x, y \in J_r$, if $\operatorname{rank}(x \circ y) = r$, then
   $$x \circ y \;=\; \operatorname{glue}(x, y).$$
   In particular, for $r = 0$, $x \circ y = \operatorname{glue}(x, y)$ holds for all $x, y \in J_0$.
3. For any sequence $x_1, x_2, \dots, x_t \in J_r$ ($t \ge 1$) such that $\operatorname{rank}(x_i \circ x_{i+1}) = r$ for every $1 \le i \le t - 1$,
   $$x_1 \circ x_2 \circ \cdots \circ x_t \;=\; \operatorname{glue}(x_1, x_t) \;\in\; J_r.$$

*Proof.*
(1) Form the glued graph $H$ on $L \cup M \cup R$ from $x$ (on $L \cup M$) and $y$ (on $M \cup R$). A connected component $K$ of $H$ touches both $L$ and $R$ if and only if $K \cap M$ is non-empty, contains some vertex of $M$ attached to $L$ via $x$ (i.e., in $\bigcup_{i=1}^r R_i(x)$), and contains some vertex of $M$ attached to $R$ via $y$ (i.e., in $\bigcup_{j=1}^r L_j(y)$). Moreover, because left-only blocks of $x$ and right-only blocks of $y$ do not touch $M$, the restriction of connected components of $H$ to $M$ is precisely the join $\rho_{\mathrm{part}}(x) \vee \lambda_{\mathrm{part}}(y)$ (two vertices of $M$ connected via $L$ in $x$ already lie in the same block of $\rho_{\mathrm{part}}(x)$, and two vertices of $M$ connected via $R$ in $y$ already lie in the same block of $\lambda_{\mathrm{part}}(y)$). Thus $\operatorname{rank}(x \circ y)$ equals the stated count, depending solely on $\rho(x)$ and $\lambda(y)$.

(2) Suppose $x, y \in J_r$ and $\operatorname{rank}(x \circ y) = r$. Every left-only block of $x$ is disjoint from $M$, hence remains an isolated left-only block of $x \circ y$; symmetrically every right-only block of $y$ remains an isolated right-only block of $x \circ y$. Now consider the $r$ left-traversing blocks $L_1(x), \dots, L_r(x)$ of $x$. Every traversing block of $x \circ y$ intersects $L$ in a non-empty union of one or more of $\{L_1(x), \dots, L_r(x)\}$. Since there are $r$ traversing blocks in $x \circ y$ and only $r$ sets $L_1(x), \dots, L_r(x)$, by the pigeonhole principle no two distinct $L_i(x), L_{i'}(x)$ can merge in $x \circ y$, and every $L_i(x)$ must belong to a traversing block of $x \circ y$. Hence $\lambda(x \circ y) = \lambda(x)$. Symmetrically, $\rho(x \circ y) = \rho(y)$. Since $x \circ y \in NC_{2m} \cap J_r$, Lemma 2.3(2) implies $x \circ y$ is uniquely determined by $(\lambda(x), \rho(y))$, i.e., $x \circ y = \operatorname{glue}(x, y)$.

(3) Induction on $t \ge 1$. For $t = 1$, $\operatorname{glue}(x_1, x_1) = x_1$. For $t = 2$, this is (2). For $t \ge 3$, let $z = x_1 \circ \cdots \circ x_{t-1}$. By the induction hypothesis, $z = \operatorname{glue}(x_1, x_{t-1}) \in J_r$, so $\lambda(z) = \lambda(x_1)$ and $\rho(z) = \rho(x_{t-1})$. By (1), since $\rho(z) = \rho(x_{t-1})$, we have
$$\operatorname{rank}(z \circ x_t) \;=\; \operatorname{rank}(x_{t-1} \circ x_t) \;=\; r.$$
Applying (2) to $z$ and $x_t$ yields $z \circ x_t = \operatorname{glue}(z, x_t) = (\lambda(z), \rho(x_t)) = (\lambda(x_1), \rho(x_t)) = \operatorname{glue}(x_1, x_t) \in J_r$. $\blacksquare$

*(Algebraic remark: $J_m >_{\mathcal{J}} J_{m-1} >_{\mathcal{J}} \cdots >_{\mathcal{J}} J_0$ are in fact the exact $m + 1$ $\mathcal{J}$-classes of $NC_{2m}$. Indeed, if $x \in J_s$ and $y \in J_r$ with $s \le r$, picking representatives $p_i \in L_i(y)$ and $q_i \in R_i(y)$ for $1 \le i \le s$, defining $a \in NC_{2m}$ to keep the left-only blocks of $x$ and join $L_i(x)$ to $p_i$ (leaving all other right ports singletons), and defining $b \in NC_{2m}$ to keep the right-only blocks of $x$ and join $q_i$ to $R_i(x)$ (leaving all other left ports singletons), yields $a \circ y \circ b = x$. Thus $G_m$ has only $m + 1$ $\mathcal{J}$-classes, each an aperiodic Rees matrix semigroup with trivial structuring group, rather than the $2^{O(m)}$ generic upper bound used by `BLMS97`/`FMS97`.)*

---

## 3. Word-RAM Lookup Tables and Exact Bit Budget ($m \le \frac{1}{32}\log_2 n$)

Throughout Sections 3, 5, and 6, assume $n \ge 2^{64}$ (so $L := \lfloor \log_2 n \rfloor \ge 64$) and $2 \le m \le \lfloor L / 32 \rfloor$. Every element $x \in NC_{2m}$ is represented by its $4m$-bit Dyck code $W(x) \in \{0, \dots, 2^{4m} - 1\}$ (Lemma 2.2), and every one-sided partition $\alpha \in NC_m$ by its $2m$-bit Dyck code $W(\alpha) \in \{0, \dots, 2^{2m} - 1\}$.

**Lemma 3.1 (Bit Budget and $o(n)$ Lookup Tables).**
For all $n \ge 2^{64}$ and $2 \le m \le \lfloor \frac{1}{32}\log_2 n \rfloor$, define $B := 2^{\lfloor \log_2 \lfloor \frac{\log_2 n}{16 m} \rfloor \rfloor}$. Then:
1. $B \ge 2$, $4m \le \frac{1}{8}\log_2 n$, $8m \le \frac{1}{4}\log_2 n$, $4mB \le \frac{1}{4}\log_2 n$, and $8m + 2\lceil \log_2 m \rceil \le \frac{1}{2}\log_2 n$.
2. On a unit-cost word RAM with word size $w \ge \lceil \log_2 n \rceil$, the following lookup tables occupy $O(\sqrt{n}) = o(n)$ words of space, can be precomputed deterministically in $O(m^2 n^{1/4} + \sqrt{n}) = o(n)$ time, and answer each query in $O(1)$ worst-case time:
   - `RANK[x]` ($4m$-bit index): returns $\operatorname{rank}(x) \in \{0, \dots, m\}$.
   - `RHO[x]` and `LAM[x]` ($4m$-bit index): return the $2m$-bit Dyck codes $W(\rho_{\mathrm{part}}(x))$ and $W(\lambda_{\mathrm{part}}(x))$.
   - `SLICE[mask]` ($(2m-1)$-bit index): returns the $4m$-bit Dyck code of the $2 \times m$ slice with edge mask `mask`.
   - `MUL[(x << 4m) | y]` ($8m$-bit index): returns $W(x \circ y)$.
   - `GLUE_LR[(x << 4m) | y]` ($8m$-bit index): for $x, y \in J_r$ (same rank), returns $W(\operatorname{glue}(x, y))$.
   - `PROD_B[packed]` ($4mB$-bit index, packing $B$ codes $g_0, \dots, g_{B-1} \in NC_{2m}$ at bit offsets $4mj$): returns $W(g_0 \circ g_1 \circ \cdots \circ g_{B-1})$.
   - `CONN[idx]` ($(8m + 2\lceil \log_2 m \rceil)$-bit index packing $W(\rho_{\mathrm{part}}(A))$, $W(B)$, $W(\lambda_{\mathrm{part}}(C))$, $y_1 - 1$, $y_2 - 1$): returns $1$ iff $(1, y_1)$ and $(2, y_2)$ are connected in $H(A, B, C)$ (Lemma 2.1).

*Proof.*
(1) Let $x = \log_2 n \ge 64$. Since $m \le x / 32$, we have $\frac{x}{16m} \ge 2$, hence $B \ge 2$ and $B \le \frac{x}{16m}$, giving $4mB \le x / 4$, $4m \le x / 8$, and $8m \le x / 4$. Moreover, $m \le x/32$ implies $\lceil \log_2 m \rceil \le \log_2(x/32) + 1 = \log_2 x - 4$. Define $g(x) = \frac{x}{4} - (2\log_2 x - 8)$. At $x = 64$, $g(64) = 16 - (12 - 8) = 12 > 0$, and for all $x \ge 64$, $g'(x) = \frac{1}{4} - \frac{2}{x \ln 2} \ge \frac{1}{4} - \frac{2}{64 \cdot 0.69} > 0$. Thus $2\lceil \log_2 m \rceil \le 2\log_2 x - 8 < \frac{x}{4}$, so $8m + 2\lceil \log_2 m \rceil \le \frac{x}{2}$.

(2) Every index bit-length is at most $\frac{1}{2}\log_2 n < w$, so every table has size at most $2^{\frac{1}{2}\log_2 n} = \sqrt{n}$ words. We enumerate all $C_{2m} < 2^{4m} \le n^{1/8}$ valid Dyck codes $D_{2m}$ (and $C_m < 2^{2m} \le n^{1/16}$ codes $D_m$) by standard backtracking in $O(m \cdot 2^{4m})$ time and decode each in $O(m)$ time (Lemma 2.2).
- `RANK`, `RHO`, `LAM`: $O(m)$ per valid code $\implies O(m \cdot n^{1/8})$ time.
- `SLICE`: $2^{2m-1}$ masks, each solved by $2m$-vertex BFS in $O(m)$ time $\implies O(m \cdot n^{1/16})$ time.
- `MUL` and `GLUE_LR`: $C_{2m}^2 < 2^{8m} \le n^{1/4}$ valid pairs, each computed in $O(m)$ time by $3m$-vertex BFS (for `MUL`) or linear top-to-bottom scan (for `GLUE_LR`) $\implies O(m \cdot n^{1/4})$ time.
- `PROD_B`: computed by $B$-level recursion over valid tuples $(g_0, \dots, g_{B-1}) \in D_{2m}^B$, carrying the running packed key and running product via $O(1)$ `MUL` lookups; total recursive nodes $= \sum_{j=0}^B C_{2m}^j \le 2 C_{2m}^B < 2 \cdot 2^{4mB} \le 2 n^{1/4}$ time.
- `CONN`: iterate over all valid triples $(\rho, B, \lambda) \in D_m \times D_{2m} \times D_m$ ($C_m^2 C_{2m} < 2^{8m} \le n^{1/4}$ triples); for each triple, compute connected components of the $2m$-vertex graph $H$ in $O(m)$ time and fill all $m^2$ entries $(y_1, y_2) \in \{1, \dots, m\}^2$ in $O(m^2)$ time $\implies O(m^2 \cdot n^{1/4})$ time.
Unused table entries (for invalid Dyck bit-patterns) are never queried; even allocating/zeroing the arrays takes $O(\sqrt{n}) = o(n)$ time. $\blacksquare$

---

## 4. Deterministic Linear-Space van Emde Boas Trees

Let $U = 2^b$ with $b = \lceil \log_2(n + 2) \rceil$ (so $n + 1 < U < 4n$). A **van Emde Boas tree** `VEB(b)` maintains a dynamic subset $X \subseteq \{0, 1, \dots, 2^b - 1\}$ supporting `insert(x)`, `delete(x)`, and `pred_le(x)` ($= \max\{y \in X : y \le x\}$, or $-1$ if none).

For $b = 1$, `VEB(1)` stores only two integers `mn`, `mx` $\in \{-1, 0, 1\}$. For $b \ge 2$, let $h = \lfloor b / 2 \rfloor$ and $\ell = \lceil b / 2 \rceil$ (so $h + \ell = b$ and $1 \le h \le \ell$). Every key $x \in [0, 2^b - 1]$ splits via bit operations into $\mathrm{hi}(x) = x \gg \ell \in [0, 2^h - 1]$ and $\mathrm{lo}(x) = x \mathbin{\&} (2^\ell - 1) \in [0, 2^\ell - 1]$. `VEB(b)` stores:
- `mn` (the minimum element of $X$, **not** stored recursively in any cluster) and `mx` (the maximum element of $X$, stored both in `mx` and in its cluster if $|X| \ge 2$),
- `summary`: a `VEB(h)` storing $\{c \in [0, 2^h - 1] : \mathrm{cluster}[c] \text{ is non-empty}\}$,
- `cluster[0..2^h - 1]`: an array of $2^h$ structures `VEB(l)`.

The standard operations are:
- **`insert(x)`:** If empty, set `mn = mx = x` and return. If $x \in \{\mathrm{mn}, \mathrm{mx}\}$, return. If $x < \mathrm{mn}$, swap $x \leftrightarrow \mathrm{mn}$. If $b > 1$, let $c = \mathrm{cluster}[\mathrm{hi}(x)]$; if $c$ is empty, call `summary.insert(hi(x))` and set `c.mn = c.mx = lo(x)` in $O(1)$; otherwise call `c.insert(lo(x))`. Finally, if $x > \mathrm{mx}$, set `mx = x`.
- **`delete(x)`:** (Assumes $x \in X$.) If `mn == mx`, set `mn = mx = -1` and return. If $b = 1$, set `mn = mx = 1 - x` and return. If $x = \mathrm{mn}$, let $c_0 = \mathrm{summary.mn}$, replace $x \leftarrow (c_0 \ll \ell) \mid \mathrm{cluster}[c_0].\mathrm{mn}$, and set `mn = x`. Now let $c = \mathrm{cluster}[\mathrm{hi}(x)]$. If $c.\mathrm{mn} = c.\mathrm{mx}$ (so $c$ contains only $\mathrm{lo}(x)$), set $c.\mathrm{mn} = c.\mathrm{mx} = -1$ in $O(1)$ and call `summary.delete(hi(x))`; if also $x = \mathrm{mx}$, update `mx` from `summary.mx` in $O(1)$ (or set `mx = mn` if `summary` is empty). Otherwise ($c$ contains at least two elements), call `c.delete(lo(x))`, and if $x = \mathrm{mx}$, set `mx = (hi(x) << l) | c.mx`.
- **`pred_le(x)`:** If empty or $x < \mathrm{mn}$, return $-1$. If $x \ge \mathrm{mx}$, return `mx`. If $b = 1$, return $0$. Let $c = \mathrm{cluster}[\mathrm{hi}(x)]$. If $c$ is non-empty and $\mathrm{lo}(x) \ge c.\mathrm{mn}$, return $(\mathrm{hi}(x) \ll \ell) \mid c.\mathrm{pred\_le}(\mathrm{lo}(x))$. Otherwise let $p = \mathrm{summary.pred\_le}(\mathrm{hi}(x) - 1)$; if $p = -1$, return `mn`, else return $(p \ll \ell) \mid \mathrm{cluster}[p].\mathrm{mx}$.

**Lemma 4.1 (Exact Space, Linear Bottom-Up Build, and Worst-Case Time of `VEB(b)`).**
1. Define $W(1) = 1$ and $W(b) = 2^h + W(h) + 2^h W(\ell)$ for $b \ge 2$ ($h = \lfloor b/2 \rfloor$, $\ell = \lceil b/2 \rceil$). Then for every integer $b \ge 1$,
   $$W(b) \;=\; 2^{b + 1} - 3.$$
   Consequently, `VEB(b)` uses $O(2^b) = O(n)$ words of space and can be initialized bottom-up from any bit-array `present[0..2^b - 1]` in $O(2^b) = O(n)$ deterministic worst-case time.
2. Each call to `insert`, `delete`, or `pred_le` makes at most one recursive call per node, for at most $\lceil \log_2 b \rceil + 1$ total node visits, running in deterministic worst-case time $O(\log b) = O(\log\log n)$ using only bit-shifts, bitmasks, comparisons, and array accesses.

*Proof.*
(1) Base $b = 1$: $2^2 - 3 = 1 = W(1)$. For $b \ge 2$, by the induction hypothesis $W(h) = 2^{h+1} - 3$ and $W(\ell) = 2^{\ell+1} - 3$, so
$$W(b) \;=\; 2^h + (2^{h+1} - 3) + 2^h (2^{\ell+1} - 3) \;=\; 3 \cdot 2^h - 3 + 2^{h + \ell + 1} - 3 \cdot 2^h \;=\; 2^{b + 1} - 3.$$
Since each node of `VEB(b)` stores $O(1)$ scalar fields plus an array of $2^h$ pointers (when $b \ge 2$), the total word count is $O(W(b)) = O(2^b) = O(n)$. For true bottom-up initialization from `present[0..2^b - 1]`: if $b = 1$, read the two bits directly in $O(1)$ time to set `mn` and `mx`. For $b \ge 2$: first recursively build all $2^h$ clusters `cluster[hi]` on their full length-$2^\ell$ slices; next scan the $2^h$ clusters in $O(2^h)$ time to find the first non-empty cluster `hi_0` (with `cluster[hi_0].mn != -1`)—if none exists, set `mn = mx = -1`, recursively initialize `summary` on an all-zero length-$2^h$ array, and return; otherwise set `mn = (hi_0 << l) | cluster[hi_0].mn` and remove that minimum from its cluster via `cluster[hi_0].delete(cluster[hi_0].mn)` (whose recursion depth is at most $\lceil \log_2 \ell \rceil + 1$ by part (2) below, proved independently of initialization; since $h = \lfloor b/2 \rfloor \ge 1$ and $\ell = \lceil b/2 \rceil \le h + 1$, we have $\lceil \log_2 \ell \rceil + 1 \le 2^h$, so this deletion takes $O(\log \ell) = O(2^h)$ time); finally scan the $2^h$ clusters in $O(2^h)$ time to set `summary_present[hi] = (cluster[hi].mn != -1)` and record the last non-empty cluster `hi_last`, recursively build `summary` from `summary_present`, and set `mx = (hi_last << l) | cluster[hi_last].mx` (or `mx = mn` if no cluster remains non-empty). Per-node local work outside the recursive builds is therefore genuinely $O(2^h)$, so total build time satisfies $T_{\mathrm{build}}(1) = O(1)$ and $T_{\mathrm{build}}(b) = O(2^h) + T_{\mathrm{build}}(h) + 2^h T_{\mathrm{build}}(\ell) = O(W(b)) = O(2^b) = O(n)$.

(2) In all three operations (`insert`, `delete`, and `pred_le`), each node performs $O(1)$ bit-shifts, bitmasks, and field updates and issues **at most one** recursive call — either to `summary` (parameter $h = \lfloor b/2 \rfloor \le \lceil b/2 \rceil$) or to a single cluster `cluster[hi(x)]` (parameter $\ell = \lceil b/2 \rceil$). Defining $D(1) = 1$ and $D(b) = 1 + D(\lceil b/2 \rceil)$ for $b \ge 2$, induction on $k \ge 0$ shows $b \le 2^k \implies D(b) \le k + 1$, whence $D(b) \le \lceil \log_2 b \rceil + 1 = O(\log b) = O(\log\log n)$. $\blacksquare$

---

## 5. Algorithm A: $\mathcal{J}$-Class Contiguous-Chunk vEB Decomposition ($O(m \log\log n)$)

We now construct a deterministic dynamic range-product data structure for a sequence $(a_1, \dots, a_n) \in NC_{2m}^n$ supporting single-element updates and arbitrary range queries `range_prod(L, R)` $= a_L \circ a_{L+1} \circ \cdots \circ a_R$. Combined with Lemma 2.1 and Lemma 3.1, this solves dynamic width-$m$ grid graph connectivity in deterministic worst-case time $O(m \log\log n)$ for all $2 \le m \le \lfloor \frac{1}{32}\log_2 n \rfloor$.

### 5.1 Data Structure Layout and Structural Invariants

The structure consists of $m + 1$ levels indexed by rank $r = m, m - 1, \dots, 0$. Every item at every level is keyed by an integer in $\{1, \dots, n\}$ (the leftmost original slice index covered by that item), stored in direct-indexed arrays of length $n + 1$ per level (total $O(nm)$ words, zero dynamic allocation).

- **Level $r$ sequence $T_r$ ($0 \le r \le m$):** A doubly-linked list (stored via arrays `T_val[r][k]`, `T_prev[r][k]`, `T_next[r][k]`, and endpoints `T_head[r]`, `T_tail[r]`) of key-value pairs $(k, v)$ in strictly increasing key order. At level $r = m$, $T_m$ always has exact key set $\{1, 2, \dots, n\}$ with `T_val[m][i]` $= a_i$.
- **Compressed run sequence $T'_r$ ($1 \le r \le m$):** A doubly-linked list (`Tp_val[r][k]`, `Tp_end[r][k]`, `Tp_is_Jr[r][k]`, `Tp_prev[r][k]`, `Tp_next[r][k]`, `Tp_group[r][k]`, endpoints `Tp_head[r]`, `Tp_tail[r]`, and exact count `Tp_count[r]`), together with a van Emde Boas tree `V[r]` (`VEB(b)` with $b = \lceil \log_2(n + 2) \rceil$) holding the exact key set $\mathrm{keys}(T'_r) \subseteq \{1, \dots, n\}$.
- **2–3 grouping ($1 \le r \le m$):** For each key $g \in \mathrm{keys}(T_{r-1})$, an array `G_members[r][g]` storing the 2 or 3 consecutive keys of $T'_r$ belonging to group $g$.

We maintain four structural invariants for every level $r \in \{0, \dots, m\}$:
- **(I1) Rank invariant:** Every $(k, v) \in T_r$ satisfies $\operatorname{rank}(v) \le r$.
- **(I2) Maximal $J_r$-run invariant ($r \ge 1$):** Partition $T_r$ greedily left-to-right into maximal contiguous runs $[k_1, \dots, k_t]$ such that either:
  - $t = 1$ and $\operatorname{rank}(T_r[k_1]) < r$ (`Tp_is_Jr = False`), or
  - every $T_r[k_j] \in J_r$ and $\operatorname{rank}(T_r[k_j] \circ T_r[k_{j+1}]) = r$ for all $1 \le j < t$ (`Tp_is_Jr = True`).
  Each maximal run $[k_1, \dots, k_t]$ is stored in $T'_r$ at key $k_1$, with `Tp_end[r][k_1]` $= k_t$ and `Tp_val[r][k_1]` $= T_r[k_1] \circ \cdots \circ T_r[k_t]$ (which equals $\operatorname{glue}(T_r[k_1], T_r[k_t]) \in J_r$ when `Tp_is_Jr` is `True`, by Lemma 2.4(3)). The tree `V[r]` stores $\mathrm{keys}(T'_r)$.
- **(I3) Pair-collapsing invariant ($r \ge 1$):** For any two adjacent elements $e_1, e_2$ in $T'_r$, $\operatorname{rank}(e_1 \circ e_2) \le r - 1$.
  *(Proof from (I1)–(I2): If either $e_1$ or $e_2$ has rank $< r$, Lemma 2.3(1) gives $\operatorname{rank}(e_1 \circ e_2) \le r - 1$. Otherwise both are consecutive maximal $J_r$-runs $[a_1, \dots, b_1]$ and $[a_2, \dots, b_2]$ in $T_r$ with $a_2 = \mathrm{next}_{T_r}(b_1)$. By Lemma 2.4(3), $\rho(e_1) = \rho(T_r[b_1])$ and $\lambda(e_2) = \lambda(T_r[a_2])$, so by Lemma 2.4(1), $\operatorname{rank}(e_1 \circ e_2) = \operatorname{rank}(T_r[b_1] \circ T_r[a_2]) < r$ by maximality of the runs.)*
- **(I4) 2–3 grouping invariant ($r \ge 1$):**
  - If `Tp_count[r]` $\le 1$, then $T_{r-1}$ is empty and `Tp_group[r][k] = 0` for any $k \in T'_r$.
  - If `Tp_count[r]` $\ge 2$, then $T'_r$ is partitioned into contiguous groups of size $2$ or $3$; each group with member keys $(m_0, \dots, m_{s-1})$ ($s \in \{2, 3\}$) is stored in $T_{r-1}$ at key $g = m_0$ with value $T'_r[m_0] \circ \cdots \circ T'_r[m_{s-1}]$ (which has rank $\le r - 1$ by (I3) and Lemma 2.3(1)!), `G_members[r][g]` $= (m_0, \dots, m_{s-1})$, and `Tp_group[r][m_j]` $= g$ for each $0 \le j < s$.

**Remark on 2–3 partitioning:** Every integer $M \ge 2$ can be partitioned into $\lceil M / 3 \rceil$ groups of sizes in $\{2, 3\}$ by taking groups of size $3$ until the remaining length is $0$, $2$, or $4$ (splitting $4 = 2 + 2$).

---

### 5.2 Updates: The Contiguous-Chunk Localization Theorem ($L = 6$)

A **contiguous-chunk update** at level $r$ is specified by `(old_keys, new_items, x_left, x_right)`:
- `old_keys` is a contiguous list of $u_r$ existing keys in $T_r$ (possibly empty), flanked immediately on the left by `x_left` ($0$ if none) and immediately on the right by `x_right` ($0$ if none);
- `new_items` is a list of $v_r$ pairs $(k, v)$ with strictly increasing keys strictly between `x_left` and `x_right` (respecting `0` as $-\infty / +\infty$) and $\operatorname{rank}(v) \le r$.

A single edge toggle in slice $i \in \{1, \dots, n\}$ recomputes $a_i = \mathrm{SLICE}[\text{mask}_i]$ in $O(1)$ time and invokes `update_level(m, [i], [(i, a_i)], i - 1, i + 1 if i < n else 0)` (having $u_m = v_m = 1 \le 6$).

**Procedure `update_level(r, old_keys, new_items, x_left, x_right)`:**
If $u_r = v_r = 0$, return. If $r = 0$, set `T_val[0][k] = v` for $(k, v) \in \mathrm{new\_items}$, splice `new_items` between `x_left` and `x_right` in $T_0$, and return. Otherwise ($r \ge 1$):

1. **Phase 1a (Locate affected runs in $T'_r$ before mutating $T_r$):**
   Define `first_touch` as `x_left` if $\ne 0$, else `old_keys[0]` if non-empty, else `x_right`; define `last_touch` as `x_right` if $\ne 0$, else `old_keys[-1]` if non-empty, else `x_left`.
   - If `first_touch == 0` (old $T_r$ was empty), set `old_runs = []`, `a_L = b_R = run_prev = run_next = 0`.
   - Otherwise, compute `r_start = V[r].pred_le(first_touch)` and `r_end = V[r].pred_le(last_touch)`, and follow `Tp_next[r]` from `r_start` to `r_end` to collect `old_runs`. Record `a_L = r_start`, `b_R = Tp_end[r][r_end]`, `run_prev = Tp_prev[r][r_start]`, `run_next = Tp_next[r][r_end]`.

2. **Phase 1b (Mutate $T_r$):**
   Write `T_val[r][k] = v` for $(k, v) \in \mathrm{new\_items}$ and splice their keys between `x_left` and `x_right` in $T_r$'s doubly-linked list.

3. **Phase 1c (Construct `new_runs`):**
   Build a short list `pieces` of tuples `(start, end, val, is_Jr)`:
   - If `x_left != 0`: if `RANK[T_val[r][x_left]] == r`, append `(a_L, x_left, vL, True)` where `vL = T_val[r][a_L]` if `a_L == x_left` else `GLUE_LR[T_val[r][a_L]][T_val[r][x_left]]`; else append `(x_left, x_left, T_val[r][x_left], False)`.
   - For each $(k, v) \in \mathrm{new\_items}$: append `(k, k, v, RANK[v] == r)`.
   - If `x_right != 0`: if `RANK[T_val[r][x_right]] == r`, append `(x_right, b_R, vR, True)` where `vR = T_val[r][x_right]` if `x_right == b_R` else `GLUE_LR[T_val[r][x_right]][T_val[r][b_R]]`; else append `(x_right, x_right, T_val[r][x_right], False)`.
   Scan `pieces` left-to-right into `new_runs`: whenever the current last run `(s0, e0, v0, True)` and the next piece `(s, e, v, True)` satisfy `RANK[MUL[v0][v]] == r`, merge them into `(s0, e, GLUE_LR[v0][v], True)`; otherwise append `(s, e, v, is_Jr)`.

4. **Phase 2 (Locate affected groups in $T_{r-1}$, mutate $T'_r$ and `V[r]`, and recurse):**
   Let `old_count = Tp_count[r]` and `new_count = old_count - len(old_runs) + len(new_runs)`.
   - **Case A (`old_count <= 1`):** Delete `old_runs` from `V[r]`, insert `new_runs` into `V[r]` and splice into $T'_r$, set `Tp_count[r] = new_count`. If `new_count <= 1`, return; else collect all `new_count` keys of $T'_r$, partition into 2–3 groups `new_groups`, and call `update_level(r - 1, [], new_groups, 0, 0)`.
   - **Case B (`old_count >= 2` and `new_count <= 1`):** Collect all current group keys of $T_{r-1}$ into `old_groups` (clearing their `G_members`). Apply the `old_runs` $\to$ `new_runs` update to $T'_r$ and `V[r]` (setting `Tp_group[r]` $= 0$). Call `update_level(r - 1, old_groups, [], 0, 0)`.
   - **Case C (`old_count >= 2` and `new_count >= 2`):** Since old $T_r$ is non-empty, `old_runs` is non-empty. Let `g_first = Tp_group[r][old_runs[0]]` and `g_last = Tp_group[r][old_runs[-1]]`; follow `T_next[r-1]` from `g_first` to `g_last` to collect `old_groups`. Collect `left_rem` $= \{k \in \mathrm{G\_members}[r][g_{\mathrm{first}}] : k < \mathrm{old\_runs}[0]\}$ and `right_rem` $= \{k \in \mathrm{G\_members}[r][g_{\mathrm{last}}] : k > \mathrm{old\_runs}[-1]\}$.
     - If $| \mathrm{left\_rem} | + | \mathrm{new\_runs} | + | \mathrm{right\_rem} | = 1$: since `new_count >= 2`, at least one neighbor group `g_p = T_prev[r-1][g_first]` or `g_n = T_next[r-1][g_last]` exists; absorb one such neighbor group into `old_groups` and prepend/append its members to `left_rem`/`right_rem`.
     - Record `g_left = T_prev[r-1][old_groups[0]]` and `g_right = T_next[r-1][old_groups[-1]]`, and clear `G_members[r][g]` for $g \in \mathrm{old\_groups}$.
     - Delete `old_runs` from `V[r]`, insert `new_runs` into `V[r]` and splice into $T'_r$, set `Tp_count[r] = new_count`.
     - Form $W = \mathrm{left\_rem} + \mathrm{keys}(\mathrm{new\_runs}) + \mathrm{right\_rem}$, partition $W$ into $\lceil |W| / 3 \rceil$ groups of sizes in $\{2, 3\}$ (or $0$ groups if $|W| = 0$) to obtain `new_groups` (updating `G_members[r]` and `Tp_group[r]`), and call `update_level(r - 1, old_groups, new_groups, g_left, g_right)`.

**Lemma 5.1 (Contiguous-Chunk Localization Theorem, $L = 6$).**
Suppose invariants (I1)–(I4) hold before `update_level(r, old_keys, new_items, x_left, x_right)`, with $u_r = |\mathrm{old\_keys}| \le 6$ and $v_r = |\mathrm{new\_items}| \le 6$. Then:
1. Phase 1 restores (I1)–(I3) at level $r$, with $|\mathrm{old\_runs}| \le u_r + 2 \le 8$ and $|\mathrm{new\_runs}| \le v_r + 2 \le 8$.
2. Phase 2 restores (I4) at level $r$ and issues at most one recursive call at level $r - 1$ whose contiguous-chunk sizes satisfy
   $$u_{r-1} \le 6 \qquad \text{and} \qquad v_{r-1} \le 4 \le 6.$$
3. The local work at level $r$ (excluding the recursive call) consists of at most $18$ operations on `V[r]` (at most $2$ `pred_le`, $8$ `delete`, $8$ `insert`) and $O(1)$ table lookups and pointer operations.

*Proof.*
(1) Every run in `old_runs` contains at least one key in $\{x_{\mathrm{left}}\} \cup \mathrm{old\_keys} \cup \{x_{\mathrm{right}}\}$, so $|\mathrm{old\_runs}| \le u_r + 2 \le 8$. Every run strictly before `a_L` or strictly after `b_R` in old $T'_r$ consists exclusively of untouched elements of $T_r$.
If `x_left != 0` and $\operatorname{rank}(T_r[x_{\mathrm{left}}]) = r$, then `a_L` is the start of the old $J_r$-run containing `x_left`; all elements in $[a_L, x_{\mathrm{left}}]$ are untouched, so every adjacent pair in $[a_L, x_{\mathrm{left}}]$ still has product in $J_r$, and by Lemma 2.4(3) their product equals `vL` $= \operatorname{glue}(T_r[a_L], T_r[x_{\mathrm{left}}])$ (or $T_r[a_L]$ if $a_L = x_{\mathrm{left}}$). If $\operatorname{rank}(T_r[x_{\mathrm{left}}]) < r$, then `x_left` was a singleton run, so $a_L = x_{\mathrm{left}}$. Symmetrically, when `x_right != 0`, $[x_{\mathrm{right}}, b_R]$ is either an intact $J_r$-subrun with product `vR` or a singleton $x_{\mathrm{right}} = b_R$.
Moreover, when `x_left != 0`, neither `a_L` nor its left neighbor in $T_r$ (the end of `run_prev`, if any) changed, so the pre-existing break before `a_L` persists; when `x_left == 0`, `run_prev == 0`. Symmetrically, no merge can cross the boundary after `b_R` into `run_next`. By Lemma 2.4(1,3), greedy left-to-right merging of `pieces` (of length $\le v_r + 2 \le 8$) therefore produces the exact maximal $J_r$-runs covering $[a_L, b_R]$, with $|\mathrm{new\_runs}| \le v_r + 2 \le 8$. This restores (I2) and hence (I3).

(2) We verify $u_{r-1} \le 6$ and $v_{r-1} \le 4$ in all three cases of Phase 2:
- **Case A (`old_count <= 1`):** If `new_count <= 1`, no recursive call is made. If `new_count >= 2`, then `new_count` $\le 1 + |\mathrm{new\_runs}| \le 9$, so $u_{r-1} = 0$ and $v_{r-1} = \lceil \mathrm{new\_count} / 3 \rceil \le 3 \le 4$.
- **Case B (`old_count >= 2`, `new_count <= 1`):** Since `new_count` $= \mathrm{old\_count} - |\mathrm{old\_runs}| + |\mathrm{new\_runs}| \le 1$ and $|\mathrm{old\_runs}| \le 8$, we have `old_count` $\le 9$. Every group in old $T_{r-1}$ has size $\ge 2$, so $u_{r-1} \le \lfloor 9 / 2 \rfloor = 4 \le 6$ and $v_{r-1} = 0$.
- **Case C (`old_count >= 2`, `new_count >= 2`):** Because old $T_r$ is non-empty, `first_touch != 0`, so $|\mathrm{old\_runs}| \ge 1$. Let $k$ be the number of old groups overlapping `old_runs` before possible neighbor absorption. If $k \ge 2$, then `g_first` and `g_last` each contain at least $1$ element of `old_runs` and each of the $k - 2$ interior groups lies completely inside `old_runs` and has size $\ge 2$, giving $2(k - 2) + 2 \le |\mathrm{old\_runs}| \le 8$, hence $k \le 5$. Also, since `g_first` and `g_last` each have size $\le 3$ and contain at least $1$ element of `old_runs`, we have $|\mathrm{left\_rem}| \le 2$ and $|\mathrm{right\_rem}| \le 2$ (and if $k = 1$, $|\mathrm{left\_rem}| + |\mathrm{right\_rem}| \le 2$).
  - If $|\mathrm{left\_rem}| + |\mathrm{new\_runs}| + |\mathrm{right\_rem}| = 0$: no absorption occurs, $u_{r-1} = k \le 5 \le 6$, and $v_{r-1} = 0$.
  - If $|\mathrm{left\_rem}| + |\mathrm{new\_runs}| + |\mathrm{right\_rem}| = 1$: absorbing one adjacent group (which must exist since `new_count >= 2`) gives $u_{r-1} = k + 1 \le 6$ and $|W| \in \{3, 4\}$, hence $v_{r-1} \le 2 \le 4$.
  - If $|\mathrm{left\_rem}| + |\mathrm{new\_runs}| + |\mathrm{right\_rem}| \ge 2$: no absorption occurs, $u_{r-1} = k \le 5 \le 6$, and $|W| \le 2 + 8 + 2 = 12$, so $v_{r-1} = \lceil |W| / 3 \rceil \le 4$.

In every case the replaced groups form a single contiguous interval in $T_{r-1}$ flanked by `g_left` and `g_right`, each new group has size in $\{2, 3\}$ and rank $\le r - 1$ by (I3), and `new_groups` has strictly increasing keys strictly between `g_left` and `g_right`.

(3) Phase 1a makes at most $2$ `pred_le` calls on `V[r]`; Phase 2 makes $|\mathrm{old\_runs}| \le 8$ `delete` calls and $|\mathrm{new\_runs}| \le 8$ `insert` calls on `V[r]`, for at most $18$ vEB operations and $O(1)$ table lookups and list operations. $\blacksquare$

---

### 5.3 Non-Branching Range Queries

To compute `range_prod(L, R)` for $1 \le L \le R \le n$ (returning $1_m$ if $L > R$), invoke `range_eval(m, L, R)`.

**Procedure `range_eval(r, p, q)`** (precondition: $p, q \in \mathrm{keys}(T_r)$ with $p \le q$):
1. **Base case ($r = 0$):** If $p = q$, return `T_val[0][p]`; else return `GLUE_LR[T_val[0][p]][T_val[0][q]]`.
2. **Recursive step ($r \ge 1$):**
   Compute `a1 = V[r].pred_le(p)` and `a2 = V[r].pred_le(q)`.
   - If `a1 == a2`: if $p = q$, return `T_val[r][p]`; else return `GLUE_LR[T_val[r][p]][T_val[r][q]]`.
   - Otherwise (`a1 < a2`): let `b1 = Tp_end[r][a1]`. Set
     $$P_{\mathrm{left}} = \begin{cases} T_r[p] & \text{if } p = b_1, \\ \operatorname{glue}(T_r[p], T_r[b_1]) & \text{if } p < b_1, \end{cases} \qquad P_{\mathrm{right}} = \begin{cases} T_r[q] & \text{if } a_2 = q, \\ \operatorname{glue}(T_r[a_2], T_r[q]) & \text{if } a_2 < q. \end{cases}$$
     Let `u = Tp_next[r][a1]` and `v = Tp_prev[r][a2]`.
     - If $u = 0$ or $v = 0$ or $u > v$ (runs `a1` and `a2` are adjacent in $T'_r$), return `MUL[P_left][P_right]`.
     - Otherwise ($u \le v$, so `Tp_count[r]` $\ge 3$ and every element of $T'_r$ belongs to a 2–3 group in $T_{r-1}$): let `g1 = Tp_group[r][u]` and `g2 = Tp_group[r][v]`.
       - If `g1 == g2`: multiply the at most $3$ elements of $T'_r$ from $u$ to $v$ to get $M$, and return $P_{\mathrm{left}} \circ M \circ P_{\mathrm{right}}$.
       - If `g1 < g2`: multiply the suffix of `G_members[r][g1]` starting at $u$ ($\le 3$ elements) to get $Q_{\mathrm{left}}$, and multiply the prefix of `G_members[r][g2]` ending at $v$ ($\le 3$ elements) to get $Q_{\mathrm{right}}$. Let `p_next = T_next[r-1][g1]` and `q_prev = T_prev[r-1][g2]`. If `p_next == 0` or `q_prev == 0` or `p_next > q_prev`, return $P_{\mathrm{left}} \circ Q_{\mathrm{left}} \circ Q_{\mathrm{right}} \circ P_{\mathrm{right}}$; otherwise compute $M = \mathrm{range\_eval}(r - 1, p_{\mathrm{next}}, q_{\mathrm{prev}})$ and return $P_{\mathrm{left}} \circ Q_{\mathrm{left}} \circ M \circ Q_{\mathrm{right}} \circ P_{\mathrm{right}}$.

**Lemma 5.2 (Correctness and Non-Branching Complexity of `range_eval`).**
Under invariants (I1)–(I4), `range_eval(r, p, q)` returns the exact product of all elements of $T_r$ with keys in $[p, q]$, makes at most $2$ `pred_le` queries on `V[r]` and $O(1)$ table/pointer operations at each level $r \ge 1$, and makes at most **one** recursive call to level $r - 1$.

*Proof.*
By induction on $r$.
- For $r = 0$, every element of $T_0$ lies in $J_0$ by (I1), so by Lemma 2.4(2,3) the product from $p$ to $q$ ($p < q$) is $\operatorname{glue}(T_0[p], T_0[q])$.
- For $r \ge 1$, by (I2), `a1 = V[r].pred_le(p)` is the start key of the unique run $[a_1, b_1]$ in $T'_r$ containing $p$, and `a2 = V[r].pred_le(q)` is the start key of the unique run $[a_2, b_2]$ containing $q$.
  - If `a1 == a2` and $p < q$, then $[a_1, b_1]$ has length $\ge 2$, hence must be a $J_r$-run; every adjacent pair in $[p, q]$ has product in $J_r$, so by Lemma 2.4(3) the product is $\operatorname{glue}(T_r[p], T_r[q])$.
  - If `a1 < a2`, the interval $[p, q]$ in $T_r$ decomposes into the disjoint contiguous pieces: $[p, b_1]$ (product $P_{\mathrm{left}}$ by Lemma 2.4(3)), all complete runs of $T'_r$ strictly between `a1` and `a2` (namely keys $[u, v]$ in $T'_r$), and $[a_2, q]$ (product $P_{\mathrm{right}}$). When $u \le v$, the complete runs $[u, v]$ decompose into the suffix of group `g1` starting at $u$ ($Q_{\mathrm{left}}$), all complete groups strictly between `g1` and `g2` (whose product equals `range_eval(r - 1, p_next, q_prev)` by (I4) and the induction hypothesis), and the prefix of group `g2` ending at $v$ ($Q_{\mathrm{right}}$). By associativity of $\circ$, the returned product is exact. Clearly at most $2$ `pred_le` queries and at most $1$ recursive call are performed at level $r$. $\blacksquare$

**Theorem 5.3 (Algorithm A Complexity).**
For all $n \ge 2^{64}$ and $2 \le m \le \lfloor \frac{1}{32}\log_2 n \rfloor$, Algorithm A maintains dynamic connectivity on an $n \times m$ grid graph in deterministic worst-case time **$O(m \log\log n)$** per edge insertion, edge deletion, and connectivity query, using **$O(nm)$** words of space and **$O(nm)$** deterministic preprocessing time.

*Proof.*
- **Space:** The $m + 1$ levels of direct-indexed arrays use $O(n)$ words per level ($O(nm)$ total); the $m$ trees `V[1..m]` use $O(n)$ words each by Lemma 4.1(1) ($O(nm)$ total); the lookup tables of Lemma 3.1 use $O(\sqrt{n}) = o(n)$ words. Total space: $O(nm)$ words.
- **Preprocessing:** Build the lookup tables in $o(n)$ time (Lemma 3.1). Read the initial $n \times m$ grid edges into `slice_mask[1..n]` in $O(nm)$ time and compute $T_m$ via `SLICE` in $O(n)$ time. For $r = m, m - 1, \dots, 1$: greedily scan $T_r$ to build $T'_r$ in $O(|T_r|)$ time, build `V[r]` bottom-up from the indicator array of $\mathrm{keys}(T'_r)$ in $O(n)$ time (Lemma 4.1(1)), and partition $T'_r$ into 2–3 groups to form $T_{r-1}$ in $O(|T'_r|)$ time. Total preprocessing time: $O(nm)$.
- **Update time:** By Lemma 2.1(1), toggling one edge updates one slice mask and calls `update_level` once at level $m$ with $u_m = v_m = 1 \le 6$. By Lemma 5.1, across levels $r = m, \dots, 1$ this performs at most $18m$ vEB operations (each $O(\log\log n)$ worst-case by Lemma 4.1(2)) and $O(m)$ $O(1)$-time table/list operations. Total worst-case update time: $O(m \log\log n)$.
- **Query time:** By Lemma 2.1(2), `connected((x_1, y_1), (x_2, y_2))` makes $3$ calls to `range_prod` (at most $6m$ vEB `pred_le` queries by Lemma 5.2, plus $O(m)$ table/pointer operations) and $1$ lookup in `CONN` (or a single $2m$-vertex BFS in $O(m)$ time). Total worst-case query time: $O(m \log\log n)$. $\blacksquare$

**Corollary 5.4 (Table-Free Variant for General $m$).**
Without lookup tables (computing `mul`, `rank`, `glue_lr` on the fly in $O(m)$ time by $3m$-vertex BFS / linear scan, storing explicit $2m$-word partitions), Algorithm A solves dynamic width-$m$ grid connectivity and `G_m-RANGE` for **all** $2 \le m \le n$ in deterministic worst-case time $O(m(\log\log n + m))$ per operation.

---

## 6. Algorithm B: Word-Packed $B$-ary Segment Tree over $G_m$ ($O(\frac{\log n}{\log(2 + (\log n)/m)})$)

Still assuming $n \ge 2^{64}$ and $2 \le m \le \lfloor \frac{1}{32}\log_2 n \rfloor$, set $k := \lfloor \log_2 \lfloor \frac{\log_2 n}{16 m} \rfloor \rfloor \ge 1$ and $B := 2^k \ge 2$. By Lemma 3.1(1), $4mB \le \frac{1}{4}\log_2 n$, so $B$ elements of $G_m$ packed into a single $(4mB)$-bit integer fit inside a single machine word, and the table `PROD_B` has size $\le n^{1/4}$ words.

### 6.1 Tree Structure, Bit-Packing, Updates, and Range Queries

Build a bottom-up $B$-ary tree on the $n$ leaves $a_0, \dots, a_{n-1}$ (0-indexed slices $a_{i+1}$):
- Level $0$ has $n_0 = n$ nodes (the leaves).
- For $\ell \ge 0$ while $n_\ell > 1$, level $\ell + 1$ has $n_{\ell+1} = \lceil n_\ell / B \rceil$ internal nodes; node $p \in [0, n_{\ell+1} - 1]$ at level $\ell + 1$ has children $pB + c$ at level $\ell$ for $0 \le c < B$ (with any trailing indices $\ge n_\ell$ padded by the identity code $W(1_m)$).
- Each internal node $v$ stores a single $(4mB)$-bit word `packed[v]` holding its $B$ children's $4m$-bit Dyck codes at bit offsets $4mc$ ($0 \le c < B$), and `val[v] = PROD_B[packed[v]]`.
- Precompute six length-$B$ arrays ($O(B) = O(\log n)$ words, initialized iteratively in $O(B)$ time using only additions and bit-shifts) for $0 \le c < B$:
  - `SHIFT[c] = 4mc` and `CLEAR_MASK[c]`: bitmask clearing the $4m$-bit slot $c$ (so updates require no multiplication);
  - `MASK_SUFFIX[c]`: bitmask keeping slots $c, \dots, B - 1$; `ID_PREFIX[c]`: $W(1_m)$ placed in slots $0, \dots, c - 1$;
  - `MASK_PREFIX[c]`: bitmask keeping slots $0, \dots, c$; `ID_SUFFIX[c]`: $W(1_m)$ placed in slots $c + 1, \dots, B - 1$.

**Operations** (denoting level-$\ell$ arrays by $\mathrm{val}_\ell$ and $\mathrm{packed}_\ell$; since $n \ge m \ge 2$, $H \ge 1$):
- **Update (toggle edge in slice $i$):** Compute `code = SLICE[slice_mask[i]]` in $O(1)$, set $\mathrm{val}_0[i - 1] = \mathrm{code}$ and $u = i - 1$, and walk up each level $\ell = 0, \dots, H - 1$: compute parent $p = u \gg k$ and child slot $c = u \mathbin{\&} (B - 1)$, replace slot $c$ via $\mathrm{packed}_{\ell+1}[p] \leftarrow (\mathrm{packed}_{\ell+1}[p] \mathbin{\&} \mathrm{CLEAR\_MASK}[c]) \mid (\mathrm{code} \ll \mathrm{SHIFT}[c])$ (one mask, shift, and OR, strictly multiplication-free per Section 1), set `code` $= \mathrm{val}_{\ell+1}[p] = \mathrm{PROD\_B}[\mathrm{packed}_{\ell+1}[p]]$, and set $u \leftarrow p$.
- **Range query `range_prod(L, R)` ($0$-indexed $0 \le u \le v < n$):** Initialize `left_prod = right_prod = W(1_m)` and level $\ell = 0$.
  - While $(u \gg k) \ne (v \gg k)$:
    - Let $p_u = u \gg k$, $c_u = u \mathbin{\&} (B - 1)$; set `sub_L = (packed_{l+1}[p_u] & MASK_SUFFIX[c_u]) | ID_PREFIX[c_u]` and `left_prod = MUL[left_prod][PROD_B[sub_L]]`; set $u \leftarrow p_u + 1$.
    - Let $p_v = v \gg k$, $c_v = v \mathbin{\&} (B - 1)$; set `sub_R = (packed_{l+1}[p_v] & MASK_PREFIX[c_v]) | ID_SUFFIX[c_v]` and `right_prod = MUL[PROD_B[sub_R]][right_prod]`; set $v \leftarrow p_v - 1$.
    - Advance $\ell \leftarrow \ell + 1$; if $u > v$, return `MUL[left_prod][right_prod]`.
  - After the loop ($u \le v$ and $p = u \gg k = v \gg k$): let $c_u = u \mathbin{\&} (B - 1)$, $c_v = v \mathbin{\&} (B - 1)$, set
    $$\mathrm{sub\_M} = \big(\mathrm{packed}_{\ell+1}[p] \mathbin{\&} (\mathrm{MASK\_SUFFIX}[c_u] \mathbin{\&} \mathrm{MASK\_PREFIX}[c_v])\big) \mid (\mathrm{ID\_PREFIX}[c_u] \mid \mathrm{ID\_SUFFIX}[c_v]),$$
    and return `MUL[MUL[left_prod][PROD_B[sub_M]]][right_prod]`.
- **Connectivity query `connected((x_1, y_1), (x_2, y_2))` ($x_1 \le x_2$):** Perform $3$ calls to `range_prod` for $A, B, C$ and look up `CONN[RHO[A], B, LAM[C], y_1 - 1, y_2 - 1]` in $O(1)$ time (Lemma 2.1(2) and Lemma 3.1(2)).

**Lemma 6.1 (Correctness, Tree Size, and Height Bound of Algorithm B).**
1. The tree height is $H = \lceil \log_B n \rceil$, and the total number of tree nodes is at most $2n + H - 1 < 3n = O(n)$.
2. Both update and range query maintain exact monoid products and execute $O(H)$ word-RAM operations.
3. For all $n \ge 2^{64}$ and $2 \le m \le \lfloor \frac{1}{32}\log_2 n \rfloor$,
   $$H \;=\; \lceil \log_B n \rceil \;\le\; 7 \cdot \frac{\log_2 n}{\log_2\!\left(2 + \frac{\log_2 n}{m}\right)} + 1.$$

*Proof.*
(1) Since $B \ge 2$ and $n_{\ell+1} = \lceil n_\ell / B \rceil$, induction gives $n_\ell = \lceil n / B^\ell \rceil$, so $n_H = 1$ at $H = \lceil \log_B n \rceil$. Furthermore, $n_{\ell+1} = \lceil n_\ell / B \rceil \le \lceil n_\ell / 2 \rceil = \lfloor (n_\ell + 1) / 2 \rfloor$, which rearranges to $n_{\ell+1} - 1 \le \lfloor (n_\ell - 1) / 2 \rfloor \le \frac{1}{2}(n_\ell - 1)$. Since $n_H - 1 = 0$, summing the geometric series gives
$$\sum_{\ell=0}^H n_\ell \;=\; (H + 1) + \sum_{\ell=0}^{H-1} (n_\ell - 1) \;\le\; (H + 1) + 2(n - 1) \;=\; 2n + H - 1 \;<\; 3n$$
(using $H = \lceil \log_B n \rceil \le \lceil \log_2 n \rceil \le n$ for all $n \ge 2$).

(2) In the range query loop, at the start of iteration $\ell$ the desired product equals $\mathrm{left\_prod} \circ \big(\prod_{j=u}^{v} \mathrm{val}_\ell[j]\big) \circ \mathrm{right\_prod}$. When $p_u < p_v$, the children of $p_u$ from $c_u$ to $B - 1$ cover $[u, (p_u + 1)B - 1]$, and the children of $p_v$ from $0$ to $c_v$ cover $[p_v B, v]$; these two blocks are disjoint since $p_u < p_v$, leaving precisely the complete blocks covered by parents $p_u + 1, \dots, p_v - 1$ at level $\ell + 1$. Replacing slots outside the desired subrange by $W(1_m)$ preserves the product because $1_m$ is the monoid identity. Thus each iteration advances $\ell$ by $1$ in $O(1)$ time, terminating in at most $H$ iterations.

(3) Write $q = \frac{\log_2 n}{m} \ge 32$. By definition, $B = 2^k$ with $k = \lfloor \log_2 \lfloor q/16 \rfloor \rfloor \ge 1$.
- If $32 \le q < 64$: then $\log_2 B = k \ge 1$, while $\log_2(2 + q) < \log_2 66 < 7 \le 7 \log_2 B$.
- If $q \ge 64$: because $2^{k+1}$ and $\lfloor q/16 \rfloor$ are integers with $2^{k+1} > \lfloor q/16 \rfloor$, we have $2^{k+1} \ge \lfloor q/16 \rfloor + 1 > q / 16$, hence $B = 2^k > q / 32$ and $\log_2 B > \log_2 q - 5$. Set $h(q) = 7(\log_2 q - 5) - \log_2(2 + q)$. At $q = 64$, $h(64) = 7 - \log_2 66 > 0$ (since $2^7 = 128 > 66$), and for all $q \ge 64$, $h'(q) = \frac{1}{\ln 2}\!\left(\frac{7}{q} - \frac{1}{q + 2}\right) > 0$. Hence $\log_2(2 + q) < 7(\log_2 q - 5) < 7 \log_2 B$.

In both cases $\log_2 B > \frac{1}{7}\log_2(2 + q)$, so $H = \lceil \frac{\log_2 n}{\log_2 B} \rceil \le 7 \frac{\log_2 n}{\log_2(2 + (\log_2 n)/m)} + 1$. $\blacksquare$

**Theorem 6.2 (Algorithm B Complexity).**
For all $n \ge 2^{64}$ and $2 \le m \le \lfloor \frac{1}{32}\log_2 n \rfloor$, Algorithm B maintains dynamic connectivity on an $n \times m$ grid graph in deterministic worst-case time **$O\!\left(\frac{\log n}{\log(2 + (\log n)/m)}\right)$** per edge insertion, edge deletion, and connectivity query, using **$O(n)$** words of space and **$O(nm)$** deterministic preprocessing time.

*Proof.*
Space is $O(\sqrt{n}) = o(n)$ words for the tables of Lemma 3.1, $O(B) = O(\log n)$ words for the six length-$B$ mask/shift arrays, and $O(n)$ words for `slice_mask` and the $< 3n$ tree nodes (Lemma 6.1(1)), totaling $O(n)$ words. For deterministic preprocessing, building the tables takes $o(n)$ time (Lemma 3.1), building the length-$B$ mask/shift arrays takes $O(B) = o(n)$ time, reading the initial edges into `slice_mask` and computing leaves takes $O(nm)$ time, and bottom-up construction of levels $\ell = 1, \dots, H$ packs $B$ children per node and queries `PROD_B` in $O(B)$ time per node, taking $O\!\left(B \sum_{\ell=1}^H n_\ell\right) = O\!\left(B \sum_{\ell=1}^H (n/B^\ell + 1)\right) = O(n + BH) = O(n)$ time (as $B \ge 2$ and $BH = O(\log^2 n) = o(n)$), for $O(nm)$ total preprocessing time. The worst-case update and query bounds follow immediately from Lemma 6.1(2,3), Lemma 2.1, and Lemma 3.1(2). $\blacksquare$

---

## 7. Algorithm C (Large Width $m > \frac{1}{32}\log_2 n$) and Proof of Theorem 1

For $m > \lfloor \frac{1}{32}\log_2 n \rfloor$ (or $n < 2^{64}$), we maintain dynamic connectivity on the fixed $n \times m$ grid graph in deterministic worst-case time $O(\log n)$ per operation, $O(nm)$ words of space, and $O(nm)$ deterministic preprocessing time via the classical primal-dual minimum spanning tree reduction of Eppstein, Italiano, Tamassia, Tarjan, Westbrook, and Yung (*J. Algorithms* 13:33–54, 1992) instantiated with deterministic worst-case $O(\log N)$ **top trees** of Alstrup, Holm, de Lichtenberg, and Thorup (*ACM TALG* 1(2):243–264, 2005, Theorems 2.1–2.2; equivalently Frederickson 1985/1997 topology trees on ternarized trees):

- Let $G_0 = (V_{n,m}, E_{n,m})$ be the complete $n \times m$ grid graph ($N = nm \le n^2$ vertices, $E_0 = 2nm - n - m$ edges) with its canonical planar embedding, and let $G_0^*$ be its planar dual multigraph (one vertex per $1 \times 1$ unit square plus one outer face vertex $\infty$, with dual edge $e^* \in E(G_0^*)$ keyed by $e \in E_{n,m}$ separating the two faces incident to $e$; note that $G_0^*$ has parallel edges incident to $\infty$—which never co-occur in the spanning tree $T^*$—and $\deg_{G_0^*}(\infty) = 2(n - 1) + 2(m - 1) = \Theta(n)$).
- Assign weight $w(e) = 0$ if $e \in E(G)$ (present) and $w(e) = 1$ if $e \notin E(G)$ (absent).
- Maintain a minimum spanning tree $T$ of $(G_0, w)$ together with its complementary dual spanning tree $T^* = \{e^* : e \in E_{n,m} \setminus T\}$ of $G_0^*$, storing both $T$ and $T^*$ in Alstrup–Holm–de Lichtenberg–Thorup (2005, *ACM TALG* 1(2):243–264, Theorems 2.1–2.2) top trees (or Frederickson 1985/1997 topology trees on ternarized $T, T^*$), which natively support arbitrary-degree unrooted trees (handling $\deg(\infty) = \Theta(n)$) under `link`, `cut`, `expose`, edge-weight updates, `path_max` on $T$, and `path_min` on $T^*$ (where $e^*$ carries weight $w(e)$) in deterministic worst-case $O(\log N) = O(\log n)$ time per operation.
- **Correctness of operations:**
  1. `connected(s, t)`: return `True` iff the maximum edge weight on the unique $s$–$t$ path in $T$ is $0$. (Because $T$ is an MST of $(G_0, w)$ with $w \in \{0, 1\}$, $T \cap E(G)$ is a spanning forest of $G$.)
  2. `insert(e)` ($w(e) : 1 \to 0$): if $e \in T$, update $w(e) \leftarrow 0$ in $T$. If $e \notin T$, query a maximum-weight edge $e'$ on the fundamental cycle path in $T$ between the endpoints of $e$. If $w(e') = 1$, perform $T \leftarrow (T \setminus \{e'\}) \cup \{e\}$ and $T^* \leftarrow (T^* \setminus \{e^*\}) \cup \{(e')^*\}$; otherwise set $w(e^*) \leftarrow 0$ in $T^*$. By the MST cycle property, $T$ remains an MST and $T^*$ remains its dual spanning tree.
  3. `delete(e)` ($w(e) : 0 \to 1$): if $e \notin T$, update $w(e^*) \leftarrow 1$ in $T^*$. If $e \in T$, by planar cycle-cut duality the edges of $G_0$ crossing the fundamental cut of $e$ in $T$ are precisely the primal edges whose duals lie on the unique path in $T^*$ between the two faces incident to $e$. Query a minimum-weight dual edge $(e')^*$ on that path in $T^*$. If $w(e') = 0$, perform $T \leftarrow (T \setminus \{e\}) \cup \{e'\}$ and $T^* \leftarrow (T^* \setminus \{(e')^*\}) \cup \{e^*\}$; otherwise set $w(e) \leftarrow 1$ in $T$. By the MST cut property, $T$ remains an MST and $T^*$ remains its dual spanning tree.
- Every operation performs $O(1)$ top-tree operations, taking deterministic worst-case time $O(\log(nm)) = O(\log n)$ in $O(nm)$ space. For deterministic $O(nm)$ preprocessing, first compute an initial MST $T$ of $(G_0, w)$ and its complementary dual spanning tree $T^*$ in $O(nm)$ time via two linear-time BFS passes (a BFS spanning forest on the weight-$0$ subgraph $G$, followed by BFS over the contracted components of $G$ using weight-$1$ edges); then construct the top-tree representations of $T$ and $T^*$ in deterministic $O(N) = O(nm)$ time via elementary bottom-up greedy-contraction initialization (Alstrup–Holm–de Lichtenberg–Thorup 2005, Theorems 2.1–2.2; or bottom-up cluster construction for Frederickson 1985/1997 topology trees on ternarized $T, T^*$).

### Proof of Theorem 1

Given $(n, m)$ with $2 \le m \le n$:
- If $n < 2^{64}$ or $m > \lfloor \frac{1}{32}\log_2 n \rfloor$, run Algorithm C. When $m > \frac{1}{32}\log_2 n$ (and $n \ge 2^{64}$), we have $\frac{\log_2 n}{m} < 32$, so $\log_2(2 + \frac{\log_2 n}{m}) < 6$ and $m \log_2\log_2 n > \frac{3}{16}\log_2 n$, hence
  $$\min\!\left(\log_2 n,\; \frac{\log_2 n}{\log_2(2 + (\log_2 n)/m)},\; m \log_2\log_2 n\right) \;\ge\; \frac{1}{6}\log_2 n,$$
  so Algorithm C's $O(\log n)$ bound matches the claimed minimum.
- If $n \ge 2^{64}$ and $2 \le m \le \lfloor \frac{1}{32}\log_2 n \rfloor$, run Algorithm A (Theorem 5.3, $O(m \log\log n)$) when $m \log_2\log_2 n \le \frac{\log_2 n}{\log_2(2 + (\log_2 n)/m)}$, and Algorithm B (Theorem 6.2, $O(\frac{\log n}{\log(2 + (\log n)/m)})$) otherwise.

In all regimes, space is $O(nm)$ words, preprocessing is $O(nm)$, and every edge insertion, edge deletion, and connectivity query runs in deterministic worst-case time
$$O\!\left(\min\!\left(\log n,\; \frac{\log n}{\log\!\left(2 + \frac{\log n}{m}\right)},\; m \log\log n\right)\right). \qquad \blacksquare$$

---

## 8. Computational Verification Summary

The accompanying exact verifier [`verify.py`](file:///home/antigravity/kolinhuang0427/open-math/targets/blms-tr97-044-dynamic-grid-connectivity/verify.py) (pure Python stdlib, exact integer arithmetic only, zero floating-point/division/power/randomness) mechanically verifies:
1. **Algebraic lemmas (Lemmas 2.2, 2.3, 2.4):** Exhaustive verification of the Dyck bijection, $NC_{2m}$ closure, strict traversing-block ordering, rank monotonicity, the Planar Rank-Preservation identity $x \circ y = \operatorname{glue}(x, y)$, and $\mathcal{J}$-class equivalence across all $C_{2m}^2$ pairs for $m = 1, 2, 3$ (plus $G_m = NC_{2m}$ generation from $2 \times m$ grid slices).
2. **van Emde Boas tree (Lemma 4.1):** Exact verification of $W(b) = 2^{b+1} - 3$ for $b = 1, \dots, 64$, actual node/word counts for $b = 1, \dots, 12$, bottom-up linear initialization, exact query/update equivalence against a reference set, and strict recursion-depth bound $\le \lceil \log_2 b \rceil + 1$.
3. **Bit-budget and height inequalities (Lemmas 3.1, 6.1):** Exact integer verification across $L = \log_2 n \in [64, 1024]$ and all $2 \le m \le \lfloor L/32 \rfloor$.
4. **Algorithm A (Theorem 5.3):** Full dynamic stress-tests and adversarial edge-case suites (run splitting/merging, `Tp_count` transitions $0 \leftrightarrow 1 \leftrightarrow 2 \leftrightarrow 3$, `W_len == 1` left/right neighbor absorption) for $m = 2, 3$ (lookup tables) and $m = 4, 5, 6$ (on-the-fly $O(m)$ ops), checking invariants (I1)–(I4), chunk bounds $u_r \le 6, v_r \le 4$, vEB call budgets, and 100% agreement with brute-force BFS.
5. **Algorithm B (Theorem 6.2):** Exact bit-packed $B$-ary segment tree (`packed[v]`, `PROD_B`, `MASK_*`, `ID_*`, `CONN`) tested for $m = 2$ ($B \in \{2, 4\}$) and $m = 3$ ($B = 2$) on non-power-of-$B$ lengths $n$, checking 100% agreement with brute-force BFS.
6. **Algorithm C (§7):** Exact primal-dual MST maintenance on fixed embedded $n \times m$ grid graphs tested for $m \in \{2, 3, 4, 5\}$ (including $2 \times 2$ and $2 \times 3$ grids stressing corner parallel dual edges), verifying primal/dual spanning-tree complementarity, exact MST-weight optimality $\sum_{e \in T} w(e) = (\#\text{components of } G) - 1$, and 100% connectivity agreement with brute-force BFS.
