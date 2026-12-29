# Proof: Exact Formula and Asymptotic Limit of the Anti-Correlated Urn Walk (`arXiv:cs/0512043v1`)

## Theorem

For any positive integer $k \ge 1$ (corresponding to even $\delta = 2k$ in Wagner and Noga, `arXiv:cs/0512043v1`), let an urn contain $k$ red marbles ($+1$) and $2k$ white marbles ($-1$), drawn uniformly at random without replacement. Define the walk by $\mu_0 = 0$ and $\mu_t = \sum_{i=1}^t X_i$ for $0 \le t \le 3k$, where $X_i \in \{+1, -1\}$ is the $i$-th draw, and set $M_k := \max_{0 \le t \le 3k} \mu_t$ and $E_k := \mathbb{E}[M_k]$. Then:

1. **(Exact tail probabilities and expectation.)** For every integer $1 \le m \le k$,
   $$\mathbb{P}(M_k \ge m) = \frac{\binom{3k}{k - m}}{\binom{3k}{k}},$$
   and consequently
   $$E_k = \frac{1}{\binom{3k}{k}} \sum_{m=1}^{k} \binom{3k}{k - m} = \frac{1}{\binom{3k}{k}} \sum_{j=0}^{k-1} \binom{3k}{j}.$$
2. **(Sharp finite bounds.)** For every integer $k \ge 1$,
   $$1 - \frac{4}{k} \;\le\; E_k \;\le\; \min\!\left(\frac{k}{k+1},\; 1 - \frac{4}{k} + \frac{93}{2k^2}\right) \;<\; 1.$$
3. **(Asymptotic conjecture and exact first-order rate.)**
   $$\lim_{k \to \infty} E_k = 1 \qquad \text{and} \qquad \lim_{k \to \infty} k(1 - E_k) = 4,$$
   while $E_k < 1$ strictly for every finite $k \ge 1$ (e.g., $E_1 = 1/3$, $E_2 = 7/15$, $E_3 = 46/84 = 23/42$).

*(Remark on stopping time: Drawing stops once the urn is empty at $t = 3k$, where $\mu_{3k} = k - 2k = -k$. The walk also satisfies $M_k = \max_{0 \le t \le 2k} \mu_t$ because after $t = 2k$ draws with $r \le k$ red marbles already drawn, only $k - r$ red marbles remain, so for all $t \ge 2k$, $\mu_t \le \mu_{2k} + (k - r) = (2r - 2k) + (k - r) = r - k \le 0 = \mu_0$.)*

---

## Proof

### Step 1: Exact Tail Probabilities via André's Reflection Principle

Since all orderings of the $k$ indistinguishable red marbles and $2k$ indistinguishable white marbles are equally likely, the step sequence $x = (x_1, \dots, x_{3k})$ is uniformly distributed over the set $\Omega_k$ of all sequences in $\{+1, -1\}^{3k}$ having exactly $k$ entries equal to $+1$ and $2k$ entries equal to $-1$, so $|\Omega_k| = \binom{3k}{k}$.

Fix any integer $m$ with $1 \le m \le k$. Let
$$A_{k,m} := \Bigl\{x \in \Omega_k : \max_{0 \le t \le 3k} \sum_{i=1}^t x_i \ge m\Bigr\}$$
and let $B_{k,m}$ be the set of all sequences $y = (y_1, \dots, y_{3k}) \in \{+1, -1\}^{3k}$ with exactly $k - m$ entries equal to $+1$ and $2k + m$ entries equal to $-1$ (so $|B_{k,m}| = \binom{3k}{k - m}$).

Define $\varphi : A_{k,m} \to B_{k,m}$ as follows. For $x \in A_{k,m}$, let $\mu_t = \sum_{i=1}^t x_i$ with $\mu_0 = 0$. Since $\mu_0 = 0 < m$, $\mu_t - \mu_{t-1} \in \{+1, -1\}$, and $\max_{0 \le t \le 3k} \mu_t \ge m$, the first hitting time
$$\tau(x) := \min\{t \in \{0, \dots, 3k\} : \mu_t = m\}$$
is well-defined and satisfies $1 \le \tau(x) \le 3k - 1$. Set
$$\varphi(x)_i := \begin{cases} -x_i & \text{if } 1 \le i \le \tau(x), \\ x_i & \text{if } \tau(x) < i \le 3k. \end{cases}$$
The total sum of $\varphi(x)$ is
$$\sum_{i=1}^{3k} \varphi(x)_i = -\mu_{\tau(x)} + (\mu_{3k} - \mu_{\tau(x)}) = \mu_{3k} - 2m = -k - 2m.$$
Because $\varphi(x) \in \{+1, -1\}^{3k}$ has length $3k$ and sum $-k - 2m$, the number of $+1$ entries is $(3k + (-k - 2m))/2 = k - m$ and the number of $-1$ entries is $2k + m$; thus $\varphi(x) \in B_{k,m}$.

