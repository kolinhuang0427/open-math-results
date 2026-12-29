# Complete Proof of the Behsaz–Hatami–Mahmoodian Conjecture (`arXiv:1008.3208v1`)

We prove the conjecture of B. Behsaz, P. Hatami, and E. S. Mahmoodian (*"On minimum vertex cover of generalized Petersen graphs"*, *Australasian Journal of Combinatorics* **40**:253–264, 2008; `arXiv:1008.3208v1`, L862–864):

### Theorem
*For all natural numbers $n$ and $k$ with $n > 2k \ge 2$, the generalized Petersen graph $P(n, k)$ satisfies*
$$\beta(P(n, k)) \le n + \left\lceil \frac{n}{5} \right\rceil.$$

### Equivalence to Independence Number
For any $n > 2k \ge 2$, $P(n, k)$ has vertex set $V = \{u_i, v_i : i \in \mathbb{Z}_n\}$ of cardinality $2n$ and edge set
$$E = \{u_i u_{i+1},\; u_i v_i,\; v_i v_{i+k} : i \in \mathbb{Z}_n\}$$
(all indices modulo $n$). Since $\alpha(G) + \beta(G) = |V(G)|$ for every simple graph $G$, we have
$$\beta(P(n, k)) \le n + \left\lceil \frac{n}{5} \right\rceil \iff \alpha(P(n, k)) \ge 2n - \left(n + \left\lceil \frac{n}{5} \right\rceil\right) = n - \left\lceil \frac{n}{5} \right\rceil = \left\lfloor \frac{4n}{5} \right\rfloor.$$
*(Identity check: write $n = 5q + s$ with $s \in \{0, 1, 2, 3, 4\}$; for $s = 0$, $n - \lceil n/5 \rceil = 4q = \lfloor 4n/5 \rfloor$; for $s \in \{1, 2, 3, 4\}$, $n - \lceil n/5 \rceil = 4q + s - 1 = \lfloor 4q + 4s/5 \rfloor = \lfloor 4n/5 \rfloor$ since $s - 1 \le 4s/5 < s$.)*

Thus it suffices to prove $\alpha(P(n, k)) \ge \lfloor 4n/5 \rfloor$ for all integers $n, k$ with $n > 2k \ge 2$. The proof is completely self-contained.

---

## 1. Two Short Lemmas

### Lemma 1 (Circle-Packing Lower Bound)
*Let $n > 2k \ge 2$ and let $a \in \{1, \dots, n - 1\}$ be any integer. Let $b := ak \bmod n \in \{0, \dots, n - 1\}$, and set*
$$L_1 := \min(a, n - a), \qquad L_2 := \min(b, n - b).$$
*Then $\alpha(P(n, k)) \ge L_1 + L_2$.*

**Proof.** Note that $0 \le L_1 \le \lfloor n/2 \rfloor$ and $0 \le L_2 \le \lfloor n/2 \rfloor$, hence $0 \le L_1 + L_2 \le 2\lfloor n/2 \rfloor \le n$. Thus $[0, L_1) := \{0, \dots, L_1 - 1\}$ and $[L_1, L_1 + L_2) := \{L_1, \dots, L_1 + L_2 - 1\}$ are disjoint subsets of $\{0, \dots, n - 1\}$ (taking $[x, x) = \emptyset$).

For each $t \in \{0, \dots, n - 1\}$, define
$$I_t := \{i \in \mathbb{Z}_n : (ai + t) \bmod n \in [0, L_1)\}, \qquad J_t := \{j \in \mathbb{Z}_n : (aj + t) \bmod n \in [L_1, L_1 + L_2)\},$$
and put $S_t := \{u_i : i \in I_t\} \cup \{v_j : j \in J_t\} \subseteq V(P(n, k))$. We verify that $S_t$ is an independent set:
- **Spokes ($u_i v_i$):** For every $i \in \mathbb{Z}_n$, $(ai + t) \bmod n$ cannot lie in both disjoint sets $[0, L_1)$ and $[L_1, L_1 + L_2)$, so $I_t \cap J_t = \emptyset$.
- **Outer edges ($u_i u_{i+1}$):** Suppose for contradiction that $i, i + 1 \in I_t$ (modulo $n$). Let $x := (ai + t) \bmod n \in [0, L_1)$ and $y := (a(i + 1) + t) \bmod n \in [0, L_1)$. Then $y - x \equiv a \pmod n$ and $|y - x| \le L_1 - 1$. If $y - x \ge 0$, then $a = y - x \le L_1 - 1$; if $y - x < 0$, then $n - a = x - y \le L_1 - 1$. Both contradict $L_1 = \min(a, n - a)$.
- **Inner edges ($v_j v_{j+k}$):** Suppose for contradiction that $j, j + k \in J_t$ (modulo $n$). Let $x := (aj + t) \bmod n \in [L_1, L_1 + L_2)$ and $y := (a(j + k) + t) \bmod n \in [L_1, L_1 + L_2)$. Then $y - x \equiv ak \equiv b \pmod n$ and $|y - x| \le L_2 - 1$. As above, either $b \le L_2 - 1$ or $n - b \le L_2 - 1$, contradicting $L_2 = \min(b, n - b)$.

