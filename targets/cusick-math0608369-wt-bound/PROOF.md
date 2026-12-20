# Disproof of Conjecture 2 (`arXiv:math/0608369v1`, Section 6, `BalSymm.tex` L1436)

## Statement

Conjecture 2 of Cusick, Li, and Stănică (*"Balanced Symmetric Functions over $GF(p)$"*, `arXiv:math/0608369v1`, Section 6, `BalSymm.tex` L1436) states:

> If $n \ge 2(d - 1)$, $d$ is fixed and $\mathrm{wt}(d) \ge 6$, then $\mathrm{wt}(X(d, n)) - 2^{n-2} < 0$.

Here $X(d, n) = \sum_{1 \le i_1 < \dots < i_d \le n} x_{i_1}\cdots x_{i_d}$ is the elementary symmetric Boolean function of degree $d$ in $n$ variables over $\mathrm{GF}(2)$, $\mathrm{wt}(X(d, n))$ is the Hamming weight of its truth table on $\mathrm{GF}(2)^n$, and $\mathrm{wt}(d)$ is the number of `1`-bits in the binary expansion of $d$.

**Answer: `FALSE`.** We give explicit finite counterexamples for both even $d$ (with equality $n = 2(d - 1)$) and odd $d$ (with $n > 2(d - 1)$), as well as elementary infinite counterexample families for **every** binary weight $w = \mathrm{wt}(d) \ge 6$ (both even and odd $d$).

*(Scope note: this refutes Conjecture 2, the strict inequality $\mathrm{wt}(X(d, n)) - 2^{n-2} < 0$. It does **not** refute Conjecture 1 or eq. `(\ref{eq26})`, $\mathrm{wt}(X(d, n)) \ne 2^{n-2}$.)*

---

## Lemma 1 (Exact Weight Formula, Self-Contained)

Write $d \preceq i$ for nonnegative integers $d, i$ when every `1`-bit in the binary expansion of $d$ is also a `1`-bit in the binary expansion of $i$ (equivalently, $(i \mathbin{\&} d) = d$). Then for all integers $1 \le d \le n$,
$$\mathrm{wt}(X(d, n)) = \sum_{\substack{0 \le i \le n \\ d \preceq i}} \binom{n}{i}.$$

**Proof.** Let $x \in \mathrm{GF}(2)^n$ have Hamming weight $i$. Then $X(d, n)(x)$ is the number of $d$-element subsets of the $i$ coordinates equal to $1$, reduced modulo $2$, i.e., $\binom{i}{d} \bmod 2$.

In the polynomial ring $\mathrm{GF}(2)[t]$, let $i = \sum_{r \ge 0} i_r 2^r$ and $d = \sum_{r \ge 0} d_r 2^r$ with $i_r, d_r \in \{0, 1\}$. Using the Frobenius identity $(1 + t)^{2^r} = 1 + t^{2^r}$ in $\mathrm{GF}(2)[t]$,
$$(1 + t)^i = \prod_{r \ge 0} (1 + t^{2^r})^{i_r} = \sum_{m \ge 0} \left(\prod_{r \ge 0} \binom{i_r}{m_r}\right) t^m,$$
where the expansion is uniquely indexed by binary digits $m_r \in \{0, 1\}$ because each integer $m \ge 0$ has a unique binary representation $m = \sum_{r \ge 0} m_r 2^r$. Comparing the coefficient of $t^d$ gives
$$\binom{i}{d} \equiv \prod_{r \ge 0} \binom{i_r}{d_r} \pmod{2}.$$
Since $i_r, d_r \in \{0, 1\}$, we have $\binom{i_r}{d_r} = 1$ unless $(i_r, d_r) = (0, 1)$, in which case $\binom{0}{1} = 0$. Hence $\binom{i}{d} \equiv 1 \pmod 2$ if and only if $d_r \le i_r$ for every $r \ge 0$, i.e., $d \preceq i$. Summing over the $\binom{n}{i}$ vectors $x \in \mathrm{GF}(2)^n$ of weight $i$ yields the lemma. $\square$

*(This also matches eq. `(\ref{eq10})` of `BalSymm.tex`, L884–887.)*

---

## Theorem 1 (Explicit Counterexamples, Even and Odd)

Both pairs $(d, n)$ below satisfy $n \ge 2(d - 1)$, $\mathrm{wt}(d) = 6$, and $\mathrm{wt}(X(d, n)) > 2^{n-2}$:

