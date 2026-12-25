# Proof of Conjecture 6.1 of Milson (2000)

For integers $N \ge 1$ and $n \ge N$, recall

$$S^N(n) := \{(x_1, \dots, x_N) \in \mathbb{N}^N : 0 \le x_1 < x_2 < \dots < x_N \le n\}.$$

For $1 \le d \le N$ and $0 \le i \le k := n - N + 1$, the number of tuples in $S^N(n)$ satisfying $x_d = d - 1 + i$ is

$$m_d(i) = \binom{d - 1 + i}{d - 1} \binom{k + N - d - i}{N - d},$$

because $x_1, \dots, x_{d-1}$ form a $(d - 1)$-subset of $\{0, \dots, d - 2 + i\}$ (size $d - 1 + i$) and $x_{d+1}, \dots, x_N$ form an $(N - d)$-subset of $\{d + i, \dots, n\}$ (size $n - d - i + 1 = k + N - d - i$). All other values of $x_d$ have multiplicity $0$.

For any $l \ge 1$, the number of $l$-element subsets of $S^N(n)$ with pairwise distinct $x_d$-coordinates is the $l$-th elementary symmetric polynomial

$$e_l(m_d) := \sum_{0 \le i_1 < i_2 < \dots < i_l \le k} m_d(i_1) m_d(i_2) \cdots m_d(i_l).$$

In particular, $e_1(m_d) = \sum_{i=0}^k m_d(i) = |S^N(n)| = \binom{n+1}{N}$ is independent of $d$, so the smallest nontrivial cardinality is $l = 2$.

**Theorem.** Let $N > 2$, $1 \le d < N/2$, and $n \ge N$ be integers. Set $a := d - 1 \ge 0$, $b := N - d \ge a + 2$, and $k := n - N + 1 \ge 1$. Then:

1. Defining $p_2(m_d) := \sum_{i=0}^k m_d(i)^2$, we have
   $$p_2(m_d) - p_2(m_{d+1}) \ge 2(N - 2d)\binom{k + 2N - 2}{2N - 1} > 0,$$
   and hence $e_2(m_{d+1}) - e_2(m_d) = \frac{1}{2}\bigl(p_2(m_d) - p_2(m_{d+1})\bigr) \ge (N - 2d)\binom{k + 2N - 2}{2N - 1} > 0$.
2. For every integer $l$ satisfying $2 \le l \le l_0(N, d, n)$, where $l_0(N, d, n) = 2$ for $n < 2N - 1$ and
   $$l_0(N, d, n) := \max\!\left(2,\; \left\lfloor \sqrt{\frac{8(N - 2d)\,(a!\, b!)^2}{2^{2N - 2}\,(2N - 1)!}\,(n - N + 1)} \right\rfloor\right)$$
   for $n \ge 2N - 1$, we have $e_l(m_{d+1}) > e_l(m_d)$. (More generally, for any $l \ge 3$ and any $k \ge 1$, the strict inequality holds whenever $l^2 (2N - 1)!\,(k + N)^{2N - 2} \le 8(N - 2d)\,(a!\, b!)^2\,k^{2N - 1}$.)

*(Since $d < N/2 - 1$ implies $d < N/2$, this proves Conjecture 6.1 with an explicit threshold $l_0(N, d, n) \ge 2$ satisfying $l_0(N, d, n) = \Theta_{N,d}(\sqrt{n}) \to \infty$ as $n \to \infty$.)*

---

## Proof

Write $a := d - 1$ and $b := N - d$. Note that $a \ge 0$, $a + b = N - 1$, and $d < N/2 \iff 2d < N \iff b - 1 - a = N - 2d \ge 1$, so $0 \le a \le b - 2$. Moreover,

$$m_d(i) = \binom{a + i}{a}\binom{k + b - i}{b}, \qquad m_{d+1}(i) = \binom{a + 1 + i}{a + 1}\binom{k + b - 1 - i}{b - 1}.$$

### Step 1: Generating function for squared binomial coefficients

For each integer $m \ge 0$, define the polynomial $P_m(x) := \sum_{j=0}^m \binom{m}{j}^2 x^j \in \mathbb{Z}_{\ge 0}[x]$ and the formal power series

$$F_m(x) := \sum_{i=0}^{\infty} \binom{m + i}{m}^2 x^i.$$

**Lemma 1.** For every integer $m \ge 0$, as formal power series,

