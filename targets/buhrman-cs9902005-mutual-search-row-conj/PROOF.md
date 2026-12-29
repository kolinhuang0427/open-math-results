# Disproof of the Buhrman–Franklin–Garay–Hoepman–Tromp–Vitányi Row-Length Conjecture (Mutual Search)

**Target:** `buhrman-cs9902005-mutual-search-row-conj`
**Source:** Harry Buhrman, Matthew Franklin, Juan A. Garay, Jaap-Henk Hoepman, John Tromp, and Paul Vitányi, *Mutual Search*, `arXiv:cs/9902005v1 [cs.DS]` (2 Feb 1999), §6 ("Conclusion"), pp. 15–16; published in *Journal of the ACM* 46(4):517–536 (Jul 1999), `doi:10.1145/320211.320232` (preliminary version SODA 1998).
**Status:** Disproved (explicit infinite saturated even-cost family with unbounded violation $\Omega(n)$, plus proof that the smallest member $T_3$ on $n = 10$ sites is even globally cost-optimal).

---

## 1. Definitions and Exact Conjecture Statement

From `cs/9902005v1`, §2.1–2.4 (pp. 4–7) and §6 (pp. 15–16):

- **Definition 1 (MS algorithm):** An algorithm for Mutual Search on $n$ sites is an ordered tournament $T = (V, E, \prec)$, where $V = \{0, 1, \dots, n - 1\}$, $E$ is the edge set of a tournament on $V$ ($|E| = \binom{n}{2} = \frac{1}{2}n(n-1)$; for each unordered pair $\{i, j\}$ with $i \neq j$, exactly one of $(i, j)$ and $(j, i)$ belongs to $E$), and $\prec$ is a total order on $E$. For $i \in V$, $E_i := \{(i, j) \in E\}$ is *row $i$*, and $\deg(i) := |E_i|$ is its *length*. Let $d_{(0)} \le d_{(1)} \le \dots \le d_{(n-1)}$ denote the sorted row lengths, so $d_{(k)}$ is the length of the $(k+1)$st shortest row ($0 \le k \le n - 1$).
- **Definition 2 (Cost):** For any edge $e = (i, j) \in E$, define $E_u^{\prec e} := \{f \in E_u : f \prec e\}$ and $c(e) := |E_i^{\prec e}| + 1 + |E_j^{\prec e}|$. The *cost* of $T$ is $c(T) := \max_{e \in E} c(e)$.
- **Definition 3 (Saturated):** $T$ is *saturated* if $c(T) = \max_{i \in V} \deg(i)$.
- **Equivalence with retirement order (Definition 4):** Listing $E$ in reverse $\prec$-order (the *retirement order*, last query first), let $R$ be the set of edges retired strictly before $e = (i, j)$, and let $r(u) := |E_u \setminus R|$ be the number of unretired outgoing edges of $u$ immediately before $e$ is retired. Because $e \in E_i$ and $e \notin E_j$, we have $|E_i^{\prec e}| + 1 = |E_i \setminus R| = r(i)$ and $|E_j^{\prec e}| = |E_j \setminus R| = r(j)$, so $c(e) = r(i) + r(j)$ identically.
- **Lemma 6 (p. 7):** For any MS algorithm $T$ for $n$ sites with cost $c$ and any $k \in \{0, \dots, n - 1\}$, $d_{(k)} \le c/2 + k$. (In particular, for $k = 0$, $c \ge 2 d_{(0)}$.)

**Conjecture (`cs/9902005v1`, §6, pp. 15–16):**
> "Let $T$ be an algorithm for $n$ sites with cost $c$, such that no row is shorter than $\lfloor \frac{c}{2} \rfloor$. Then the $(k+1)$st shortest row of $T$ has length at most $(c+k)/2$."

---

## 2. Main Disproof Theorem

