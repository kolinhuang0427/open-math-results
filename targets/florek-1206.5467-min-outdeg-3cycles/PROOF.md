# Disproof of the Minimum-Out-Degree Arc-Disjoint $3$-Cycles Conjecture (`arXiv:1206.5467v1`)

## Claim Disproved

> Every tournament $T$ has a vertex of the minimum out-degree which belongs to $\delta^+(T)$ arc-disjoint $3$-cycles.

(Jan Florek, *"Arc-Disjoint Cycles and Feedback Arc Sets"*, `arXiv:1206.5467v1`, Section 1; *J. Graph Theory* **75**(4):340–344, 2014.)

---

## Theorem (Counterexample and Infinite Family)

For every integer $m \ge 2$, there exists a tournament $T$ on $n = 5m + 5$ vertices such that:
1. $T$ has a **unique** vertex $v$ of minimum out-degree, with $\delta^+(T) = d^+(v) = 2m + 1$ (every other vertex has out-degree at least $2m + 2$); and
2. $v$ belongs to at most $m + 2$ arc-disjoint directed $3$-cycles in $T$ (and indeed achieves exactly $m + 2$).

In particular, for $m = 2$, $T_{15}$ is an explicit $15$-vertex tournament with $\delta^+(T_{15}) = 5$ uniquely attained at $v = 0$, in which $v$ belongs to at most $4$ arc-disjoint $3$-cycles. As $m \to \infty$, the deficit $\delta^+(T) - (m + 2) = m - 1$ grows arbitrarily large (and the ratio approaches $1/2$).

*(Remark: A $14$-vertex counterexample $T_{14}$ also exists by taking $m = 2$, $|B_2| = 4$, and choosing $B_1$ to be a tournament on $4$ vertices with score sequence $(1, 1, 2, 2)$, so every vertex in $B_1$ still has out-degree at least $1 + 1 + 4 = 6 > 5$.)*

---

## Proof

Fix an integer $m \ge 2$. Partition a set $V$ of $n = 5m + 5$ vertices into four pairwise disjoint sets:
$$V = \{v\} \sqcup A \sqcup B_1 \sqcup B_2,$$
where $|A| = 2m + 1$, $|B_1| = m + 2$, and $|B_2| = 2m + 1$.

Orient every unordered pair of distinct vertices in $V$ to form a tournament $T$ as follows:
1. **Edges incident to $v$:** $v \to a$ for all $a \in A$, and $b \to v$ for all $b \in B_1 \cup B_2$.
2. **Edges between $A, B_1, B_2$:**
   - $a \to b_1$ for all $a \in A$ and $b_1 \in B_1$;
   - $b_2 \to a$ for all $b_2 \in B_2$ and $a \in A$;
   - $b_1 \to b_2$ for all $b_1 \in B_1$ and $b_2 \in B_2$.
3. **Edges inside $A$:** Label $A = \{a_0, a_1, \ldots, a_{2m}\}$ and make $T[A]$ the regular circular tournament of order $2m + 1$, i.e., $a_i \to a_{(i+r) \bmod (2m+1)}$ for all $i \in \{0, \ldots, 2m\}$ and all $r \in \{1, \ldots, m\}$. (Every vertex of $A$ has out-degree exactly $m$ in $T[A]$.)
4. **Edges inside $B_1$ and $B_2$:** Orient $T[B_1]$ and $T[B_2]$ arbitrarily (for concreteness, make both transitive tournaments).

Since $\{v\}, A, B_1, B_2$ partition $V$ and every pair within each part and between each pair of distinct parts receives exactly one arc, $T$ is a valid tournament on $n = 1 + (2m+1) + (m+2) + (2m+1) = 5m + 5$ vertices.

### Step 1: $v$ is the unique vertex of minimum out-degree $\delta^+(T) = 2m + 1$.