$$F_m(x) = \frac{P_m(x)}{(1 - x)^{2m + 1}}.$$

*Proof.* Since $(1 - x)^{-(2m+1)} = \sum_{s=0}^{\infty} \binom{s + 2m}{2m} x^s$, the coefficient of $x^i$ ($i \ge 0$) on the right-hand side is

$$R(i) := \sum_{j=0}^{\min(m, i)} \binom{m}{j}^2 \binom{i + 2m - j}{2m} = \sum_{j=0}^{m} \binom{m}{j}^2 \binom{i + 2m - j}{2m},$$

where the extension to $j \le m$ adds only zero terms (for $i < j \le m$, we have $0 \le i + 2m - j < 2m$, so $\binom{i + 2m - j}{2m} = 0$).

Apply Chu–Vandermonde's identity to $\binom{(m - j) + (i + m)}{2m}$:

$$\binom{i + 2m - j}{2m} = \sum_{r=0}^{m - j} \binom{m - j}{r}\binom{i + m}{2m - r}.$$

Using $\binom{m}{j}^2 = \binom{m}{j}\binom{m}{m - j}$ and $\binom{m}{m - j}\binom{m - j}{r} = \binom{m}{r}\binom{m - r}{m - r - j}$ (both equal $\frac{m!}{j!\,r!\,(m-j-r)!}$), and exchanging the order of summation, we get

$$R(i) = \sum_{r=0}^{m} \binom{m}{r}\binom{i + m}{2m - r} \sum_{j=0}^{m - r} \binom{m}{j}\binom{m - r}{m - r - j}.$$

By Chu–Vandermonde, the inner sum equals $\binom{2m - r}{m - r} = \binom{2m - r}{m}$. Next, we claim $\binom{i + m}{2m - r}\binom{2m - r}{m} = \binom{i + m}{m}\binom{i}{m - r}$ for all $i \ge 0$ and $0 \le r \le m$:

- If $i < m - r$, then $i + m < 2m - r$, so both sides equal $0$.
- If $i \ge m - r$, both sides equal $\frac{(i + m)!}{m!\,(m - r)!\,(i - m + r)!}$.

Substituting and applying Chu–Vandermonde once more yields

$$R(i) = \binom{i + m}{m} \sum_{r=0}^{m} \binom{m}{r}\binom{i}{m - r} = \binom{i + m}{m}^2. \qquad \square$$

Consequently, $p_2(m_d) = \sum_{i=0}^k \binom{a+i}{a}^2 \binom{k+b-i}{b}^2$ is the coefficient of $x^k$ in $F_a(x) F_b(x)$, and similarly for $p_2(m_{d+1})$ in $F_{a+1}(x) F_{b-1}(x)$. Since $(2a + 1) + (2b + 1) = 2(a + b + 1) = 2N$ and $(2(a+1)+1) + (2(b-1)+1) = 2N$, we obtain

$$\sum_{k=0}^{\infty} \bigl(p_2(m_d) - p_2(m_{d+1})\bigr) x^k = \frac{P_a(x) P_b(x) - P_{a+1}(x) P_{b-1}(x)}{(1 - x)^{2N}}. \tag{1}$$

---

### Step 2: Coefficientwise positivity via total positivity

For all integers $m \ge 0$ and $r \ge 0$, define

$$S_{m, r}(x) := \sum_{j=0}^{m - r} \binom{m}{j}\binom{m}{j + r} x^j \in \mathbb{Z}_{\ge 0}[x]$$

(with $S_{m, r}(x) := 0$ if $r > m$). In particular, $S_{m, 0}(x) = P_m(x)$, and we write $Q_m(x) := S_{m, 1}(x)$.

**Lemma 2.** Let $M$ be the $\mathbb{Z}_{\ge 0} \times \mathbb{Z}_{\ge 0}$ tridiagonal matrix with entries in $\mathbb{Z}_{\ge 0}[x]$ given by

$$M_{r, c} := \begin{cases} 1 + x & \text{if } c = r, \\ 1 & \text{if } r \ge 1 \text{ and } c = r - 1, \\ 2x & \text{if } r = 0 \text{ and } c = 1, \\ x & \text{if } r \ge 1 \text{ and } c = r + 1, \\ 0 & \text{if } |r - c| \ge 2. \end{cases}$$

Then:

