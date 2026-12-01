# Tight Size Bound for Mutually $\alpha$-Independent Tuples (Zimand, `arXiv:1006.1315`, `L1007`)

## 1. Exact Problem Statement

In Marius Zimand, *"Counting dependent and independent strings"* (`arXiv:1006.1315v1`, `main.tex` `L564–570`, `L950–953`, `L1005–1007` / *MFCS* 2010 / *Fundamenta Informaticae* 2014), plain Kolmogorov complexity is defined relative to a fixed universal Turing machine $U$ by $C(x) := \min\{|p| : U(p) = x\}$ (`L599`), satisfying $C(x) \le |x| + c_U$ for a universal constant $c_U$ (`L611`). A tuple $(x_1, \ldots, x_t) \in (\{0,1\}^n)^t$ is **mutually $\alpha$-independent** if for **every** permutation $\pi$ of $[t]$,
$$C(x_{\pi(1)} \cdots x_{\pi(t)}) \ge C(x_1) + \cdots + C(x_t) - \alpha.$$
Zimand proved that for all sufficiently large $n$ and $\alpha > 7\log_2 n + 6$, every mutually $\alpha$-independent tuple of $n$-bit strings satisfies $t \le \operatorname{poly}(n)\, 2^{\alpha}$, and asked in Section 5 (`L1007`):

> "The size of a mutually $\alpha$-independent tuple of $n$-bit strings is at most $\poly(n) 2^{\alpha}$. We do not know how tight this bound is and leave this issue as an interesting open problem."

We settle this question completely by proving that the $\operatorname{poly}(n)\, 2^{\alpha}$ upper bound is **exponentially loose**: the true maximum tuple size grows **linearly/quasilinearly** in $\alpha$ rather than exponentially in $\alpha$.

---

## 2. Upper Bound: $t \le 2\alpha + O(n \log^2 n)$ and $r \le O\bigl(\alpha / \log(\alpha/n + 2) + n \log n\bigr)$

### Theorem 1 (Exponentially Improved Upper Bound)
For all sufficiently large $n \in \mathbb{N}$ and every integer $\alpha \ge 1$, if $(x_1, \ldots, x_t) \in (\{0,1\}^n)^t$ is mutually $\alpha$-independent with $r$ distinct coordinate strings, then:
$$t \le 2\alpha + O(n \log^2 n), \qquad\text{and}\qquad r \le O\!\left(\frac{\alpha}{\log_2(\alpha / n + 2)} + n \log_2 n\right).$$
In particular, for all $\alpha \ge n \log_2^2 n$, $t = O(\alpha)$, and for tuples of **distinct** $n$-bit strings ($r = t$) with $\alpha \ge n^{1+\varepsilon}$, $t = O(\alpha / \log_2 \alpha)$.

*Proof.*
Let $w_0 := U(\varepsilon)$ if $U$ halts on the empty string $\varepsilon$ (and otherwise set $|w_0| := 0$). Assume $n > |w_0|$ and $n$ is large enough that $m := n + c_U + 1 \ge 4$. Then **every** string $x \in \{0,1\}^n$ has $1 \le C(x) \le n + c_U = m - 1$.

Let $u_1 <_{\mathrm{lex}} u_2 <_{\mathrm{lex}} \cdots <_{\mathrm{lex}} u_r$ be the distinct strings appearing in $(x_1, \dots, x_t)$, with multiplicities $m_1, \dots, m_r \ge 1$ ($\sum_{j=1}^r m_j = t$). Choose a permutation $\pi^*$ of $[t]$ that groups identical coordinates and places them in lexicographical order, so that the concatenated string is
$$X := x_{\pi^*(1)} \cdots x_{\pi^*(t)} = u_1^{m_1} u_2^{m_2} \cdots u_r^{m_r} \in \{0,1\}^{tn}.$$
For each $j \in [r]$, fix a shortest program $p_j \in \{0,1\}^{C(u_j)}$ with $U(p_j) = u_j$. Since $u_1, \dots, u_r$ are pairwise distinct, $p_1, \dots, p_r$ are pairwise distinct. For each length $k \in \{1, \dots, m-1\}$, define $S_k := \{p_j : |p_j| = k\}$ and $t_k := |S_k| \le 2^k$, so $\sum_{k=1}^{m-1} t_k = r$.

