# Disproof: $q$-Query Message Reconstruction Does Not Imply $q$-Query Local Decoding with Error Probability $O(1/k)$

**Target:** `chakraborty-fischer-matsliah-toc2014.v010a019-msg-recon-ldc`
**Source:** Sourav Chakraborty, Eldar Fischer, and Arie Matsliah, *"Query Complexity Lower Bounds for Reconstruction of Codes"*, *Theory of Computing* **10**(19), 2014, pp. 515–533, §6.3, p. 530 (`doi:10.4086/toc.2014.v010a019`).
**Outcome:** Disproved (explicit counterexample family).

---

## 1. Main Theorem

We adopt Definition 3.1 of Chakraborty–Fischer–Matsliah (2014, p. 519) verbatim.

**Theorem 1.** *For every pair of integers $K \ge 1$ and $c \ge 1$, set*
$$r := 32 c K, \qquad \delta := \frac{1}{8r}, \qquad \varepsilon := \frac{1}{1024 r^2}.$$
*Then $0 < \varepsilon < \delta < 1/6$, and there exist an integer $k_0 = k_0(K, c) \ge 2r + 1$, a query bound $q(k) = 2t(k) = \Theta_{c,K}(\log k)$, and an explicit family of binary linear $[n(k), k, d(k)]$ codes $C_k : \{0,1\}^k \to \{0,1\}^{n(k)}$ ($k \ge k_0$) with $d(k) > 2\delta n(k)$ such that:*

1. *(Non-adaptive message reconstruction.) For every $k \ge k_0$, $C_k$ admits a non-adaptive $(q(k), \varepsilon)$-message reconstructor $A$ (with exact unbiased binary randomness $r_{\mathrm{seed}} \in \{0,1\}^{\rho(k)}$) satisfying*
   $$\Pr_{r_{\mathrm{seed}}}\!\bigl[A_{r_{\mathrm{seed}}}^w = C_k^{-1}(D_{C_k}(w))\bigr] > \frac{2}{3}$$
   *for every received word $w \in \{0,1\}^{n(k)}$ with $d(w, C_k) \le \varepsilon n(k)$.*
2. *(Failure of local decoding with error $O(1/k)$.) For every $k \ge k_0$ and every randomized adaptive $Kq(k)$-query local decoder $D$ (even with unbounded computation and arbitrary randomness), there exist a message $x \in \{0,1\}^k$ and a received word $w \in \{0,1\}^{n(k)}$ with $d(w, C_k(x)) \le (\varepsilon/c) n(k)$ such that*
   $$\Pr\!\bigl[D^w(1) \ne x_1\bigr] > \frac{1}{4r}(512 r k)^{-3/8}.$$

In particular, no constant $C_0$ allows a $Kq(k)$-query local decoder at noise rate $\varepsilon/c$ to achieve worst-case error probability at most $C_0/k$ on all message bits for all $k \ge k_0$. Setting $K = c = 1$ refutes the literal question in §6.3 ("whether $q$-query message reconstruction implies $q$-query local decoding with error probability $O(1/k)$").

---

## 2. Construction of $C_k$

Fix integers $K \ge 1$ and $c \ge 1$, and define $r = 32 c K$, $\delta = \frac{1}{8r}$, and $\varepsilon = \frac{1}{1024 r^2}$. Note that $r \ge 32$, $2\delta = \frac{1}{4r} \le \frac{1}{128}$, and $0 < \varepsilon < \delta \le \frac{1}{256} < \frac{1}{6}$.

For any integer $k \ge 2r + 1$:

1. Let $m := \lceil (k - 1)/r \rceil \ge 2$. Write $k - 1 = r(m - 1) + u$ with $1 \le u \le r$.
2. Partition the message coordinates $\{2, \dots, k\}$ into $r$ disjoint contiguous blocks $B_1, \dots, B_r$ where $|B_j| = m$ for $1 \le j \le u$ and $|B_j| = m - 1$ for $u + 1 \le j \le r$. Let $m_j := |B_j| \in \{m - 1, m\}$; note $m_j \ge 1$ for every $j \in [r]$.
3. For each $j \in [r]$, let $b_j := x_{\min B_j}$ be the first message bit in block $B_j$, and define the parity bit
   $$s(x) := x_1 \oplus b_1 \oplus b_2 \oplus \cdots \oplus b_r \in \{0,1\}.$$