1. $S_{m, r}(x) = (M^m)_{r, 0}$ for all integers $m, r \ge 0$.
2. Every $2 \times 2$ minor of $M^m$ belongs to $\mathbb{Z}_{\ge 0}[x]$ (i.e., has all coefficients nonnegative) for every integer $m \ge 0$.

*Proof.* (1) We induct on $m$. For $m = 0$, $S_{0, 0}(x) = 1$ and $S_{0, r}(x) = 0$ for $r \ge 1$, matching $(M^0)_{r, 0} = I_{r, 0}$. For the inductive step, compare the coefficient of $x^j$ ($j \ge 0$) in $S_{m+1, r}(x)$ and $(M S_m)_r$ (taking $\binom{m}{t} = 0$ for $t < 0$ or $t > m$):

- If $r = 0$: by Pascal's identity,
  $$\binom{m + 1}{j}^2 = \left(\binom{m}{j} + \binom{m}{j - 1}\right)^2 = \binom{m}{j}^2 + \binom{m}{j - 1}^2 + 2\binom{m}{j - 1}\binom{m}{j}.$$
  Summing against $x^j$ gives $S_{m+1, 0}(x) = (1 + x) S_{m, 0}(x) + 2x S_{m, 1}(x) = M_{0,0} S_{m,0} + M_{0,1} S_{m,1}$.
- If $r \ge 1$: by Pascal's identity,
  $$\begin{aligned}
  \binom{m + 1}{j}\binom{m + 1}{j + r}
  &= \left(\binom{m}{j} + \binom{m}{j - 1}\right)\left(\binom{m}{j + r} + \binom{m}{j + r - 1}\right) \\
  &= \binom{m}{j}\binom{m}{j + r - 1} + \binom{m}{j}\binom{m}{j + r} + \binom{m}{j - 1}\binom{m}{j + r - 1} + \binom{m}{j - 1}\binom{m}{j + r}.
  \end{aligned}$$
  Summing against $x^j$ gives $S_{m+1, r}(x) = S_{m, r-1}(x) + (1 + x) S_{m, r}(x) + x S_{m, r+1}(x) = \sum_c M_{r, c} S_{m, c}(x)$.

(Note that in both cases, for $j = 0$, terms containing $j - 1 = -1$ vanish, and for $j > m + 1 - r$, every term vanishes.) This completes the induction for (1).

(2) First consider any $2 \times 2$ minor $\Delta = M_{r_1, c_1} M_{r_2, c_2} - M_{r_1, c_2} M_{r_2, c_1}$ of $M$ with $0 \le r_1 < r_2$ and $0 \le c_1 < c_2$. Since every entry of $M$ lies in $\mathbb{Z}_{\ge 0}[x]$, if $M_{r_1, c_2} = 0$ or $M_{r_2, c_1} = 0$ then $\Delta = M_{r_1, c_1} M_{r_2, c_2} \in \mathbb{Z}_{\ge 0}[x]$ immediately. Otherwise, both $M_{r_1, c_2}$ and $M_{r_2, c_1}$ are nonzero, so $c_2 \le r_1 + 1$ and $r_2 \le c_1 + 1$. Combined with $r_1 < r_2$ and $c_1 < c_2$, we obtain

$$r_1 + 1 \le r_2 \le c_1 + 1 \le c_2 \le r_1 + 1,$$

forcing $r_2 = r_1 + 1$, $c_1 = r_1$, and $c_2 = r_1 + 1$. There are only two cases:

- If $r_1 = 0$: $\Delta = (1 + x)^2 - 2x \cdot 1 = 1 + x^2 \in \mathbb{Z}_{\ge 0}[x]$.
- If $r_1 \ge 1$: $\Delta = (1 + x)^2 - x \cdot 1 = 1 + x + x^2 \in \mathbb{Z}_{\ge 0}[x]$.

Thus every $2 \times 2$ minor of $M$ lies in $\mathbb{Z}_{\ge 0}[x]$. For $m = 0$, every $2 \times 2$ minor of $M^0 = I$ is $0$ or $1$. Because every row and column of $M^m$ has finitely many nonzero entries ($(M^m)_{r, c} = 0$ whenever $|r - c| > m$), the Cauchy–Binet formula applies to $M^{m+1} = M^m \cdot M$: for any $0 \le r_1 < r_2$ and $0 \le c_1 < c_2$,

