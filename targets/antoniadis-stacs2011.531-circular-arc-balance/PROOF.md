# Proof: Complexity of Optimal Balanced Coloring of Circular Arcs

We settle Open Question 2 of Antonios Antoniadis, Falk Hüffner, Pascal Lenzner, Carsten Moldenhauer, and Alexander Souza, *"Balanced Interval Coloring"*, STACS 2011, LIPIcs Vol. 9, pp. 531–542 (Section 4, p. 541), which asks whether an optimal-imbalance $k$-coloring of a set of circular arcs can be found in polynomial time (given that Theorem 7 finds a coloring of imbalance at most $2$ in $O(n \log n + kn \log k)$ time).

## Definitions

Let $S^1$ be the circle, parameterized cyclically as $\mathbb{R} / M\mathbb{Z}$ for a positive period $M$ (with counterclockwise orientation). A *circular arc* is either the full circle $S^1$, or a proper closed arc $[a, b]$ (containing all points moving counterclockwise from $a$ to $b$, inclusive) or half-open arc $[a, b)$ with $a, b \in S^1$. For a finite multiset $\mathcal{I}$ of $n$ arcs, an integer $k \ge 1$, and a $k$-coloring $\chi : \mathcal{I} \to \{1, \dots, k\}$, let $c_i(x) = |\{I \in \mathcal{I} : x \in I,\; \chi(I) = i\}|$, $c(x) = \sum_{i=1}^k c_i(x)$,
$$\operatorname{imb}_\chi(x) = \max_{1 \le i, j \le k} |c_i(x) - c_j(x)|, \qquad \operatorname{imb}(\chi) = \max_{x \in S^1} \operatorname{imb}_\chi(x).$$
We write $\operatorname{opt}(\mathcal{I}, k) = \min_{\chi : \mathcal{I} \to \{1,\dots,k\}} \operatorname{imb}(\chi)$. By Theorem 7 of Antoniadis et al. [STACS 2011], $\operatorname{opt}(\mathcal{I}, k) \in \{0, 1, 2\}$ for every $(\mathcal{I}, k)$ (with non-full-circle and full-circle arcs alike). A $k$-coloring is *balanced* if $\operatorname{imb}(\chi) \le 1$.

The decision problem **BALANCED CIRCULAR-ARC $k$-COLORING** takes $(\mathcal{I}, k)$ (with $k$ given as part of the input, matching `MINIMUM IMBALANCE INTERVAL k-COLORING` and Theorem 7) and asks whether $\operatorname{opt}(\mathcal{I}, k) \le 1$. The optimization problem **MINIMUM IMBALANCE CIRCULAR-ARC $k$-COLORING** asks for a $k$-coloring achieving $\operatorname{opt}(\mathcal{I}, k)$.

---

## Theorem 1 (General $k$: NP-Completeness and NP-Hardness)

When $k$ is part of the input:
1. **BALANCED CIRCULAR-ARC $k$-COLORING** is **NP-complete**, even when restricted to proper **closed** arcs with **pairwise-disjoint endpoints** (and $k \ge 3$), where every instance satisfies $\operatorname{opt}(\mathcal{I}', k) \in \{1, 2\}$ and deciding $\operatorname{opt}(\mathcal{I}', k) = 1$ versus $2$ is NP-complete.
2. For **half-open** arcs $[a, b)$ (allowing coinciding endpoints, $k \ge 3$), every reduced instance satisfies $c''(x) = k$ for all $x \in S^1$ and $\operatorname{opt}(\mathcal{I}'', k) \in \{0, 2\}$, and deciding $\operatorname{opt}(\mathcal{I}'', k) = 0$ versus $2$ is NP-complete.
3. Consequently, **MINIMUM IMBALANCE CIRCULAR-ARC $k$-COLORING** is **NP-hard** (in fact, NP-hard to distinguish imbalance $1$ from $2$ on closed arcs with pairwise-disjoint endpoints — ruling out any better-than-$2$ multiplicative approximation — and NP-hard to distinguish imbalance $0$ from $2$ on half-open arcs — ruling out any **finite** multiplicative approximation and any additive error $< 2$ — unless $\mathrm{P} = \mathrm{NP}$).