4. For any integer $d \ge 1$ and $y \in \{0,1\}^d$, let $\operatorname{Had}(y) \in \{0,1\}^{2^d}$ be the Hadamard encoding indexed by $v \in \mathbb{F}_2^d$, with coordinate $v$ equal to $\langle v, y \rangle := \sum_{\alpha=1}^d v_\alpha y_\alpha \bmod 2$.
   For each $j \in [r]$, define the block encoding $H_j(x) \in \{0,1\}^{2^m}$ by:
   - $H_j(x) := \operatorname{Had}(x_{B_j})$ if $m_j = m$ (indexed by $(0, v) \in \{0\} \times \mathbb{F}_2^m$);
   - $H_j(x) := (\operatorname{Had}(x_{B_j}), \operatorname{Had}(x_{B_j}))$ if $m_j = m - 1$ (indexed by $(\beta, v) \in \{0,1\} \times \mathbb{F}_2^{m-1}$).
   In both cases, $H_j(x)$ has length exactly $2^m$, and its index set is $I_j := \{0,1\}^{m - m_j} \times \mathbb{F}_2^{m_j}$ of size $2^m$.
5. Set $N := r \cdot 2^m$, let
   $$M := 2^{\lceil \log_2(N / (4r - 1)) \rceil},$$
   and set $n := M + N$. Since $\gcd(r, 4r - 1) = 1$ and $4r - 1 \ge 127$ is odd, $4r - 1$ does not divide $N = r \cdot 2^m$, so $N / (4r - 1)$ is not a power of $2$. Thus
   $$\frac{N}{4r - 1} < M < \frac{2N}{4r - 1}. \tag{1}$$
6. Define $C_k : \{0,1\}^k \to \{0,1\}^n$ by
   $$C_k(x) := \bigl(\underbrace{s(x), \dots, s(x)}_{M},\; H_1(x),\; H_2(x),\; \dots,\; H_r(x)\bigr).$$
   Let $I_0 := [M]$ denote the coordinate set of the $s$-block and let $I_1, \dots, I_r$ denote the disjoint coordinate sets of the blocks $H_1, \dots, H_r$, so $[n] = I_0 \sqcup I_1 \sqcup \cdots \sqcup I_r$.

**Query bound $q(k)$ and threshold $k_0(K, c)$.** Let $t(k)$ be the smallest odd positive integer satisfying
$$(256 r)^{t(k)} \ge 3^{t(k)} \cdot 36 k^2,$$
equivalently (since $12 r \varepsilon = \frac{12 r}{1024 r^2} = \frac{3}{256 r}$),
$$(12 r \varepsilon)^{t(k)/2} \le \frac{1}{6k}. \tag{2}$$
Set $q(k) := 2t(k)$. Note that $t(k) \to \infty$ as $k \to \infty$, and $q(k) = \Theta_{c,K}(\log k)$. Choose $k_0 = k_0(K, c)$ large enough that for all $k \ge k_0$:
- (T1) $k \ge 2r + 1$ (hence $m \ge 2$, $m_j \ge 1$, and $N \ge 32 \cdot 4 = 128$);
- (T2) $q(k) \ge 3 + 6r$ (hence $t(k) \ge 99 \ge 3$);
- (T3) $2^m \ge 2^{22} c r^3 k$.

Since $m = \lceil (k - 1)/r \rceil$ grows linearly with $k$, $2^m$ grows exponentially in $k$ while the right-hand side of (T3) is linear in $k$; thus such a finite $k_0(K, c)$ exists.

---

## 3. Linearity, Block Ratios, and Minimum Distance

**Lemma 1 (Linearity and block ratios).** *For all $k \ge k_0$, $C_k$ is an $\mathbb{F}_2$-linear code satisfying $M > 2\delta n$, $M < n/3$, and $N > 2n/3$.*

*Proof.* Every bit of $s(x)$ and every bit of $H_j(x)$ is an $\mathbb{F}_2$-linear combination of $x_1, \dots, x_k$, so $C_k$ is $\mathbb{F}_2$-linear. Using (1) and $2\delta = \frac{1}{4r}$,
$$M > \frac{N}{4r - 1} = \frac{2\delta}{1 - 2\delta} N \iff M(1 - 2\delta) > 2\delta N \iff M > 2\delta(M + N) = 2\delta n.$$
Moreover, since $r \ge 32$, $4r - 1 \ge 127 > 4$, so (1) gives $M < \frac{2N}{4r - 1} < \frac{N}{2}$. Therefore $n = M + N < \frac{3}{2} N$, which yields $N > \frac{2}{3} n$ and $M = n - N < \frac{1}{3} n$. $\square$

**Lemma 2 (Minimum distance and unique decoding).** *For all $k \ge k_0$, $C_k$ is injective and has minimum Hamming distance $d(C_k) > 2\delta n$. Consequently, every $w \in \{0,1\}^n$ with $d(w, C_k) \le \varepsilon n$ has a unique nearest codeword $D_{C_k}(w)$.*