$$\det \begin{pmatrix} (M^{m+1})_{r_1, c_1} & (M^{m+1})_{r_1, c_2} \\ (M^{m+1})_{r_2, c_1} & (M^{m+1})_{r_2, c_2} \end{pmatrix} = \sum_{0 \le u < v} \det \begin{pmatrix} (M^m)_{r_1, u} & (M^m)_{r_1, v} \\ (M^m)_{r_2, u} & (M^m)_{r_2, v} \end{pmatrix} \det \begin{pmatrix} M_{u, c_1} & M_{u, c_2} \\ M_{v, c_1} & M_{v, c_2} \end{pmatrix}.$$

The sum is finite, and by the induction hypothesis every summand is a product of two polynomials in $\mathbb{Z}_{\ge 0}[x]$, hence belongs to $\mathbb{Z}_{\ge 0}[x]$. $\square$

**Lemma 3.** For all integers $0 \le a \le b - 2$, the polynomial $P_a(x) P_b(x) - P_{a+1}(x) P_{b-1}(x)$ belongs to $\mathbb{Z}_{\ge 0}[x]$ and has coefficient of $x^1$ at least $2(b - 1 - a)$.

*Proof.* Set $c := b - 1 > a$. Using $P_{m+1}(x) = (1 + x) P_m(x) + 2x Q_m(x)$ from Lemma 2(1) for $m = a$ and $m = c$, the $(1 + x) P_a(x) P_c(x)$ terms cancel:

$$P_a(x) P_b(x) - P_{a+1}(x) P_{b-1}(x) = P_a(x) P_{c+1}(x) - P_{a+1}(x) P_c(x) = 2x \bigl(P_a(x) Q_c(x) - Q_a(x) P_c(x)\bigr).$$

By Lemma 2(1) and $M^c = M^a M^{c-a}$, we have $(M^c)_{r, 0} = \sum_{j=0}^{c-a} (M^a)_{r, j}(M^{c-a})_{j, 0}$, and therefore

$$\begin{aligned}
P_a(x) Q_c(x) - Q_a(x) P_c(x)
&= (M^a)_{0, 0}(M^c)_{1, 0} - (M^a)_{1, 0}(M^c)_{0, 0} \\
&= \sum_{j=1}^{c - a} \det \begin{pmatrix} (M^a)_{0, 0} & (M^a)_{0, j} \\ (M^a)_{1, 0} & (M^a)_{1, j} \end{pmatrix} (M^{c-a})_{j, 0}
\end{aligned}$$

(the $j = 0$ term vanishes identically). By Lemma 2(2), each $2 \times 2$ minor of $M^a$ in the sum lies in $\mathbb{Z}_{\ge 0}[x]$, and since $M$ has entries in $\mathbb{Z}_{\ge 0}[x]$, each $(M^{c-a})_{j, 0}$ also lies in $\mathbb{Z}_{\ge 0}[x]$. Thus $P_a Q_c - Q_a P_c \in \mathbb{Z}_{\ge 0}[x]$.

To lower-bound its constant term, examine the $j = 1$ summand at $x = 0$. Since $M_{r, r}(0) = 1$, $M_{r, r-1}(0) = 1$ ($r \ge 1$), and $M_{r, c}(0) = 0$ for $c > r$, the matrix $M(0)$ is lower triangular with unit diagonal; hence $M^a(0)$ is also lower triangular with $(M^a)_{0,0}(0) = (M^a)_{1,1}(0) = 1$ and $(M^a)_{0,1}(0) = 0$, so the $j = 1$ minor has constant term $1$. Moreover, $(M^{c-a})_{1, 0}(0) = S_{c-a, 1}(0) = \binom{c-a}{0}\binom{c-a}{1} = c - a = b - 1 - a$. Since all other summands have nonnegative constant terms, $[x^0](P_a Q_c - Q_a P_c) \ge b - 1 - a$. Multiplying by $2x$ yields the lemma. $\square$

---

### Step 3: Proof of Part 1 ($l = 2$ and lower bound on $p_2(m_d) - p_2(m_{d+1})$)

Write $P_a(x) P_b(x) - P_{a+1}(x) P_{b-1}(x) = \sum_{r \ge 1} \gamma_r x^r$ with every $\gamma_r \ge 0$ and $\gamma_1 \ge 2(b - 1 - a) = 2(N - 2d)$ (by Lemma 3). Substituting into (1) and expanding $(1 - x)^{-2N} = \sum_{s=0}^{\infty} \binom{s + 2N - 1}{2N - 1} x^s$ gives, for every integer $k \ge 1$,