### Proof

**Membership in NP.** Given a $k$-coloring $\chi : \mathcal{I} \to \{1, \dots, k\}$ (note that if $k \ge n$, assigning distinct colors trivially yields $\operatorname{imb}(\chi) \le 1$, so we may assume $k < n$ and $\chi$ has polynomial encoding size), the multiset of arcs containing $x$ is constant on each open elementary region between consecutive sorted endpoints and at each distinct endpoint itself (when all arcs are full-circle, there are $0$ endpoints and $1$ region, namely $S^1$). Sorting the at most $2n$ distinct endpoints takes $O(n \log n)$ time, and evaluating $\max_{i,j} |c_i(x) - c_j(x)|$ across all at most $4n$ regions and endpoints takes $O(n(n + k))$ time, confirming $\operatorname{imb}(\chi) \le 1$ in polynomial time.

**NP-hardness.** We reduce from **CIRCULAR-ARC $k$-COLORING**: given a finite family $\mathcal{I}$ of $n$ circular arcs on $S^1$ and an integer $k \ge 1$, decide whether there exists a proper $k$-coloring $\chi : \mathcal{I} \to \{1, \dots, k\}$ (i.e., $\chi(I) \neq \chi(J)$ whenever $I \cap J \neq \emptyset$). This problem is NP-complete by Garey, Johnson, Miller, and Papadimitriou (*"The Complexity of Coloring Circular Arcs and Chords"*, SIAM J. Algebraic Discrete Methods **1**(2):216–227, 1980, `doi:10.1137/0601025`), even for proper closed arcs with distinct endpoints (and even for $k \ge 3$, since $k \le 2$ is solvable in polynomial time by bipartiteness testing).

Given an instance $(\mathcal{I}, k)$ of CIRCULAR-ARC $k$-COLORING:

- **Preprocessing (polynomial time):**
  Fix the following explicit $k = 3$ gadgets for Part 1 (proper closed, pairwise-disjoint endpoints):
  - *Fixed YES-instance (Part 1):* $\{[0, 1]\}$ on $\mathbb{R}/3\mathbb{Z}$ with $k = 3$ (clearly $\operatorname{opt} = 1$).
  - *Fixed NO-instance (Part 1):* $\{[0, 5], [2, 7], [4, 9], [6, 1], [8, 3]\}$ on $\mathbb{R}/10\mathbb{Z}$ with $k = 3$ (all $10$ endpoints are distinct; every pair of arcs overlaps on one of the five coverage-$3$ regions $(2j, 2j+1)$, so in any $3$-coloring two arcs share a color and witness counts $\ge 2$ and $0$ on a coverage-$3$ region, giving $\operatorname{opt} = 2$).
  (Part 2 uses its own uniform-coverage $k = 3$ fixed gadgets defined below.)
  - While $\mathcal{I}$ contains a full-circle arc $I$, remove $I$ from $\mathcal{I}$ and decrement $k$ by $1$ (any full-circle arc intersects all other arcs and must receive a unique color). If $k < 0$, or ($k = 0$ and $\mathcal{I}$ is nonempty), output the fixed NO-instance.
  - Else if $k \ge |\mathcal{I}|$ or $|\mathcal{I}| = 0$, output the fixed YES-instance.
  - If $k \le 2$, solve proper $k$-coloring directly in polynomial time (a circular-arc graph is $2$-colorable iff it is bipartite; it is $1$-colorable iff its arcs are pairwise disjoint) and output the fixed YES- or NO-instance accordingly.
  - Now $3 \le k < n := |\mathcal{I}|$ and every arc in $\mathcal{I}$ is a proper closed arc.