**Theorem.** *For every integer $m \ge 1$, there exists a saturated ordered tournament (MS algorithm) $T_m$ on $n = 3m + 1$ sites with even cost $c(T_m) = 2m$ (so $\lfloor c/2 \rfloor = c/2 = m$), minimum row length $d_{(0)} = m$, maximum row length $d_{(n-1)} = 2m = c$, and $(m+1)$st shortest row length*
$$d_{(m)} = 2m - \left\lceil \frac{m + 1}{4} \right\rceil.$$
*In particular, for $m = 3$ and for every integer $m \ge 5$,*
$$d_{(m)} > \frac{c + m}{2} = \frac{3m}{2},$$
*refuting the conjecture — even restricted to saturated, even-cost, optimally refined algorithms. Moreover:*
1. *The violation is unbounded and linear in $n$:*
   $$d_{(m)} - \frac{c + m}{2} = \frac{m}{2} - \left\lceil \frac{m + 1}{4} \right\rceil \ge \frac{m - 4}{4} = \frac{n - 13}{12} \xrightarrow{m \to \infty} +\infty,$$
   *so even the weakened bound $(c + k)/2 + O(1)$ fails.*
2. *The smallest counterexample $T_3$ ($n = 10$, $c = 6$, sorted row lengths $(3, 3, 3, 5, 5, 5, 5, 5, 5, 6)$, violating at $k = 3$ with $d_{(3)} = 5 > 4.5 = (6+3)/2$) is additionally **globally cost-optimal** among all MS algorithms on $10$ sites (matching $\mathrm{SR}_{10}$ at $c = 6$).*

---

## 3. Construction of $T_m$

Fix any integer $m \ge 1$, and set $b := 2m + 1$, $n := m + b = 3m + 1$, and $N := \frac{m(m+1)}{2}$. Partition $V := \{0, 1, \dots, 3m\}$ into
$$S := \{0, 1, \dots, m - 1\} \quad (|S| = m), \qquad B := \{m, m + 1, \dots, 3m\} \quad (|B| = 2m + 1),$$
and distinguish the vertex $v^* := 3m \in B$.

Orient the edges of the complete graph on $V$ as follows:
1. **Within $S$ (transitive tournament):** For all $0 \le s < s' \le m - 1$, orient $s \to s'$.
2. **Within $B$ (regular circulant tournament):** For all $0 \le i \le 2m$ and all $1 \le d \le m$, orient $(m + i) \to (m + ((i + d) \bmod (2m + 1)))$.
3. **Between $S$ and $B$:** For each $s \in \{0, \dots, m - 1\}$ and each $a \in \{0, \dots, s\}$, set
   $$p(s, a) := \frac{s(s + 1)}{2} + a \in \{0, \dots, N - 1\}, \qquad j(s, a) := p(s, a) \bmod 2m \in \{0, \dots, 2m - 1\},$$
   and orient $s \to (m + j(s, a))$. Orient every remaining pair between $S$ and $B$ from $B$ to $S$ (in particular, $v^* \to s$ for all $s \in S$).

Define the total order $\prec$ on $E$ by specifying its reverse (the retirement order, last query first) in $m + 1$ phases:
- **Phase $s$ (for $s = 0, 1, \dots, m - 1$, in increasing order of $s$):**
  1. **Substep 1:** Retire all edges $s \to s'$ with $s < s' \le m - 1$ (in any order).
  2. **Substep 2:** Retire all edges $s \to v$ with $v \in B$ (in any order).
  3. **Substep 3:** Retire all edges $v \to s$ with $v \in B$ (in any order).
- **Phase $m$:** Retire all edges $u \to v$ with $u, v \in B$ (in any order).

---

## 4. Proof

### 4.1 $T_m$ is a well-defined tournament and the retirement order partitions $E$