$$p_2(m_d) - p_2(m_{d+1}) = \sum_{r=1}^{k} \gamma_r \binom{k - r + 2N - 1}{2N - 1} \ge \gamma_1 \binom{k + 2N - 2}{2N - 1} \ge 2(N - 2d)\binom{k + 2N - 2}{2N - 1} > 0.$$

Since $e_1(m_d) = e_1(m_{d+1}) = \binom{n+1}{N}$, the identity $e_2(m) = \frac{1}{2}\bigl(e_1(m)^2 - p_2(m)\bigr)$ yields

$$e_2(m_{d+1}) - e_2(m_d) = \frac{1}{2}\bigl(p_2(m_d) - p_2(m_{d+1})\bigr) \ge (N - 2d)\binom{k + 2N - 2}{2N - 1} > 0.$$

This proves Part 1.

---

### Step 4: Proof of Part 2 ($2 \le l \le l_0(N, d, n)$)

For any sequence $m = (m_0, \dots, m_k)$ of nonnegative integers, set $S := \sum_{i=0}^k m_i$, $p_2(m) := \sum_{i=0}^k m_i^2$, $p_3(m) := \sum_{i=0}^k m_i^3$, and $M(m) := \max_{0 \le i \le k} m_i$. Assign weight $w(i_1, \dots, i_l) := m_{i_1} \cdots m_{i_l} \ge 0$ to each tuple $(i_1, \dots, i_l) \in \{0, \dots, k\}^l$. For each $2$-subset $\alpha = \{u, v\} \subseteq \{1, \dots, l\}$, let $E_\alpha := \{(i_1, \dots, i_l) : i_u = i_v\}$. Then $l!\, e_l(m) = w\bigl(\{0,\dots,k\}^l \setminus \bigcup_\alpha E_\alpha\bigr)$.

For any nonnegative integer $t$, we have the elementary inequalities

$$1 - t \le \mathbf{1}_{t = 0} \le 1 - t + \binom{t}{2}$$

(for $t = 0$, all three equal $1$; for $t = 1$, all three equal $0$; for $t \ge 2$, $1 - t < 0 = \mathbf{1}_{t=0} \le \frac{(t-1)(t-2)}{2}$). Applying this to $t = \sum_\alpha \mathbf{1}_{E_\alpha}$ and summing against the nonnegative weights $w$ yields the first- and second-order Bonferroni inequalities:

$$S^l - \sum_{\alpha} w(E_\alpha) \;\le\; l!\, e_l(m) \;\le\; S^l - \sum_{\alpha} w(E_\alpha) + \sum_{\{\alpha, \beta\}} w(E_\alpha \cap E_\beta),$$

where $\{\alpha, \beta\}$ ranges over unordered pairs of distinct $2$-subsets of $\{1, \dots, l\}$. Now:

- There are $\binom{l}{2}$ subsets $\alpha$, each with $w(E_\alpha) = S^{l-2} p_2(m)$.
- Pairs $\{\alpha, \beta\}$ with $|\alpha \cap \beta| = 1$ correspond to choosing a $3$-subset $\alpha \cup \beta$ and one of $3$ pairs of $2$-subsets inside it, giving $3\binom{l}{3}$ pairs, each with $w(E_\alpha \cap E_\beta) = S^{l-3} p_3(m)$ (this term is $0$ when $l < 3$).
- Pairs $\{\alpha, \beta\}$ with $|\alpha \cap \beta| = 0$ correspond to choosing a $4$-subset $\alpha \cup \beta$ and one of $3$ partitions into two $2$-subsets, giving $3\binom{l}{4}$ pairs, each with $w(E_\alpha \cap E_\beta) = S^{l-4} p_2(m)^2$ (this term is $0$ when $l < 4$).

Using $p_3(m) \le M(m)^2 S$ and $p_2(m) \le M(m) S$ (hence $p_2(m)^2 \le M(m)^2 S^2$), together with $3\binom{l}{3} = \binom{l}{2}(l - 2)$ and $3\binom{l}{4} = \binom{l}{2}\frac{(l-2)(l-3)}{4}$ (valid for all $l \ge 2$), the error term is bounded by

$$3\binom{l}{3} S^{l-3} p_3(m) + 3\binom{l}{4} S^{l-4} p_2(m)^2 \le \binom{l}{2} S^{l-2} M(m)^2 \left((l - 2) + \frac{(l - 2)(l - 3)}{4}\right) = \binom{l}{2} S^{l-2} M(m)^2 \frac{(l - 2)(l + 1)}{4}.$$