*Proof.* Since $C_k$ is linear, it suffices to show that every nonzero $x \in \{0,1\}^k$ has Hamming weight $|C_k(x)| > 2\delta n$.
- **Case 1:** $x_{B_j} = 0^{m_j}$ for all $j \in [r]$. Since $x \ne 0^k$, we have $x_1 = 1$, so $s(x) = 1$. Hence $|C_k(x)| = M > 2\delta n$ by Lemma 1.
- **Case 2:** $x_{B_j} \ne 0^{m_j}$ for some $j \in [r]$. For any nonzero $y \in \{0,1\}^{m_j}$, exactly half of the vectors $v \in \mathbb{F}_2^{m_j}$ satisfy $\langle v, y \rangle = 1$, so $|\operatorname{Had}(y)| = 2^{m_j - 1}$. If $m_j = m$, then $|H_j(x)| = 2^{m-1}$; if $m_j = m - 1$, then $H_j(x)$ consists of two copies of $\operatorname{Had}(x_{B_j})$, so $|H_j(x)| = 2 \cdot 2^{m-2} = 2^{m-1}$. In either case, using Lemma 1,
  $$|C_k(x)| \ge |H_j(x)| = 2^{m-1} = \frac{N}{2r} > \frac{2n/3}{2r} = \frac{n}{3r} > \frac{n}{4r} = 2\delta n.$$

Thus $d(C_k) > 2\delta n$ and $C_k$ is injective (since $2\delta n > 0$). Because $\varepsilon < \delta$, any $w$ with $d(w, C_k) \le \varepsilon n$ satisfies $d(w, C_k) < \delta n < d(C_k)/2$, so $D_{C_k}(w)$ is unique. $\square$

---

## 4. Non-Adaptive $(q(k), \varepsilon)$-Message Reconstructor

We first record an elementary binomial tail bound.