- **Pure-integer endpoint separation (ensuring pairwise-disjoint endpoints):**
  *(If the input already consists of proper closed arcs with pairwise-disjoint endpoints, this step is unnecessary; we include it so the reduction holds for arbitrary closed-arc representations, including coinciding endpoints and single-point arcs.)*
  Collect all distinct endpoint coordinates of arcs in $\mathcal{I}$ in cyclic order around $S^1$ and replace them with their ranks in $\{0, 1, \dots, L - 1\}$ on the circle $\mathbb{R} / L\mathbb{Z}$ (where $1 \le L \le 2n$). Index the arcs as $I_i = [a_i, b_i]$ for $i = 1, \dots, n$ (if $a_i = b_i$, $I_i$ is a single-point arc). Set $B := 3(n + 1)$ and $M_1 := B \cdot L$, and map each $I_i$ to the closed arc
  $$\tilde{I}_i := \big[(B a_i - i) \bmod M_1,\; (B b_i + i) \bmod M_1\big] \subset \mathbb{R} / M_1\mathbb{Z}.$$
  We verify three properties:
  1. *Non-degenerate proper arcs:* For $a_i = b_i$, the counterclockwise length of $\tilde{I}_i$ is $2i \in [2, 2n] \subset (0, M_1)$. For $a_i \neq b_i$, letting $d = (b_i - a_i) \bmod L \in [1, L - 1]$, the counterclockwise length of $\tilde{I}_i$ is $Bd + 2i \in [B + 2, B(L - 1) + 2n] \subset (0, M_1)$ since $M_1 - (B(L-1) + 2n) = B - 2n = n + 3 > 0$.
  2. *Pairwise-disjoint endpoints:* For each $v \in \{0, \dots, L - 1\}$, the shifted left endpoints $(Bv - i) \bmod M_1$ occupy residues $\{-n, \dots, -1\} \pmod B$ and the shifted right endpoints $(Bv + i) \bmod M_1$ occupy residues $\{1, \dots, n\} \pmod B$, all strictly inside the open window $(Bv - B/2, Bv + B/2)$ around $Bv$ (since $n < B/2 = \frac{3}{2}(n + 1)$). Hence all $2n$ endpoints are pairwise distinct.
  3. *Identical intersection graph:* Every point of $I_i$ belongs to $\tilde{I}_i$, so $I_i \cap I_j \neq \emptyset \implies \tilde{I}_i \cap \tilde{I}_j \neq \emptyset$. Conversely, each $\tilde{I}_i$ extends $B \cdot I_i$ by $i \le n$ on each side; if $I_i \cap I_j = \emptyset$, then the cyclic distance between $B \cdot I_i$ and $B \cdot I_j$ in $\mathbb{R} / M_1\mathbb{Z}$ is at least $B = 3(n + 1) > 2n \ge i + j$, so $\tilde{I}_i \cap \tilde{I}_j = \emptyset$.

