# Refutation of Holshouser and Reiter's Exponential Growth Conjecture for $B_f$

We refute the conjecture on p. 4 of Arthur Holshouser and Harold Reiter, *"One Pile Nim with Arbitrary Move Function"*, *The Electronic Journal of Combinatorics* **10** (2003), #N7, pp. 1–8 (`doi:10.37236/1747`); see [TARGET.md](TARGET.md) for verbatim definitions and statement, and [verify.py](verify.py) for exact pure-integer verification.

Throughout, $\mathbb{Z}^+ = \{1, 2, 3, \dots\}$ and $\mathbb{Z}_{\ge 0} = \{0, 1, 2, \dots\}$.

---

## 1. Self-Contained Reduction for Non-Decreasing $f$ with $f(n) \ge n$

We first verify directly from Holshouser and Reiter's definitions (pp. 1–4) that whenever $f : \mathbb{Z}^+ \to \mathbb{Z}^+$ is non-decreasing and satisfies $f(n) \ge n$ for all $n \in \mathbb{Z}^+$, the generated $g$-base $B_f$ is infinite, $g'(b_k) = b_k$ on $B_f$, and $g(b_k) = b_k$ directly from the game rules $F(N, x)$. (This also follows from Holshouser–Reiter's remark on pp. 3–4 and Main Theorem, as well as Schwenk 1970, but we include the short self-contained proof so no external theorem is used as a black box.)

**Lemma 1.** *Let $f : \mathbb{Z}^+ \to \mathbb{Z}^+$ be non-decreasing with $f(n) \ge n$ for all $n \in \mathbb{Z}^+$. Then:*
1. *The generating algorithm (pp. 2–3) produces an infinite $g$-base $B_f = (b_0, b_1, b_2, \dots)$ with $b_0 = 1$, $b_1 = 2$, and for every $k \ge 1$,*
   $$b_{k+1} = b_k + b_i, \qquad \text{where } b_i = \min\{b_j \in \{b_0, \dots, b_k\} : f(b_j) \ge b_k\}.$$
2. *$g'(b_k) = b_k$ for every $k \ge 0$.*
3. *Directly from the game-position table $F(N, x)$ (p. 3), for every $N \in \mathbb{Z}^+$ we have $g(N) = \bar{g}(N)$, where $\bar{g}(N)$ is the smallest summand in the greedy $B_f$-representation of $N$. In particular, $g(b_k) = b_k$ for all $k \ge 0$, so $g$ is unbounded.*

*Proof.*
**Parts (1) and (2).** We induct on $k \ge 1$. For $k = 1$, the definition initializes $b_0 = 1$, $g'(b_0) = 1$, $b_1 = 2$, $g'(b_1) = 2$. Assume $b_0 < b_1 < \dots < b_k$ have been generated with $b_{r+1} \le 2 b_r$ for $0 \le r < k$ and $g'(b_j) = b_j$ for all $0 \le j \le k$.

Since $g'(b_k) = b_k$ and $f(b_k) \ge b_k = g'(b_k)$, the set
$$S_k = \{b_j \in \{b_0, \dots, b_k\} : g'(b_j) = b_j \text{ and } f(b_j) \ge g'(b_k)\} = \{b_j \in \{b_0, \dots, b_k\} : f(b_j) \ge b_k\}$$
is nonempty (it contains $b_k$). Hence $b_{k+1} = b_k + b_i$ is well-defined with $b_i = \min S_k \in \{b_0, \dots, b_k\}$, and $1 \le b_i \le b_k$ gives $b_k < b_{k+1} \le 2 b_k$.

Next, by definition (p. 3),
$$g'(b_{k+1}) = \min\Big(\{b_{k+1}\} \cup \{b_i + \bar{x} : 1 \le \bar{x} < b_k \text{ and } f(b_i + \bar{x}) < g'(\bar{g}(b_k - \bar{x}))\}\Big).$$
For any integer $\bar{x}$ with $1 \le \bar{x} < b_k$, we have $1 \le b_k - \bar{x} < b_k$. The greedy $(b_0, \dots, b_k)$-representation of $b_k - \bar{x}$ uses only summands strictly less than $b_k$, so its smallest summand $\bar{g}(b_k - \bar{x})$ belongs to $\{b_0, \dots, b_{k-1}\}$ and satisfies $\bar{g}(b_k - \bar{x}) \le b_k - \bar{x} < b_k$. By the inductive hypothesis, $g'(\bar{g}(b_k - \bar{x})) = \bar{g}(b_k - \bar{x}) < b_k$. On the other hand, since $f$ is non-decreasing and $\bar{x} \ge 1$,
$$f(b_i + \bar{x}) \ge f(b_i) \ge b_k > g'(\bar{g}(b_k - \bar{x})).$$
Hence no $\bar{x} \in \{1, \dots, b_k - 1\}$ satisfies $f(b_i + \bar{x}) < g'(\bar{g}(b_k - \bar{x}))$, so $g'(b_{k+1}) = b_{k+1}$. This completes the induction for (1) and (2).

