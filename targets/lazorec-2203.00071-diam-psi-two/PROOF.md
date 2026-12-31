# Proof of `lazorec-2203.00071-diam-psi-two`

**Statement** (*Open problem*, `arXiv:2203.00071v1`, `main.tex` line 686; Mihai-Silviu Lazorec, *A graph related to the sum of element orders of a finite group*, *Contributions to Discrete Mathematics* **18**(2), pp. 113–128, Dec 2023):

> Let $G$ be a finite cyclic group. Prove that if $\operatorname{diam}(\psi_G) = 2$, then $|\pi(G)| \ge 2$ and $G$ is of square-free order.

Here $\psi(H) = \sum_{x \in H} o(x)$ is the sum of element orders of a finite group $H$, $\pi(G)$ is the set of distinct prime divisors of $|G|$, and $\psi_G$ is the simple undirected graph whose vertex set is the set of non-trivial subgroups of $G$, with two distinct vertices $H, K$ adjacent if and only if either ($H \subset K$ and $\psi(H) \mid \psi(K)$) or ($K \subset H$ and $\psi(K) \mid \psi(H)$). Since $G$ is cyclic, for each divisor $d \mid |G|$ with $d > 1$ there is a unique subgroup of order $d$, denoted $C_d$; writing $\psi(d) := \psi(C_d)$, distinct vertices $C_x$ and $C_y$ are adjacent iff ($x \mid y$ and $\psi(x) \mid \psi(y)$) or ($y \mid x$ and $\psi(y) \mid \psi(x)$).

(Note: if $\psi_G$ is empty or disconnected, it does not have diameter $2$.)

---

## Lemmas

**Lemma 1 (Formula and multiplicativity of $\psi$ on cyclic groups).**
1. If $u, v \ge 1$ satisfy $\gcd(u, v) = 1$, then $\psi(uv) = \psi(u)\psi(v)$.
2. For every prime $p$ and every integer $k \ge 0$,
   $$\psi(p^k) = \frac{p^{2k+1} + 1}{p + 1}.$$
   In particular, $\psi(p^k) \ge 3$ for all $k \ge 1$, and $\psi(p^k)$ is strictly increasing in $k \ge 0$.

*Proof.*
(1) By the Chinese Remainder Theorem, $C_{uv} \cong C_u \times C_v$. For any $(x, y) \in C_u \times C_v$, since $\gcd(o(x), o(y)) \mid \gcd(u, v) = 1$, we have $o(x, y) = \operatorname{lcm}(o(x), o(y)) = o(x)o(y)$. Summing over all $(x, y) \in C_u \times C_v$ yields $\psi(uv) = \psi(u)\psi(v)$.

(2) For $k = 0$, $\psi(1) = 1 = \frac{p + 1}{p + 1}$. For $k \ge 1$, $C_{p^k}$ contains $1$ element of order $1$ and $\varphi(p^j) = p^j - p^{j-1}$ elements of order $p^j$ for each $1 \le j \le k$. Thus
$$\psi(p^k) = 1 + \sum_{j=1}^k p^j(p^j - p^{j-1}) = 1 + p(p-1)\sum_{j=0}^{k-1} p^{2j} = 1 + p(p-1)\frac{p^{2k}-1}{p^2-1} = 1 + \frac{p^{2k+1}-p}{p+1} = \frac{p^{2k+1}+1}{p+1}.$$
For $k \ge 1$ and $p \ge 2$, $\psi(p^k) \ge \psi(2) = \frac{2^3+1}{2+1} = 3$. Strict monotonicity follows from strict monotonicity of $p^{2k+1}+1$. $\square$

---

**Lemma 2 (GCD and divisibility of $\psi(p^k)$).**
Let $p \ge 2$ be a prime and let $x, y \ge 0$ be integers. Set $g = \gcd(2x+1, 2y+1)$. Then
$$\gcd\!\big(\psi(p^x), \psi(p^y)\big) = \frac{p^g + 1}{p + 1}.$$
In particular, $\psi(p^x) \mid \psi(p^y)$ if and only if $(2x+1) \mid (2y+1)$.

*Proof.* Let $k = 2x+1$ and $\ell = 2y+1$, both odd positive integers, so $g = \gcd(k, \ell)$ is also odd. We first show $\gcd(p^k + 1, p^\ell + 1) = p^g + 1$.

Since $k/g$ is odd, writing $t = p^g$ gives the identity $p^k + 1 = t^{k/g} + 1 = (t + 1)\sum_{i=0}^{k/g - 1} (-t)^i$, so $(p^g + 1) \mid (p^k + 1)$. Similarly $(p^g + 1) \mid (p^\ell + 1)$, so $(p^g + 1) \mid d$, where $d := \gcd(p^k + 1, p^\ell + 1)$.