To see that $\varphi$ is a bijection, define $\psi : B_{k,m} \to A_{k,m}$ by letting $\nu_t = \sum_{i=1}^t y_i$ for $y \in B_{k,m}$. Since $\nu_0 = 0 > -m$, $\nu_{3k} = (k - m) - (2k + m) = -k - 2m < -m$, and $|\nu_t - \nu_{t-1}| = 1$, the first hitting time
$$\sigma(y) := \min\{t \in \{0, \dots, 3k\} : \nu_t = -m\}$$
is well-defined. Set $\psi(y)_i := -y_i$ for $1 \le i \le \sigma(y)$ and $\psi(y)_i := y_i$ for $\sigma(y) < i \le 3k$. Then the partial sums $\tilde{\mu}_t = \sum_{i=1}^t \psi(y)_i$ satisfy $\tilde{\mu}_t = -\nu_t$ for $0 \le t \le \sigma(y)$, so $\tilde{\mu}_t < m$ for all $0 \le t < \sigma(y)$ and $\tilde{\mu}_{\sigma(y)} = m$. Hence $\max_{0 \le t \le 3k} \tilde{\mu}_t \ge m$ and $\tau(\psi(y)) = \sigma(y)$. Moreover,
$$\tilde{\mu}_{3k} = -\nu_{\sigma(y)} + (\nu_{3k} - \nu_{\sigma(y)}) = \nu_{3k} + 2m = -k,$$
so $\psi(y)$ has exactly $k$ entries equal to $+1$ and $2k$ entries equal to $-1$, giving $\psi(y) \in A_{k,m}$. Clearly $\varphi(\psi(y)) = y$ (since $\tau(\psi(y)) = \sigma(y)$ flips the same prefix back) and $\psi(\varphi(x)) = x$ (since for $0 \le t \le \tau(x)$, the partial sums of $\varphi(x)$ equal $-\mu_t > -m$ for $t < \tau(x)$ and $-m$ at $t = \tau(x)$, so $\sigma(\varphi(x)) = \tau(x)$).

Thus $|A_{k,m}| = |B_{k,m}| = \binom{3k}{k-m}$ and $\mathbb{P}(M_k \ge m) = \binom{3k}{k-m}/\binom{3k}{k}$ for every $1 \le m \le k$. Since $M_k$ takes integer values in $\{0, 1, \dots, k\}$ (as $\mu_0 = 0$ and at most $k$ steps are $+1$), the tail-sum identity yields
$$E_k = \mathbb{E}[M_k] = \sum_{m=1}^{k} \mathbb{P}(M_k \ge m) = \frac{1}{\binom{3k}{k}} \sum_{m=1}^{k} \binom{3k}{k - m} = \frac{1}{\binom{3k}{k}} \sum_{j=0}^{k-1} \binom{3k}{j}.$$

*(Note: Setting $p_{k,m} := \mathbb{P}(M_k \ge m)$, direct cancellation of factorials gives, for every $1 \le m \le k$,
$$p_{k,m} = \frac{\binom{3k}{k-m}}{\binom{3k}{k}} = \frac{k!\,(2k)!}{(k-m)!\,(2k+m)!} = \prod_{j=0}^{m-1} \frac{k - j}{2k + 1 + j} = 2^{-m} \prod_{j=0}^{m-1} (1 - b_{k,j}),$$
where $b_{k,j} := \frac{3j + 1}{2k + 1 + j} \in (0, 1)$ since $0 < 3j + 1 \le 3k - 2 < 3k$ and $2k + 1 + j - (3j + 1) = 2(k - j) \ge 2$.)*

---