**Part (3).** Recall from pp. 3–4 that $F(0, x) = 0$ for all $x \in \mathbb{Z}^+$, $F(N, x) = 1 \iff \exists m \in \{1, \dots, \min(N, x)\}$ with $F(N - m, f(m)) = 0$, and $g(N) = \min\{x \in \mathbb{Z}^+ : F(N, x) = 1\}$, so $F(N, x) = 0$ iff $x < g(N)$ and $F(N, x) = 1$ iff $x \ge g(N)$ (taking $g(0) = \infty$). Equivalently, for every $N \ge 1$,
$$g(N) = \min\{m \in \{1, \dots, N\} : f(m) < g(N - m)\},$$
with $m = N$ always qualifying since $f(N) < \infty = g(0)$.

We prove by strong induction on $N \ge 1$ that $g(N) = \bar{g}(N)$. Base cases: $g(1) = 1 = \bar{g}(1)$ and $g(2) = 2 = \bar{g}(2)$ (since $f(1) \ge 1 = g(1)$). Now let $N \ge 3$ and assume $g(M) = \bar{g}(M)$ for all $1 \le M < N$. Let $k \ge 1$ be the unique index with $b_k \le N < b_{k+1}$, where $b_{k+1} = b_k + b_i$ with $b_i = \min\{b_j \in \{b_0, \dots, b_k\} : f(b_j) \ge b_k\}$.

- **Case 3a: $N = b_k$.** Note that $k \ge 2$ (as $N \ge 3$ and $b_1 = 2$), so $b_k = b_{k-1} + b_r$ where $b_r = \min\{b_j \in \{b_0, \dots, b_{k-1}\} : f(b_j) \ge b_{k-1}\}$. We must show $g(b_k) = b_k$, i.e., $f(m) \ge g(b_k - m)$ for every $1 \le m < b_k$.
  - If $1 \le m < b_r$, then $b_{k-1} < b_k - m < b_k$, so the greedy representation of $b_k - m$ starts with largest summand $b_{k-1}$ and remainder $b_r - m$. Thus by the inductive hypothesis, $g(b_k - m) = \bar{g}(b_k - m) = \bar{g}(b_r - m) = g(b_r - m)$. Since $1 \le m < b_r$ and $g(b_r) = \bar{g}(b_r) = b_r$ (by the inductive hypothesis, as $b_r < b_k$), we have $f(m) \ge g(b_r - m) = g(b_k - m)$.
  - If $b_r \le m < b_k$, then $1 \le b_k - m \le b_{k-1}$. Since $f$ is non-decreasing and $m \ge b_r$, we get $f(m) \ge f(b_r) \ge b_{k-1} \ge b_k - m \ge g(b_k - m)$.
  Hence $f(m) \ge g(b_k - m)$ for all $1 \le m < b_k$, so $g(b_k) = b_k = \bar{g}(b_k)$.