Finally, for each fixed $i \in \mathbb{Z}_n$, the map $t \mapsto (ai + t) \bmod n$ is a bijection on $\{0, \dots, n - 1\}$ (requiring no coprimality assumption on $a$ and $n$). Therefore each $i \in \mathbb{Z}_n$ contributes $1$ to $|I_t| + |J_t|$ for exactly $L_1 + L_2$ values of $t$. Summing over all $t \in \{0, \dots, n - 1\}$ yields
$$\sum_{t=0}^{n-1} |S_t| = \sum_{t=0}^{n-1} (|I_t| + |J_t|) = n(L_1 + L_2).$$
Hence there exists $t \in \{0, \dots, n - 1\}$ with $|S_t| \ge L_1 + L_2$. $\square$

### Lemma 2 (Explicit Bound for $P(n, 2)$)
*For every integer $n \ge 5$, $\alpha(P(n, 2)) \ge \lfloor 4n/5 \rfloor$.*

**Proof.** Write $n = 5q + s$ with $q \ge 1$ and $s \in \{0, 1, 2, 3, 4\}$. Define
$$U_0 := \bigcup_{m=0}^{q-1} \{5m, 5m + 3\}, \qquad V_0 := \bigcup_{m=0}^{q-1} \{5m + 1, 5m + 2\},$$
and define $(U, V)$ by augmenting $(U_0, V_0)$ on the tail $\{5q, \dots, 5q + s - 1\}$ as follows:
- $s \in \{0, 1\}$: $(U, V) = (U_0, V_0)$ (size $4q = \lfloor 4n/5 \rfloor$);
- $s = 2$: $U = U_0$, $V = V_0 \cup \{5q\}$ (size $4q + 1 = \lfloor 4n/5 \rfloor$);
- $s = 3$: $U = U_0 \cup \{5q\}$, $V = V_0 \cup \{5q + 1\}$ (size $4q + 2 = \lfloor 4n/5 \rfloor$);
- $s = 4$: $U = U_0 \cup \{5q, 5q + 2\}$, $V = V_0 \cup \{5q + 1\}$ (size $4q + 3 = \lfloor 4n/5 \rfloor$).

Let $S := \{u_i : i \in U\} \cup \{v_j : j \in V\}$. Clearly $U, V \subseteq \{0, \dots, n - 1\}$ and $U \cap V = \emptyset$ (within each $5$-block $\{0, 3\} \cap \{1, 2\} = \emptyset$; within the tail $\{5q, 5q+2\} \cap \{5q+1\} = \emptyset$).
- **Outer edges:** Within each $5$-block, consecutive elements of $U_0$ differ by $3$ or $2$; within the tail, $5q$ and $5q + 2$ differ by $2$. Between the last block element $5q - 2$ and $5q$ (when $s \ge 3$), the difference is $2$. Modulo $n$, the wraparound distance from the largest element of $U$ to $0 \in U$ is: $2$ ($s = 0$), $3$ ($s = 1$), $4$ ($s = 2$), $3$ ($s = 3$), $2$ ($s = 4$). All distances are $\ge 2$, so $U$ is independent in the outer cycle.
- **Inner edges (step $2$):** Within $\{0, \dots, 5q - 1\}$, $V_0$ consists of consecutive pairs $\{5m + 1, 5m + 2\}$ whose differences mod $5$ are $\pm 1$, and consecutive blocks differ by $(5(m+1)+1) - (5m+2) = 4 \ge 3$ (so no element of $V_0$ is at distance $2$ from another in $V_0$ in $\mathbb{Z}$).
  Checking the wraparound from $V_0$ to $V_0$: the largest two elements of $V_0$ are $5q - 4$ and $5q - 3$, and the smallest two are $1$ and $2$. Since $n \ge 5q$, the cyclic gaps $(1 + n) - (5q - 3) = n - 5q + 4 = s + 4 \ge 4$, $(2 + n) - (5q - 3) = s + 5 \ge 5$, and $(1 + n) - (5q - 4) = s + 5 \ge 5$ are all $\ge 4$ (and hence $\neq 2$).
  Checking the single tail element $x \in V \setminus V_0$ (when $s \ge 2$): $x = 5q$ ($s = 2$) or $x = 5q + 1$ ($s \in \{3, 4\}$).
  - For $s = 2$ ($n = 5q + 2$, $x = 5q$): $(x - 2) = 5q - 2 \notin V_0$ and $(x + 2) \bmod n = 0 \notin V_0$.
  - For $s = 3$ ($n = 5q + 3$, $x = 5q + 1$): $(x - 2) = 5q - 1 \notin V_0$ and $(x + 2) \bmod n = 0 \notin V_0$.
  - For $s = 4$ ($n = 5q + 4$, $x = 5q + 1$): $(x - 2) = 5q - 1 \notin V_0$ and $(x + 2) \bmod n = 5q + 3 \notin V_0$.
  Hence $V$ has no step-$2$ edges modulo $n$.

