# Proof: $K_5^{\star 7} \notin \mathfrak{N}_c$ (Answer to Problem 6: YES)

We answer Problem 6 (`myproblem6`) of Petrosyan and Mkhitaryan (`arXiv:1411.0290v1`, `Article.tex` L1610–1613; *Discrete Mathematics* 339(7):1848–1860, 2016) in the **affirmative**: the finite, simple, undirected, connected graph $G = K_5^{\star 7}$ has $|V(G)| = 13$, $|E(G)| = 18$, maximum degree $\Delta(G) = 8 \in [4, 11]$, and admits no interval cyclic $t$-coloring for any positive integer $t$ (i.e., $K_5^{\star 7} \notin \mathfrak{N}_c$).

More generally, $K_5^{\star m} \notin \mathfrak{N}_c$ for every integer $m \ge 7$ (so for every integer $d \ge 8$ there is a connected simple graph $G$ with $\Delta(G) = d$ and $G \notin \mathfrak{N}_c$), and $m = 7$ is sharp since $K_5^{\star 6}$ admits an interval cyclic $7$-coloring.

---

## 1. Construction

Following Petrosyan and Mkhitaryan (`Article.tex` L1423–1431), for any integer $m \ge 1$ let $K_5^{\star m}$ be the simple undirected graph with
$$V(K_5^{\star m}) = \{v_1, v_2, v_3, v_4, v_5, u, w_1, \ldots, w_m\},$$
$$E(K_5^{\star m}) = \{v_i v_j : 1 \le i < j \le 5\} \cup \{v_1 u\} \cup \{u w_1, \ldots, u w_m\}.$$

For $m = 7$:
- $K_5^{\star 7}$ is finite, simple, undirected, and connected, with $|V| = 13$ and $|E| = 18$.
- Its degrees are $d(u) = 8$, $d(v_1) = 5$, $d(v_2) = d(v_3) = d(v_4) = d(v_5) = 4$, and $d(w_1) = \cdots = d(w_7) = 1$.
- Hence $\Delta(K_5^{\star 7}) = 8$, which satisfies $4 \le \Delta(K_5^{\star 7}) \le 11$.

(For any $m \ge 7$, $K_5^{\star m}$ is connected and simple with $\Delta(K_5^{\star m}) = m + 1 \ge 8$.)

---

## 2. Reduction to $H = K_5 + v_1 u$ and Parity-of-Coverage Lemma

Suppose for contradiction that for some $m \ge 7$, the graph $G = K_5^{\star m}$ admits an interval cyclic $t$-coloring $\alpha$ for some positive integer $t$. Relabel the color set $\{1, \ldots, t\}$ as $\mathbb{Z}_t = \{0, 1, \ldots, t-1\}$ (via $c \mapsto c - 1$).

1. **Lower bound on $t$:** Because $\alpha$ is a proper edge-coloring, $t \ge d_G(u) = m + 1 \ge 8$.
2. **Restriction to $H$:** Let $H = G - \{w_1, \ldots, w_m\}$, which has $6$ vertices and $|E(H)| = 11$ edges. For each $i \in \{1, \ldots, 5\}$, all edges of $G$ incident to $v_i$ lie in $H$, so
   $$S_i := S_H(v_i, \alpha) = S_G(v_i, \alpha)$$
   is a cyclic interval in $\mathbb{Z}_t$ of size $|S_1| = 5$ and $|S_2| = |S_3| = |S_4| = |S_5| = 4$.
   (Note that this holds even under the weaker definition that does not require all $t$ colors to be used.)
3. **Pairwise intersection:** For all $1 \le i < j \le 5$, the edge $v_i v_j$ lies in $E(H)$ and its color belongs to $S_i \cap S_j$, so
   $$S_i \cap S_j \neq \emptyset.$$
4. **Special color $c^*$:** Let $c^* := \alpha(v_1 u) \in S_1$.
5. **Color set $C$:** Let $C := \bigcup_{i=1}^5 S_i \subseteq \mathbb{Z}_t$. Every edge of $H$ has both endpoints in $V(K_5)$ except $v_1 u$ (whose color is $c^* \in S_1$), so $C$ is the exact set of colors used on $E(H)$. Consequently,
   $$t' := |C| \le |E(H)| = 11.$$