1. **Even $d$, boundary $n = 2(d - 1)$:**
   $$d = 1008 = 63 \cdot 2^4 = (1111110000)_2, \qquad n = 2014 = 2(d - 1).$$
   Here $\mathrm{wt}(1008) = 6$, and the integers $i \in [0, 2014]$ with $1008 \preceq i$ are precisely $i \in \{1008, 1009, \dots, 1023\}$ (the next integer with bits $4..9$ all equal to $1$ is $2032 > 2014$). By exact integer arithmetic (verified by [verify.py](verify.py)),
   $$\mathrm{wt}(X(1008, 2014)) = \sum_{i=1008}^{1023} \binom{2014}{i} > 2^{2012}$$
   with $\mathrm{wt}(X(1008, 2014)) / 2^{2012} \in [1.0401, 1.0402]$.

2. **Odd $d$ (also refuting the conjecture under an implicit "$d$ odd" hypothesis):**
   $$d = 993 = 31 \cdot 2^5 + 1 = (1111100001)_2, \qquad n = 2015 > 1984 = 2(d - 1).$$
   Here $d$ is odd with $\mathrm{wt}(993) = 6$, and the integers $i \in [0, 2015]$ with $993 \preceq i$ are precisely the $16$ odd integers $\{993, 995, \dots, 1023\}$ (the next integer with bits $0, 5, 6, 7, 8, 9$ all equal to $1$ is $2017 > 2015$). By exact integer arithmetic (verified by [verify.py](verify.py)),
   $$\mathrm{wt}(X(993, 2015)) = \sum_{m=0}^{15} \binom{2015}{993 + 2m} > 2^{2013}$$
   with $\mathrm{wt}(X(993, 2015)) / 2^{2013} \in [1.0481, 1.0482]$.

*(As a remark, $\mathrm{wt}(X(993, 2015)) = \mathrm{wt}(X(1008, 2015))$ identically, because reflecting $993 + 2m \mapsto 2015 - (993 + 2m) = 1022 - 2m$ for $0 \le m \le 7$ maps $\{993, 995, \dots, 1007\}$ onto $\{1008, 1010, \dots, 1022\}$, which together with $\{1009, 1011, \dots, 1023\}$ gives $\{1008, \dots, 1023\}$.)*

Note that because `(\ref{eq26})` in Section 6 concerns fixed $d$ and all $n \ge 2(d - 1)$, either pair directly refutes the universal claim of Conjecture 2.

---

## Theorem 2 (Infinite Counterexample Families for Every $\mathrm{wt}(d) \ge 6$)

The failure is not isolated to a single $(d, n)$ or to $\mathrm{wt}(d) = 6$. The reason is that for fixed $d$ the authors' limit $\mathrm{wt}(X(d, n))/2^n \to 2^{-\mathrm{wt}(d)}$ requires $n$ to be large compared to $2^{2k}$ (where $k$ is the gap below a block of high `1`-bits of $d$), whereas $n \ge 2(d - 1)$ allows $n = \Theta(2^k)$, so the binomial distribution $\mathrm{Bin}(n, 1/2)$ concentrates inside a single interval of integers dominating $d$.

Fix any integer $w \ge 6$ and any integer $k \ge w + 4$.

### Part A (Even $d$)

Set
$$d = (2^w - 1) 2^k, \qquad n = 2d + 2^{k-1}.$$

1. **Hypotheses:** The binary expansion of $d$ has `1`-bits precisely in positions $\{k, k+1, \dots, k+w-1\}$, so $\mathrm{wt}(d) = w \ge 6$. Clearly $n = 2d + 2^{k-1} > 2(d - 1)$.
2. **Containment:** Let $i$ be any integer with $|i - n/2| < 2^{k-2}$. Since $n/2 = d + 2^{k-2}$, we have $d < i < d + 2^{k-1}$. Writing $i = d + r$, we have $1 \le r < 2^{k-1} < 2^k$, so the binary expansion of $r$ is supported on $\{0, 1, \dots, k-1\}$, disjoint from the support $\{k, \dots, k+w-1\}$ of $d$. Thus adding $r$ to $d$ produces no carries, every `1`-bit of $d$ remains `1` in $i$, and hence $d \preceq i$. Moreover $i < d + 2^{k-1} < 2d + 2^{k-1} = n$ (since $d > 0$).
3. **Chebyshev lower bound:** Let $X \sim \mathrm{Bin}(n, 1/2)$, so $\Pr[X = i] = \binom{n}{i} 2^{-n}$, $\mu = \mathbb{E}[X] = n/2$, and $\mathrm{Var}(X) = n/4$. By Lemma 1 and Chebyshev's inequality,
   $$\frac{\mathrm{wt}(X(d, n))}{2^n} = \Pr[d \preceq X \le n] \ge \Pr\big[|X - \mu| < 2^{k-2}\big] = 1 - \Pr\big[|X - \mu| \ge 2^{k-2}\big] \ge 1 - \frac{n/4}{(2^{k-2})^2} = 1 - \frac{4n}{2^{2k}}.$$
   Now
   $$n = 2(2^w - 1) 2^k + 2^{k-1} = \left(2^{w+1} - \tfrac{3}{2}\right) 2^k < 2^{w+1} \cdot 2^k,$$
   so using $k \ge w + 4$,
   $$\frac{4n}{2^{2k}} < \frac{2^{w+3}}{2^k} \le \frac{1}{2}.$$
   Therefore $\mathrm{wt}(X(d, n)) / 2^n > 1/2 > 1/4$, i.e., $\mathrm{wt}(X(d, n)) > 2^{n-1} > 2^{n-2}$.