Conversely, since $d \mid (p^k + 1)$, we have $\gcd(p, d) = 1$, so $p$ represents a unit in $(\mathbb{Z}/d\mathbb{Z})^\times$ with $p^k \equiv -1 \pmod d$ and $p^\ell \equiv -1 \pmod d$. By Bézout's identity, choose integers $u, v \in \mathbb{Z}$ with $uk + v\ell = g$. Reducing modulo $2$ gives $u + v \equiv g \equiv 1 \pmod 2$. Working in $(\mathbb{Z}/d\mathbb{Z})^\times$,
$$p^g \equiv (p^k)^u (p^\ell)^v \equiv (-1)^u (-1)^v = (-1)^{u+v} = -1 \pmod d,$$
so $d \mid (p^g + 1)$. Because both $d$ and $p^g + 1$ are positive, $d = p^g + 1$.

Since $1$ is odd, $(p+1) \mid (p^g + 1)$, and dividing both sides of $\gcd(p^k + 1, p^\ell + 1) = p^g + 1$ by $p + 1$ yields $\gcd(\psi(p^x), \psi(p^y)) = \frac{p^g + 1}{p + 1}$.

Finally, $\psi(p^x) \mid \psi(p^y)$ holds iff $\gcd(\psi(p^x), \psi(p^y)) = \psi(p^x)$, i.e., iff $\frac{p^g+1}{p+1} = \frac{p^{2x+1}+1}{p+1}$, iff $g = 2x+1$ (as $p \ge 2$), iff $(2x+1) \mid (2y+1)$. $\square$

---

**Lemma 3 (Exponent pair).**
For every integer $a \ge 2$, there exist integers $b, c$ such that:
1. $1 \le b < c \le a$,
2. $2c + 1$ is prime, and
3. $3(2b + 1) > 2a + 1$.

*Proof.*
- For $a = 2$: take $(b, c) = (1, 2)$. Then $1 \le 1 < 2 \le 2$, $2c+1 = 5$ is prime, and $3(2b+1) = 9 > 5 = 2a+1$.
- For $a = 3$: take $(b, c) = (2, 3)$. Then $1 \le 2 < 3 \le 3$, $2c+1 = 7$ is prime, and $3(2b+1) = 15 > 7 = 2a+1$.
- For $a = 4$: take $(b, c) = (2, 3)$. Then $1 \le 2 < 3 \le 4$, $2c+1 = 7$ is prime, and $3(2b+1) = 15 > 9 = 2a+1$.
- For $a \ge 5$: by Bertrand's postulate (Chebyshev's theorem), there exists a prime $r$ satisfying $a < r < 2a$. Since $a \ge 5$, we have $r \ge 7$, so $r$ is odd and $a + 1 \le r \le 2a - 1$. Set $c = (r-1)/2$ and $b = c - 1$. Then:
  - $c \ge (7-1)/2 = 3$ so $b = c - 1 \ge 2 \ge 1$, and $c \le (2a-2)/2 = a - 1 < a$, giving $1 \le b < c \le a$;
  - $2c + 1 = r$ is prime;
  - $3(2b + 1) = 3(r - 2) = 3r - 6 \ge 3(a + 1) - 6 = 3a - 3 > 2a + 1$, because $a - 4 \ge 1 > 0$. $\square$

---

## Main Proof

Let $G \cong C_n$ be a finite cyclic group with $\operatorname{diam}(\psi_G) = 2$.

