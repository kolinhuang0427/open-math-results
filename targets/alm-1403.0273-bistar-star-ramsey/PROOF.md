# Disproof of $R(B_{n,n}, S_n) = 2n + 1$ for All $n \ge 4$ (`arXiv:1403.0273v2`)

## Claim Disproved

> $R(B_{n,n}, S_n) = 2n + 1$ for $n \ge 4$.

(Jeremy F. Alm, Nicholas Hommowun, and Aaron Schneider, *"Mixed, Multi-color, and Bipartite Ramsey Numbers Involving Trees of Small Diameter"*, `arXiv:1403.0273v2`, Section 2.)

---

## Theorem

For **every** integer $n \ge 7$, there exists a red/blue edge-coloring of $K_{2n+1}$ containing neither a blue star $S_n = K_{1, n}$ nor a red bistar $B_{n, n}$ ($2n$ vertices: spine $uv$ with $n - 1$ distinct leaves at $u$ and $n - 1$ distinct leaves at $v$). Consequently,
$$R(B_{n, n}, S_n) \ge 2n + 2 > 2n + 1 \qquad \text{for all } n \ge 7.$$

*(In particular, for $n = 7$, the Kneser graph $\mathrm{KG}(6, 2)$ on $15$ vertices gives a second, three-line counterexample: blue degree $\binom{4}{2} = 6 < 7$, and any two intersecting $2$-subsets $\{a, b\}, \{a, c\}$ have $\binom{3}{2} = 3 \ge 2$ common disjoint $2$-subsets.)*

---

## Proof

### Sufficient Criterion for a Cyclic Coloring

Let $N := 2n + 1$ and let $S \subseteq \mathbb{Z}_N \setminus \{0\}$ be a symmetric subset ($S = -S$). Color each edge $uv$ of $K_N$ (with vertex set $\mathbb{Z}_N$) **blue** if $u - v \in S$ and **red** otherwise.

1. **No blue $S_n$:** Every vertex has blue degree $|S|$, so if $|S| \le n - 1$, then $K_N$ contains no blue $S_n = K_{1, n}$.
2. **No red $B_{n,n}$:** Suppose for contradiction that some red edge $uv$ (so $x := u - v \in \mathbb{Z}_N \setminus (S \cup \{0\})$) is the spine of a red $B_{n,n}$. Then $u$ and $v$ must have $2(n - 1) = 2n - 2$ distinct red neighbors in $\mathbb{Z}_N \setminus \{u, v\}$, so
   $$\big|(N_{\text{red}}(u) \cup N_{\text{red}}(v)) \setminus \{u, v\}\big| \ge 2n - 2.$$
   Since $|\mathbb{Z}_N \setminus \{u, v\}| = N - 2 = 2n - 1$, at most $1$ vertex $w \in \mathbb{Z}_N \setminus \{u, v\}$ can be adjacent in **blue** to both $u$ and $v$. On the other hand, writing $a := u - w$ and $b := v - w$ gives a bijection between common blue neighbors $w$ of $u, v$ and the set
   $$D_S(x) := \big\{(a, b) \in S \times S : a - b \equiv x \pmod N\big\}$$
   (automatically $w \ne u, v$ since $0 \notin S$). Therefore, if $|D_S(x)| \ge 2$ for every $x \in \mathbb{Z}_N \setminus (S \cup \{0\})$, then $K_N$ contains no red $B_{n,n}$.

Notice also that because $S = -S$, the map $(a, b) \mapsto (b, a)$ is a bijection $D_S(x) \to D_S(-x)$, so it suffices to check $|D_S(x)| \ge 2$ for all $x \in \{1, 2, \ldots, n\} \setminus S$ (since $N = 2n + 1$).

We now give explicit symmetric sets $S \subseteq \mathbb{Z}_{2n+1} \setminus \{0\}$ with $|S| \le n - 1$ and $|D_S(x)| \ge 2$ for all $x \in \{1, \ldots, n\} \setminus S$ across all $n \ge 7$.

---

### Case 1: All odd $n = 2m + 1 \ge 7$ ($m \ge 3$, $N = 4m + 3$)

Set $S := S_+ \cup S_-$, where
$$S_+ := \{1, 3, 5, \ldots, 2m - 1\}, \qquad S_- := -S_+ = \{2m + 4, 2m + 6, \ldots, 4m + 2\}.$$
Since $1 \le 2m - 1 < 2m + 4 \le 4m + 2 < 4m + 3$, the sets $S_+, S_-$ are disjoint, $0 \notin S$, $S = -S$, and $|S| = 2m = n - 1$.

The set $\{1, \ldots, n\} \setminus S = \{1, \ldots, 2m + 1\} \setminus S_+$ consists of $\{2k : 1 \le k \le m\}$ and $\{2m + 1\}$:
- **Subcase 1a ($x = 2k$, $1 \le k \le m$):**
  - For each $j \in \{0, \ldots, k - 1\}$, put $a = 2j + 1 \in S_+$ and $c = 2k - 2j - 1 \in S_+$ (both are odd and satisfy $1 \le a, c \le 2k - 1 \le 2m - 1$). Then $b := -c \in S_-$ gives $(a, b) \in D_S(2k)$ because $a - b = a + c = 2k$. This yields $k$ distinct pairs in $S_+ \times S_-$.
  - For each $j \in \{0, \ldots, m - 1 - k\}$, put $b = 2j + 1 \in S_+$ and $a = 2j + 1 + 2k \in S_+$. Then $(a, b) \in D_S(2k)$ (giving $m - k$ pairs in $S_+ \times S_+$) and $(-b, -a) \in D_S(2k)$ (giving $m - k$ pairs in $S_- \times S_-$).
  - Since $S_+ \times S_-$, $S_+ \times S_+$, and $S_- \times S_-$ are pairwise disjoint,
    $$|D_S(2k)| \ge k + 2(m - k) = 2m - k \ge m \ge 3 \ge 2.$$