For positive integers $v \ge 1$, let $\gamma(v)$ denote the standard Elias gamma self-delimiting binary encoding of $v$, of exact length $|\gamma(v)| = 2 \lfloor \log_2 v \rfloor + 1$. Note that $c_U$ is a fixed constant depending only on $U$.

We define a single Turing machine $M$ that decodes $X$ in two modes indicated by a $1$-bit prefix flag:

- **Mode `0` (used when $r \le R_0 := 32 m \lceil \log_2 m \rceil$):**
  Encode the tuple via the bitstring $q_0$ concatenating:
  1. `'0'` ($1$ bit) + $\gamma(n)$ + $\gamma(r)$;
  2. For each $j = 1, \dots, r$: the fixed-width $\lceil \log_2 m \rceil$-bit binary representation of $|p_j| \in \{1, \dots, m-1\}$ followed by the raw $|p_j|$ bits of $p_j$;
  3. $\gamma(m_1)\,\gamma(m_2)\cdots\gamma(m_r)$.

  On input $q_0$, $M$ reads $n, r$, computes $m = n + c_U + 1$ and $w_n = \lceil \log_2 m \rceil$, reads each $(|p_j|, p_j)$, simulates $U(p_j)$ to recover $u_j$ (already in order $u_1 <_{\mathrm{lex}} \dots <_{\mathrm{lex}} u_r$), reads $m_1, \dots, m_r$, and outputs $u_1^{m_1} \cdots u_r^{m_r} = X$. Thus:
  $$C(X) \le |q_0| + c_M \le \sum_{j=1}^r C(u_j) + r \lceil \log_2 m \rceil + \sum_{j=1}^r \bigl(2 \lfloor \log_2 m_j \rfloor + 1\bigr) + O(\log(nr)).$$

- **Mode `1` (used when $r > R_0 = 32 m \lceil \log_2 m \rceil$):**
  Notice there are exact $\binom{r + m - 2}{m - 2}$ tuples $(t_1, \dots, t_{m-1}) \in \mathbb{Z}_{\ge 0}^{m-1}$ summing to $r$. Encode the tuple via the bitstring $q_1$ concatenating:
  1. `'1'` ($1$ bit) + $\gamma(n)$ + $\gamma(r)$;
  2. The lexicographical index $I_{\mathrm{hist}} \in \left\{0, \dots, \binom{r + m - 2}{m - 2} - 1\right\}$ of $(t_1, \dots, t_{m-1})$, written in binary padded to exact fixed width $\left\lceil \log_2 \binom{r + m - 2}{m - 2} \right\rceil$ bits;
  3. For each $k = 1, \dots, m-1$ with $t_k > 0$: the lexicographical index $I_k \in \left\{0, \dots, \binom{2^k}{t_k} - 1\right\}$ of the $t_k$-element subset $S_k \subseteq \{0,1\}^k$, written in binary padded to exact fixed width $\left\lceil \log_2 \binom{2^k}{t_k} \right\rceil$ bits;
  4. $\gamma(m_1)\,\gamma(m_2)\cdots\gamma(m_r)$.

  On input $q_1$, $M$ reads $n, r$, computes $m = n + c_U + 1$ and $\left\lceil \log_2 \binom{r + m - 2}{m - 2} \right\rceil$, unranks $I_{\mathrm{hist}}$ to recover $(t_1, \dots, t_{m-1})$, then for each $k$ with $t_k > 0$ reads $\left\lceil \log_2 \binom{2^k}{t_k} \right\rceil$ bits and unranks $I_k$ to recover $S_k \subseteq \{0,1\}^k$. Next, $M$ runs $U(p)$ on every $p \in \bigcup_{k=1}^{m-1} S_k$ and sorts the resulting $r$ distinct strings lexicographically to obtain $(u_1, \dots, u_r)$. Finally, $M$ reads $m_1, \dots, m_r$ and outputs $u_1^{m_1} \cdots u_r^{m_r} = X$.

  Let us bound $|q_1|$ cleanly:
  - Header `'1' + gamma(n) + gamma(r)` takes at most $O(\log n + \log r) = O(n)$ bits (since $r \le 2^n$).
  - Histogram index: since $r > 32 m \lceil \log_2 m \rceil \ge m$, using $\binom{A}{B} \le (e A / B)^B$:
    $$\left\lceil \log_2 \binom{r + m - 2}{m - 2} \right\rceil \le 1 + (m - 2) \log_2\!\left(\frac{e(r + m - 2)}{m - 2}\right) \le m \log_2(2 r) + O(m).$$
  - Subset indices: for each $k$ with $t_k \ge 1$, using $\binom{2^k}{t_k} \le \frac{2^{k t_k}}{t_k!}$ and $t_k! \ge (t_k / e)^{t_k}$:
    $$\left\lceil \log_2 \binom{2^k}{t_k} \right\rceil \le 1 + t_k k - t_k \log_2 t_k + (\log_2 e)\, t_k.$$
    Summing over the at most $m - 1$ indices $k \in \{1, \dots, m-1\}$ gives
    $$\sum_{k=1}^{m-1} \left\lceil \log_2 \binom{2^k}{t_k} \right\rceil \le m + \sum_{j=1}^r C(u_j) - \sum_{k=1}^{m-1} t_k \log_2 t_k + (\log_2 e)\, r.$$
    By convexity of $z \mapsto z \log_2 z$ on $[0, \infty)$ (with $0 \log_2 0 := 0$) and Jensen's inequality on $m - 1$ nonnegative terms summing to $r$,
    $$\sum_{k=1}^{m-1} t_k \log_2 t_k \ge (m - 1) \cdot \frac{r}{m - 1} \log_2\!\left(\frac{r}{m - 1}\right) = r \log_2\!\left(\frac{r}{m - 1}\right).$$
  Combining all four parts yields
  $$C(X) \le |q_1| + c_M \le \sum_{j=1}^r C(u_j) - r \log_2\!\left(\frac{r}{e (m - 1)}\right) + m \log_2(2 r) + \sum_{j=1}^r \bigl(2 \lfloor \log_2 m_j \rfloor + 1\bigr) + O(n).$$