**Step 1: $|\pi(G)| \ge 2$.**
- If $n = 1$, then $\psi_G$ has no vertices.
- If $n = p$ is prime, then $\psi_G$ has a single vertex $C_p$, so $\operatorname{diam}(\psi_G) = 0 \neq 2$.
- If $n = p^a$ with $p$ prime and $a \in \{2, 3\}$, the odd integers $\{2j+1 : 1 \le j \le a\}$ are $\{3, 5\}$ (for $a=2$) or $\{3, 5, 7\}$ (for $a=3$). No distinct pair divides another, so by Lemma 2 there are no edges in $\psi_G$; having $a \ge 2$ vertices, $\psi_G$ is disconnected.
- If $n = p^a$ with $p$ prime and $a \ge 4$, then $\psi_G$ is disconnected by Theorem 2.7(ii) of `arXiv:2203.00071v1` (explicitly: applying Bertrand's postulate to $a + 1 \ge 5$ gives a prime $q$ with $a + 1 < q < 2a + 2$; since $q$ is odd, $q \le 2a + 1$, so $q = 2z + 1$ with $1 \le z \le a$, and $q$ has no proper divisor $> 1$ and no proper multiple $\le 2a + 1$ because $3q > 3(a + 1) > 2a + 1$. By Lemma 2, $C_{p^z}$ is an isolated vertex in a graph with $a \ge 4$ vertices, so $\psi_G$ is disconnected).

In every case with $|\pi(G)| \le 1$, $\operatorname{diam}(\psi_G) \neq 2$. Therefore $|\pi(G)| \ge 2$.

**Step 2: $n$ is square-free.**
Suppose for the sake of contradiction that $n$ is not square-free. Then there exists a prime $p$ such that $p^2 \mid n$. Write
$$n = p^a m, \qquad a \ge 2, \quad \gcd(p, m) = 1.$$
Since $|\pi(G)| \ge 2$ by Step 1, we have $m > 1$.

Let $b, c$ be the integers given by Lemma 3 for $a$, so $1 \le b < c \le a$, $2c+1$ is prime, and $3(2b+1) > 2a+1$. Consider the two divisors of $n$:
$$x = p^b m, \qquad y = p^c.$$
Both satisfy $1 < x \le n$ and $1 < y \le n$, so $C_x$ and $C_y$ are vertices of $\psi_G$.

- **Non-adjacency and incomparability.** Since $m > 1$ and $\gcd(p, m) = 1$, there is a prime $q \mid m$ with $q \neq p$; then $q \mid x$ but $q \nmid y$, so $x \nmid y$. Since $c > b$, $p^c \mid y$ but $p^c \nmid x$, so $y \nmid x$. Hence $C_x \neq C_y$, they are not adjacent in $\psi_G$, and no vertex $C_z$ can satisfy $x \mid z \mid y$ or $y \mid z \mid x$.

- **No common neighbor $C_z$.** Suppose for contradiction that $C_z$ (with $z \mid n$, $z > 1$) is adjacent to both $C_x$ and $C_y$. Because $z$ cannot lie strictly between $x$ and $y$ under divisibility, either ($z \mid x$ and $z \mid y$) or ($x \mid z$ and $y \mid z$).

  - *Case 1: $z \mid x$ and $z \mid y$.* Since $y = p^c$, $x = p^b m$ with $\gcd(p, m) = 1$, and $b < c$, we have $\gcd(x, y) = p^b$. Because $z > 1$ divides $\gcd(x, y)$, we have $z = p^t$ for some integer $t$ with $1 \le t \le b$. Adjacency of $C_z$ and $C_y$ requires $\psi(p^t) \mid \psi(p^c)$. By Lemma 2, this implies $(2t + 1) \mid (2c + 1)$. However, $t \ge 1$ and $t \le b < c$ give $1 < 2t + 1 < 2c + 1$, contradicting the primality of $2c + 1$.

  - *Case 2: $x \mid z$ and $y \mid z$.* Then $\operatorname{lcm}(x, y) = \operatorname{lcm}(p^b m, p^c) = p^c m$ divides $z$, and $z$ divides $n = p^a m$. Hence $z = p^u m$ for some integer $u$ with $c \le u \le a$. Adjacency of $C_x$ and $C_z$ requires $\psi(p^b m) \mid \psi(p^u m)$. Since $\gcd(p, m) = 1$, Lemma 1(1) gives $\psi(p^b)\psi(m) \mid \psi(p^u)\psi(m)$, and canceling $\psi(m) \ge 1$ gives $\psi(p^b) \mid \psi(p^u)$. By Lemma 2, this implies $(2b + 1) \mid (2u + 1)$. However, $b < c \le u \le a$ gives
    $$2b + 1 < 2u + 1 \le 2a + 1 < 3(2b + 1).$$
    Because both $2b + 1$ and $2u + 1$ are odd, any proper multiple of $2b + 1$ is at least $3(2b + 1)$, which exceeds $2u + 1$. Contradiction!

Therefore $C_x$ and $C_y$ have no common neighbor in $\psi_G$, so $d(C_x, C_y) \ge 3$ and hence $\operatorname{diam}(\psi_G) \ge 3$, contradicting $\operatorname{diam}(\psi_G) = 2$. Thus $G$ has square-free order. $\square$

---

## Remark on edge cases and verification

Notice in Step 1 for $a \ge 4$: if $a = 4$, $a+1 = 5$, and Bertrand's postulate gives a prime $q$ with $5 < q < 10$, hence $q = 7 \le 9 = 2a+1$ (since $8, 9$ are composite, in fact for *every* $a \ge 4$, $a+1 \ge 5$, so Bertrand's postulate guarantees a prime $q$ with $a+1 < q < 2(a+1) = 2a+2$; since $q$ is odd and $< 2a+2$, $q \le 2a+1$!). Thus $z = (q-1)/2$ satisfies $1 \le z \le a$, $q = 2z+1$ is prime (no proper odd divisor $> 1$), and $3q > 3(a+1) > 2a+1$ (no proper odd multiple $\le 2a+1$). Zero gap!

See [verify.py](verify.py) for exact zero-float pure-stdlib checks of Lemmas 1, 2, 3, Step 1, Step 2, and exhaustive computation of $\operatorname{diam}(\psi_{C_n})$ for all non-square-free $n \le 600$ (plus targeted large prime-power cases).