Therefore $S$ is an independent set of size $|U| + |V| = \lfloor 4n/5 \rfloor$. $\square$

---

## 2. Proof of the Theorem (Four Exhaustive Cases)

Fix any integers $n, k$ with $n > 2k \ge 2$. Note that $n = 3$ forces $k = 1$ ($\alpha(P(3, 1)) = 2 = \lfloor 12/5 \rfloor$, witness $\{u_0, v_1\}$), and $n = 4$ forces $k = 1$ (covered by Case 1). Assume $n \ge 5$.

### Case 1: $n$ is even and $k$ is odd
Set $S := \{u_i : i \text{ even}\} \cup \{v_i : i \text{ odd}\}$. Since $n$ is even, parity modulo $2$ is well-defined on $\mathbb{Z}_n$. Every outer edge $u_i u_{i+1}$, every spoke $u_i v_i$, and every inner edge $v_i v_{i+k}$ (as $k$ is odd) connects opposite parities, so $S$ is an independent set of size $n \ge \lfloor 4n/5 \rfloor$.

### Case 2: $n$ is odd and $2k < n \le 3k$
Write $r := n - 2k$. Since $n$ is odd and $2k$ is even, $r$ is odd; since $2k < n \le 3k$, we have $1 \le r \le k$ and hence $3r = 2r + r \le 2k + r = n$.

- **Subcase 2a ($r = 1$, i.e., $n = 2k + 1$):**
  Since $2k \equiv -1 \pmod n$, we have $\gcd(k, n) = 1$, so the map $\phi : V(P(n, 2)) \to V(P(n, k))$ defined by $\phi(u_i) = v_{(ki) \bmod n}$ and $\phi(v_i) = u_{(ki) \bmod n}$ is a bijection. It preserves all edges:
  - outer edge $u_i u_{i+1} \mapsto v_{ki} v_{ki+k}$ (inner edge of $P(n, k)$),
  - spoke $u_i v_i \mapsto v_{ki} u_{ki}$ (spoke of $P(n, k)$),
  - inner edge $v_i v_{i+2} \mapsto u_{ki} u_{ki+2k} = u_{ki} u_{ki-1}$ (outer edge of $P(n, k)$).
  Thus $P(2k+1, k) \cong P(n, 2)$, so $\alpha(P(n, k)) = \alpha(P(n, 2)) \ge \lfloor 4n/5 \rfloor$ by Lemma 2.