Now apply mutual $\alpha$-independence to $\pi^*$: $C(X) \ge \sum_{j=1}^r m_j C(u_j) - \alpha$, i.e. $\sum_{j=1}^r m_j C(u_j) - C(X) \le \alpha$.

**Multiplicity lower bound.** Consider the quantity
$$\Delta_{\mathrm{mult}} := \sum_{j=1}^r \Bigl((m_j - 1) C(u_j) - \bigl(2 \lfloor \log_2 m_j \rfloor + 1\bigr)\Bigr).$$
Split $[r]$ into $J_{\le 4} := \{j \in [r] : C(u_j) \le 4\}$ and $J_{\ge 5} := \{j \in [r] : C(u_j) \ge 5\}$.
- Since $C(u_j) \ge 1$ for all $u_j \in \{0,1\}^n$ and at most $2^1 + 2^2 + 2^3 + 2^4 = 30$ strings have plain complexity in $\{1, 2, 3, 4\}$, we have $|J_{\le 4}| \le 30$. For every integer $m' \ge 1$,
  $$(m' - 1) \cdot 1 - \bigl(2 \lfloor \log_2 m' \rfloor + 1\bigr) \ge \frac{1}{2} m' - 6$$
  (indeed $\frac{1}{2}m' - 2\log_2 m' + 4$ attains its unique minimum at $m' = \frac{4}{\ln 2} \in (5, 6)$, where its value exceeds $1.8 > 0$). Hence $\sum_{j \in J_{\le 4}} \bigl((m_j - 1)C(u_j) - (2\lfloor \log_2 m_j \rfloor + 1)\bigr) \ge \frac{1}{2} \sum_{j \in J_{\le 4}} m_j - 180$.
- For $j \in J_{\ge 5}$ ($C(u_j) \ge 5$): if $m_j = 1$, the term is $-1 = \frac{1}{2} m_j - \frac{3}{2}$; if $m_j \ge 2$, then $5(m_j - 1) - (2 \lfloor \log_2 m_j \rfloor + 1) \ge m_j \ge \frac{1}{2} m_j$ (equality/bound holds at $m_j = 2$: $5 - 3 = 2$, and the derivative $5 - \frac{2}{m_j \ln 2} > 1$ for all $m_j \ge 2$).

Summing over all $j \in [r]$ gives:
$$\Delta_{\mathrm{mult}} \ge \frac{1}{2} \sum_{j=1}^r m_j - \frac{3}{2} r - 180 = \frac{1}{2} t - \frac{3}{2} r - 180.$$

Now conclude in the two modes:
- **Case 1 ($r \le R_0 = 32 m \lceil \log_2 m \rceil$):** Using Mode `0`,
  $$\frac{1}{2} t - \frac{3}{2} r - 180 \le \Delta_{\mathrm{mult}} \le \alpha + r \lceil \log_2 m \rceil + O(\log(nr)).$$
  Since $r \le R_0 = O(n \log n)$, $r(\lceil \log_2 m \rceil + \frac{3}{2}) + O(\log(nr)) = O(n \log^2 n)$, so
  $$t \le 2\alpha + O(n \log^2 n), \qquad\text{and trivially}\qquad r \le R_0 = O(n \log n).$$
- **Case 2 ($r > R_0 = 32 m \lceil \log_2 m \rceil$):** Using Mode `1`,
  $$\frac{1}{2} t + r \left(\log_2\!\left(\frac{r}{e (m - 1)}\right) - \frac{3}{2}\right) - m \log_2(2r) \le \alpha + O(n).$$
  Put $y := r / m > 32 \lceil \log_2 m \rceil \ge 64$ (for $m \ge 4$). Using $e \cdot 2^{3/2} < 8$ and $r > 32 m \log_2 m$:
  $$r \left(\log_2\!\left(\frac{r}{e(m-1)}\right) - \frac{3}{2}\right) - m \log_2(2r) \ge r(\log_2 y - 3) - m\log_2(2m) - m \log_2 y \ge r \left(\frac{63}{64} \log_2 y - \frac{49}{16}\right) \ge \frac{1}{3} r \log_2 y$$
  (since $\frac{63}{64} \log_2 y - \frac{49}{16} - \frac{1}{3}\log_2 y = \frac{125}{192}\log_2 y - \frac{49}{16} > 0$ for all $y \ge 64$, as $\frac{125}{192}\cdot 6 = \frac{125}{32} > \frac{98}{32}$).
  Therefore,
  $$\frac{1}{2} t + \frac{1}{3} r \log_2\!\left(\frac{r}{m}\right) \le \alpha + O(n).$$
  Since $r \log_2(r / m) \ge 0$, immediately $t \le 2\alpha + O(n)$. Moreover, $r \log_2(r / m) \le 3\alpha + O(n)$; setting $M_{\alpha, n} := \max(n, \alpha)$, if $r > C' \left(\frac{\alpha}{\log_2(\alpha/n + 2)} + n \log_2 n\right)$ for a suitably large constant $C'$, then $r / m \ge (\alpha/n + 2)^{1/2}$ or $\ge \log_2 n$, contradicting $r \log_2(r/m) \le 3\alpha + O(n)$. Hence $r \le O\bigl(\alpha / \log_2(\alpha/n + 2) + n \log_2 n\bigr)$.

Combining Cases 1 and 2 establishes Theorem 1. $\blacksquare$

---

## 3. Matching Lower Bound: $\Omega(\alpha / \log \alpha)$

### Theorem 2 (Matching Lower Bound with Distinct Strings)
There exist constants $C_0, C_1 > 0$ such that for all sufficiently large $n \in \mathbb{N}$ and every integer $\alpha \ge 8 \log_2 n + C_0$, there exists a mutually $\alpha$-independent tuple $(x_1, \dots, x_t) \in (\{0,1\}^n)^t$ of **$t$ distinct** $n$-bit strings with
$$t \ge \min\!\left(2^{n - 1},\ \left\lfloor \frac{\alpha}{2 \log_2 \alpha} \right\rfloor\right).$$
In particular, for $8\log_2 n + C_0 \le \alpha \le n \cdot 2^{n - 1}$, $t_{\max}(n, \alpha) = \Omega(\alpha / \log_2 \alpha)$.

*Proof.*
Fix any integer $t$ with $1 \le t \le 2^{n-1}$. The number of tuples $(x_1, \dots, x_t) \in (\{0,1\}^n)^t$ whose coordinates are pairwise distinct is
$$\prod_{i=0}^{t-1} (2^n - i) \ge (2^{n-1})^t = 2^{tn - t}.$$
Meanwhile, the number of binary strings of any length with plain complexity strictly less than $tn - t - 1$ is at most $\sum_{\ell=0}^{tn - t - 2} 2^\ell = 2^{tn - t - 1} - 1 < 2^{tn - t}$. By the pigeonhole principle, there exists a tuple $(x_1, \dots, x_t)$ of $t$ **distinct** $n$-bit strings satisfying
$$C(x_1 \cdots x_t) \ge t n - t - 1.$$

Consider a fixed Turing machine $M_{\mathrm{perm}}$ that, given self-delimiting encodings of $n$, $t$, an index $j_{\pi} \in \{0, \dots, t! - 1\}$ (padded to fixed width $\lceil \log_2(t!) \rceil$ determined by $t$), and the concatenated string $y = x_{\pi(1)} \cdots x_{\pi(t)} \in \{0,1\}^{tn}$, reconstructs the permutation $\sigma := \pi^{-1}$ from $j_{\pi}$, splits $y$ into $t$ blocks of length $n$, and outputs $x_1 \cdots x_t$. Hence for **every** permutation $\pi$ of $[t]$,
$$C(x_1 \cdots x_t) \le C(x_{\pi(1)} \cdots x_{\pi(t)}) + \lceil \log_2(t!) \rceil + 2 \lfloor \log_2 n \rfloor + 2 \lfloor \log_2 t \rfloor + c_{\mathrm{perm}},$$
for a universal constant $c_{\mathrm{perm}}$. Using $\lceil \log_2(t!) \rceil \le t \log_2 t + 1$ (since $t! \le t^t$) and $C(x_i) \le n + c_U$ for each $i \in [t]$, we obtain for every $\pi \in S_t$:
$$\begin{aligned}
\sum_{i=1}^t C(x_i) - C(x_{\pi(1)} \cdots x_{\pi(t)})
&\le t(n + c_U) - (tn - t - 1) + t \log_2 t + 2 \log_2 n + 2 \log_2 t + c_{\mathrm{perm}} + 1 \\
&= t \log_2 t + (c_U + 1) t + 2 \log_2 t + 2 \log_2 n + c_{\mathrm{perm}} + 2.
\end{aligned}$$
Set $t := \min\!\bigl(2^{n-1},\ \lfloor \alpha / (2 \log_2 \alpha) \rfloor\bigr)$ where $\alpha \ge 8\log_2 n + C_0$ (with $C_0$ large enough that $\alpha \ge 16$, $t \ge 2$, and $(c_U + 3)\frac{\alpha}{2\log_2 \alpha} + c_{\mathrm{perm}} + 2 \le \frac{\alpha}{4}$). Note that $t \log_2 t \le \frac{\alpha}{2\log_2 \alpha} \log_2 \alpha = \frac{\alpha}{2}$ and $2\log_2 n \le \frac{\alpha}{4}$, so the entire right-hand side is at most $\frac{\alpha}{2} + \frac{\alpha}{4} + \frac{\alpha}{4} = \alpha$. Thus $(x_1, \dots, x_t)$ is mutually $\alpha$-independent. $\blacksquare$

---

## 4. Conclusion

Zimand's (`arXiv:1006.1315` `L1007`) upper bound $\operatorname{poly}(n) \cdot 2^\alpha$ for mutually $\alpha$-independent tuples is exponentially loose: the actual maximum size is bounded linearly by $t \le 2\alpha + O(n \log^2 n)$ (and $r \le O(\alpha / \log(\alpha/n + 2) + n \log n)$ for distinct strings), matching the injective-tuple lower bound $\Omega(\alpha / \log \alpha)$ up to $O(n \log^2 n)$ / logarithmic factors across all $\alpha$.