- **Within $S$:** Each unordered pair $\{s, s'\} \subseteq S$ ($s < s'$) gets the unique orientation $s \to s'$.
- **Within $B$:** Since $b = 2m + 1$ is odd, for any distinct $i, i' \in \{0, \dots, 2m\}$, the unique nonzero residue $d := (i' - i) \bmod (2m + 1)$ lies in $\{1, \dots, 2m\}$, and its negative $(i - i') \bmod (2m + 1) = 2m + 1 - d$ lies in $\{1, \dots, 2m\}$. Exactly one of $d$ and $2m + 1 - d$ belongs to $\{1, \dots, m\}$, so each unordered pair in $B$ receives a unique orientation.
- **Between $S$ and $B$:** For each fixed $s \in \{0, \dots, m - 1\}$, the $s + 1$ integers $p(s, 0), p(s, 1), \dots, p(s, s)$ are consecutive integers, and $s + 1 \le m < 2m$. Hence their residues $j(s, 0), \dots, j(s, s)$ modulo $2m$ are pairwise distinct elements of $\{0, \dots, 2m - 1\}$. Therefore each vertex $s \in S$ receives exactly $s + 1$ distinct outgoing edges into $\{m, \dots, 3m - 1\}$ (and none to $v^* = 3m$), and all other pairs between $S$ and $B$ are uniquely oriented from $B$ to $S$.
- **Retirement order:** Every directed edge belongs to exactly one of the four disjoint classes: $(s, s') \in S^2$ (Phase $s$, Substep 1), $(s, v) \in S \times B$ (Phase $s$, Substep 2), $(v, s) \in B \times S$ (Phase $s$, Substep 3), or $(u, v) \in B^2$ (Phase $m$). Thus the reverse of the retirement order is a valid total order $\prec$ on $E$.

### 4.2 Exact row lengths of $T_m$

- For every $s \in S$: $s$ has $(m - 1 - s)$ outgoing edges to $\{s+1, \dots, m-1\}$ and $(s + 1)$ outgoing edges to $B$, so
  $$\deg(s) = (m - 1 - s) + (s + 1) = m.$$
- For every $j \in \{0, \dots, 2m - 1\}$, let $t_j$ be the number of pairs $(s, a)$ ($0 \le s < m$, $0 \le a \le s$) such that $p(s, a) \equiv j \pmod{2m}$. Set $t_{2m} := 0$ (for $v^* = 3m$). As $(s, a)$ ranges over all such pairs, $p(s, a)$ traverses $\{0, 1, \dots, N - 1\}$ bijectively. Thus $t_j$ equals the number of $p \in \{0, \dots, N - 1\}$ with $p \equiv j \pmod{2m}$, so writing $N = 2mq + r$ with $0 \le r < 2m$, we have $t_j = q + 1$ for $0 \le j < r$ and $t_j = q$ for $r \le j < 2m$. In particular,
  $$\max_{0 \le j \le 2m - 1} t_j = \left\lceil \frac{N}{2m} \right\rceil = \left\lceil \frac{m(m + 1)}{4m} \right\rceil = \left\lceil \frac{m + 1}{4} \right\rceil.$$
- For every $v = m + j \in B$ ($0 \le j \le 2m$): $v$ has $m$ outgoing edges in $B$ and $m - t_j$ outgoing edges to $S$, so
  $$\deg(m + j) = 2m - t_j.$$
  In particular, $\deg(v^*) = 2m - 0 = 2m$.
- Check that $t_j \le m$ for all $m \ge 1$ and all $0 \le j \le 2m$: for $m = 1$, $N = 1$ and $t_j \le 1 = m$; for $m \ge 2$, $\lceil (m+1)/4 \rceil \le (m + 4)/4 \le m$ since $4 \le 3m$. Hence $\deg(v) \ge m$ for every $v \in B$.
- Because $|S| = m$, every $s \in S$ has $\deg(s) = m$, and every $v \in B$ has $\deg(v) \ge m$:
  - $d_{(0)} = m$,
  - $d_{(n-1)} = \deg(v^*) = 2m$,
  - $d_{(m)} = \min_{v \in B} \deg(v) = 2m - \max_{0 \le j \le 2m - 1} t_j = 2m - \left\lceil \frac{m + 1}{4} \right\rceil$.

### 4.3 Exact cost $c(T_m) = 2m$ (and saturation)

We bound the retiring cost $r(i) + r(j)$ of every edge $e = (i, j)$ in the retirement order above:

- **Phase $s$ ($0 \le s \le m - 1$), Substep 1 ($e = s \to s'$ with $s < s' \le m - 1$):** No outgoing edge of $s'$ has been retired before this edge (every prior edge started in $\{0, \dots, s\} \cup B$), so $r(s') = \deg(s') = m$. Also $r(s) \le \deg(s) = m$. Thus $r(s) + r(s') \le m + m = 2m$. At the end of Substep 1, $s$ has retired all $m - 1 - s$ outgoing edges in $S$, leaving $r(s) = s + 1$.
- **Phase $s$, Substep 2 ($e = s \to v$ with $v = m + j \in B$):** During Substep 2, $r(s) \le s + 1$. Let $a_v := |\{s' \in \{0, \dots, s - 1\} : s' \to v\}|$. Because $s \to v$ and $s \notin \{0, \dots, s - 1\}$, we have $t_j \ge a_v + 1$. The remaining $s - a_v$ vertices $s' \in \{0, \dots, s - 1\}$ satisfy $v \to s'$, and all $s - a_v$ edges $v \to s'$ were retired in Substep 3 of Phases $0, \dots, s - 1$. Therefore,
  $$r(v) = \deg(v) - (s - a_v) = (2m - t_j) - (s - a_v) = 2m - s - (t_j - a_v) \le 2m - s - 1.$$
  Hence $r(s) + r(v) \le (s + 1) + (2m - s - 1) = 2m$. At the end of Substep 2, $s$ has retired all $s + 1$ outgoing edges to $B$, leaving $r(s) = 0$.
- **Phase $s$, Substep 3 ($e = v \to s$ with $v \in B$):** At this point $r(s) = 0$ and $r(v) \le \deg(v) \le 2m$, so $r(v) + r(s) \le 2m$.
- **Phase $m$ ($e = u \to v$ with $u, v \in B$):** After Phases $0, \dots, m - 1$, every vertex $w \in B$ has retired all $m - t_{w-m}$ outgoing edges to $S$ and none of its $m$ outgoing edges in $B$. Thus $r(u) \le m$ and $r(v) \le m$ throughout Phase $m$, so $r(u) + r(v) \le 2m$.

Therefore $c(T_m) \le 2m$. Conversely, $c(T_m) \ge \max_{i \in V} \deg(i) = \deg(v^*) = 2m$ (and independently $c(T_m) \ge 2 d_{(0)} = 2m$ by Lemma 6 at $k = 0$). Hence **$c(T_m) = 2m$**, $T_m$ is **saturated**, and the underlying tournament itself has optimal cost $2m$.

### 4.4 Violation of the conjecture

Since $c = 2m$ is even, $\lfloor c/2 \rfloor = m = d_{(0)}$, so $T_m$ satisfies the hypothesis *"no row is shorter than $\lfloor c/2 \rfloor$"*. At $k = m$ (the $(m+1)$st shortest row),
$$2 d_{(m)} - (c + m) = 2\left(2m - \left\lceil \frac{m + 1}{4} \right\rceil\right) - 3m = m - 2\left\lceil \frac{m + 1}{4} \right\rceil.$$
Write $m = 4q + r'$ with $q \in \mathbb{Z}_{\ge 0}$ and $r' \in \{0, 1, 2, 3\}$; then $\lceil (m+1)/4 \rceil = q + 1$, so
$$2 d_{(m)} - (c + m) = (4q + r') - 2(q + 1) = 2q + r' - 2.$$
This is strictly positive whenever:
- $r' = 3$ and $q \ge 0$ (i.e., $m = 3, 7, 11, \dots$),
- $r' = 1$ and $q \ge 1$ (i.e., $m = 5, 9, 13, \dots$),
- $r' = 2$ and $q \ge 1$ (i.e., $m = 6, 10, 14, \dots$),
- $r' = 0$ and $q \ge 2$ (i.e., $m = 8, 12, 16, \dots$),

that is, for **$m = 3$ and every integer $m \ge 5$**. Moreover, since $\lceil (m+1)/4 \rceil \le (m + 4)/4$,
$$d_{(m)} - \frac{c + m}{2} = \frac{m - 2\lceil (m+1)/4 \rceil}{2} \ge \frac{m - 4}{4} = \frac{n - 13}{12} \xrightarrow{m \to \infty} +\infty.$$

### 4.5 Global cost-optimality of $T_3$ ($n = 10, c = 6$)

For $m = 3$, $n = 10$, $|E| = \binom{10}{2} = 45$, $c(T_3) = 6$, and the sorted row lengths of $T_3$ are $(3, 3, 3, 5, 5, 5, 5, 5, 5, 6)$ (at $k = 3$, $d_{(3)} = 5 > 4.5 = (6+3)/2$). Suppose for contradiction that some MS algorithm $T$ on $10$ sites had cost $c \le 5$. By Lemma 6, $d_{(k)} \le \lfloor 5/2 + k \rfloor$ for every $k \in \{0, \dots, 9\}$, and also $d_{(k)} \le c \le 5$. Therefore:
$$45 = \binom{10}{2} = \sum_{k=0}^{9} d_{(k)} \le 2 + 3 + 4 + 7 \cdot 5 = 44,$$
a contradiction. Thus no MS algorithm on $10$ sites has cost $\le 5$, so $c(T_3) = 6$ is globally optimal for $n = 10$ (matching $\mathrm{SR}_{10}$, which has cost $\lceil (2 - \sqrt{2})\cdot 9 \rceil = 6$). $\square$

---

## 5. Verification

`verify.py` (strict zero-float, zero-bitwise, pure-integer AST-audited, `imports == {'ast', 'sys'}`, only `+`, `-`, `*` in `ast.BinOp`) independently verifies:
1. $T_m$ is a valid tournament (no self-loops, every unordered pair oriented once, $|E| = n(n-1)/2$) for all $m \in \{1, \dots, 25\}$.
2. Exact row lengths match the theorem formulas ($d_{(0)} = m$, $d_{(n-1)} = 2m$, $d_{(m)} = 2m - \lceil (m+1)/4 \rceil$, checked without division via $4\lceil (m+1)/4 \rceil$).
3. Explicit retirement order $\prec$ partitions $E$ without duplicates and achieves maximum cost **exactly $2m$**, checked independently under BOTH Definition 4 (backward retirement) AND Definition 2 (chronological execution `c(e) = |E_i^{<e}| + 1 + |E_j^{<e}|`).
4. Greedy optimal refinement cost (Lemma 4) equals $2m$ for all $m \in \{1, \dots, 12\}$.
5. Conjecture hypothesis $2 d_{(0)} \ge c$ (in fact $= c$) and violation $2 d_{(m)} > c + m$ for $m = 3$ and all $m \in \{5, \dots, 25\}$, plus the linear lower bound $4(2 d_{(m)} - (c+m)) \ge 2(m - 4)$.
6. Global cost-optimality of $T_3$ ($n = 10$, $c = 6$): Lemma 6 sum bound for all $c \in \{0, \dots, 5\}$ gives $\le 44 < 45$.
7. Additional odd-cost small counterexample $n = 8, c = 5$ (sorted row lengths $(2, 2, 4, 4, 4, 4, 4, 4)$, violating at $k = 2$ with $4 > 3.5$) verified under both Definition 2 and Lemma 4.