- **Subcase 2b ($r \ge 3$, odd, with $3r \le n$):**
  Let $t_{\mathrm{res}} := 3$ if $k$ is even, and $t_{\mathrm{res}} := 1$ if $k$ is odd. Let $t$ be the largest integer satisfying $t \le \lfloor n/r \rfloor$ and $t \equiv t_{\mathrm{res}} \pmod 4$. Since $\lfloor n/r \rfloor \ge 3 \ge t_{\mathrm{res}}$, such a $t$ exists and satisfies
  $$t_{\mathrm{res}} \le t \le \frac{n}{r}, \qquad t > \frac{n}{r} - 4, \qquad t \text{ odd}, \qquad tr \le n.$$
  Set $a := \frac{n - t}{2}$ and $b := \frac{n + tr}{4}$. We check:
  1. $a \in \mathbb{Z}$ (since $n, t$ are odd) and $1 \le a \le \frac{n - 1}{2}$ (since $1 \le t \le n/r \le n/3 < n$). Hence $L_1 = \min(a, n - a) = a = \frac{n - t}{2}$.
  2. $n + tr \equiv 0 \pmod 4$: using $r = n - 2k$,
     - if $k$ is even, then $t \equiv 3 \pmod 4$ and $2k \equiv 0 \pmod 4$, so $n + tr \equiv n + 3n = 4n \equiv 0 \pmod 4$;
     - if $k$ is odd, then $t \equiv 1 \pmod 4$ and $2k \equiv 2 \pmod 4$, so $n + tr \equiv n + (n - 2) = 2(n - 1) \equiv 0 \pmod 4$ (as $n$ is odd).
     Thus $b \in \mathbb{Z}$.
  3. $4b = n + tr \equiv tr = t(n - 2k) \equiv -2tk \equiv 2(n - t)k = 4ak \pmod n$. Since $n$ is odd, $\gcd(4, n) = 1$, hence $ak \equiv b \pmod n$.
  4. Since $n + tr > 0$ and $tr \le n$, we have $1 \le b \le \frac{2n}{4} = \frac{n}{2}$. Hence $L_2 = \min(b, n - b) = b = \frac{n + tr}{4}$.

  By Lemma 1, for **any** valid choice of $t \equiv t_{\mathrm{res}} \pmod 4$ with $t_{\mathrm{res}} \le t \le n/r$,
  $$\alpha(P(n, k)) \ge a + b = \frac{n - t}{2} + \frac{n + tr}{4} = \frac{3n + t(r - 2)}{4}. \tag{1}$$

  Note also a purely algebraic helper bound: for any $0 < r_1 \le r \le r_2$, setting $h(r) := \frac{n}{r} + 2r$, the inequality $(r - r_1)(r_2 - r) \ge 0$ gives $r_1 r_2 \le r r_2 + r r_1 - r^2$, so dividing by $r r_1 r_2 > 0$ yields $\frac{1}{r} \le \frac{1}{r_1} + \frac{1}{r_2} - \frac{r}{r_1 r_2}$. Therefore
  $$h(r) \le \frac{n}{r_1} + \frac{n}{r_2} + r\left(2 - \frac{n}{r_1 r_2}\right) \le \max\bigl(h(r_1), h(r_2)\bigr), \tag{2}$$
  since a linear function on $[r_1, r_2]$ attains its maximum at an endpoint. Moreover, substituting $t > \frac{n}{r} - 4$ into (1) gives
  $$4(a + b) > 3n + \left(\frac{n}{r} - 4\right)(r - 2) = 4n - 2h(r) + 8. \tag{3}$$

  We now verify $\alpha(P(n, k)) \ge \lfloor 4n/5 \rfloor$ in all subcases of $(k, r)$:
  - **Finite small range $n \le 75$:** For every odd $n \in [9, 75]$ and every $k$ with $2k + 3 \le n \le 3k$, the exact value of (1) with the maximal $t$ satisfies $a + b \ge \lfloor 4n/5 \rfloor$ (verified exhaustively in `verify.py` across all pairs).
  - **$r = 3$ and $n > 75$:** Using $t > \frac{n}{3} - 4$ in (1) gives $4(a + b) > 3n + \frac{n}{3} - 4 = \frac{16n}{5} + \frac{2n - 60}{15} > \frac{16n}{5}$ (since $n > 75 > 30$), so $a + b > \frac{4n}{5} \ge \lfloor 4n/5 \rfloor$.
  - **$k$ even, $r \ge 5$, and $n > 75$:**
    - If $15r \ge n + 30$ (i.e., $r \ge \frac{n}{15} + 2$): apply (1) with $t = 3$ (valid since $t_{\mathrm{res}} = 3$ and $3r \le n$). Then $4(a + b) = 3n + 3r - 6 = \frac{16n}{5} + \frac{15r - n - 30}{5} \ge \frac{16n}{5}$, so $a + b \ge \frac{4n}{5} \ge \lfloor 4n/5 \rfloor$.
    - If $5 \le r < \frac{n}{15} + 2$: apply (2) with $r_1 = 5$ and $r_2 = \frac{n}{15} + 2 > 5$ (since $n > 75 > 45$). We have $h(5) = \frac{n}{5} + 10 < \frac{2n}{5} + 4$ (as $n > 30$) and $h(r_2) = \frac{n}{r_2} + \frac{2n}{15} + 4 < \frac{n}{5} + \frac{2n}{15} + 4 = \frac{n}{3} + 4 < \frac{2n}{5} + 4$ (as $r_2 > 5$). Thus $h(r) < \frac{2n}{5} + 4$, so (3) gives $4(a + b) > 4n - 2(\frac{2n}{5} + 4) + 8 = \frac{16n}{5}$, hence $a + b > \frac{4n}{5} \ge \lfloor 4n/5 \rfloor$.
  - **$k$ odd, $r \ge 5$, and $n > 75$:**
    - If $5r > n$: apply the elementary odd-$k$ bound proved in Case 4b below, $\alpha(P(n, k)) \ge n - \frac{k + 1}{2} = \frac{3n + r - 2}{4} > \frac{16n/5 - 2}{4} = \frac{4n}{5} - \frac{1}{2}$. Writing $4n = 5q + rem$ ($rem \in \{0, 1, 2, 3, 4\}$), we have $\frac{4n}{5} - \frac{1}{2} = q + \frac{2rem - 5}{10} > q - 1$, so the integer $\alpha(P(n, k))$ satisfies $\alpha(P(n, k)) \ge q = \lfloor 4n/5 \rfloor$.
    - If $25r \ge n + 50$ and $5r \le n$: apply (1) with $t = 5$ (valid since $t_{\mathrm{res}} = 1 \equiv 5 \pmod 4$ and $5r \le n$). Then $4(a + b) = 3n + 5r - 10 = \frac{16n}{5} + \frac{25r - n - 50}{5} \ge \frac{16n}{5}$, so $a + b \ge \frac{4n}{5} \ge \lfloor 4n/5 \rfloor$.
    - If $5 \le r < \frac{n}{25} + 2$: apply (2) with $r_1 = 5$ and $r_2 = \frac{n}{25} + 2 > 5$ (since $n > 75$). We have $h(5) = \frac{n}{5} + 10 < \frac{2n}{5} + 4$ (as $n > 30$) and $h(r_2) = \frac{n}{r_2} + \frac{2n}{25} + 4 < \frac{n}{5} + \frac{2n}{25} + 4 = \frac{7n}{25} + 4 < \frac{2n}{5} + 4$ (as $r_2 > 5$). By (3), $4(a + b) > \frac{16n}{5}$, hence $a + b > \frac{4n}{5} \ge \lfloor 4n/5 \rfloor$.

