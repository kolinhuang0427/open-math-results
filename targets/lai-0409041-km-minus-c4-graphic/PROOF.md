# Disproof of Lai's Conjecture on $\sigma(K_m - C_4, n)$ (`arXiv:math/0409041v2`)

**Verdict: FALSE (DISPROVED unconditionally).**

Let
$$T(m, n) := (2m - 6)n - (m - 3)(m - 2) + 2.$$
Chunhui Lai (`arXiv:math/0409041v2`, `Km-C4.tex` L198–199; *JCMCC* **61** (2007), 59–63) conjectured that for all integers $n \ge m \ge 4$,
$$\sigma(K_m - C_4, n) = T(m, n).$$
Note that $T(m, n)$ is always even because $(m - 3)(m - 2)$ is a product of two consecutive integers. We refute this conjecture unconditionally — with strictly positive degree sequences throughout — at $(m, n) = (7, 8)$, for every $m \ge 7$ at $n = m + 1$, and for every fixed gap $r = n - m \ge 1$ for all $m \ge r^2 + 4r + 4$.

*(Disclosure: the extremal sequences $S_m$ and $S_{m,r}$ coincide with those in the swarm's separate report `targets/lai-0409466-km-minus-pk-graphic/` refuting Lai's distinct $K_m - P_k$ conjecture in `arXiv:math/0409466`; the obstruction proof below is tailored to $K_m - C_4$.)*

---

## Lemma 1 (Complement Criterion)

Let $G$ be a simple graph of order $n$, let $H = \overline{G}$ be its complement, and let $4 \le m \le n$. If $G$ contains $K_m - C_4$ as a subgraph, then there exists an $m$-vertex subset $U \subseteq V(G)$ such that $H[U]$ has **at most $4$ non-isolated vertices** (vertices of degree at least $1$ in $H[U]$).

**Proof.** Suppose $G$ contains a copy of $K_m - C_4$ on an $m$-vertex subset $U \subseteq V(G)$. Every edge of $K_m$ on $U$ outside the four edges of the removed $4$-cycle $C_4$ belongs to $E(G[U])$. Consequently, $E(H[U]) \subseteq E(C_4)$, where $C_4$ is a $4$-cycle on four vertices of $U$. Therefore, every vertex of $U$ outside those four vertices has degree $0$ in $H[U]$, so $H[U]$ has at most $4$ non-isolated vertices. $\square$

---

## Theorem 1 (Minimal $n = m + 1$ Counterexample: $m = 7, n = 8$)

For $m = 7$ and $n = 8$, the sequence
$$S = (6, 6, 6, 6, 6, 6, 5, 5) = (6^6, 5^2)$$
is a strictly positive graphic sequence with $\sigma(S) = 46 = T(7, 8)$, yet no simple realization of $S$ contains $K_7 - C_4$ as a subgraph. Hence
$$\sigma(K_7 - C_4, 8) \ge 48 > 46 = T(7, 8).$$

**Proof.**
1. **Degree sum:** $\sigma(S) = 6 \cdot 6 + 2 \cdot 5 = 46$, and
   $$T(7, 8) = (2 \cdot 7 - 6) \cdot 8 - (7 - 3)(7 - 2) + 2 = 64 - 20 + 2 = 46.$$