- **Case 3b: $b_k < N < b_{k+1}$.** Write $t = N - b_k$; then $1 \le t < b_i \le b_k$, and by definition of the greedy representation, $\bar{g}(N) = \bar{g}(t)$. By the inductive hypothesis, $g(t) = \bar{g}(t) \le t < b_i$, and for every $1 \le m < t$, $b_k < N - m < b_{k+1}$ gives
  $$g(N - m) = \bar{g}(N - m) = \bar{g}(t - m) = g(t - m).$$
  Therefore, for $1 \le m < g(t)$, we have $f(m) \ge g(t - m) = g(N - m)$. At $m = g(t)$:
  - If $g(t) < t$, then $f(g(t)) < g(t - g(t)) = g(N - g(t))$, so $g(N) = g(t)$.
  - If $g(t) = t$, then $t = \bar{g}(t) \in B_f$ with $t < b_i$, so by minimality of $b_i$ we have $f(t) < b_k = g(b_k) = g(N - t)$, hence again $g(N) = t = g(t)$.
  Thus $g(N) = g(t) = \bar{g}(t) = \bar{g}(N)$.

This completes the induction. In particular $g(b_k) = \bar{g}(b_k) = b_k \ge k + 1 \to \infty$, so $g$ is unbounded. $\square$

---

## 2. Theorem 1: Concrete Quadratic Counterexample $f(n) = n^2$

**Theorem 1.** *Define $f : \mathbb{Z}^+ \to \mathbb{Z}^+$ by $f(n) = n^2$. Then $B_f = (b_0, b_1, b_2, \dots)$ is an infinite $g$-base, $g(b_k) = g'(b_k) = b_k$ for all $k \ge 0$ (so $g$ is unbounded), and $B_f$ grows quadratically:*
$$\frac{k^2 + 1}{4} \le b_k \le k^2 \quad \text{for all } k \ge 2, \qquad \text{and} \qquad \frac{k^2 + 1}{4} \le b_k \le (k+1)^2 \quad \text{for all } k \ge 0.$$
*In particular, $\lim_{k \to \infty} b_k^{1/k} = 1$, and for every real $\alpha > 1$, $\lim_{k \to \infty} b_k / \alpha^k = 0$. Hence Holshouser and Reiter's conjecture is false.*

*Proof.*
Since $f(n) = n^2$ is strictly increasing and $f(n) \ge n$ for all $n \in \mathbb{Z}^+$, Lemma 1 applies: $B_f = (b_0, b_1, \dots)$ is an infinite $g$-base with $g(b_k) = g'(b_k) = b_k$ for all $k \ge 0$, $g$ is unbounded, and for every $k \ge 1$,
$$b_{k+1} = b_k + b_i, \qquad \text{where } b_i = \min\{b_j \in \{b_0, \dots, b_k\} : b_j^2 \ge b_k\}.$$
The initial terms are $b_0 = 1$, $b_1 = 2$, $b_2 = 2 + 2 = 4$, $b_3 = 4 + 2 = 6$, $b_4 = 6 + 4 = 10$, $b_5 = 14$, $b_6 = 18$, $b_7 = 24, \dots$.

**Upper bound ($b_k \le k^2$ for all $k \ge 2$, and $b_k \le (k+1)^2$ for all $k \ge 0$).**
For $k = 0, 1$, we check directly $b_0 = 1 \le 1^2$ and $b_1 = 2 \le 2^2$. For $k \ge 2$, we prove $b_k \le k^2$ by induction on $k$ (which also implies $b_k \le (k+1)^2$).
- Base case $k = 2$: $b_2 = 4 = 2^2$.
- Inductive step: Assume $b_k \le k^2$ for some $k \ge 2$. Since $b_k \ge b_2 = 4 > 1 = b_0^2$, the minimal index $i \in \{0, \dots, k\}$ with $b_i^2 \ge b_k$ satisfies $i \ge 1$. By minimality of $i$,
  $$b_{i-1}^2 < b_k \le k^2.$$
  Since $b_{i-1}$ and $k$ are positive integers, this forces $b_{i-1} \le k - 1$. Because $B_f$ is a $g$-base, $b_i \le 2 b_{i-1} \le 2k - 2$. Therefore,
  $$b_{k+1} = b_k + b_i \le k^2 + (2k - 2) = (k+1)^2 - 3 < (k+1)^2.$$