### Case 3: $n$ is even, $k$ is even, and $2k < n \le 3k$
Since $k \ge 2$ and $n > 2k$, we have $n \ge 6$. Set $a := \frac{n}{2} - 1 \in \{2, \dots, \frac{n}{2} - 1\}$, so $L_1 = \min(a, n - a) = \frac{n}{2} - 1$. Because $k$ is even,
$$ak = \frac{n}{2} k - k = n \cdot \frac{k}{2} - k \equiv n - k \pmod n.$$
Since $0 < k < \frac{n}{2}$, we have $b = n - k$ and $L_2 = \min(n - k, k) = k$. By Lemma 1,
$$\alpha(P(n, k)) \ge \frac{n}{2} + k - 1.$$
- If $n \ge 30$: since $k \ge n/3$, $\frac{n}{2} + k - 1 \ge \frac{5n}{6} - 1 = \frac{4n}{5} + \frac{n - 30}{30} \ge \frac{4n}{5} \ge \lfloor 4n/5 \rfloor$.
- If $6 \le n \le 28$: all even pairs $(n, k)$ with $k$ even and $2k < n \le 3k$ satisfy $\frac{n}{2} + k - 1 \ge \lfloor 4n/5 \rfloor$ (verified exhaustively in `verify.py`).

### Case 4: $n > 3k$ (with $n \ge 5$)
- **Subcase 4a ($n$ even, $k$ odd):** already covered by Case 1.
- **Subcase 4b ($n$ odd, $k$ odd):** We prove $\alpha(P(n, k)) \ge n - \frac{k + 1}{2}$ directly (valid for all odd $n > 2k$, odd $k$). Set $I := \{u_0, u_2, \dots, u_{n-3}\}$ (size $\frac{n-1}{2}$; clearly independent in the outer cycle since $n - 3 + 2 = n - 1 < n$). The remaining vertices with no spoke to $I$ are $V_{\mathrm{rem}} := \{v_i : i \in R\}$, where $R := \{1, 3, \dots, n - 2\} \cup \{n - 1\}$ (size $\frac{n+1}{2}$). Count all inner edges $v_i v_j$ with $i, j \in R$ and $j \equiv i + k \pmod n$:
  - Edges with $i + k < n$ (putting $j = i + k$): since $i \le n - 1 - k < n - 1$, $i$ must be odd, so $j = i + k$ is even. The only even element of $R$ is $n - 1$, giving the **single** edge with $i = n - 1 - k$, $j = n - 1$.
  - Edges with $i + k \ge n$ (putting $j = i + k - n \in [0, k - 1]$): since $k - 1 < n - 1$ (as $n > 2k$), $j \in R$ iff $j$ is odd. Since $n - k$ is even, $j = i - (n - k)$ is odd iff $i$ is odd. Thus $i$ ranges over all odd integers in $[n - k, n - 2]$, namely $\{n - k + 1, n - k + 3, \dots, n - 2\}$ (as $n - k$ is even and $n - 2$ is odd), giving exactly $\frac{(n - 2) - (n - k + 1)}{2} + 1 = \frac{k - 1}{2}$ edges.
  (Notice these two families partition all inner edges in $P(n, k)[V_{\mathrm{rem}}]$ because $k < n/2$ implies no edge satisfies both $i + k < n$ and $j + k < n$ with $i, j$ reversed: every edge $\{v_x, v_y\}$ has a unique ordered representation $(x, y)$ with $y \equiv x + k \pmod n$.)
  Thus $P(n, k)[V_{\mathrm{rem}}]$ has exactly $1 + \frac{k - 1}{2} = \frac{k + 1}{2}$ edges. Removing one endpoint of each edge leaves an independent set $J \subseteq V_{\mathrm{rem}}$ of size at least $\frac{n + 1}{2} - \frac{k + 1}{2} = \frac{n - k}{2}$. Hence $I \cup J$ is an independent set of size at least $\frac{n - 1}{2} + \frac{n - k}{2} = n - \frac{k + 1}{2}$.
  Now, since $n > 3k$ implies $k \le \frac{n - 1}{3}$:
  - if $n \ge 10$: $n - \frac{k + 1}{2} \ge n - \frac{n + 2}{6} = \frac{5n - 2}{6} = \frac{4n}{5} + \frac{n - 10}{30} \ge \frac{4n}{5} \ge \lfloor 4n/5 \rfloor$;
  - if $n \in \{5, 7, 9\}$: $n > 3k$ forces $k = 1$, and $n - \frac{1 + 1}{2} = n - 1 \ge \lfloor 4n/5 \rfloor$ (as $4 \ge 4$, $6 \ge 5$, $8 \ge 7$).