Define the coverage multiplicity $m(c) := |\{i \in \{1, 2, 3, 4, 5\} : c \in S_i\}|$.

**Lemma (Parity of Coverage).** *For every color $c \in \mathbb{Z}_t$,*
$$m(c) \equiv \mathbf{1}_{c = c^*} \pmod 2.$$
*In particular, $m(c)$ is odd if and only if $c = c^*$, and every $c \in C \setminus \{c^*\}$ satisfies $m(c) \in \{2, 4\}$.*

*Proof.* Because $\alpha$ is a proper edge-coloring, for each color $c$ and each $i \in \{1, \ldots, 5\}$, $c \in S_i$ iff exactly one edge of $H$ incident to $v_i$ has color $c$. Each edge of $K_5$ colored $c$ has two endpoints in $\{v_1, \ldots, v_5\}$ and therefore contributes $2$ to $m(c)$, while the edge $v_1 u$ has exactly one endpoint ($v_1$) in $\{v_1, \ldots, v_5\}$ and therefore contributes $1$ to $m(c^*)$ and $0$ to $m(c)$ for all $c \neq c^*$. Since $0 \le m(c) \le 5$, any even positive value of $m(c)$ lies in $\{2, 4\}$. $\square$

We split into two cases according to whether $t' < t$ or $t' = t$.

---

## 3. Case 1: $t' < t$ (covers all $t \ge 12$, and all proper-subset colorings for $8 \le t \le 11$)

Since $t' = |C| < t$, there exists a missing color $g \in \mathbb{Z}_t \setminus C$. Rotating all colors modulo $t$ by $c \mapsto (c - g - 1) \bmod t$ preserves all cyclic intervals and parity properties while ensuring $t - 1 \notin C$.

Hence every $S_i$ ($i = 1, \ldots, 5$) is a subset of $\{0, 1, \ldots, t - 2\}$ that is a cyclic interval in $\mathbb{Z}_t$ avoiding $t - 1$. Therefore no $S_i$ wraps around from $t - 1$ to $0$: each $S_i$ is an **ordinary integer interval** $S_i = [s_i, s_i + d_i - 1] \subset \mathbb{Z}$ with $d_1 = 5$ and $d_2 = d_3 = d_4 = d_5 = 4$.

Translating all integers by $-s_1$, we may assume $s_1 = 0$, so $S_1 = \{0, 1, 2, 3, 4\}$ and $c^* \in \{0, 1, 2, 3, 4\}$, while $s_2, s_3, s_4, s_5 \in \mathbb{Z}$.

Work in the Laurent polynomial ring $\mathbb{F}_2[x, x^{-1}]$. By the Parity Lemma,
$$\sum_{c \in \mathbb{Z}} m(c) x^c = x^{c^*} \quad \text{in } \mathbb{F}_2[x, x^{-1}].$$
For any ordinary integer interval $I = [s, s + d - 1]$, we have $(1 + x)\sum_{c \in \mathbb{Z}} \mathbf{1}_I(c) x^c = x^s + x^{s+d}$ in $\mathbb{F}_2[x, x^{-1}]$. Multiplying the parity identity by $(1 + x)$ therefore gives
$$(1 + x^5) + (1 + x^4) P(x) = x^{c^*}(1 + x) \quad \text{in } \mathbb{F}_2[x, x^{-1}],$$
where $P(x) := x^{s_2} + x^{s_3} + x^{s_4} + x^{s_5}$. Rearranging,
$$(1 + x^4) P(x) = L_{c^*}(x) := 1 + x^5 + x^{c^*}(1 + x) \in \mathbb{F}_2[x].$$
Since $L_{c^*}(x) \in \mathbb{F}_2[x]$ and the lowest-degree term of $1 + x^4$ is $1$, the Laurent polynomial $P(x)$ cannot have any negative-degree term (otherwise multiplying by $1 + x^4$ would leave that term nonzero). Thus $P(x) \in \mathbb{F}_2[x]$, and $1 + x^4$ must divide $L_{c^*}(x)$ in $\mathbb{F}_2[x]$.

