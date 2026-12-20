# Disproof of Lai's Conjecture on Potentially $K_m - P_k$-Graphic Sequences (`arXiv:math/0409466v2`)

## Statement Refuted

In `arXiv:math/0409466v2` (and identically in `v1`), §1 L54–57 defines $P_k$ as a path on $k+1$ vertices ($k$ edges) and $K_m - P_k$ as the graph obtained from $K_m$ by removing the $k$ edges of a path $P_k$. The Conjecture (L221–222; also Abstract L27–29 and §1 L86–88) asserts:
$$\sigma(K_m - P_k, n) = (2m - 6)n - (m - 3)(m - 2) + 2 \qquad \text{for all } n \ge m \ge k + 1 \ge 4.$$

Let $T(m, n) := (2m - 6)n - (m - 3)(m - 2) + 2$. Recall that an $n$-term graphical sequence $S$ is **potentially $(K_m - P_k)$-graphical** if and only if some simple graph $G$ on $n$ vertices with degree sequence $S$ contains an $m$-vertex subset $U \subseteq V(G)$ such that the complement induced subgraph $\overline{G}[U]$ is isomorphic to a subgraph of $P_k \sqcup \overline{K}_{m-k-1}$ (equivalently, every component of $\overline{G}[U]$ is a path, $|E(\overline{G}[U])| \le k$, and the sum of the orders of the non-trivial components of $\overline{G}[U]$ is at most $k + 1$).

**Note on path-length convention:** If $P_k$ were instead interpreted as a path on $k$ vertices ($k - 1$ edges), then $P_{k-1} \subset P_k$, so $\overline{G}[U] \not\subseteq P_k$ immediately implies $\overline{G}[U] \not\subseteq P_{k-1}$. Hence every counterexample below refutes both conventions.

---

## Theorem 1 (Smallest Explicit Counterexample: $(m, k, n) = (7, 3, 8)$)

For $(m, k, n) = (7, 3, 8)$ (which satisfies $8 \ge 7 \ge 3 + 1 \ge 4$), the target degree sum is
$$T(7, 8) = (2 \cdot 7 - 6) \cdot 8 - (7 - 3)(7 - 2) + 2 = 64 - 20 + 2 = 46.$$
The sequence $S = (6, 6, 6, 6, 6, 6, 5, 5)$ is graphical, has $\sigma(S) = 46 = T(7, 8)$, and is **not** potentially $(K_7 - P_3)$-graphical. Consequently,
$$\sigma(K_7 - P_3, 8) \ge 48 > 46 = T(7, 8).$$

### Proof

In fact, Theorem 1 is the $m = 7$ instance of Theorem 2 below (and is also independently verified by exhaustive enumeration in `verify.py`). $\square$

---

## Theorem 2 (Minimal-Excess $k = 3$ Infinite Family for All $m \ge 7$ at $n = m + 1$)

For every integer $m \ge 7$, set $k = 3$ and $n = m + 1$ (so $n \ge m \ge k + 1 \ge 4$). Define
$$S_m := (\underbrace{m, \dots, m}_{m - 7},\, \underbrace{m - 1, \dots, m - 1}_{6},\, m - 2,\, m - 2).$$
Then $S_m$ is graphical, satisfies $\sigma(S_m) = T(m, m + 1)$, and is **not** potentially $(K_m - P_3)$-graphical. Therefore, for every $m \ge 7$,
$$\sigma(K_m - P_3, m + 1) \ge T(m, m + 1) + 2.$$

### Proof

1. **Exact degree sum.** The sequence $S_m$ has $(m - 7) + 6 + 2 = m + 1 = n$ terms (valid since $m \ge 7$), and
   $$T(m, m + 1) = (2m - 6)(m + 1) - (m - 3)(m - 2) + 2 = (2m^2 - 4m - 6) - (m^2 - 5m + 6) + 2 = m^2 + m - 10.$$
   Meanwhile,
   $$\sigma(S_m) = (m - 7)m + 6(m - 1) + 2(m - 2) = m^2 - 7m + 6m - 6 + 2m - 4 = m^2 + m - 10 = T(m, m + 1).$$
   *(At $m = 7$, $S_7 = (6, 6, 6, 6, 6, 6, 5, 5)$.)*