- **Closed-arc gap padding (Part 1):**
  Set $M_2 := (2k + 1) M_1$ and scale every endpoint of $\tilde{\mathcal{I}}$ by $(2k + 1)$, yielding $n$ proper closed arcs $\hat{I}_1, \dots, \hat{I}_n$ on $\mathbb{R} / M_2\mathbb{Z}$ with $2n$ pairwise-distinct integer endpoints sorted in cyclic order as $p_0 < p_1 < \dots < p_{2n-1}$. (Identify $p_{2n} := p_0 + M_2$.) Every cyclic gap satisfies $g_j := (p_{j+1} - p_j) \bmod M_2 \ge 2k + 1$.
  For each $j \in \{0, \dots, 2n - 1\}$, let $R_j$ be the open arc $(p_j, p_{j+1}) \subset S^1$. Because no endpoint lies in $R_j$, every point of $R_j$ is covered by the same subset of $\hat{\mathcal{I}}$; denote its cardinality by $c_j := |\{i : R_j \subseteq \hat{I}_i\}|$ (which equals the coverage at the integer point $(p_j + 1) \bmod M_2$).
  - If $c_j > k$ for some $j$, then $\hat{\mathcal{I}}$ contains a $(k+1)$-clique, so $\mathcal{I}$ is not properly $k$-colorable; output the fixed NO-instance above ($k = 3$).
  - Otherwise, $c_j \le k$ for every $j$. For each $j \in \{0, \dots, 2n - 1\}$, let $s_j := k - c_j \in \{0, \dots, k\}$ and add $s_j$ closed dummy arcs
    $$D_{j, r} := \big[(p_j + r) \bmod M_2,\; (p_{j+1} - r) \bmod M_2\big] \qquad (r = 1, \dots, s_j).$$
  Let $\mathcal{I}' := \hat{\mathcal{I}} \cup \{D_{j, r} : 0 \le j < 2n,\; 1 \le r \le s_j\}$.

  *Size and endpoint disjointness:* Since $k < n$, we have $|\mathcal{I}'| = n + \sum_{j=0}^{2n-1} s_j \le n + 2nk \le 2n^2 + n$, and all coordinate values are integers bounded by $M_2 \le (2n+1) \cdot 3(n+1) \cdot 2n = O(n^3)$, so constructing $(\mathcal{I}', k)$ takes polynomial time. Because $s_j \le k$ and $p_{j+1} - p_j \ge 2k + 1$, the points satisfy
  $$p_j < p_j + 1 < \dots < p_j + s_j < p_{j+1} - s_j < \dots < p_{j+1} - 1 < p_{j+1},$$
  so each $D_{j, r}$ is a nonempty proper closed arc contained strictly in $R_j$, and all $2|\mathcal{I}'|$ endpoints of $\mathcal{I}'$ are pairwise distinct.

  *Coverage profile:* Let $c'(x)$ denote the coverage of $x \in S^1$ by $\mathcal{I}'$. For every $j$, the dummy arcs $D_{j, 1}, \dots, D_{j, s_j}$ are nested inside $R_j$ and disjoint from all other $R_{j'}$ and all $p_{j'}$. Hence:
  - For every $x$ in the core $[p_j + s_j, p_{j+1} - s_j]$ (which is nonempty and contains the integer point $m_j := (p_j + k) \bmod M_2$, since $p_j + s_j \le p_j + k < p_j + k + 1 \le p_{j+1} - k \le p_{j+1} - s_j$), we have $c'(x) = c_j + s_j = k$.
  - For every $x \in R_j$ outside the core, the arcs of $\mathcal{I}'$ covering $x$ are a proper subset of those covering $m_j$.
  - At every endpoint $p_j$ of $\hat{\mathcal{I}}$, no dummy arc covers $p_j$, so $c'(p_j) = \max(c_{j-1}, c_j) \le k$ (and the arcs covering $p_j$ equal those of $\hat{\mathcal{I}}$ covering $R_j$ if $p_j$ is a start endpoint, or $R_{j-1}$ if $p_j$ is an end endpoint).
  - Because $n \ge 1$ and $\hat{\mathcal{I}}$ has at least one proper arc, there exists a start endpoint $p_j$ with $c_{j-1} = c_j - 1 \le k - 1$ (since $c_j \le k$). Thus $s_{j-1} = k - c_{j-1} \ge 1$. If $c_{j-1} \ge 1$, any point $x \in (p_{j-1}, p_{j-1} + 1)$ has $c'(x) = c_{j-1} \in \{1, \dots, k - 1\}$; if $c_{j-1} = 0$, then $s_{j-1} = k \ge 3$ and any point $x \in (p_{j-1} + 1, p_{j-1} + 2)$ is covered solely by $D_{j-1, 1}$, giving $c'(x) = 1 \in \{1, \dots, k - 1\}$. In either case $k \nmid c'(x)$, so $\operatorname{imb}(\chi') \ge 1$ for every $k$-coloring $\chi'$ of $\mathcal{I}'$.

  *Correctness of the reduction:*
  - ($\Rightarrow$) Suppose $\chi : \mathcal{I} \to \{1, \dots, k\}$ is a proper $k$-coloring of $\mathcal{I}$, inducing a proper $k$-coloring $\hat{\chi}$ of $\hat{\mathcal{I}}$. In each region $R_j$, the $c_j$ arcs of $\hat{\mathcal{I}}$ covering $R_j$ pairwise intersect, so $\hat{\chi}$ assigns them $c_j$ pairwise-distinct colors. Assign the remaining $s_j = k - c_j$ unused colors in $\{1, \dots, k\}$ bijectively to the dummy arcs $D_{j, 1}, \dots, D_{j, s_j}$. Call the resulting $k$-coloring $\chi'$. Then at each $m_j$, every color appears exactly once; and at every other point $x \in S^1$, the arcs of $\mathcal{I}'$ covering $x$ are a subset of those covering some $m_j$, so $c'_i(x) \in \{0, 1\}$ for all $i \in \{1, \dots, k\}$. Thus $\operatorname{imb}(\chi') \le 1$ (and hence $\operatorname{opt}(\mathcal{I}', k) = 1$).
  - ($\Leftarrow$) Suppose $\chi' : \mathcal{I}' \to \{1, \dots, k\}$ satisfies $\operatorname{imb}(\chi') \le 1$. For every $j \in \{0, \dots, 2n - 1\}$, at $m_j$ we have $c'(m_j) = k$; since $\max_{i,i'} |c'_i(m_j) - c'_{i'}(m_j)| \le 1$ and $\sum_{i=1}^k c'_i(m_j) = k$, every color $i \in \{1, \dots, k\}$ must satisfy $c'_i(m_j) = 1$. Hence no two arcs of $\hat{\mathcal{I}}$ covering $R_j$ receive the same color. Because all endpoints of $\hat{\mathcal{I}}$ are pairwise distinct, any two intersecting closed arcs $\hat{I}_a, \hat{I}_b \in \hat{\mathcal{I}}$ overlap on a nonempty open arc and therefore both cover some region $R_j$ (hence $m_j$). Thus $\chi'|_{\hat{\mathcal{I}}}$ is a proper $k$-coloring of $\hat{\mathcal{I}}$, and by identical intersection graph, of $\mathcal{I}$.
  - If $\mathcal{I}$ is not properly $k$-colorable, then $\operatorname{opt}(\mathcal{I}', k) \ge 2$, and by Theorem 7 of Antoniadis et al. [STACS 2011], $\operatorname{opt}(\mathcal{I}', k) = 2$.

- **Half-open arc variant (Part 2):**
  Fix the following explicit uniform-coverage $k = 3$ gadgets for Part 2:
  - *Fixed YES-instance (Part 2):* three copies of $\{[0, 1), [1, 0)\}$ on $\mathbb{R}/2\mathbb{Z}$ with $k = 3$ ($c''(x) = 3$ identically, $\operatorname{opt} = 0$).
  - *Fixed NO-instance (Part 2):* $\{[0, 3), [1, 4), [2, 0), [3, 1), [4, 2)\}$ on $\mathbb{R}/5\mathbb{Z}$ with $k = 3$ (every unit interval $[j, j+1)$ is covered by exactly $3$ arcs, so $c''(x) = 3$ identically on $S^1$; all $5$ arcs pairwise intersect on a nonempty open arc, so any $3$-coloring puts two arcs in the same color on a coverage-$3$ region, giving $\operatorname{opt} = 2$).

  For non-trivial instances ($3 \le k < n$, all $c_j \le k$), replace the $s_j$ closed dummy arcs $D_{j, 1}, \dots, D_{j, s_j}$ in $\mathcal{I}'$ by $s_j = k - c_j$ copies of the half-open arc $[p_j, p_{j+1})$ (interpreting each $\hat{I}_i = [a_i, b_i]$ as $[a_i, b_i)$). Call the resulting multiset $\mathcal{I}''$. Every point $x \in S^1$ lies in a unique half-open region $[p_j, p_{j+1})$, so $c''(x) = c_j + s_j = k$ identically on all of $S^1$. Because $k \mid c''(x)$ everywhere, $\operatorname{imb}(\chi'') = 0$ if $c''_i(x) = 1$ for all $i, x$, and $\operatorname{imb}(\chi'') \ge 2$ otherwise (if some color has count $\ge 2$, another must have count $0$ to keep the sum equal to $k$). By the same argument as above (with Theorem 7 giving $\operatorname{opt}(\mathcal{I}'', k) \le 2$), $\operatorname{opt}(\mathcal{I}'', k) = 0$ if $\mathcal{I}$ is properly $k$-colorable and $\operatorname{opt}(\mathcal{I}'', k) = 2$ otherwise.

Part 3 follows immediately from Parts 1 and 2. $\square$

---

## Theorem 2 (Fixed $k = 2$, Pairwise-Disjoint Endpoints: Exact $O(n^2)$ Algorithm)

Let $\mathcal{I}$ be a finite multiset of $n$ circular arcs on $S^1$ consisting of $f \ge 0$ full-circle arcs and $n_0 = n - f \ge 0$ proper closed arcs whose $2n_0$ endpoints are pairwise disjoint (the same holds for open or half-open arcs with pairwise-disjoint endpoints). Then:
1. It can be decided in deterministic **$O(n^2)$ time** whether a balanced $2$-coloring ($\operatorname{imb}(\chi) \le 1$) exists, and hence the exact value $\operatorname{opt}(\mathcal{I}, 2) \in \{0, 1, 2\}$ is computable in $O(n^2)$ time (when $n_0 \ge 1$, $\operatorname{opt}(\mathcal{I}, 2) \in \{1, 2\}$; when $n_0 = 0$, $\operatorname{opt}(\mathcal{I}, 2) = 0$ if $f$ is even and $1$ if $f$ is odd).
2. Whenever $\operatorname{opt}(\mathcal{I}, 2) \le 1$, an optimal $2$-coloring can be constructed in deterministic $O(n^2)$ time. (When $\operatorname{opt}(\mathcal{I}, 2) = 2$, Theorem 7 constructs an optimal $2$-coloring in $O(n \log n)$ time.)

### Proof

If $n_0 = 0$, all $f$ arcs are full-circle: color $\lfloor f/2 \rfloor$ of them with color $+1$ and $\lceil f/2 \rceil$ with color $-1$ (using colors $\{+1, -1\}$). This gives $\operatorname{imb} = 0$ if $f$ is even and $\operatorname{imb} = 1$ if $f$ is odd, which is optimal.

Now assume $n_0 \ge 1$. Sort the $2n_0$ pairwise-distinct endpoints (called *events*) in cyclic counterclockwise order around $S^1$ as $e_0, e_1, \dots, e_{2n_0 - 1}$ (indices modulo $2n_0$), where each event $e_t$ has a type $\tau(e_t) \in \{S, E\}$ (start or end) and belongs to a unique proper arc $\alpha(e_t)$. Because the arcs are closed with pairwise-disjoint endpoints, every endpoint has the exact same covering multiset as one of its two adjacent open regions $R_t = (e_t, e_{t+1})$ (specifically, $R_t$ if $\tau(e_t) = S$, and $R_{t-1}$ if $\tau(e_t) = E$). Hence, for any $2$-coloring $\chi : \mathcal{I} \to \{+1, -1\}$, letting
$$\Delta_\chi(R_t) := c_{+1}(R_t) - c_{-1}(R_t) = \sum_{I \in \mathcal{I} : R_t \subseteq I} \chi(I),$$
we have $\operatorname{imb}(\chi) = \max_{0 \le t < 2n_0} |\Delta_\chi(R_t)|$.

Call a region $R_t$ *even* if its total coverage $c(R_t)$ (including the $f$ full-circle arcs!) is even, and *odd* if $c(R_t)$ is odd. Crossing any single event changes $c(R_t)$ by $\pm 1$, flipping its parity. Therefore, the $2n_0$ regions alternate strictly between even and odd around the circle ($n_0$ even regions and $n_0$ odd regions). By cyclic relabeling, assume $R_{2n_0 - 1}$ is even; then the even regions are $R_{2n_0 - 1}, R_1, R_3, \dots, R_{2n_0 - 3}$, and the odd regions are $R_0, R_2, \dots, R_{2n_0 - 2}$.

**Claim A (Reduction to even regions).** A $2$-coloring $\chi$ is balanced ($\operatorname{imb}(\chi) \le 1$) if and only if $\Delta_\chi(R) = 0$ for every even region $R$. Moreover, if $n_0 \ge 1$, every $2$-coloring has $|\Delta_\chi(R_0)| \ge 1$ (odd coverage), so $\operatorname{opt}(\mathcal{I}, 2) \in \{1, 2\}$.

*Proof of Claim A.* For any even region $R$, $\Delta_\chi(R) \equiv c(R) \equiv 0 \pmod 2$, so $|\Delta_\chi(R)| \le 1 \iff \Delta_\chi(R) = 0$. Conversely, if $\Delta_\chi(R) = 0$ for all even regions, every odd region $R_{2j}$ differs in covering multiset from the adjacent even region $R_{2j - 1}$ by exactly one arc (at event $e_{2j}$), so $|\Delta_\chi(R_{2j})| = 1$. $\square$

**Claim B (Pair constraints and consistency).** Consider the $n_0$ consecutive event pairs $P_j = (e_{2j}, e_{2j+1})$ ($j = 0, \dots, n_0 - 1$), each separating the flanking even regions $R_{2j-1}$ and $R_{2j+1}$. For any $2$-coloring $\chi$:
$$\Delta_\chi(R_{2j-1}) = \Delta_\chi(R_{2j+1}) \quad \Longleftrightarrow \quad \begin{cases} \chi(\alpha(e_{2j})) = \chi(\alpha(e_{2j+1})) & \text{if } \tau(e_{2j}) \neq \tau(e_{2j+1}), \\ \chi(\alpha(e_{2j})) = -\chi(\alpha(e_{2j+1})) & \text{if } \tau(e_{2j}) = \tau(e_{2j+1}). \end{cases}$$
(Note that if $\alpha(e_{2j}) = \alpha(e_{2j+1})$, then $\tau(e_{2j}) \neq \tau(e_{2j+1})$ automatically and the equality condition holds vacuously.)

*Proof of Claim B.* Writing $s(e) = +1$ if $\tau(e) = S$ and $s(e) = -1$ if $\tau(e) = E$, we have
$$\Delta_\chi(R_{2j+1}) - \Delta_\chi(R_{2j-1}) = s(e_{2j}) \chi(\alpha(e_{2j})) + s(e_{2j+1}) \chi(\alpha(e_{2j+1})).$$
Since $\chi(\cdot) \in \{+1, -1\}$, this sum is $0$ iff $\chi(\alpha(e_{2j})) = -s(e_{2j}) s(e_{2j+1}) \chi(\alpha(e_{2j+1}))$, which is $+$ when $\tau(e_{2j}) \neq \tau(e_{2j+1})$ and $-$ when $\tau(e_{2j}) = \tau(e_{2j+1})$. $\square$

Define a signed constraint multigraph $G = (\mathcal{I}, E_G)$ on all $n$ arcs:
- The $f$ full-circle arcs are isolated vertices (degree $0$).
- For each pair $P_j = (e_{2j}, e_{2j+1})$ with $\alpha(e_{2j}) \neq \alpha(e_{2j+1})$, add an edge between $\alpha(e_{2j})$ and $\alpha(e_{2j+1})$ labeled with parity $r_j := \mathbf{1}[\tau(e_{2j}) = \tau(e_{2j+1})] \in \mathbb{F}_2$ (where $0$ means equal colors and $1$ means opposite colors).
- If $\alpha(e_{2j}) = \alpha(e_{2j+1})$, add no edge (such an arc has no incident edges at all, because its only two events are $e_{2j}$ and $e_{2j+1}$; it is an isolated vertex).

**Claim C ($G$ is always consistent).** Every connected component $C$ of $G$ admits a valid coloring $\sigma_C : C \to \{+1, -1\}$ satisfying all edge labels $r_j$ in $C$, unique up to global sign flip $\sigma_C \mapsto -\sigma_C$.

*Proof of Claim C.* Every proper arc $I$ has exactly two events (one of type $S$ and one of type $E$), so each vertex $I \in \mathcal{I}$ has degree either $0$ (full-circle or self-paired) or $2$ (one edge attached to its $S$-event and one edge attached to its $E$-event). Thus each connected component $C$ is either an isolated vertex or a simple cycle (possibly of length $2$ or odd length $L \ge 3$) $I_0, I_1, \dots, I_{L-1}, I_L = I_0$ with edges $f_0, \dots, f_{L-1}$, where at every vertex $I_t$ the two incident edges $f_{t-1}$ and $f_t$ attach to opposite event types ($S$ and $E$).

Write $\mathrm{tp}(e) = 0$ if $\tau(e) = S$ and $\mathrm{tp}(e) = 1$ if $\tau(e) = E$. For each edge $f_t$ joining event $e_t^-$ (at $I_t$) to event $e_t^+$ (at $I_{t+1}$), we have $r(f_t) \equiv 1 + \mathrm{tp}(e_t^-) + \mathrm{tp}(e_t^+) \pmod 2$. Summing around the cycle and pairing terms at each vertex $I_t$:
$$\sum_{t=0}^{L-1} r(f_t) \equiv L + \sum_{t=0}^{L-1} \big(\mathrm{tp}(e_{t-1}^+) + \mathrm{tp}(e_t^-)\big) \equiv L + \sum_{t=0}^{L-1} 1 = 2L \equiv 0 \pmod 2.$$
Hence fixing $\sigma_C(I_0) = +1$ uniquely determines $\sigma_C$ along the cycle consistently with all $L$ edges, and the only two valid colorings of $C$ are $+\sigma_C$ and $-\sigma_C$. $\square$

**Claim D (Subset-sum characterization).** Let $C_1, \dots, C_p$ be the connected components of $G$, each equipped with a canonical valid coloring $\sigma_\ell : C_\ell \to \{+1, -1\}$ from Claim C. Define the integer weight of each component at the reference even region $R_{2n_0 - 1}$ by
$$w_\ell := \sum_{I \in C_\ell : R_{2n_0 - 1} \subseteq I} \sigma_\ell(I) \qquad (\ell = 1, \dots, p).$$
Then $\mathcal{I}$ admits a balanced $2$-coloring if and only if there exist signs $\varepsilon_1, \dots, \varepsilon_p \in \{+1, -1\}$ such that
$$\sum_{\ell=1}^{p} \varepsilon_\ell w_\ell = 0.$$

*Proof of Claim D.* By Claims A, B, and C, a $2$-coloring $\chi$ is balanced iff (i) $\chi$ satisfies every edge constraint of $G$—equivalently, $\chi|_{C_\ell} = \varepsilon_\ell \sigma_\ell$ for some choices $\varepsilon_\ell \in \{+1, -1\}$—and (ii) $\Delta_\chi(R) = 0$ for every even region $R$. Under (i), Claim B implies $\Delta_\chi(R_{2j-1}) = \Delta_\chi(R_{2j+1})$ for all $j$, so $\Delta_\chi(R)$ is constant across all even regions and equals
$$\Delta_\chi(R_{2n_0 - 1}) = \sum_{\ell=1}^{p} \varepsilon_\ell \sum_{I \in C_\ell : R_{2n_0 - 1} \subseteq I} \sigma_\ell(I) = \sum_{\ell=1}^{p} \varepsilon_\ell w_\ell.$$
Thus (ii) holds iff $\sum_{\ell=1}^p \varepsilon_\ell w_\ell = 0$. $\square$

**Running time and reconstruction.** Sorting the $2n_0$ events takes $O(n \log n)$ time. Finding the first even region, building $G$, and computing $\sigma_\ell$ and $w_\ell$ take $O(n)$ time (checking whether $R_{2n_0 - 1} \subseteq I$ is $O(1)$ per arc). Notice that
$$\sum_{\ell=1}^{p} |w_\ell| \le \sum_{\ell=1}^{p} |C_\ell| = n,$$
so all partial sums $\sum_{\ell=1}^{t} \varepsilon_\ell w_\ell$ lie in $\{-n, \dots, n\}$. Standard dynamic programming over $t = 0, \dots, p$ and sums $s \in \{-n, \dots, n\}$ (storing a parent pointer $\varepsilon_t \in \{+1, -1\}$ for each reachable state) runs in $O(p \cdot n) = O(n^2)$ deterministic time, decides whether $0$ is reachable at $t = p$, and recovers signs $\varepsilon_1, \dots, \varepsilon_p$ (and hence the balanced $2$-coloring $\chi|_{C_\ell} = \varepsilon_\ell \sigma_\ell$) in $O(n)$ backtracking time. $\square$