Check all five values $c^* \in \{0, 1, 2, 3, 4\}$ in $\mathbb{F}_2[x]$:
- $c^* = 0$: $L_0(x) = x + x^5 = x(1 + x^4)$, so $P(x) = x$.
- $c^* = 1$: $L_1(x) = 1 + x + x^2 + x^5 = x(1 + x^4) + (1 + x^2)$, remainder $1 + x^2 \neq 0$.
- $c^* = 2$: $L_2(x) = 1 + x^2 + x^3 + x^5 = x(1 + x^4) + (1 + x + x^2 + x^3)$, remainder $1 + x + x^2 + x^3 \neq 0$.
- $c^* = 3$: $L_3(x) = 1 + x^3 + x^4 + x^5 = (x + 1)(1 + x^4) + (x + x^3)$, remainder $x + x^3 \neq 0$.
- $c^* = 4$: $L_4(x) = 1 + x^4 = 1 \cdot (1 + x^4)$, so $P(x) = 1$.

In the only two divisible cases ($c^* = 0$ and $c^* = 4$), we obtain $P(1) = 1$ in $\mathbb{F}_2$. This contradicts $P(1) = 1^{s_2} + 1^{s_3} + 1^{s_4} + 1^{s_5} = 4 \equiv 0 \pmod 2$.

---

## 4. Case 2: $t' = t$ (so $8 \le t \le 11$ and $C = \mathbb{Z}_t$)

Rotate colors modulo $t$ so that $S_1 = \{0, 1, 2, 3, 4\}$; thus $c^* \in \{0, 1, 2, 3, 4\}$. Because $C = \mathbb{Z}_t$, every $c \in \mathbb{Z}_t$ satisfies $m(c) \ge 1$. Combined with the Parity Lemma, $m(c) \in \{2, 4\}$ for every $c \in \mathbb{Z}_t \setminus \{c^*\}$, and $m(c^*) \in \{1, 3, 5\}$. Moreover, $\sum_{c \in \mathbb{Z}_t} m(c) = 5 + 4 + 4 + 4 + 4 = 21$.

We eliminate each $t \in \{8, 9, 10, 11\}$ separately.

### Subcase $t = 8$
Every cyclic interval of length $4$ in $\mathbb{Z}_8$ contains *exactly one* element from each antipodal pair $\{c, c + 4\}$. Summing over $S_2, S_3, S_4, S_5$ yields
$$m(c) + m(c + 4) = \mathbf{1}_{S_1}(c) + \mathbf{1}_{S_1}(c + 4) + 4 \quad \text{for all } c \in \mathbb{Z}_8.$$
- At $c = 2$: $2 \in S_1$ and $6 \notin S_1$, so $m(2) + m(6) = 5$ (odd), forcing $c^* \in \{2, 6\}$.
- At $c = 3$: $3 \in S_1$ and $7 \notin S_1$, so $m(3) + m(7) = 5$ (odd), forcing $c^* \in \{3, 7\}$.

This contradicts $\{2, 6\} \cap \{3, 7\} = \emptyset$.

### Subcase $t = 9$
Write each $S_i = \{s_i, s_i + 1, s_i + 2, s_i + 3\} \subset \mathbb{Z}_9$ ($i = 2, 3, 4, 5$). Working in $\mathbb{F}_2[x]/(x^9 - 1)$, the Parity Lemma gives $\sum_{c \in \mathbb{Z}_9} m(c) x^c = x^{c^*}$, and multiplying by $(1 + x)$ gives
$$(1 + x^5) + (1 + x^4) P(x) = x^{c^*}(1 + x) \quad \text{in } \mathbb{F}_2[x]/(x^9 - 1),$$
where $P(x) := x^{s_2} + x^{s_3} + x^{s_4} + x^{s_5}$. Since $P(x)$ is a sum of $4$ monomials over $\mathbb{F}_2$, its Hamming weight (number of nonzero coefficients) belongs to $\{0, 2, 4\}$.