Compute the out-degree $d^+(x)$ for every $x \in V$:
- **$x = v$:** $N^+(v) = A$, so $d^+(v) = |A| = 2m + 1$.
- **$x \in A$:** $N^+(x) = N^+_{T[A]}(x) \sqcup B_1$, so $d^+(x) = m + |B_1| = m + (m + 2) = 2m + 2$.
- **$x \in B_1$:** $N^+(x) \supseteq \{v\} \sqcup B_2$, so $d^+(x) \ge 1 + |B_2| = 1 + (2m + 1) = 2m + 2$.
- **$x \in B_2$:** $N^+(x) \supseteq \{v\} \sqcup A$, so $d^+(x) \ge 1 + |A| = 1 + (2m + 1) = 2m + 2$.

Thus $\delta^+(T) = 2m + 1$, and $v$ is the **unique** vertex of $T$ satisfying $d^+(x) = \delta^+(T)$.

### Step 2: $v$ belongs to at most $m + 2$ arc-disjoint $3$-cycles.

Suppose $C = (v, x, y, v)$ is any directed $3$-cycle in $T$ containing $v$.
- Because $vx$ is an arc, $x \in N^+(v) = A$.
- Because $yv$ is an arc, $y \in N^-(v) = B_1 \cup B_2$.
- Because $xy$ is an arc with $x \in A$, we must have $y \in N^+(x) \cap (B_1 \cup B_2)$. By rule (2), every arc between $A$ and $B_2$ is oriented from $B_2$ to $A$, so no arc goes from $A$ to $B_2$. Hence $y \in B_1$.

Therefore, every directed $3$-cycle through $v$ contains the directed arc $yv$ for some vertex $y \in B_1$. Since there are only $|B_1| = m + 2$ distinct arcs in $\{(y, v) : y \in B_1\}$, any collection of arc-disjoint directed $3$-cycles through $v$ has size at most
$$|B_1| = m + 2 < 2m + 1 = \delta^+(T)$$
(the strict inequality holds for every $m \ge 2$).

*(In fact, picking any $m + 2$ distinct vertices $a_0, \ldots, a_{m+1} \in A$ and pairing them with the $m + 2$ distinct vertices $b_0, \ldots, b_{m+1} \in B_1$ gives exactly $m + 2$ arc-disjoint $3$-cycles $(v, a_j, b_j, v)$.)*

Since $v$ is the unique vertex of minimum out-degree in $T$ and belongs to at most $m + 2 < \delta^+(T)$ arc-disjoint $3$-cycles, Florek's conjecture is **false**. $\blacksquare$

---

## Explicit Smallest Verified Instances

- **$T_{15}$ ($m = 2$):** $v = 0$, $A = \{1,2,3,4,5\}$, $B_1 = \{6,7,8,9\}$, $B_2 = \{10,11,12,13,14\}$, transitive on $B_1$ and $B_2$. Out-degrees: $d^+(0) = 5$, $d^+(a) = 6$, $d^+(B_1) = (9,8,7,6)$, $d^+(B_2) = (10,9,8,7,6)$. Unique min-out-degree vertex is $0$ ($\delta^+ = 5$), and all $20$ directed $3$-cycles through $0$ use one of the $4$ arcs $(6,0), (7,0), (8,0), (9,0)$, so at most $4$ are arc-disjoint.
- **$T_{14}$ ($m = 2$, $|B_2| = 4$):** $v = 0$, $A = \{1,2,3,4,5\}$, $B_1 = \{6,7,8,9\}$ with arcs $\{(6,7),(7,8),(8,9),(9,6),(6,8),(7,9)\}$ (internal out-degrees $2,2,1,1$), $B_2 = \{10,11,12,13\}$ transitive. Out-degrees: $d^+(0) = 5$, $d^+(a) = 6$, $d^+(B_1) = (7,7,6,6)$, $d^+(B_2) = (9,8,7,6)$. Unique min-out-degree vertex is $0$ ($\delta^+ = 5$), at most $4$ arc-disjoint $3$-cycles through $0$.