- **Subcase 1b ($x = 2m + 1$):**
  By symmetry $|D_S(2m + 1)| = |D_S(-2m - 1)| = |D_S(2m + 2)|$. For each $j \in \{1, \ldots, m - 1\}$, set $a = 2j + 1$ and $c = 2m + 1 - 2j$. Both are odd and satisfy $3 \le a, c \le 2m - 1$, so $a, c \in S_+$ and $(a, -c) \in S_+ \times S_-$ satisfies $a - (-c) = 2m + 2$. Thus
  $$|D_S(2m + 1)| = |D_S(2m + 2)| \ge m - 1 \ge 2$$
  for all $m \ge 3$.

---

### Case 2: $n = 8$ ($N = 17$)

Set $S := \{\pm 3, \pm 7, \pm 8\} = \{3, 7, 8, 9, 10, 14\} \subset \mathbb{Z}_{17}$. Clearly $0 \notin S$, $S = -S$, and $|S| = 6 \le 7 = n - 1$. Checking every $x \in \{1, \ldots, 8\} \setminus S = \{1, 2, 4, 5, 6\}$ modulo $17$:
- $x = 1$: $(8, 7), (9, 8), (10, 9) \in D_S(1)$ ($|D_S(1)| = 3 \ge 2$).
- $x = 2$: $(9, 7), (10, 8) \in D_S(2)$ ($|D_S(2)| = 2 \ge 2$).
- $x = 4$: $(7, 3), (14, 10) \in D_S(4)$ ($|D_S(4)| = 2 \ge 2$).
- $x = 5$: $(8, 3), (14, 9) \in D_S(5)$ ($|D_S(5)| = 2 \ge 2$).
- $x = 6$: $(3, 14), (9, 3), (14, 8) \in D_S(6)$ ($|D_S(6)| = 3 \ge 2$).

Thus $|D_S(x)| \ge 2$ for every $x \in \mathbb{Z}_{17} \setminus (S \cup \{0\})$, so $R(B_{8,8}, S_8) \ge 18$.

---

### Case 3: All even $n = 2m \ge 10$ ($m \ge 5$, $N = 4m + 1$)

Set $S := S_+ \cup S_-$, where
$$S_+ := \{1, 3, 5, \ldots, 2m - 3\}, \qquad S_- := -S_+ = \{2m + 4, 2m + 6, \ldots, 4m\}.$$
Since $1 \le 2m - 3 < 2m + 4 \le 4m < 4m + 1$, the sets $S_+, S_-$ are disjoint, $0 \notin S$, $S = -S$, and $|S| = 2m - 2 = n - 2 \le n - 1$.

The set $\{1, \ldots, n\} \setminus S = \{1, \ldots, 2m\} \setminus S_+$ consists of $\{2k : 1 \le k \le m\}$ and $\{2m - 1\}$:
- **Subcase 3a ($x = 2k$, $1 \le k \le m - 1$):**
  - For each $j \in \{0, \ldots, k - 1\}$, put $a = 2j + 1 \in S_+$ and $c = 2k - 2j - 1 \in S_+$ (both odd, in $[1, 2k - 1] \subseteq [1, 2m - 3]$). Then $(a, -c) \in S_+ \times S_-$ satisfies $a - (-c) = 2k$ ($k$ pairs).
  - For each $j \in \{0, \ldots, m - 2 - k\}$, put $b = 2j + 1 \in S_+$ and $a = 2j + 1 + 2k \in S_+$. Then $(a, b) \in S_+ \times S_+$ and $(-b, -a) \in S_- \times S_-$ lie in $D_S(2k)$ ($2(m - 1 - k)$ pairs).
  - Total: $|D_S(2k)| \ge k + 2(m - 1 - k) = 2m - 2 - k \ge m - 1 \ge 4 \ge 2$.
- **Subcase 3b ($x = 2m$):**
  For each $j \in \{1, \ldots, m - 2\}$, put $a = 2j + 1$ and $c = 2m - 2j - 1$. Both are odd and satisfy $3 \le a, c \le 2m - 3$, so $a, c \in S_+$ and $(a, -c) \in S_+ \times S_-$ satisfies $a - (-c) = 2m$. Thus $|D_S(2m)| \ge m - 2 \ge 3 \ge 2$.
- **Subcase 3c ($x = 2m - 1$):**
  By symmetry $|D_S(2m - 1)| = |D_S(-2m + 1)| = |D_S(2m + 2)|$. For each $j \in \{2, \ldots, m - 2\}$, put $a = 2j + 1$ and $c = 2m + 1 - 2j$. Both are odd and satisfy $5 \le a, c \le 2m - 3$, so $a, c \in S_+$ and $(a, -c) \in S_+ \times S_-$ satisfies $a - (-c) = 2m + 2$. Thus
  $$|D_S(2m - 1)| = |D_S(2m + 2)| \ge m - 3 \ge 2$$
  for all $m \ge 5$.

Therefore $R(B_{n,n}, S_n) \ge 2n + 2$ for every integer $n \ge 7$, refuting the conjecture. $\blacksquare$