**Lower bound ($4 b_k \ge k^2 + 1$ for all $k \ge 0$).**
We prove $4 b_k \ge k^2 + 1$ by induction on $k \ge 0$.
- Base cases: $k = 0 \implies 4 b_0 = 4 \ge 1$; $k = 1 \implies 4 b_1 = 8 \ge 2$.
- Inductive step: Assume $4 b_k \ge k^2 + 1$ for some $k \ge 1$. Since $b_i^2 \ge b_k$,
  $$(2 b_i)^2 = 4 b_i^2 \ge 4 b_k \ge k^2 + 1 > k^2.$$
  Since $2 b_i$ and $k$ are positive integers, $(2 b_i)^2 > k^2$ implies $2 b_i \ge k + 1$, and multiplying by $2$ gives $4 b_i \ge 2k + 2$. Therefore,
  $$4 b_{k+1} = 4 b_k + 4 b_i \ge (k^2 + 1) + (2k + 2) = (k+1)^2 + 2 > (k+1)^2 + 1.$$

Combining both bounds yields $\frac{k^2 + 1}{4} \le b_k \le k^2$ for all $k \ge 2$, hence $b_k = \Theta(k^2)$ and $\lim_{k\to\infty} b_k^{1/k} = 1$. For any real $\alpha > 1$, $\lim_{k\to\infty} k^2 / \alpha^k = 0$, so $b_k / \alpha^k \to 0$. $\square$

---

## 3. Theorem 2: Arbitrarily Slow Superlinear Growth

The failure of exponential growth is not limited to polynomial rates: choosing $f$ to grow sufficiently fast makes $B_f$ grow slower than *any* prescribed superlinear rate while keeping $f$ strictly increasing and $g$ unbounded.

**Theorem 2.** *Let $\psi : \mathbb{Z}^+ \to \mathbb{R}_{>0}$ be any function such that $\lim_{k \to \infty} \psi(k) = \infty$. Then there exists a strictly increasing move function $f : \mathbb{Z}^+ \to \mathbb{Z}^+$ such that $B_f = (b_0, b_1, b_2, \dots)$ is infinite, $g(b_k) = g'(b_k) = b_k$ for all $k \ge 0$ (so $g$ is unbounded), and*
$$\lim_{k \to \infty} \frac{b_k}{k \cdot \psi(k)} = 0 \qquad \bigl(\text{i.e., } b_k = o(k \cdot \psi(k))\bigr).$$

*Proof.*
Since $\lim_{k\to\infty} \psi(k) = \infty$, for every integer $m \ge 1$ there exists $N_m \in \mathbb{Z}^+$ such that $\psi(k) \ge m \cdot 2^{m+2}$ for all $k \ge N_m$. Define integers $1 = K_0 < K_1 < K_2 < \dots$ recursively by $K_0 = 1$ and $K_m = \max(K_{m-1} + 1, N_m)$ for $m \ge 1$. For each $m \ge 1$, set $L_m = 2^{m+1} K_{m+1}$.

Define $f : \mathbb{Z}^+ \to \mathbb{Z}^+$ by
$$f(1) = 1, \qquad f(n) = L_m + n \quad \text{for } 2^{m-1} < n \le 2^m \;\; (m \ge 1).$$
Every integer $n \ge 2$ lies in a unique dyadic interval $(2^{m-1}, 2^m]$, so $f$ is well-defined. Moreover, $f$ is strictly increasing and satisfies $f(n) \ge n$ for all $n \ge 1$:
- $f(1) = 1 < 4 K_2 + 2 = f(2)$ (since $K_2 \ge 3$);
- within each block $(2^{m-1}, 2^m]$, $f(n+1) = L_m + n + 1 > L_m + n = f(n)$;
- at block boundaries, since $K_{m+2} > K_{m+1} \ge 1$, we have $L_{m+1} = 2^{m+2} K_{m+2} > 2^{m+1} K_{m+1} = L_m$, hence $f(2^m + 1) = L_{m+1} + 2^m + 1 > L_m + 2^m = f(2^m)$.