- **Subcase 4c ($k = 2$, $n > 6$):** covered directly by Lemma 2.
- **Subcase 4d ($k \ge 4$ even, $n > 3k$, arbitrary parity of $n$):**
  Write $n = 2kq + r$ with $q \ge 1$ and $0 \le r < 2k$. For each $i \in \{0, \dots, n - 1\}$, put $t(i) := i \bmod 2k \in \{0, \dots, 2k - 1\}$. Initially partition $\{0, \dots, n - 1\}$ into
  $$U_0 := \{i : (t(i) < k \text{ and } t(i) \text{ even}) \text{ or } (t(i) \ge k \text{ and } t(i) \text{ odd})\}, \qquad V_0 := \{0, \dots, n - 1\} \setminus U_0.$$
  Thus $|U_0| + |V_0| = n$ and $U_0 \cap V_0 = \emptyset$ (no spoke conflicts). Form $(U, V)$ by deleting:
  - from $U_0$: every $i \in \{0, \dots, n - 2\}$ with $t(i) = 2k - 1$ (and $i + 1 \in U_0$), plus $n - 1$ if both $n - 1 \in U_0$ and $0 \in U_0$;
  - from $V_0$: every $j \in \{n - k, \dots, n - 1\}$ such that both $j \in V_0$ and $j' := j + k - n \in V_0$.

  We verify independence of $S = \{u_i : i \in U\} \cup \{v_j : j \in V\}$:
  - *Spokes:* $U \cap V \subseteq U_0 \cap V_0 = \emptyset$.
  - *Outer edges:* For $0 \le i < n - 1$, $U_0$ alternates parity inside $[0, k)$ and inside $[k, 2k)$; at $t(i) = k - 1$ (odd), $i \notin U_0$ (and $t(i + 1) = k$ even, $i + 1 \notin U_0$). The only adjacent pair in $U_0$ with $i < n - 1$ is $t(i) = 2k - 1, t(i + 1) = 0$, resolved by deleting $i$. The wraparound edge $(n - 1, 0)$ is resolved by deleting $n - 1$ if needed.
  - *Inner edges:* For $0 \le j < n - k$, $t(j + k) = (t(j) + k) \bmod 2k$ switches between $[0, k)$ and $[k, 2k)$ while preserving parity (since $k$ is even), so exactly one of $j, j + k$ lies in $V_0$. Every wraparound inner edge has endpoints $j \in [n - k, n)$ and $j' = j + k - n \in [0, k)$, resolved by deleting $j$ if both lie in $V_0$.

  We now count deletions:
  - *Outer deletions $c_{\mathrm{out}}$:* If $r = 0$, then $t(i) = 2k - 1$ occurs $q$ times in $[0, n)$ (including $n - 1$), so $c_{\mathrm{out}} = q$. If $r \ge 1$, then $t(i) = 2k - 1$ occurs $q$ times in $[0, n - 1)$ and the wraparound removes at most $1$ vertex, so $c_{\mathrm{out}} \le q + 1$.
  - *Inner deletions $c_{\mathrm{in}}$:* For $j \in [n - k, n)$, we have $j' = j + k - n \in [0, k)$, so $j' \in V_0 \iff j'$ is odd. Since $k$ is even, $j' = j + k - 2kq - r \equiv j - r \equiv t(j) - r \pmod 2$.
    1. If $r = 0$: $t(j) \in [k, 2k)$, so $j \in V_0 \iff t(j)$ even, while $j' \in V_0 \iff t(j)$ odd; hence $c_{\mathrm{in}} = 0$.
    2. If $1 \le r < k$:
       - For $j \in [n - k, 2kq)$: $t(j) \in [k + r, 2k)$, so $j \in V_0 \iff t(j)$ even, and $j' \in V_0 \iff t(j) - r$ odd. Clashes require $r$ odd and $t(j)$ even in $[k + r, 2k - 1]$ (count $\frac{k - r - 1}{2} \le \frac{k}{2} - 1$).
       - For $j \in [2kq, n)$: $t(j) \in [0, r)$, so $j \in V_0 \iff t(j)$ odd, and $j' \in V_0 \iff t(j) - r$ odd. Clashes require $r$ even and $t(j)$ odd in $[0, r - 1]$ (count $\frac{r}{2} \le \frac{k}{2} - 1$).
       Thus $c_{\mathrm{in}} \le \frac{k}{2} - 1$ whenever $1 \le r < k$.
    3. If $k \le r < 2k$:
       - For $j \in [n - k, 2kq + k)$: $t(j) \in [r - k, k)$, so $j \in V_0 \iff t(j)$ odd, and $j' \in V_0 \iff t(j) - r$ odd. Clashes require $r$ even and $t(j)$ odd in $[r - k, k - 1]$ (count $\frac{2k - r}{2} = k - \frac{r}{2} \le \frac{k}{2}$).
       - For $j \in [2kq + k, n)$: $t(j) \in [k, r)$, so $j \in V_0 \iff t(j)$ even, and $j' \in V_0 \iff t(j) - r$ odd. Clashes require $r$ odd and $t(j)$ even in $[k, r - 1]$ (count $\frac{r - k + 1}{2} \le \frac{k}{2}$).
       Thus $c_{\mathrm{in}} \le \frac{k}{2}$ whenever $k \le r < 2k$.

  Hence $|S| = n - c_{\mathrm{out}} - c_{\mathrm{in}} \ge \frac{4n}{5}$ holds in all of the following cases:
  - $r = 0$: $|S| = n - q = \frac{2k - 1}{2k} n \ge \frac{7}{8} n > \frac{4}{5} n$ (as $k \ge 4$).
  - $1 \le r < k$ (forces $q \ge 2$ since $n > 3k$):
    $$\frac{n}{5} - c_{\mathrm{out}} - c_{\mathrm{in}} \ge \frac{2kq + r}{5} - (q + 1) - \left(\frac{k}{2} - 1\right) = \left(\frac{2k}{5} - 1\right) q + \frac{r}{5} - \frac{k}{2}.$$
    - For $k \ge 8$: $\ge \frac{4k}{5} - 2 - \frac{k}{2} = \frac{3k - 20}{10} > 0$.
    - For $k = 6$: $\ge \frac{7q + r}{5} - 3 \ge \frac{15}{5} - 3 = 0$ (as $q \ge 2, r \ge 1$).
    - For $k = 4$: $\ge \frac{3q + r}{5} - 2 \ge 0$ whenever $3q + r \ge 10$ (so all $q \ge 3$, leaving only $q = 2, r \in \{1, 2, 3\}$, i.e., $n \in \{17, 18, 19\}$).
  - $k \le r < 2k$ ($q \ge 1$):
    $$\frac{n}{5} - c_{\mathrm{out}} - c_{\mathrm{in}} \ge \frac{2kq + k}{5} - (q + 1) - \frac{k}{2} = \left(\frac{2q}{5} - \frac{3}{10}\right) k - q - 1.$$
    - For $q \ge 2$ and $k \ge 6$: note the expression is increasing in $q$ (slope $\frac{2k}{5} - 1 \ge \frac{7}{5} > 0$), so at $q = 2$ it equals $\frac{k}{2} - 3 \ge 0$.
    - For $q = 1$ and $k \ge 20$: it equals $\frac{k}{10} - 2 \ge 0$.
    - For $k = 4$ and $q \ge 2$: $\frac{8q + r}{5} - (q + 1) - 2 = \frac{3q + r}{5} - 3 \ge 0$ whenever $3q + r \ge 15$ (leaving only $q = 2, r \in \{4, 5, 6, 7\}$ and $q = 3, r \in \{4, 5\}$, i.e., $n \in \{20, 21, 22, 23, 28, 29\}$).
  - **Finite residual set:** $k \in \{4, 6, \dots, 18\}$ even with $3k < n < 4k$, plus $k = 4$ with $n \in \{17, 18, 19, 20, 21, 22, 23, 28, 29\}$. In every single residual pair $(n, k)$, the exact same construction $(U, V)$ satisfies $|U| + |V| \ge \lfloor 4n/5 \rfloor$ (verified exhaustively in `verify.py`).