2. **Graphicness and complete classification of realizations.**
   A simple graph $G$ on $n = m + 1$ vertices realizes $S_m$ if and only if its complement $F = \overline{G}$ is a simple graph on $m + 1$ vertices with degree sequence
   $$(2, 2, 1, 1, 1, 1, 1, 1, \underbrace{0, \dots, 0}_{m-7}).$$
   (Since $m \ge 7$, $m - 7 \ge 0$.)
   - **Existence:** $F = P_3 \sqcup 2K_2 \sqcup \overline{K}_{m-7}$ uses $4 + 2 + 2 + (m - 7) = m + 1$ vertices and realizes this degree sequence, so $S_m$ is graphical.
   - **Classification:** Let $F$ be any simple graph with this degree sequence. Every vertex has degree at most $2$, and only $2$ vertices have degree $2$, so $F$ contains no cycle (any simple cycle has at least $3$ vertices of degree $2$). Therefore the $8$ non-isolated vertices of $F$ form a disjoint union of nontrivial paths. Since there are $6$ vertices of degree $1$ and every nontrivial path has exactly $2$ endpoints of degree $1$, there are exactly $3$ nontrivial path components, with $10/2 = 5$ edges in total. Distributing the $2$ vertices of degree $2$ among the $3$ paths gives exactly two possibilities (up to isomorphism):
     - **Case 1:** both degree-$2$ vertices lie in the same path, so $F \cong P_3 \sqcup 2K_2 \sqcup \overline{K}_{m-7}$.
     - **Case 2:** the two degree-$2$ vertices lie in different paths, so $F \cong 2P_2 \sqcup K_2 \sqcup \overline{K}_{m-7}$.

3. **No $m$-vertex induced subgraph embeds into $P_3$.**
   Let $U \subseteq V(G)$ be any $m$-vertex subset, and let $v$ be the unique vertex in $V(G) \setminus U$, so $\overline{G}[U] = F - v$.
   - If $d_F(v) \le 1$, then $|E(F - v)| = 5 - d_F(v) \ge 4 > 3 = |E(P_3)|$, so $F - v \not\subseteq P_3$.
   - If $d_F(v) = 2$ in Case 1, then $v$ is an internal vertex of the $4$-vertex path $P_3$, so removing $v$ deletes both incident edges and yields $P_3 - v \cong K_2 \sqcup K_1$ (one isolated leaf endpoint plus the remaining $K_2$ edge). Together with the two other $K_2$ components and $\overline{K}_{m-7}$, this gives $F - v \cong 3K_2 \sqcup \overline{K}_{m-6}$, which has $6$ non-isolated vertices, strictly more than $|V(P_3)| = 4$ (and matching number $3 > 2 = \nu(P_3)$). Hence $F - v \not\subseteq P_3$.
   - If $d_F(v) = 2$ in Case 2, then $v$ is the center of one $P_2$, so removing $v$ leaves $F - v \cong P_2 \sqcup K_2 \sqcup \overline{K}_{m-5}$, which has $5$ non-isolated vertices, strictly more than $|V(P_3)| = 4$ (and is a disconnected $3$-edge graph, whereas every $3$-edge subgraph of $P_3$ is $P_3$ itself). Hence $F - v \not\subseteq P_3$.

   Therefore no realization of $S_m$ contains $K_m - P_3$. Since $\sigma(S_m) = T(m, m + 1)$ and $\sigma(K_m - P_3, m + 1)$ is even, $\sigma(K_m - P_3, m + 1) \ge T(m, m + 1) + 2$. $\square$

---

## Theorem 3 (Infinite Counterexample Family for Every $k \ge 3$)

For every integer $r \ge 1$, every integer $k$ with $3 \le k \le r^2 + 3r + 2$, and every integer $m \ge r^2 + 4r + 4$, set $n := m + r$ and $e_r := (r + 1)(r + 4)/2 \in \mathbb{Z}_{>0}$. Define
$$S_{m,r} := (\underbrace{n - 1, \dots, n - 1}_{n - 2e_r},\, \underbrace{n - 2, \dots, n - 2}_{2e_r}).$$
Then $n \ge m \ge k + 1 \ge 4$, $S_{m,r}$ is graphical, $\sigma(S_{m,r}) = T(m, n)$, and $S_{m,r}$ is **not** potentially $(K_m - P_k)$-graphical. Hence
$$\sigma(K_m - P_k, n) \ge T(m, n) + 2.$$
In particular, for **every** integer $k \ge 3$, choosing any $r \ge 1$ with $r^2 + 3r + 2 \ge k$ yields infinitely many counterexamples $(m, k, m + r)$ (for all $m \ge r^2 + 4r + 4$).

### Proof

1. **Parameter validity.** Since $r \ge 1$, we have $n = m + r > m$. Since $k \le r^2 + 3r + 2$, we have $k + 1 \le r^2 + 3r + 3 < r^2 + 4r + 4 \le m$. Since $k \ge 3$, we have $k + 1 \ge 4$. Moreover, $r + 1$ and $r + 4$ have opposite parity, so $e_r = (r + 1)(r + 4)/2$ is a positive integer, and $n - 2e_r = (m + r) - (r^2 + 5r + 4) = m - (r^2 + 4r + 4) \ge 0$. Thus $S_{m,r}$ is a well-defined $n$-term sequence.