### Part B (Odd $d$)

Set
$$d = (2^{w-1} - 1) 2^k + 1, \qquad n = 2d + 2^{k-1}.$$

1. **Hypotheses:** Since $w \ge 6$ and $k \ge w + 4 \ge 10 > 0$, the binary expansion of $d$ has `1`-bits precisely in positions $\{0\} \cup \{k, k+1, \dots, k+w-2\}$, so $d$ is odd and $\mathrm{wt}(d) = 1 + (w - 1) = w \ge 6$. Clearly $n = 2d + 2^{k-1} > 2(d - 1)$.
2. **Containment:** Let $i$ be any **odd** integer with $|i - n/2| < 2^{k-2}$. Since $n/2 = d + 2^{k-2}$, we have $d < i < d + 2^{k-1}$. Because both $i$ and $d$ are odd, $r = i - d$ is an even integer satisfying $2 \le r < 2^{k-1} < 2^k$, so the binary expansion of $r$ is supported on $\{1, \dots, k-1\}$, disjoint from $\{0\} \cup \{k, \dots, k+w-2\}$. Thus adding $r$ to $d$ produces no carries, giving $d \preceq i$. Moreover $i < d + 2^{k-1} < 2d + 2^{k-1} = n$.
3. **Chebyshev lower bound:** Let $X \sim \mathrm{Bin}(n, 1/2)$, with $\mu = n/2$ and $\mathrm{Var}(X) = n/4$. Since $n \ge 1$, the identity $(1 - 1)^n = 0$ gives $\sum_{i \text{ odd}} \binom{n}{i} = \sum_{i \text{ even}} \binom{n}{i} = 2^{n-1}$, so $\Pr[X \text{ is odd}] = 1/2$. Because
   $$\{X \text{ is odd}\} \subseteq \big\{X \text{ is odd and } |X - \mu| < 2^{k-2}\big\} \cup \big\{|X - \mu| \ge 2^{k-2}\big\},$$
   Lemma 1 and Chebyshev's inequality yield
   $$\frac{\mathrm{wt}(X(d, n))}{2^n} \ge \Pr\big[X \text{ is odd and } |X - \mu| < 2^{k-2}\big] \ge \frac{1}{2} - \Pr\big[|X - \mu| \ge 2^{k-2}\big] \ge \frac{1}{2} - \frac{4n}{2^{2k}}.$$
   Now
   $$n = 2\big((2^{w-1} - 1) 2^k + 1\big) + 2^{k-1} = \left(2^w - \tfrac{3}{2}\right) 2^k + 2 < 2^w \cdot 2^k$$
   (since $\tfrac{3}{2} \cdot 2^k \ge 3 \cdot 2^9 = 1536 > 2$), so using $k \ge w + 4$,
   $$\frac{4n}{2^{2k}} < \frac{2^{w+2}}{2^k} \le \frac{1}{4}.$$
   Therefore $\mathrm{wt}(X(d, n)) / 2^n > \tfrac{1}{2} - \tfrac{1}{4} = \tfrac{1}{4}$, i.e., $\mathrm{wt}(X(d, n)) > 2^{n-2}$. $\square$

*(Remark: As $k \to \infty$ for any fixed $w \ge 6$, $4n / 2^{2k} = O(2^{w-k}) \to 0$, so $\mathrm{wt}(X(d, n)) / 2^{n-2}$ approaches $4$ for the even family (Part A, since $\mathrm{wt}(X(d, n)) / 2^n \to 1$) and $2$ for the odd family (Part B, since $\mathrm{wt}(X(d, n)) / 2^n \to 1/2$).)*