Cases 1–4 exhaust all pairs $(n, k)$ with $n > 2k \ge 2$. Therefore $\alpha(P(n, k)) \ge \lfloor 4n/5 \rfloor$ and hence $\beta(P(n, k)) \le n + \lceil n/5 \rceil$ for all $n > 2k \ge 2$. $\square$

---

## 3. Verification

`verify.py` (stdlib-only, zero-float, exact integer arithmetic, AST-checked) independently verifies:
1. Exact equivalence $\beta(P(n, k)) \le n + \lceil n/5 \rceil \iff \alpha(P(n, k)) \ge \lfloor 4n/5 \rfloor$ for $n = 3..200$, and base cases $n = 3, 4$.
2. Lemma 1 explicit independent-set validity and shift-averaging witness $S_t$ (checking all $3n$ edges directly on the constructed vertex sets) for Case 2b ($n$ odd, $n \in [9, 121]$, $3 \le n - 2k \le k$) and Case 3 ($n$ even, $k$ even, $n \in [6, 80]$, $2k < n \le 3k$), including the exact arithmetic conditions on $a, b, t$.
3. Subcase 2a explicit isomorphism $P(2k+1, 2) \xrightarrow{\sim} P(2k+1, k)$ for $k = 2..40$ and Lemma 2 explicit $P(n, 2)$ independent set for all $n = 5..120$.
4. Subcase 4b odd-$k$ explicit independent set $I \cup J$ of size $\ge n - (k + 1)/2$ (checking all $3n$ edges and exact inner edge count $(k + 1)/2$) for all odd $n \in [5, 81]$, odd $k$ with $2k < n$ (covering both $n > 3k$ and the $5r > n$ subcase of Subcase 2b).
5. Subcase 4d alternating-parity $2k$-block independent set (checking all $3n$ edges and exact $c_{\mathrm{out}}, c_{\mathrm{in}}$ bounds) covering **100%** of the finite residual set ($4 \le k \le 18$ even, $3k < n < 4k$, plus $k = 4, n \in \{17, 18, 19, 20, 21, 22, 23, 28, 29\}$) and all $4 \le k \le 30$ even, $3k < n \le \max(5k + 15, 42)$, plus Case 1 ($n$ even, $k$ odd) for $n = 4..40$.

## References

1. B. Behsaz, P. Hatami, and E. S. Mahmoodian, *On minimum vertex cover of generalized Petersen graphs*, `arXiv:1008.3208v1` (L862–864) / *Australasian Journal of Combinatorics* **40**:253–264 (2008). *(Primary source of conjecture.)*
2. N. Besharati, J. B. Ebrahimi, and A. Azadi, *Independence number of generalized Petersen graphs*, `arXiv:1008.2583v2` (2010/2011; *Ars Combinatoria*, 2016). *(Context: prior proof for $n > 3k$ and computer check $n < 78$; not used as a black box in our proof.)*
3. D. D. D. Jin and D. G. L. Wang, *On the minimum vertex cover of generalized Petersen graphs*, *Discrete Applied Mathematics* **266**:309–318 (Aug 2019), `doi:10.1016/j.dam.2018.12.011`. *(Context: prior characterization of $\beta(P(n, k)) = n + 2$.)*