By Lemma 1, $B_f = (b_0, b_1, b_2, \dots)$ is an infinite $g$-base with $g(b_k) = g'(b_k) = b_k$ for all $k \ge 0$ (so $g$ is unbounded), and $b_{k+1} = b_k + b_i$ where $b_i = \min\{b_r \in \{b_0, \dots, b_k\} : f(b_r) \ge b_k\}$.

**Claim.** *For every integer $m \ge 1$ and every integer $k$ with $0 \le k \le K_{m+1}$, we have $b_k \le 2^m (k + 1)$.*

*Proof of Claim.* Fix $m \ge 1$ and induct on $k \in \{0, 1, \dots, K_{m+1}\}$.
- Base cases: $b_0 = 1 \le 2^m(0 + 1)$ and $b_1 = 2 \le 2^m(1 + 1)$ (as $m \ge 1 \implies 2^m \ge 2$).
- Inductive step: Suppose $1 \le k \le K_{m+1} - 1$ and $b_k \le 2^m(k + 1)$. We show the increment $b_i = b_{k+1} - b_k$ satisfies $b_i \le 2^m$.
  - *Subcase 1:* $b_k < 2^m$. Since $b_i \in \{b_0, \dots, b_k\}$, we immediately have $b_i \le b_k < 2^m$.
  - *Subcase 2:* $b_k \ge 2^m$. The set $\{r \in \{0, \dots, k\} : b_r > 2^{m-1}\}$ is nonempty (it contains $k$, since $b_k \ge 2^m > 2^{m-1}$). Let $j$ be its minimum element. Because $b_0 = 1 \le 2^{m-1}$, we have $j \ge 1$ and $b_{j-1} \le 2^{m-1}$. Since $B_f$ is a $g$-base, $b_j \le 2 b_{j-1} \le 2^m$. Thus $b_j \in \{b_0, \dots, b_k\}$ satisfies $2^{m-1} < b_j \le 2^m$, so
    $$f(b_j) = L_m + b_j = 2^{m+1} K_{m+1} + b_j > 2^m K_{m+1} \ge 2^m (k + 1) \ge b_k,$$
    using $k + 1 \le K_{m+1}$. By minimality of $b_i$ among $\{b_0, \dots, b_k\}$ with $f(b_r) \ge b_k$, we obtain $b_i \le b_j \le 2^m$.

  In both subcases, $b_{k+1} = b_k + b_i \le 2^m(k + 1) + 2^m = 2^m(k + 2)$, completing the induction.

Finally, for every integer $k \ge K_1$, since $K_1 < K_2 < \dots$ is strictly increasing in $\mathbb{Z}^+$, there is a unique integer $m = m(k) \ge 1$ such that $K_m \le k < K_{m+1}$. Clearly $m(k) \to \infty$ as $k \to \infty$. By the Claim (as $k < K_{m+1}$) and $k \ge K_1 \ge 2$ (so $k + 1 \le 2k$),
$$b_k \le 2^m (k + 1) \le 2^{m+1} k.$$
On the other hand, since $k \ge K_m \ge N_m$, we have $\psi(k) \ge m \cdot 2^{m+2} > 0$. Therefore,
$$0 < \frac{b_k}{k \cdot \psi(k)} \le \frac{2^{m+1} k}{k \cdot m \cdot 2^{m+2}} = \frac{1}{2m(k)} \longrightarrow 0 \qquad \text{as } k \to \infty. \qquad \square$$

---

## 4. Proposition 3: Sharpness in the Monotone Regime and Diagnosis of Exponential Cases

The following two short observations show that Theorem 2 is asymptotically sharp among all non-decreasing move functions (more generally, whenever $g(b_k) \to \infty$), and explain why Holshouser and Reiter's linearly bounded examples all exhibited exponential growth.