2. **Graphicness:** The complementary sequence on $8$ vertices is $\overline{S} = (7 - d_i)_{i=1}^8 = (2, 2, 1, 1, 1, 1, 1, 1) = (2^2, 1^6)$, which is realized by the simple graph $P_4 \sqcup 2K_2$ (edges $\{0,1\},\{1,2\},\{2,3\},\{4,5\},\{6,7\}$), so $S$ is realized by its complement.
3. **No realization contains $K_7 - C_4$:** Let $G$ be any simple realization of $S$, and let $H = \overline{G}$ be its complement. Then $H$ is a simple $8$-vertex graph with degree sequence $(2^2, 1^6)$, so $|E(H)| = 5$. Consider any $7$-vertex subset $U = V(H) \setminus \{v\}$, and let $n_1, n_2$ denote the numbers of vertices of degrees $1$ and $2$, respectively, in $H[U] = H - v$. Since $\Delta(H - v) \le \Delta(H) = 2$, every non-isolated vertex of $H - v$ has degree $1$ or $2$, and the degree sum satisfies $2n_2 + n_1 = 2|E(H - v)| = 2(5 - \deg_H(v))$.
   - If $\deg_H(v) = 2$: $H - v$ has $3$ edges, so $2n_2 + n_1 = 6$. Since $v$ is one of the two degree-$2$ vertices of $H$, at most one vertex of $H - v$ has degree $2$, i.e., $n_2 \le 1$. Thus the number of non-isolated vertices in $H - v$ is
     $$n_1 + n_2 = 6 - n_2 \ge 5 > 4.$$
   - If $\deg_H(v) = 1$: $H - v$ has $4$ edges, so $2n_2 + n_1 = 8$. Since $H$ has only two vertices of degree $2$, we have $n_2 \le 2$. Thus the number of non-isolated vertices in $H - v$ is
     $$n_1 + n_2 = 8 - n_2 \ge 6 > 4.$$

   In every case, $H[U]$ has at least $5 > 4$ non-isolated vertices. By Lemma 1, $G$ cannot contain $K_7 - C_4$ as a subgraph. Because $\sigma(K_7 - C_4, 8)$ is an even integer strictly greater than $\sigma(S) = 46$, we conclude $\sigma(K_7 - C_4, 8) \ge 48 > 46 = T(7, 8)$. $\square$

---

## Theorem 2 (Infinite Family for $n = m + 1$, All $m \ge 7$)

For every integer $m \ge 7$, setting $n = m + 1$, the strictly positive graphic sequence
$$S_m = \bigl(m^{m-7},\, (m-1)^6,\, (m-2)^2\bigr)$$
satisfies $\sigma(S_m) = T(m, m+1)$ and is not potentially $(K_m - C_4)$-graphic. Hence $\sigma(K_m - C_4, m+1) \ge T(m, m+1) + 2$ for all $m \ge 7$.

**Proof.**
1. **Length, positivity, and degree sum:** $S_m$ has length $(m - 7) + 6 + 2 = m + 1 = n$, and every entry is at least $m - 2 \ge 5 > 0$. Its sum is
   $$\sigma(S_m) = m(m - 7) + 6(m - 1) + 2(m - 2) = m^2 + m - 10.$$
   Meanwhile,
   $$T(m, m+1) = (2m - 6)(m + 1) - (m - 3)(m - 2) + 2 = (2m^2 - 4m - 6) - (m^2 - 5m + 6) + 2 = m^2 + m - 10.$$
2. **Graphicness:** The complement sequence is $\overline{S}_m = (2^2, 1^6, 0^{m-7})$, realized by $P_4 \sqcup 2K_2 \sqcup \overline{K}_{m-7}$.
3. **Avoidance:** For any simple realization $G$ of $S_m$, the complement $H = \overline{G}$ consists of a simple $8$-vertex subgraph $H_0$ with degree sequence $(2^2, 1^6)$ together with $m - 7$ isolated vertices. For any $m$-vertex subset $U = V(H) \setminus \{v\}$:
   - If $v$ is isolated in $H$, then $H[U]$ contains all $8 > 4$ non-isolated vertices of $H_0$.
   - If $v \in V(H_0)$, then the non-isolated vertices of $H[U]$ are those of $H_0 - v$, of which there are at least $5 > 4$ by the proof of Theorem 1.

   By Lemma 1, $G$ does not contain $K_m - C_4$. Since $T(m, m+1)$ is even, $\sigma(K_m - C_4, m+1) \ge T(m, m+1) + 2$. $\square$

---

## Theorem 3 (Infinite Family for Every Gap $r = n - m \ge 1$)