### Step 2: Uniform Strict Upper Bound $E_k \le \frac{k}{k+1} < 1$

For every $k \ge 1$ and $0 \le j \le m - 1 \le k - 1$,
$$0 < \frac{k - j}{2k + 1 + j} \le \frac{k}{2k + 1}.$$
Therefore $p_{k,m} \le \left(\frac{k}{2k+1}\right)^m$ for all $1 \le m \le k$, and summing the finite geometric series yields
$$E_k = \sum_{m=1}^{k} p_{k,m} \le \sum_{m=1}^{k} \left(\frac{k}{2k+1}\right)^m = \frac{k}{k+1}\left(1 - \left(\frac{k}{2k+1}\right)^k\right) < \frac{k}{k+1} < 1.$$

---

### Step 3: Elementary Lower Bound $E_k \ge 1 - \frac{4}{k}$

We first note the standard weighted geometric-series identities at $x = 1/2$. Starting from $f_0(x) = \sum_{m=1}^{\infty} x^m = \frac{x}{1-x}$ for $|x| < 1$ and repeatedly applying the operator $x \frac{d}{dx}$ gives:
- $f_1(x) = \frac{x}{(1-x)^2}$, so $f_1(1/2) = 2$;
- $f_2(x) = \frac{x(1+x)}{(1-x)^3}$, so $f_2(1/2) = 6$;
- $f_3(x) = \frac{x(1+4x+x^2)}{(1-x)^4}$, so $f_3(1/2) = 26$;
- $f_4(x) = \frac{x(1+11x+11x^2+x^3)}{(1-x)^5}$, so $f_4(1/2) = 150$.

Writing $A_m := 3m^2 - m$ (so $\sum_{j=0}^{m-1} (3j+1) = \frac{3m(m-1)}{2} + m = \frac{A_m}{2}$), these evaluate to:
$$\sum_{m=1}^{\infty} 2^{-m} = 1, \qquad \sum_{m=1}^{\infty} 2^{-m} A_m = 3(6) - 2 = 16,$$
$$\sum_{m=1}^{\infty} 2^{-m} m A_m = 3(26) - 6 = 72, \qquad \sum_{m=1}^{\infty} 2^{-m} A_m^2 = 9(150) - 6(26) + 6 = 1200.$$

Now fix $k \ge 1$ and $1 \le m \le k$, and set $a_{k,j} := \frac{3j+1}{2k} \ge b_{k,j} > 0$. We claim
$$\prod_{j=0}^{m-1} (1 - b_{k,j}) \;\ge\; 1 - \sum_{j=0}^{m-1} a_{k,j} = 1 - \frac{A_m}{4k}.$$
- If $a_{k,j} > 1$ for some $0 \le j \le m - 1$, then $\sum_{j=0}^{m-1} a_{k,j} > 1$, so the right-hand side is strictly negative while the left-hand side is strictly positive (as $b_{k,j} < 1$).
- Otherwise $0 < b_{k,j} \le a_{k,j} \le 1$ for all $0 \le j \le m - 1$, so $\prod_{j=0}^{m-1}(1 - b_{k,j}) \ge \prod_{j=0}^{m-1}(1 - a_{k,j})$. By induction on $r \in \{0, \dots, m\}$, $\prod_{j=0}^{r-1}(1 - a_{k,j}) \ge 1 - \sum_{j=0}^{r-1} a_{k,j}$: the base case $r = 0$ is $1 \ge 1$, and for $S = \sum_{j=0}^{r-1} a_{k,j}$ and $a = a_{k,r} \in [0, 1]$, multiplying by $1 - a \ge 0$ gives $(1 - S)(1 - a) = 1 - (S + a) + aS \ge 1 - (S + a)$ (as $aS \ge 0$).

Hence $p_{k,m} \ge 2^{-m}\left(1 - \frac{A_m}{4k}\right)$ for every $1 \le m \le k$. Furthermore, for every integer $m \ge k + 1$,
$$A_m = 3m^2 - m \ge 3(k+1)^2 - (k+1) = 3k^2 + 5k + 2 > 4k,$$
so $1 - \frac{A_m}{4k} < 0$. Extending the sum from $m = 1, \dots, k$ to all $m \ge 1$ therefore only decreases it:
$$E_k = \sum_{m=1}^{k} p_{k,m} \ge \sum_{m=1}^{k} 2^{-m}\left(1 - \frac{A_m}{4k}\right) > \sum_{m=1}^{\infty} 2^{-m}\left(1 - \frac{A_m}{4k}\right) = 1 - \frac{16}{4k} = 1 - \frac{4}{k}.$$