2. **Exact degree sum.**
   $$\begin{aligned}
   n(n - 1) - T(m, n)
   &= (m + r)^2 - (m + r) - \bigl[(2m - 6)(m + r) - (m - 3)(m - 2) + 2\bigr] \\
   &= (m^2 + 2mr + r^2 - m - r) - (2m^2 + 2mr - 6m - 6r) + (m^2 - 5m + 4) \\
   &= r^2 + 5r + 4 = (r + 1)(r + 4) = 2e_r.
   \end{aligned}$$
   Therefore $\sigma(S_{m,r}) = (n - 2e_r)(n - 1) + 2e_r(n - 2) = n(n - 1) - 2e_r = T(m, n)$.

3. **Unique realization up to isomorphism.** A simple graph $G$ on $n$ vertices realizes $S_{m,r}$ if and only if its complement $F = \overline{G}$ has degree sequence $(1^{2e_r}, 0^{n - 2e_r})$. Since $n \ge 2e_r$, there is a **unique** such simple graph up to isomorphism, namely $F \cong e_r K_2 \sqcup \overline{K}_{n - 2e_r}$ (a matching of $e_r$ disjoint edges plus $n - 2e_r$ isolated vertices). Thus $S_{m,r}$ is graphical.

4. **No $m$-vertex induced subgraph embeds into $P_k$.** Let $U \subseteq V(G)$ be any $m$-vertex subset, and set $R := V(G) \setminus U$, so $|R| = n - m = r$. Every vertex of $R$ has degree at most $1$ in $F$, hence is incident to at most $1$ edge of $e_r K_2$. Deleting $R$ therefore destroys at most $r$ edges of $e_r K_2$, so $\overline{G}[U] = F - R$ contains a matching of size at least
   $$e_r - r = \frac{r^2 + 5r + 4}{2} - r = \frac{r^2 + 3r + 4}{2}.$$
   Consequently $\overline{G}[U]$ has at least $2(e_r - r) = r^2 + 3r + 4$ non-isolated vertices. On the other hand, $P_k$ has only $k + 1 \le r^2 + 3r + 3 < r^2 + 3r + 4$ vertices (and maximum matching size $\lfloor(k+1)/2\rfloor \le (r^2+3r+2)/2 = e_r - r - 1 < e_r - r$). Therefore $\overline{G}[U]$ is not isomorphic to any subgraph of $P_k$, so $G[U]$ does not contain $K_m - P_k$.

   Since $F$ is unique up to isomorphism, no realization of $S_{m,r}$ contains $K_m - P_k$, and since $\sigma(K_m - P_k, n)$ is even, $\sigma(K_m - P_k, n) \ge T(m, n) + 2$. $\square$

---

## Remark (Further $k = 3$ Counterexamples at $n = m + 2$ and Beyond)

For every $m \ge 7$, $k = 3$, and $n = m + 2$ ($r = 2$), $n(n - 1) - T(m, n) = 2e_2 = 18$, so the sequence $((m + 1)^{m-7}, (m - 1)^9)$ (complement degree sequence $(2^9, 0^{m-7})$, realized by $3K_3 \sqcup \overline{K}_{m-7}$) satisfies $\sigma = T(m, m + 2)$. Every realization has a $9$-edge complement of maximum degree $2$; deleting any $2$ vertices removes at most $4$ edges, leaving at least $5 > 3 = |E(P_3)|$ edges, so no realization contains $K_m - P_3$. In particular, for $(m, k, n) = (7, 3, 9)$ the $6$-regular sequence $(6^9)$ fails ($\sigma = 54 = T(7, 9)$). More generally, for every $r \ge 2$, every $3 \le k \le (r^2 + r + 2)/2$, and every $m \ge (r^2 + 3r + 4)/2$, setting $n = m + r$ and taking complement degree sequence $(2^{e_r}, 0^{n - e_r})$ (realized by $C_{e_r} \sqcup \overline{K}_{n - e_r}$, valid since $e_r = (r+1)(r+4)/2 \ge 9 \ge 3$ and $n \ge e_r$) yields a graphical sequence with $\sigma = T(m, n)$ whose every realization has an $e_r$-edge complement of maximum degree $2$; deleting any $r$ vertices leaves at least $e_r - 2r = (r^2 + r + 4)/2 > k = |E(P_k)|$ edges, so no realization contains $K_m - P_k$.

Notice that this remark refutes the conjecture even more broadly (e.g., $(7, 3, 9)$ with $d = (6^9)$), and Theorem 3 establishes counterexamples for every $k \ge 3$ using an elementary unique-realization matching complement.