Set $z := x^4$ in $\mathbb{F}_2[x]/(x^9 - 1)$. Since $4 \cdot 7 = 28 \equiv 1 \pmod 9$, we have $x = z^7$ and $x^5 = z^{35} = z^8$, giving an isomorphism with $\mathbb{F}_2[z]/(z^9 - 1)$ in which
$$(1 + z) P(z^7) = (1 + z^8) + z^{7c^*}(1 + z^7) \quad \text{in } \mathbb{F}_2[z]/(z^9 - 1).$$
Let $A := \sum_{k=0}^8 z^k \in \mathbb{F}_2[z]/(z^9 - 1)$. Since $(1 + z)A = 0$ and $(1 + z)\sum_{k=0}^{r-1} z^k = 1 + z^r$, we have (exponents taken modulo $9$):
- $1 + z^8 = (1 + z)(A + z^8)$, and
- $z^{7c^*}(1 + z^7) = (1 + z)(A + z^{7c^* + 7} + z^{7c^* + 8})$.

Adding these gives $(1 + z)\big(P(z^7) + Q_{c^*}(z)\big) = 0$ in $\mathbb{F}_2[z]/(z^9 - 1)$, where
$$Q_{c^*}(z) := z^8 + z^{7c^* + 7} + z^{7c^* + 8}.$$
Any $f(z) = \sum_{k=0}^8 f_k z^k \in \mathbb{F}_2[z]/(z^9 - 1)$ satisfying $(1 + z) f(z) = 0$ obeys $f_k = f_{k-1}$ for all $k \in \mathbb{Z}_9$, so $f(z) \in \{0, A\}$. Therefore $P(z^7) \in \{Q_{c^*}, Q_{c^*} + A\}$.

Evaluating $Q_{c^*}$ (exponents mod $9$) for all $c^* \in \{0, 1, 2, 3, 4\}$:
- $c^* = 0$: $Q_0 = z^8 + z^7 + z^8 = z^7$ — Hamming weights of $Q_0, Q_0 + A$ are $1, 8$.
- $c^* = 1$: $Q_1 = z^8 + z^5 + z^6$ — Hamming weights $3, 6$.
- $c^* = 2$: $Q_2 = z^8 + z^3 + z^4$ — Hamming weights $3, 6$.
- $c^* = 3$: $Q_3 = z^8 + z^1 + z^2$ — Hamming weights $3, 6$.
- $c^* = 4$: $Q_4 = z^8 + z^8 + 1 = 1$ — Hamming weights $1, 8$.

Since $z^k \mapsto x^{4k}$ is a permutation of the monomial basis, the Hamming weight of $P(x)$ equals that of $P(z^7)$, which lies in $\{1, 3, 6, 8\}$. This contradicts $\mathrm{wt}(P(x)) \in \{0, 2, 4\}$.

### Subcase $t = 10$
Let $R := \mathbb{Z}_{10} \setminus S_1 = \{5, 6, 7, 8, 9\}$. Because $c^* \in S_1$, every $c \in R$ satisfies $m(c) \in \{2, 4\}$, so $\Sigma_R := \sum_{c \in R} m(c)$ is an even integer with $\Sigma_R \ge 10$.

For each $i \in \{2, 3, 4, 5\}$, $S_i$ is a cyclic interval of length $4$ intersecting $S_1$. Thus $|S_i \cap R| \le 3$, with equality if and only if $S_i \in \{A, B\}$, where
$$A := \{4, 5, 6, 7\} \quad \text{and} \quad B := \{7, 8, 9, 0\}.$$
Therefore $\Sigma_R \le 4 \cdot 3 = 12$, so $\Sigma_R \in \{10, 12\}$.