---

### Step 4: Sharp Upper Bound $E_k \le 1 - \frac{4}{k} + \frac{93}{2k^2}$

We first prove the elementary inequality: for any real numbers $c_0, \dots, c_{m-1} \in [0, 1]$, setting $S = \sum_{j=0}^{m-1} c_j$,
$$\prod_{j=0}^{m-1} (1 - c_j) \;\le\; 1 - S + \frac{S^2}{2}.$$
Proof by induction on $m$: for $m = 0$, $1 \le 1$. Given the bound for $m$ with sum $S \ge 0$ and a new $c \in [0, 1]$, since $1 - c \ge 0$,
$$\prod_{j=0}^{m} (1 - c_j) \le \left(1 - S + \frac{S^2}{2}\right)(1 - c) = 1 - (S + c) + \frac{(S + c)^2}{2} - \frac{c^2 + cS^2}{2} \le 1 - (S + c) + \frac{(S + c)^2}{2}.$$

Now fix $k \ge 1$ and $1 \le m \le k$, and set $c_{k,m,j} := \frac{3j + 1}{2k + m}$ for $0 \le j \le m - 1$. Since $0 < 3j + 1 \le 3m - 2 < 2k + m$ (equivalent to $m - 1 < k$), we have $c_{k,m,j} \in (0, 1)$. Since $2k + 1 + j \le 2k + m$, we have $b_{k,j} \ge c_{k,m,j}$ and hence $0 < 1 - b_{k,j} \le 1 - c_{k,m,j}$. Writing $S_{k,m} := \sum_{j=0}^{m-1} c_{k,m,j} = \frac{A_m}{4k + 2m}$, the inequality above gives
$$\prod_{j=0}^{m-1} (1 - b_{k,j}) \le \prod_{j=0}^{m-1} (1 - c_{k,m,j}) \le 1 - S_{k,m} + \frac{S_{k,m}^2}{2}.$$
Observe that
$$\frac{1}{4k} - \frac{1}{4k + 2m} = \frac{2m}{4k(4k + 2m)} = \frac{m}{2k(4k + 2m)} \le \frac{m}{8k^2}, \qquad \frac{1}{4k + 2m} \le \frac{1}{4k}.$$
Therefore
$$1 - S_{k,m} + \frac{S_{k,m}^2}{2} \le 1 - \frac{A_m}{4k} + \frac{m A_m}{8k^2} + \frac{A_m^2}{32k^2} =: R_{k,m}.$$
For every integer $m \ge 1$, letting $x = \frac{A_m}{4k} > 0$, we have
$$R_{k,m} = \left(1 - x + \frac{x^2}{2}\right) + \frac{m A_m}{8k^2} = \frac{(x - 1)^2 + 1}{2} + \frac{m A_m}{8k^2} > 0.$$
Hence extending the sum to all $m \ge 1$ only increases it:
$$E_k = \sum_{m=1}^{k} p_{k,m} \le \sum_{m=1}^{k} 2^{-m} R_{k,m} < \sum_{m=1}^{\infty} 2^{-m} R_{k,m} = 1 - \frac{16}{4k} + \frac{72}{8k^2} + \frac{1200}{32k^2} = 1 - \frac{4}{k} + \frac{93}{2k^2}.$$

---

### Step 5: Conclusion

Combining Steps 2, 3, and 4 gives, for every integer $k \ge 1$,
$$1 - \frac{4}{k} \;\le\; E_k \;\le\; \min\!\left(\frac{k}{k+1},\; 1 - \frac{4}{k} + \frac{93}{2k^2}\right) \;<\; 1.$$
By the squeeze theorem, $\lim_{k \to \infty} E_k = 1$, and rearranging the two-sided bound gives $4 - \frac{93}{2k} \le k(1 - E_k) \le 4$ for all $k \ge 1$, so $\lim_{k \to \infty} k(1 - E_k) = 4$. This completely settles the conjecture of Wagner and Noga (`arXiv:cs/0512043v1`). $\blacksquare$