Applying the lower bound to $m_{d+1}$ and the upper bound to $m_d$ (both having the same sum $S = \binom{n+1}{N} > 0$) and subtracting gives

$$l!\bigl(e_l(m_{d+1}) - e_l(m_d)\bigr) \ge \binom{l}{2} S^{l-2} \left[\bigl(p_2(m_d) - p_2(m_{d+1})\bigr) - \frac{(l - 2)(l + 1)}{4} M(m_d)^2\right].$$

For $l = 2$, the error term vanishes and Part 1 gives $e_2(m_{d+1}) > e_2(m_d)$ for all $k \ge 1$.

Now assume $l \ge 3$ (and $l \le k + 1$, which is necessary for $e_l$ to be nonzero, though our bound ensures $e_l(m_{d+1}) > e_l(m_d)$ automatically). By Part 1,

$$p_2(m_d) - p_2(m_{d+1}) \ge 2(N - 2d)\binom{k + 2N - 2}{2N - 1} \ge 2(N - 2d)\frac{k^{2N - 1}}{(2N - 1)!},$$

since each of the $2N - 1$ factors $k, k + 1, \dots, k + 2N - 2$ is at least $k$. Meanwhile, for every $0 \le i \le k$, since $a = d - 1 < N$ and $b = N - d < N$ with $a + b = N - 1$,

$$m_d(i) = \binom{a + i}{a}\binom{k + b - i}{b} \le \binom{a + k}{a}\binom{b + k}{b} \le \frac{(k + N)^a}{a!} \cdot \frac{(k + N)^b}{b!} = \frac{(k + N)^{N - 1}}{a!\, b!},$$

so $M(m_d)^2 \le \frac{(k + N)^{2N - 2}}{(a!\, b!)^2}$. Since $(l - 2)(l + 1) = l^2 - l - 2 < l^2$ for every $l \ge 3$, we have

$$\frac{(l - 2)(l + 1)}{4} M(m_d)^2 < \frac{l^2 (k + N)^{2N - 2}}{4 (a!\, b!)^2}.$$

Therefore, whenever

$$l^2 (2N - 1)!\,(k + N)^{2N - 2} \le 8(N - 2d)\,(a!\, b!)^2\,k^{2N - 1},$$

we obtain $\frac{(l - 2)(l + 1)}{4} M(m_d)^2 < 2(N - 2d)\frac{k^{2N - 1}}{(2N - 1)!} \le p_2(m_d) - p_2(m_{d+1})$, and hence $e_l(m_{d+1}) > e_l(m_d)$.

Finally, if $n \ge 2N - 1$, then $k = n - N + 1 \ge N$, so $k + N \le 2k$ and $(k + N)^{2N - 2} \le 2^{2N - 2} k^{2N - 2}$. Thus every integer $l$ with $3 \le l$ and

$$l^2 \le \frac{8(N - 2d)\,(a!\, b!)^2}{2^{2N - 2}\,(2N - 1)!}\,(n - N + 1)$$

satisfies the condition above (and note that whenever $l$ satisfies this inequality, automatically $l \le k + 1$ since $\frac{8(N-2d)(a!b!)^2}{2^{2N-2}(2N-1)!} \le 1$ — indeed $(a!\,b!)^2 \le ((N-1)!)^2$ and $8(N-2d)((N-1)!)^2 < 2^{2N-2}(2N-1)!$ — so both $e_l(m_d)$ and $e_l(m_{d+1})$ are genuinely positive counts of $l$-element subsets). Combining this with $l = 2$ (which holds for all $n \ge N$) completes the proof. $\blacksquare$

*(Quick check of $l_0(N, d, n) \le k + 1$ when $n \ge 2N - 1$: since $N \ge 3$ and $a + b = N - 1$, we have $\binom{2N-1}{N-1} \ge \binom{5}{2} = 10$ and $a!\,b! \le (N-1)!$, so $\frac{8(N-2d)(a!b!)^2}{2^{2N-2}(2N-1)!} \le \frac{8(N-2)}{2^{2N-2} N \binom{2N-1}{N-1}} < 1$. Thus for $l_0 \ge 3$, $l_0 \le l_0^2 < k = n - N + 1 < k + 1$.)*