For every integer $r \ge 1$ and every integer $m \ge r^2 + 4r + 4$, let $n = m + r$ and $e_r = \frac{(r+1)(r+4)}{2}$. Then the strictly positive graphic sequence
$$S_{m,r} = \bigl((n-1)^{n - 2e_r},\, (n-2)^{2e_r}\bigr)$$
satisfies $\sigma(S_{m,r}) = T(m, n)$ and is not potentially $(K_m - C_4)$-graphic. Hence $\sigma(K_m - C_4, m+r) \ge T(m, m+r) + 2$.

**Proof.**
1. **Well-definedness, positivity, and degree sum:** Since $(r+1)$ and $(r+4)$ have opposite parity, $e_r \in \mathbb{Z}_{\ge 5}$, and $2e_r = r^2 + 5r + 4$. Thus
   $$n - 2e_r = (m + r) - (r^2 + 5r + 4) = m - (r^2 + 4r + 4) \ge 0,$$
   and every term of $S_{m,r}$ is at least $n - 2 \ge 2e_r - 2 \ge 8 > 0$. The degree sum is
   $$\sigma(S_{m,r}) = n(n - 1) - 2e_r = (m+r)(m+r-1) - (r^2 + 5r + 4) = m^2 + (2r - 1)m - 6r - 4.$$
   On the other hand,
   $$T(m, m+r) = (2m - 6)(m + r) - (m - 3)(m - 2) + 2 = (2m^2 + 2mr - 6m - 6r) - (m^2 - 5m + 6) + 2 = m^2 + (2r - 1)m - 6r - 4.$$
2. **Graphicness and unique complement:** The complementary sequence $\overline{S}_{m,r} = (1^{2e_r}, 0^{n - 2e_r})$ is uniquely realized (up to isomorphism) by $H = e_r K_2 \sqcup \overline{K}_{n - 2e_r}$, since every vertex has degree at most $1$ and therefore the $2e_r$ degree-$1$ vertices must be partitioned into $e_r$ disjoint edges.
3. **Avoidance:** Let $U \subseteq V(H)$ be any subset of size $m = n - r$. Deleting $n - m = r$ vertices from $H$ removes at most $r$ edges from the matching $e_r K_2$, leaving at least
   $$e_r - r = \frac{r^2 + 5r + 4 - 2r}{2} = \frac{r^2 + 3r + 4}{2} \ge 4$$
   disjoint edges in $H[U]$. Hence $H[U]$ has at least $2(e_r - r) = r^2 + 3r + 4 \ge 8 > 4$ non-isolated vertices. By Lemma 1, the unique realization $G = \overline{H}$ does not contain $K_m - C_4$. Therefore $\sigma(K_m - C_4, m+r) \ge T(m, m+r) + 2$. $\square$

For the smallest instance $(r, m, n) = (1, 9, 10)$, $e_1 = 5$ and $S_{9,1} = (8^{10})$ has $\sigma = 80 = T(9, 10)$, unique complement $5K_2$, and every $9$-vertex subgraph of $5K_2$ contains $4K_2$ ($8 > 4$ non-isolated vertices).

---

## Remark (Boundary Cases $n = m$ and $m \le 6$)

- For $n = m \ge 4$, $n(n - 1) - T(m, m) = 4$, so every complement graph of a sequence with $\sigma(S) \ge T(m, m)$ has at most $2$ edges, which is always a subgraph of $C_4$ (empty, $K_2$, $2K_2$, or $P_3$, plus isolated vertices). Together with Lai's Theorem 1 lower bound $\sigma(K_m - C_4, n) \ge T(m, n)$, equality holds for $n = m$.
- For $n = m + 1$, every complement graph has $5$ edges. Exhaustive enumeration (checked in `verify.py`) confirms that no $5$-edge degree sequence forces avoidance of $K_m - C_4$ at $(m, n) = (5, 6)$ or $(6, 7)$, consistent with Lai's Theorem 2 ($m = 5$) and Hu–Lai's characterization (`arXiv:0901.1356`, proving $\sigma(K_6 - C_4, n) = 6n - 10$ for all $n \ge 6$). Hence $(m, n) = (7, 8)$ is the minimal $(m, n)$ with $n = m + 1$ for which the conjecture fails.