- **If $\Sigma_R = 12$:** Every $S_i$ ($i \in \{2, 3, 4, 5\}$) belongs to $\{A, B\}$. None of $A, B$ intersects $\{1, 2, 3\}$, so $m(1) = m(2) = m(3) = 1$, giving three odd colors and contradicting the Parity Lemma.
- **If $\Sigma_R = 10$:** Since $m(c) \ge 2$ for all $c \in R$, we have $m(5) = m(6) = m(7) = m(8) = m(9) = 2$. The *only* cyclic intervals of length $4$ in $\mathbb{Z}_{10}$ that intersect $S_1$ and contain $7$ are $A$ and $B$. Hence $m(7) = 2$ forces exactly two of $S_2, S_3, S_4, S_5$ to lie in $\{A, B\}$, while the remaining two intervals $T_1, T_2$ avoid $7$ and intersect $S_1$. Thus each of $T_1, T_2$ is contained in either $\{1, 2, 3, 4, 5, 6\}$ or $\{8, 9, 0, 1, 2, 3\}$.
  - **Two copies of $A$, zero of $B$:** Together they cover $5, 6, 7$ twice each and miss $8, 9$, so both $T_1$ and $T_2$ must contain both $8$ and $9$. The unique length-$4$ interval in $\{1,2,3,4,5,6\} \cup \{8,9,0,1,2,3\}$ (as separate arcs) containing $\{8, 9\}$ is $\{8, 9, 0, 1\}$. Hence $T_1 = T_2 = \{8, 9, 0, 1\}$, yielding $m(4) = 1 + 2 = 3$ and $m(0) = 1 + 2 = 3$ — two odd colors, contradiction.
  - **Zero copies of $A$, two of $B$:** Symmetric under the reflection $c \mapsto (4 - c) \bmod 10$ (which fixes $S_1$, swaps $A \leftrightarrow B$, and swaps $0 \leftrightarrow 4$), giving $m(0) = m(4) = 3$, contradiction.
  - **One copy of $A$, one of $B$:** Together they cover $5, 6, 8, 9$ once each and $7$ twice, so $T_1, T_2$ together must cover each of $5, 6, 8, 9$ once. The unique length-$4$ interval in $\{1, 2, 3, 4, 5, 6\}$ containing $6$ is $\{3, 4, 5, 6\}$, and the unique length-$4$ interval in $\{8, 9, 0, 1, 2, 3\}$ containing $8$ is $\{8, 9, 0, 1\}$. Thus $\{T_1, T_2\} = \{\{3, 4, 5, 6\}, \{8, 9, 0, 1\}\}$, yielding $m(4) = 1 + 1 + 1 = 3$ and $m(0) = 1 + 1 + 1 = 3$ — two odd colors, contradiction.

### Subcase $t = 11$
Because $m(c) \ge 2$ for all $10$ colors $c \in \mathbb{Z}_{11} \setminus \{c^*\}$ and $m(c^*) \ge 1$, we have
$$21 = \sum_{c \in \mathbb{Z}_{11}} m(c) \ge 10 \cdot 2 + 1 = 21.$$
Equality holds throughout: $m(c^*) = 1$ and $m(c) = 2$ for all $c \in \mathbb{Z}_{11} \setminus \{c^*\}$. Consequently,
$$\sum_{i=2}^5 |S_i \cap S_1| = \sum_{c \in S_1} (m(c) - 1) = 4 \cdot 1 + 0 = 4.$$
Since $|S_i \cap S_1| \ge 1$ for each $i \in \{2, 3, 4, 5\}$, every $S_i$ meets $S_1 = \{0, 1, 2, 3, 4\}$ in *exactly one* color. A cyclic interval of length $4$ in $\mathbb{Z}_{11}$ meeting $\{0, 1, 2, 3, 4\}$ in exactly one element must be either $\{4, 5, 6, 7\}$ or $\{8, 9, 10, 0\}$, and in either case hits $\{0, 4\}$. Hence
$$(m(0) - 1) + (m(4) - 1) = \sum_{i=2}^5 |S_i \cap \{0, 4\}| = 4,$$
contradicting $m(0) \le 2$ and $m(4) \le 2$.

---

## 5. Conclusion

All cases yield a contradiction. Hence $K_5^{\star 7} \notin \mathfrak{N}_c$ (and $K_5^{\star m} \notin \mathfrak{N}_c$ for every $m \ge 7$). Since $K_5^{\star 7}$ is a finite, simple, undirected, connected graph with $\Delta(K_5^{\star 7}) = 8 \in [4, 11]$, the answer to Problem 6 of Petrosyan and Mkhitaryan (`arXiv:1411.0290v1`) is **yes**.

*(Sharpness remark: $K_5^{\star 6}$ has $\Delta = 7$ and belongs to $\mathfrak{N}_c$, as verified explicitly in `verify.py` via a cyclic interval $7$-coloring. The remaining open range for connected graphs $G \notin \mathfrak{N}_c$ is therefore reduced from $4 \le \Delta(G) \le 11$ to $4 \le \Delta(G) \le 7$.)*