**Proposition 3.**
- **(a) Superlinear necessity when $g(b_k) \to \infty$.** *Let $f : \mathbb{Z}^+ \to \mathbb{Z}^+$ be any move function such that $B_f = (b_0, b_1, \dots)$ is infinite and $\lim_{k \to \infty} g(b_k) = \infty$ (in particular, this holds for every non-decreasing $f$ with unbounded $g$, since then $g(b_k) = b_k$). Then $\lim_{k \to \infty} (b_{k+1} - b_k) = \infty$, and consequently $\lim_{k \to \infty} b_k / k = \infty$.*
- **(b) Exponential growth for linearly bounded non-decreasing $f$.** *Let $f : \mathbb{Z}^+ \to \mathbb{Z}^+$ be non-decreasing with infinite $B_f$ (equivalently, unbounded $g$), and suppose there exists an integer $c \ge 1$ such that $f(n) \le c n$ for all $n \in \mathbb{Z}^+$. Then for every $k \ge 1$,*
  $$c b_{k+1} \ge (c + 1) b_k, \qquad \text{and hence} \qquad b_k \ge 2 \left(1 + \frac{1}{c}\right)^{k-1}.$$

*Proof.*
**(a)** Fix any integer $M \ge 1$ and let $C = \max_{1 \le n \le M} f(n)$. By Holshouser and Reiter's Main Theorem (p. 3), $g'(b_k) = g(b_k) \to \infty$, so there exists $K \ge 1$ such that $g'(b_k) > C$ for all $k \ge K$. For every $k \ge K$, the increment $b_i = b_{k+1} - b_k$ satisfies $f(b_i) \ge g'(b_k) > C$, which forces $b_i > M$. Hence $b_{k+1} - b_k \to \infty$. By Cesàro averaging (for any $M \ge 1$, once $b_{j+1} - b_j \ge 2M$ for all $j \ge K$, we have $b_k \ge 2M(k - K) \ge M k$ for all $k \ge 2K$), it follows that $\lim_{k\to\infty} b_k / k = \infty$.

**(b)** Because $f$ is non-decreasing and $B_f$ is infinite, $f(b_k) \ge b_k$ must hold for all $k \ge 0$ (as shown in Lemma 1's induction: if $g'(b_j) = b_j$ for $j \le k$ and $f(b_j) < b_k$ for all $j \le k$, $B_f$ terminates at $b_k$), and hence $g'(b_k) = b_k$ for all $k \ge 0$ by the same induction as Lemma 1(2). Thus for every $k \ge 1$, the increment $b_i = b_{k+1} - b_k$ satisfies
$$c b_i \ge f(b_i) \ge b_k.$$
Adding $c b_k$ to both sides gives $c b_{k+1} = c b_k + c b_i \ge (c + 1) b_k$. Iterating from $b_1 = 2$ yields $c^{k-1} b_k \ge 2(c + 1)^{k-1}$, i.e., $b_k \ge 2(1 + 1/c)^{k-1}$. $\square$

*(Remark: In Holshouser and Reiter's paper, Fibonacci Nim has $f(n) = 2n$ [$c = 2$], Example 1 satisfies $f(n) \le 4n$, and Example 2 satisfies $f(n) \le 4n$. Proposition 3(b) explains why linearly bounded growth of $f$ forces exponential growth of $B_f$, whereas superlinear growth of $f$ reverses the behavior and drives $B_f$ to subexponential — and even arbitrarily slow superlinear — growth.)*

---

## Scope and Non-Claims

- **In scope:** Completely refutes the exponential-growth conjecture on p. 4 of Holshouser and Reiter (*E-JC* **10**, 2003, #N7) via both a concrete quadratic counterexample ($f(n) = n^2$, Theorem 1) and an arbitrarily slow superlinear construction ($b_k = o(k \cdot \psi(k))$, Theorem 2), with matching superlinear necessity when $g(b_k) \to \infty$ (Proposition 3(a)) and an exponential lower bound for linearly bounded non-decreasing $f$ (Proposition 3(b)).
- **Non-claims:** We do not claim to settle whether a *non-monotone* move function $f : \mathbb{Z}^+ \to \mathbb{Z}^+$ can simultaneously achieve unbounded $g$ ($\limsup_{N\to\infty} g(N) = \infty$) and linear growth $b_k = O(k)$. Computational checks in [verify.py](verify.py) confirm the finite-range behavior and exact game-table correspondence via pure-integer arithmetic; the general statements for all $k$ rest on the written mathematical proofs above, which are not externally peer-reviewed and not formalized in Lean 4.