**Lemma 3 (Majority tail bound).** *Let $t \ge 1$ be odd, let $0 \le p_0 \le p' \le 1$, and let $Z_1, \dots, Z_t$ be independent $\operatorname{Bernoulli}(p_0)$ random variables. Then*
$$\Pr\!\left[\sum_{\tau=1}^t Z_\tau \ge \frac{t+1}{2}\right] \le (4p')^{t/2}.$$
*In particular, for $t = 3$, this probability equals $3p_0^2(1-p_0) + p_0^3 \le 3(p')^2$.*

*Proof.* By standard monotone coupling, we may replace $p_0$ by $p'$. Then
$$\Pr\!\left[\sum_{\tau=1}^t Z_\tau \ge \frac{t+1}{2}\right] \le \sum_{v=(t+1)/2}^{t} \binom{t}{v} (p')^v (1-p')^{t-v} \le (p')^{(t+1)/2} \sum_{v=(t+1)/2}^{t} \binom{t}{v} = 2^{t-1} (p')^{(t+1)/2}.$$
Since $(p')^{1/2} \le 1 < 2$, we have $2^{t-1}(p')^{(t+1)/2} \le 2^t (p')^{t/2} = (4p')^{t/2}$. For $t = 3$, $3p_0^2(1-p_0) + p_0^3 = 3p_0^2 - 2p_0^3$ is non-decreasing on $[0, 1]$ (its derivative is $6p_0(1-p_0) \ge 0$), so $3p_0^2 - 2p_0^3 \le 3(p')^2 - 2(p')^3 \le 3(p')^2$. $\square$

**Construction of the reconstructor $A$.** Fix $k \ge k_0$. Since $M$ and $|I_j| = 2^m$ ($1 \le j \le r$) are all exact powers of $2$, a uniform binary random seed $r_{\mathrm{seed}} \in \{0,1\}^{\rho(k)}$ directly and uniformly specifies (with zero bias):
- $3$ independent uniform coordinates $a_1, a_2, a_3 \in I_0 = [M]$;
- for each $j \in [r]$, $3$ independent uniform pairs $(\beta_{j,\ell}, v_{j,\ell}) \in I_j$ ($\ell \in \{1, 2, 3\}$);
- for each $j \in [r]$, $t(k)$ independent uniform pairs $(\beta'_{j,\tau}, u'_{j,\tau}) \in I_j$ ($\tau \in [t(k)]$).

The exact seed length is $\rho(k) = 3 \log_2 M + r(3 + t(k)) m = O_{c,K}(k \log k)$.

On input $(i, r_{\mathrm{seed}})$ and oracle access to $w \in \{0,1\}^n$:
- **Case $i = 1$:** Let $e_1^{(j)} \in \mathbb{F}_2^{m_j}$ be the first standard basis vector (corresponding to $b_j = x_{\min B_j}$).
  - Query $a_1, a_2, a_3 \in I_0$ and let $\hat{s} := \operatorname{MAJ}(w_{a_1}, w_{a_2}, w_{a_3})$.
  - For each $j \in [r]$ and $\ell \in \{1, 2, 3\}$, query $(\beta_{j,\ell}, v_{j,\ell})$ and $(\beta_{j,\ell}, v_{j,\ell} \oplus e_1^{(j)})$ in $I_j$, and set
    $$\hat{b}_j := \operatorname{MAJ}_{\ell \in \{1,2,3\}}\!\bigl(w_{(j, \beta_{j,\ell}, v_{j,\ell})} \oplus w_{(j, \beta_{j,\ell}, v_{j,\ell} \oplus e_1^{(j)})}\bigr).$$
  - Output $A_{r_{\mathrm{seed}}}^w(1) := \hat{s} \oplus \hat{b}_1 \oplus \cdots \oplus \hat{b}_r$.
  This makes at most $3 + 6r \le q(k)$ non-adaptive queries (by (T2)); if the set of distinct queried indices has size less than $q(k)$, pad it arbitrarily with unused distinct indices in $[n]$ (ignoring their answers) so that $|Q_{1, r_{\mathrm{seed}}}| = q(k)$ exactly.
- **Case $i \in \{2, \dots, k\}$:** Let $j \in [r]$ be the unique block with $i \in B_j$, and let $e_\alpha^{(j)} \in \mathbb{F}_2^{m_j}$ be the standard basis vector corresponding to $i$ within $B_j$. For each $\tau \in [t(k)]$, query $(\beta'_{j,\tau}, u'_{j,\tau})$ and $(\beta'_{j,\tau}, u'_{j,\tau} \oplus e_\alpha^{(j)})$ in $I_j$, and output
  $$A_{r_{\mathrm{seed}}}^w(i) := \operatorname{MAJ}_{\tau \in [t(k)]}\!\bigl(w_{(j, \beta'_{j,\tau}, u'_{j,\tau})} \oplus w_{(j, \beta'_{j,\tau}, u'_{j,\tau} \oplus e_\alpha^{(j)})}\bigr).$$
  This makes at most $2t(k) = q(k)$ non-adaptive queries (again padded with unused distinct indices if two queried coordinates coincide, so $|Q_{i, r_{\mathrm{seed}}}| = q(k)$).

Notice that $Q_{i, r_{\mathrm{seed}}}$ depends only on $(i, r_{\mathrm{seed}})$ and never on $w$, so $A$ is non-adaptive and satisfies Definition 3.1's syntax.

**Proposition 4 (Correctness of $A$).** *For every $k \ge k_0$, every $x \in \{0,1\}^k$, and every $w \in \{0,1\}^n$ with $d(w, C_k(x)) \le \varepsilon n$, we have $\Pr_{r_{\mathrm{seed}}}[A_{r_{\mathrm{seed}}}^w = x] > 2/3$.*

*Proof.* Fix $x$ and $w$ with $d(w, C_k(x)) \le \varepsilon n$. Let $f_j := |\{a \in I_j : w_a \ne C_k(x)_a\}|$ for $0 \le j \le r$, so $f_j \le \varepsilon n$ for every $j$.

1. *Error on $\hat{s}$:* Each $a_\ell$ is uniform in $I_0$ of size $M > 2\delta n = \frac{n}{4r}$ (Lemma 1), so
   $$\Pr[w_{a_\ell} \ne s(x)] = \frac{f_0}{M} \le \frac{\varepsilon n}{M} < 4 r \varepsilon = \frac{4r}{1024 r^2} = \frac{1}{256 r} \le \frac{1}{8192} < \frac{1}{8}.$$
   By Lemma 3 ($t = 3$, $p' = 1/8$), $\Pr[\hat{s} \ne s(x)] \le 3(1/8)^2 = \frac{3}{64} < \frac{1}{12}$.

2. *Pair error inside block $I_j$:* For any $j \in [r]$ and any standard basis vector $e_\alpha^{(j)} \in \mathbb{F}_2^{m_j}$, if $(\beta, u)$ is uniform in $I_j = \{0,1\}^{m-m_j} \times \mathbb{F}_2^{m_j}$, then $(\beta, u \oplus e_\alpha^{(j)})$ is also uniform in $I_j$ (the map $(\beta, u) \mapsto (\beta, u \oplus e_\alpha^{(j)})$ is a bijection). Whenever neither coordinate is corrupted,
   $$w_{(j,\beta,u)} \oplus w_{(j,\beta,u \oplus e_\alpha^{(j)})} = \langle u, x_{B_j} \rangle \oplus \langle u \oplus e_\alpha^{(j)}, x_{B_j} \rangle = \langle e_\alpha^{(j)}, x_{B_j} \rangle = x_i.$$
   Using $|I_j| = 2^m = N/r$ and $N > 2n/3$ (Lemma 1), the union bound gives
   $$\Pr\!\bigl[w_{(j,\beta,u)} \oplus w_{(j,\beta,u \oplus e_\alpha^{(j)})} \ne x_i\bigr] \le \frac{2 f_j}{2^m} \le \frac{2 r \varepsilon n}{N} < 3 r \varepsilon =: p'.$$

3. *Error on $\hat{b}_1, \dots, \hat{b}_r$ and on coordinate $1$:* For each $j \in [r]$, the $3$ pairs are independent and each fails with probability at most $p' = 3r\varepsilon = \frac{3}{1024 r}$. By Lemma 3, $\Pr[\hat{b}_j \ne b_j] \le 3(p')^2 = \frac{27}{1048576 r^2}$. By a union bound over $j \in [r]$,
   $$\Pr[\exists j \in [r] : \hat{b}_j \ne b_j] \le \frac{27}{1048576 r} < \frac{1}{12}$$
   (since $r \ge 32$ and $27 \cdot 12 = 324 < 1048576$). Since $x_1 = s(x) \oplus b_1 \oplus \cdots \oplus b_r$, we have $A_{r_{\mathrm{seed}}}^w(1) \ne x_1$ only if $\hat{s} \ne s(x)$ or some $\hat{b}_j \ne b_j$, so
   $$\Pr\!\bigl[A_{r_{\mathrm{seed}}}^w(1) \ne x_1\bigr] < \frac{1}{12} + \frac{1}{12} = \frac{1}{6}.$$

4. *Error on each $i \in \{2, \dots, k\}$:* Fix any $i \in B_j$. The $t(k)$ pairs $(\beta'_{j,\tau}, u'_{j,\tau}), (\beta'_{j,\tau}, u'_{j,\tau} \oplus e_\alpha^{(j)})$ are mutually independent, and each fails with probability at most $p' = 3r\varepsilon$. (Note: sharing the random pairs across distinct $i \in B_j$ does not affect the marginal failure probability of any individual $i$, and we only apply a union bound over $i$.) By Lemma 3 and (2),
   $$\Pr\!\bigl[A_{r_{\mathrm{seed}}}^w(i) \ne x_i\bigr] \le (4p')^{t(k)/2} = (12 r \varepsilon)^{t(k)/2} \le \frac{1}{6k}.$$

5. *Union bound over all $i \in [k]$:*
   $$\Pr_{r_{\mathrm{seed}}}\!\bigl[\exists i \in [k] : A_{r_{\mathrm{seed}}}^w(i) \ne x_i\bigr] < \frac{1}{6} + (k - 1)\frac{1}{6k} < \frac{1}{6} + \frac{1}{6} = \frac{1}{3}.$$
   Therefore $\Pr_{r_{\mathrm{seed}}}[A_{r_{\mathrm{seed}}}^w = x] > 2/3$. Since $D_{C_k}(w) = C_k(x)$ uniquely (Lemma 2), $A$ is a non-adaptive $(q(k), \varepsilon)$-message reconstructor for $C_k$. $\square$

---

## 5. Lower Bound Against Adaptive $Kq(k)$-Query Local Decoders

**Proposition 5 (Local decoding lower bound on bit $1$).** *For every $k \ge k_0$, set $Q := Kq(k) = 2Kt(k)$ and let $D$ be any randomized adaptive $Q$-query local decoder for $C_k$ (possibly with unbounded computation and arbitrary randomness). Then there exist $x \in \{0,1\}^k$ and $w \in \{0,1\}^n$ with $d(w, C_k(x)) \le (\varepsilon/c) n$ such that*
$$\Pr\!\bigl[D^w(1) \ne x_1\bigr] > \frac{1}{4r}(512 r k)^{-3/8}.$$

*Proof.* Set $p := \frac{\varepsilon}{2c} = \frac{1}{2048 c r^2} \in (0, 1/2)$ and $S_0 := \{x \in \{0,1\}^k : s(x) = 0\}$. Note $|S_0| = 2^{k-1}$, since $x_1$ is uniquely determined by $x_1 = b_1 \oplus \cdots \oplus b_r$ for every $(x_2, \dots, x_k) \in \{0,1\}^{k-1}$.

Define a joint distribution $\mathcal{D}$ on $(X, W) \in S_0 \times \{0,1\}^n$ as follows:
1. Draw $X$ uniformly from $S_0$.
2. Obtain $W$ from $C_k(X)$ by leaving all coordinates in $I_0 = [M]$ unchanged (so $W_a = 0$ for every $a \in I_0$) and flipping each coordinate in $I_1 \sqcup \cdots \sqcup I_r$ independently with probability $p$.

Let $E$ be the event $d(W, C_k(X)) \le (\varepsilon/c) n$. Since $d(W, C_k(X))$ is a sum of $N$ independent $\operatorname{Bernoulli}(p)$ random variables, it has mean $\mu = Np < \frac{\varepsilon}{2c} n$ and variance $\sigma^2 = Np(1-p) < Np$. Whenever $d(W, C_k(X)) > (\varepsilon/c) n$, we have $d(W, C_k(X)) - \mu > \frac{\varepsilon}{c} n - \frac{\varepsilon}{2c} n = \frac{\varepsilon}{2c} n > Np$. By Chebyshev's inequality,
$$\Pr_{\mathcal{D}}[\neg E] \le \frac{\sigma^2}{(Np)^2} < \frac{1}{Np} = \frac{2048 c r^2}{r \cdot 2^m} = \frac{2048 c r}{2^m}. \tag{3}$$

Now consider any deterministic adaptive decision tree $T$ making at most $Q$ queries to $W$ and outputting a bit in $\{0,1\}$. Without loss of generality, $T$ never queries the same coordinate twice along any root-to-leaf path (otherwise, delete duplicate query nodes by routing directly down the branch matching the previously recorded answer, without increasing depth or changing the output on any input).

For each leaf $\ell$ of $T$, let $(q_1, a_1), \dots, (q_h, a_h)$ ($h \le Q$, all $q_v \in [n]$ distinct) be the query-answer transcript leading to $\ell$, let $\hat{x}_1(\ell) \in \{0,1\}$ be $T$'s output at $\ell$, and let $Q_j(\ell) := |\{v \in [h] : q_v \in I_j\}|$ for each $j \in [r]$. Because the noise bits on distinct coordinates outside $I_0$ are independent $\operatorname{Bernoulli}(p)$ random variables independent of $X$, and summing over all unqueried coordinates yields $1$, we have for every $x \in S_0$ and every leaf $\ell$:
$$\Pr_{\mathcal{D}}\!\bigl[X = x \;\wedge\; T(W) \text{ reaches } \ell\bigr] = 2^{-(k-1)} \Biggl(\prod_{v : q_v \in I_0} \mathbf{1}[a_v = 0]\Biggr) \Biggl(\prod_{v : q_v \notin I_0} p^{\mathbf{1}[a_v \ne C_k(x)_{q_v}]} (1-p)^{\mathbf{1}[a_v = C_k(x)_{q_v}]}\Biggr). \tag{4}$$

Set
$$u := \left\lfloor \frac{Q}{r} \right\rfloor = \left\lfloor \frac{2Kt(k)}{32 c K} \right\rfloor = \left\lfloor \frac{t(k)}{16 c} \right\rfloor \le \frac{t(k)}{16}.$$
For each $j \in [r]$, let $L_j := \{\ell : Q_j(\ell) \le u\}$. Because $\sum_{j=1}^r Q_j(\ell) \le h \le Q$, no leaf can satisfy $Q_j(\ell) \ge u + 1$ for all $j \in [r]$ (since $r(u + 1) > Q$). Hence every leaf belongs to at least one $L_j$, so
$$\sum_{j=1}^r \Pr_{\mathcal{D}}\!\bigl[T(W) \text{ reaches } L_j\bigr] \ge 1. \tag{5}$$

For each $j \in [r]$, define $\tau_j : S_0 \to S_0$ to be the map that flips coordinate $1$ and coordinate $\min B_j$ (i.e., $b_j$), leaving all other coordinates of $x$ unchanged. Then $\tau_j$ is an involution ($\tau_j^2 = \mathrm{id}$) on $S_0$ (as $s(\tau_j(x)) = s(x) = 0$) satisfying $\tau_j(x)_1 = 1 - x_1$. Moreover, $\tau_j(x)$ and $x$ agree on all coordinates of $I_0$ (since $s = 0$ on both) and on all blocks $I_{j'}$ with $j' \ne j$. Thus, comparing (4) at $x$ and $\tau_j(x)$ for any leaf $\ell$, every factor outside $I_j$ is identical, while each of the $Q_j(\ell)$ factors with $q_v \in I_j$ changes by a multiplicative factor in $\{\frac{p}{1-p}, 1, \frac{1-p}{p}\}$. Since $0 < p < 1/2$, we have $\frac{1-p}{p} > 1 > \frac{p}{1-p} > p$. Therefore, for every $j \in [r]$, every $\ell \in L_j$, and every $x \in S_0$,
$$\Pr_{\mathcal{D}}\!\bigl[\tau_j(x), \ell\bigr] \ge p^{Q_j(\ell)} \Pr_{\mathcal{D}}[x, \ell] \ge p^u \Pr_{\mathcal{D}}[x, \ell],$$
and consequently $\min\!\bigl(\Pr_{\mathcal{D}}[x, \ell],\, \Pr_{\mathcal{D}}[\tau_j(x), \ell]\bigr) \ge p^u \Pr_{\mathcal{D}}[x, \ell]$.

Fix $j \in [r]$. Since $\tau_j$ is a bijection on $S_0$ and $\mathbf{1}[\hat{x}_1(\ell) \ne x_1] + \mathbf{1}[\hat{x}_1(\ell) \ne \tau_j(x)_1] = 1$ for every $x \in S_0$ and every leaf $\ell$, we obtain
$$\begin{aligned}
2 \Pr_{\mathcal{D}}\!\bigl[T(W) \ne X_1 \;\wedge\; T(W) \text{ reaches } L_j\bigr]
&= \sum_{\ell \in L_j} \sum_{x \in S_0} \Bigl(\Pr_{\mathcal{D}}[x, \ell]\,\mathbf{1}[\hat{x}_1(\ell) \ne x_1] + \Pr_{\mathcal{D}}[\tau_j(x), \ell]\,\mathbf{1}[\hat{x}_1(\ell) \ne \tau_j(x)_1]\Bigr) \\
&\ge \sum_{\ell \in L_j} \sum_{x \in S_0} \min\!\bigl(\Pr_{\mathcal{D}}[x, \ell],\, \Pr_{\mathcal{D}}[\tau_j(x), \ell]\bigr) \\
&\ge p^u \sum_{\ell \in L_j} \sum_{x \in S_0} \Pr_{\mathcal{D}}[x, \ell]
= p^u \Pr_{\mathcal{D}}\!\bigl[T(W) \text{ reaches } L_j\bigr].
\end{aligned}$$
Summing over $j = 1, \dots, r$ and applying (5) yields
$$r \Pr_{\mathcal{D}}\!\bigl[T(W) \ne X_1\bigr] \ge \sum_{j=1}^r \Pr_{\mathcal{D}}\!\bigl[T(W) \ne X_1 \;\wedge\; T(W) \text{ reaches } L_j\bigr] \ge \frac{1}{2} p^u,$$
so $\Pr_{\mathcal{D}}[T(W) \ne X_1] \ge \frac{1}{2r} p^u$.

A randomized adaptive $Q$-query local decoder $D^w(1)$ is a probability distribution over deterministic depth-$\le Q$ decision trees $T$. Averaging over $D$'s internal randomness gives $\mathbb{E}_{(X,W)\sim\mathcal{D}}[\Pr[D^W(1) \ne X_1]] \ge \frac{1}{2r} p^u$. Subtracting the failure probability of $E$ from (3),
$$\mathbb{E}_{(X,W)\sim\mathcal{D}}\!\bigl[\Pr[D^W(1) \ne X_1] \cdot \mathbf{1}[E]\bigr] \ge \frac{1}{2r} p^u - \Pr_{\mathcal{D}}[\neg E] > \frac{1}{2r} p^u - \frac{2048 c r}{2^m}.$$
Since $\Pr_{\mathcal{D}}[E] \le 1$, there exists at least one pair $(x, w)$ in the support of $\mathcal{D}$ satisfying $E$ (i.e., $d(w, C_k(x)) \le (\varepsilon/c) n$) such that
$$\Pr[D^w(1) \ne x_1] > \frac{1}{2r} p^u - \frac{2048 c r}{2^m}. \tag{6}$$

It remains to lower-bound $p^u$ in terms of $k$. Compare $p = \frac{1}{2048 c r^2}$ with $(12 r \varepsilon)^3 = \bigl(\frac{3}{256 r}\bigr)^3 = \frac{27}{2^{24} r^3}$:
$$\frac{p}{(12 r \varepsilon)^3} = \frac{2^{24} r^3}{27 \cdot 2^{11} c r^2} = \frac{2^{13} r}{27 c} = \frac{8192 \cdot 32 c K}{27 c} = \frac{262144 K}{27} > 1.$$
Thus $p > (12 r \varepsilon)^3$. Since $0 < 12 r \varepsilon < 1$ and $u \le t(k)/16$,
$$p^{8u} \ge (12 r \varepsilon)^{24 u} \ge (12 r \varepsilon)^{3 t(k)/2} = \bigl((12 r \varepsilon)^{t(k)/2}\bigr)^3.$$
By (T2), $t(k) \ge 3$, so $t(k) - 2$ is a positive odd integer. By minimality of $t(k)$ in (2), $(12 r \varepsilon)^{(t(k)-2)/2} > \frac{1}{6k}$, and therefore
$$(12 r \varepsilon)^{t(k)/2} > \frac{12 r \varepsilon}{6k} = \frac{3 / (256 r)}{6k} = \frac{1}{512 r k}.$$
Hence $p^{8u} > (512 r k)^{-3}$, i.e., $p^u > (512 r k)^{-3/8}$. Finally, by (T3), $2^m \ge 2^{22} c r^3 k = 2048 c r \cdot 4r \cdot 512 r k$, so
$$\frac{2048 c r}{2^m} \le \frac{1}{4r \cdot 512 r k} \le \frac{1}{4r (512 r k)^{3/8}}$$
(since $512 r k \ge 1$). Substituting both estimates into (6) gives
$$\Pr[D^w(1) \ne x_1] > \frac{1}{2r}(512 r k)^{-3/8} - \frac{1}{4r}(512 r k)^{-3/8} = \frac{1}{4r}(512 r k)^{-3/8}. \quad \square$$

Combining Lemmas 1–2 and Propositions 4–5 proves Theorem 1. $\blacksquare$

---

## 6. Verification Summary

The pure-integer verification script `verify.py` checks (using zero imports and only `+`, `-`, `*`):
1. Exact parameter identities ($r = 32cK$, $\delta = \frac{1}{8r}$, $\varepsilon = \frac{1}{1024 r^2}$, $0 < \varepsilon < \delta < 1/6$, $p = \frac{\varepsilon}{2c} > (12 r \varepsilon)^3$, threshold constants $2^{22} = 2048 \cdot 4 \cdot 512$) for 5 pairs $(K, c) \in \{(1,1), (2,1), (1,2), (3,2), (5,5)\}$.
2. Exact block-length ratios and distance inequalities ($M$ power of $2$, $4r-1 \nmid N$, $M > 2\delta n$, $M < n/3$, $N > 2n/3$, $N/(2r) > 2\delta n$) for 10 concrete instances covering both $m_j = m$ and $m_j = m-1$ cases.
3. Exact zero codeword (`cws[0] == 0`), $\mathbb{F}_2$-linearity (`xor_vec(cws[i], cws[j]) == cws[i xor j]`, using pure-integer `xor_int`), injectivity, and exact minimum Hamming distance on a scaled-down model with $r = 3$, $k \in \{5, 6, 7, 8, 9\}$ (all $43{,}536$ pair checks — comprising $43{,}520$ distinct pairs plus $16$ diagonal $i = j$ pairs in the $k = 9$ check — verified for both distance and $\mathbb{F}_2$-linearity, and full minimum weight $d(C) = \min(M, N/(2r))$ verified over all $2^k$ codewords).
4. Exact rational error bounds for $A$ (including exact binomial sum for $t_1 = 3$ at $1/8$, exact $t_2 = 3$ at $p' = 3r\varepsilon$, union bound over $r$, and exact check of Lemma 3's algebraic inequality $2^{t-1}(p')^{(t+1)/2} \le (4p')^{t/2}$ and $3p_0^2(1-p_0)+p_0^3 \le 3(p')^2$).
5. Exact brute-force verification of the involution lower bound (4)–(5) on a scaled-down $r = 3, k = 4$ code ($m_1 = m_2 = m_3 = 1$, $S_0$ of size $8$, $p = 1/5$): $3$ concrete depth-$2$ trees at $u = 0$ with distinct leaf IDs per full transcript (`u0_checks=1632`: $3 \times 512$ input/noise evaluations plus per-pair involution checks across all leaves in $L_j$), $2$ concrete adaptive trees at $u = 1$ — depth $Q = 3$ and depth $Q = 4$ — where $\tau_j$ flips a queried bit in $I_j$ and incurs the $p^u$ factor (`u1_checks=1408`: $2 \times 512$ input/noise evaluations plus per-pair involution checks verifying $\Pr[\tau_j(x), \ell] \ge p \Pr[x, \ell]$ and $2\Pr[\text{err} \wedge L_j] \ge p \Pr[L_j]$), and exact transcript formula (4) on tree $0$ across $8$ messages $\times$ $4$ leaves (`formula_checks=32`), totaling `checks=3072`, plus direct pair-ratio checks for $q_j \in \{0, 1, 2, 3\}$.
6. Exact integer verification of Proposition 5 in the true (T1)–(T3) regime for $4$ pairs $(K, c) \in \{(1, 1), (2, 1), (1, 2), (3, 2)\}$: constructs $k$ (power of $2$, $k \ge 2r + 1$) so that minimal odd $t(k)$ satisfies $q(k) = 2t(k) \ge 3 + 6r$ and $u = \lfloor t(k)/(16c) \rfloor \ge 6K \ge 6$ (`min_u=6`), verifying $(12 r \varepsilon)^{t/2} > \frac{1}{512 r k}$, the non-vacuous cross-multiplied inequality $(512 r k)^6 > (2048 c r^2)^{16 u} > 1$, and (T3) giving $\frac{2048 c r}{2^m} \le \frac{1}{4r \cdot 512 r k}$ and $q(k) < n(k)$.

---

## 7. Scope and Non-Claims

- This disproof is **not externally peer-reviewed and not formalized in Lean 4**.
- It disproves the implication from $(q, \varepsilon)$-message reconstruction to $(Kq, \varepsilon/c)$-local decoding with error probability $O(1/k)$ for every fixed pair of constants $K \ge 1, c \ge 1$ (including the literal case $K = c = 1$), with constants $0 < \varepsilon < \delta < 1/6$ depending on $(K, c)$.
- It does **not** rule out the weaker statement in which the local decoder's noise rate $\varepsilon' > 0$ is allowed to shrink as an arbitrary function of $(C, \delta, \varepsilon)$ after fixing the code family, nor does it apply when every coordinate (rather than at least one coordinate) is required to fail with probability $\omega(1/k)$, nor when the code family is required to have polynomial block length or a fixed relative distance constant independent of $(K, c)$.
- In Definition 3.1, our reconstructor uses unbiased random seed length $\rho(k) = O_{c,K}(k \log k)$ (not $O(1)$ seed length).
